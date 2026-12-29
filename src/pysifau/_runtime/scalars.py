"""Conversion between XSD scalar text and Python values.

Each `Scalar` knows how to parse and format one XSD type. Conversions are exact:
a value that cannot be represented exactly is refused, never rounded.
"""

from __future__ import annotations

import base64
import contextlib
import datetime as dt
import re
from collections.abc import Callable
from dataclasses import dataclass
from decimal import Decimal
from enum import Enum
from typing import TypeAlias

_DATE: str = r"[0-9]{4}-[0-9]{2}-[0-9]{2}"
_TIME: str = r"[0-9]{2}:[0-9]{2}:[0-9]{2}(?:\.[0-9]{1,6})?(?:Z|[+-][0-9]{2}:[0-9]{2})?"
_INTEGER: str = r"[+-]?[0-9]+"
_G_YEAR: str = r"-?[0-9]{4,}"
_DURATION: str = (
    r"-?P(?=.)(?:[0-9]+Y)?(?:[0-9]+M)?(?:[0-9]+D)?"
    r"(?:T(?=.)(?:[0-9]+H)?(?:[0-9]+M)?(?:[0-9]+(?:\.[0-9]+)?S)?)?"
)
_ANYTHING: str = r"(?s:.*)"

ScalarValue: TypeAlias = str | int | bool | Decimal | bytes | dt.date | dt.time | dt.datetime


class JsonType(Enum):
    """How a scalar is written in PESC JSON."""

    STRING = "string"
    INTEGER = "integer"
    NUMBER = "number"
    BOOLEAN = "boolean"


class Whitespace(Enum):
    """XSD whitespace handling, applied when reading."""

    PRESERVE = "preserve"
    REPLACE = "replace"
    COLLAPSE = "collapse"

    def apply(self, text: str) -> str:
        """Normalise text.

        Args:
            text: The raw text.

        Returns:
            The text after the XSD whitespace rule is applied.
        """
        if self is Whitespace.PRESERVE:
            return text
        text = re.sub(pattern=r"[\t\n\r]", repl=" ", string=text)
        if self is Whitespace.COLLAPSE:
            text = re.sub(pattern=r" +", repl=" ", string=text).strip(" ")
        return text


def _parse_boolean(text: str) -> bool:
    return text in ("true", "1")


def _format_boolean(value: bool) -> str:
    return "true" if value else "false"


def _format_year(value: int) -> str:
    return f"{value:05d}" if value < 0 else f"{value:04d}"


def _parse_base64(text: str) -> bytes:
    return base64.b64decode(s=text.replace(" ", ""), validate=True)


def _format_base64(value: bytes) -> str:
    return base64.b64encode(s=value).decode()


def _parse_partial_date(text: str) -> str:
    """Check a date, year-month or year, and keep it as written."""
    dt.date.fromisoformat((text + "-01-01")[:10])
    return text


@dataclass(frozen=True, slots=True)
class _Rules:
    """Everything that distinguishes one scalar type from another."""

    python_type: type
    parse: Callable[[str], ScalarValue] = str
    format: Callable[..., str] = str
    pattern: str = _ANYTHING
    whitespace: Whitespace = Whitespace.COLLAPSE
    json_type: JsonType = JsonType.STRING
    minimum: int | None = None
    maximum: int | None = None


