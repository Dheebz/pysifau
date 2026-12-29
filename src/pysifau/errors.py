"""Exceptions raised by the library.

Messages say where a problem is and what kind it is. They never contain the
offending value, because values may be student data.
"""

from __future__ import annotations


class SifError(Exception):
    """Base class for every error the library raises on purpose.

    Attributes:
        path: Location in the document, such as ``StudentPersonal/LocalId``.
        reason: What is wrong, without quoting any data.
    """

    def __init__(self, path: str, reason: str) -> None:
        """Create the error.

        Args:
            path: Location in the document. Empty if the whole document is at fault.
            reason: What is wrong, without quoting any data.
        """
        # Both arguments go to Exception so that the error can be
        # pickled, which is how it gets from one process to another.
        super().__init__(path, reason)
        self.path: str = path
        self.reason: str = reason

    def __str__(self) -> str:
        """Return the path and reason as one line."""
        return f"{self.path}: {self.reason}" if self.path else self.reason


class DecodeError(SifError):
    """Input could not be turned into an object without losing information."""


class EncodeError(SifError):
    """An object could not be written without losing information."""
