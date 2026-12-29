"""Handling of content that the schema does not define."""

from __future__ import annotations

from collections.abc import Callable
from typing import TypeAlias

from pysifau.errors import DecodeError

UnknownHandler: TypeAlias = Callable[[str], None]
"""Called with the path of each piece of unknown content that is skipped."""


def report_unknown(path: str, handler: UnknownHandler | None) -> None:
    """Report unknown content.

    Args:
        path: Location of the content.
        handler: The caller's handler, or None to refuse unknown content.

    Raises:
        DecodeError: If there is no handler.
    """
    if handler is None:
        raise DecodeError(path, "not defined in the schema")
    handler(path)