class Scalar(Enum):
    """The XSD scalar types used by SIF AU."""

    STRING = _Rules(python_type=str, whitespace=Whitespace.PRESERVE)
    NORMALIZED_STRING = _Rules(python_type=str, whitespace=Whitespace.REPLACE)
    TOKEN = _Rules(python_type=str)
    BOOLEAN = _Rules(
        python_type=bool,
        parse=_parse_boolean,
        format=_format_boolean,
        pattern=r"true|false|1|0",
        json_type=JsonType.BOOLEAN,
    )
    DECIMAL = _Rules(
        python_type=Decimal,
        parse=Decimal,
        format=lambda value: format(value, "f"),
        pattern=r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)",
        json_type=JsonType.NUMBER,
    )
    INTEGER = _Rules(
        python_type=int, parse=int, format=str, pattern=_INTEGER, json_type=JsonType.INTEGER
    )
    INT = _Rules(
        python_type=int,
        parse=int,
        format=str,
        pattern=_INTEGER,
        json_type=JsonType.INTEGER,
        minimum=-(2**31),
        maximum=2**31 - 1,
    )
    UNSIGNED_INT = _Rules(
        python_type=int,
        parse=int,
        format=str,
        pattern=_INTEGER,
        json_type=JsonType.INTEGER,
        minimum=0,
        maximum=2**32 - 1,
    )
    DATE = _Rules(
        python_type=dt.date, parse=dt.date.fromisoformat, format=dt.date.isoformat, pattern=_DATE
    )
    TIME = _Rules(
        python_type=dt.time, parse=dt.time.fromisoformat, format=dt.time.isoformat, pattern=_TIME
    )
    DATE_TIME = _Rules(
        python_type=dt.datetime,
        parse=dt.datetime.fromisoformat,
        format=dt.datetime.isoformat,
        pattern=f"{_DATE}T{_TIME}",
    )
    G_YEAR = _Rules(python_type=int, parse=int, format=_format_year, pattern=_G_YEAR)
    PARTIAL_DATE = _Rules(
        python_type=str,
        parse=_parse_partial_date,
        format=str,
        pattern=r"[0-9]{4}(?:-[0-9]{2}(?:-[0-9]{2})?)?",
    )
    # Kept as text, since a timedelta cannot hold months or years.
    DURATION = _Rules(python_type=str, pattern=_DURATION)
    BASE64 = _Rules(python_type=bytes, parse=_parse_base64, format=_format_base64)

    @property
    def python_type(self) -> type:
        """The Python type that holds values of this scalar."""
        return self.value.python_type

    @property
    def json_type(self) -> JsonType:
        """How values are written in PESC JSON."""
        return self.value.json_type

    @property
    def minimum(self) -> int | None:
        """Smallest value of the XSD type, if it has a limit."""
        return self.value.minimum

    @property
    def maximum(self) -> int | None:
        """Largest value of the XSD type, if it has a limit."""
        return self.value.maximum

    @property
    def text_pattern(self) -> str | None:
        """What the text must match, for a type that is kept as text but has a format."""
        pattern: str = self.value.pattern
        return None if self.python_type is not str or pattern == _ANYTHING else pattern

    def accepts(self, value: object) -> bool:
        """Report whether a value has the right Python type.

        ``bool`` is not accepted as an integer, nor ``datetime`` as a date,
        although Python treats both as subclasses.

        Args:
            value: The value to check.

        Returns:
            True if the type is right.
        """
        if isinstance(value, bool) and self.python_type is not bool:
            return False
        if isinstance(value, dt.datetime) and self.python_type is not dt.datetime:
            return False
        return isinstance(value, self.python_type)

    def in_range(self, value: object) -> bool:
        """Report whether a value is within the limits of the XSD type.

        Args:
            value: A value of the right Python type.

        Returns:
            True if the value is in range, or the type has no limits.
        """
        if not isinstance(value, int):
            return True
        low: int | None = self.minimum
        high: int | None = self.maximum
        return (low is None or value >= low) and (high is None or value <= high)

    def parse(self, text: str) -> ScalarValue | None:
        """Convert wire text to a Python value.

        Args:
            text: The text from the document.

        Returns:
            The value, or None if the text is not valid for this type. None is
            used instead of an exception because Python's own conversion errors
            quote the text, which may be student data.
        """
        text = self.value.whitespace.apply(text=text)
        if re.fullmatch(pattern=self.value.pattern, string=text) is None:
            return None
        with contextlib.suppress(ValueError):
            return self.value.parse(text)
        return None

    def format(self, value: object) -> str | None:
        """Convert a Python value to wire text.

        Args:
            value: The value to write.

        Returns:
            The text, or None if the value cannot be written as this type.
        """
        if not self.accepts(value=value):
            return None
        text: str = self.value.format(value)
        return text if re.fullmatch(pattern=self.value.pattern, string=text) else None
