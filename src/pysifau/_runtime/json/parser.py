"""The only place where JSON text is parsed."""

from __future__ import annotations

import json
from decimal import Decimal
from typing import Any, NoReturn

from pysifau.errors import DecodeError


def _unique_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    """Build an object, refusing duplicate keys that would lose data."""
    result: dict[str, Any] = dict(pairs)
    if len(result) != len(pairs):
        raise DecodeError("", "an object has the same key twice")
    return result


def _no_constants(name: str) -> NoReturn:
    """Refuse NaN and infinities, which are not JSON."""
    raise DecodeError("", "NaN and Infinity are not allowed")


def parse_json(data: bytes | str) -> object:
    """Parse untrusted JSON.

    Args:
        data: The document.

    Returns:
        The parsed value. Numbers with a fraction become ``Decimal``.

    Raises:
        DecodeError: If the JSON is malformed or ambiguous.
    """
    try:
        return json.loads(
            s=data,
            parse_float=Decimal,
            parse_constant=_no_constants,
            object_pairs_hook=_unique_keys,
        )
    except (ValueError, RecursionError):
        # JSONDecodeError keeps the whole document, so it must not be chained.
        pass
    raise DecodeError("", "malformed JSON")
