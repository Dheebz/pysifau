"""Base class for code sets."""

from __future__ import annotations

import contextlib
from enum import StrEnum
from typing import Self


class Code(StrEnum):
    """A code from a SIF code set.

    A member is a string equal to its wire value and also carries the label
    published in the specification.
    """

    label: str

    def __new__(cls, value: str, label: str = "") -> Self:
        """Create a member.

        Args:
            value: The code as it appears on the wire.
            label: The published meaning of the code.

        Returns:
            The new member.
        """
        member: Self = str.__new__(cls, object=value)
        member._value_ = value
        member.label = label
        return member

    @classmethod
    def lookup(cls, value: str) -> Self | None:
        """Find a member by its code.

        Args:
            value: The code as it appears on the wire.

        Returns:
            The member, or None if the code is not in the set.
        """
        with contextlib.suppress(ValueError):
            return cls(value)
        return None
