"""Public description of the fields of a model.

Use this to build tables, forms or documentation from the models without
depending on how the library stores its metadata.
"""

from __future__ import annotations

import inspect
import re
from dataclasses import dataclass
from functools import cache

from pysifau._runtime.code import Code
from pysifau._runtime.fields import FieldSpec, Kind, Privacy, specs_of
from pysifau._runtime.model import SifModel
from pysifau._runtime.values import scalar_of

_ENTRY: re.Pattern[str] = re.compile(
    pattern=r"^    (?P<name>\w+): (?P<text>.*(?:\n        .*)*)", flags=re.MULTILINE
)


@dataclass(frozen=True, slots=True, kw_only=True)
class FieldInfo:
    """What a field holds.

    Attributes:
        name: Python attribute name, such as ``local_id``.
        sif_name: Name in the document, such as ``LocalId``. Empty for the text
            of an element and for the content of extended elements.
        type: Type of the value, or of each item if the field is a list. It is
            either a plain Python type or another model.
        is_list: Whether the field holds a list.
        item_name: Name of each item in the document, if the field is a list.
        is_attribute: Whether it is an attribute in XML, and not an element.
        required: Whether a complete object must have the field.
        nillable: Whether the field may be explicitly empty.
        one_of: Whether the field is an alternative. A complete object has
            exactly one of the fields of a model that are marked in this way.
        items_required: Whether a list must have at least one item.
        codes: The code set, if there is one. Values that are not in it are
            still read, as plain strings.
        open_codes: Whether values that are not in the code set are valid.
        pattern: Regular expression that the whole text must match, if there is one.
        max_length: Longest valid text, if there is a limit. SIF rarely sets one.
        minimum: Smallest valid number, if there is a limit.
        maximum: Largest valid number, if there is a limit.
        privacy: Published privacy rating. ``UNRATED`` does not mean safe.
        description: What the specification says about the field. Empty if Python runs
            without docstrings (``-OO``).
    """

    name: str
    sif_name: str
    type: type
    is_list: bool
    item_name: str | None
    is_attribute: bool
    required: bool
    nillable: bool
    one_of: bool
    items_required: bool
    codes: type[Code] | None
    open_codes: bool
    pattern: str | None
    max_length: int | None
    minimum: int | None
    maximum: int | None
    privacy: Privacy
    description: str


@cache
def _descriptions(model: type[SifModel]) -> dict[str, str]:
    """Read what the generated docstring of a model says about each field."""
    _, _, attributes = inspect.cleandoc(doc=model.__doc__ or "").partition("\nAttributes:\n")
    return {
        entry["name"]: " ".join(entry["text"].split())
        for entry in _ENTRY.finditer(string=attributes)
    }


def _describe_field(spec: FieldSpec, description: str) -> FieldInfo:
    """Describe one field."""
    value_type: type = spec.model if spec.model is not None else scalar_of(spec=spec).python_type
    minimum: int | None = spec.minimum
    maximum: int | None = spec.maximum
    pattern: str | None = spec.pattern
    if spec.scalar is not None:
        # The generated limits are always within those of the type itself.
        minimum = spec.scalar.minimum if minimum is None else minimum
        maximum = spec.scalar.maximum if maximum is None else maximum
        pattern = spec.scalar.text_pattern if pattern is None else pattern
    return FieldInfo(
        name=spec.name,
        sif_name=spec.wire,
        type=value_type,
        is_list=spec.item is not None,
        item_name=spec.item,
        is_attribute=spec.kind is Kind.ATTRIBUTE,
        required=spec.required,
        nillable=spec.nillable,
        one_of=spec.one_of,
        items_required=spec.items_required,
        codes=spec.code,
        open_codes=spec.open_code,
        pattern=pattern,
        max_length=spec.max_length,
        minimum=minimum,
        maximum=maximum,
        privacy=spec.privacy,
        description=description,
    )


def describe(model: type[SifModel]) -> tuple[FieldInfo, ...]:
    """Describe the fields of a model.

    Args:
        model: The model class, such as ``StudentDailyAttendance``. For a field
            that holds another model, pass its ``type`` to describe that too.

    Returns:
        One description per field, in schema order with attributes first.
    """
    descriptions: dict[str, str] = _descriptions(model=model)
    return tuple(
        _describe_field(spec=spec, description=descriptions.get(spec.name, ""))
        for spec in specs_of(model=model)
    )
