"""PESC JSON naming."""

from __future__ import annotations

from pysifau._runtime.fields import FieldSpec, Kind

TEXT_KEY: str = "value"
"""The key for an element's text when the element also has attributes."""


def key_of(spec: FieldSpec) -> str:
    """Return the JSON key of a field.

    Args:
        spec: The field.

    Returns:
        The wire name, or ``value`` for element text.
    """
    return TEXT_KEY if spec.kind in (Kind.TEXT, Kind.MIXED) else spec.wire
