"""The result types returned by validation."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum


class Rule(StrEnum):
    """The kinds of rule that validation checks."""

    REQUIRED = "required"
    NOT_NILLABLE = "not_nillable"
    UNKNOWN_FIELD = "unknown_field"
    UNKNOWN_CODE = "unknown_code"
    WRONG_TYPE = "wrong_type"
    PATTERN = "pattern"
    RANGE = "range"
    MAX_LENGTH = "max_length"
    TOO_FEW_ITEMS = "too_few_items"
    NOT_EXACTLY_ONE = "not_exactly_one"


@dataclass(frozen=True, slots=True)
class Issue:
    """One broken rule.

    Attributes:
        path: Location of the problem, such as ``StudentPersonal/LocalId``.
        rule: The rule that was broken.
    """

    path: str
    rule: Rule

    def __str__(self) -> str:
        """Return the path and rule as one line."""
        return f"{self.path}: {self.rule}"
