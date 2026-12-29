"""Metadata that ties a Python field to its place in a SIF document.

Generated models attach a `FieldSpec` to every field. The codecs and the
validator read these specs and hold no knowledge of any particular object.
"""

from __future__ import annotations

import dataclasses
from dataclasses import dataclass
from enum import Enum
from functools import cache
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from pysifau._runtime.code import Code
    from pysifau._runtime.model import SifModel
    from pysifau._runtime.scalars import Scalar

_METADATA_KEY: str = "pysifau"


class Kind(Enum):
    """Where a field lives in the XML."""

    ELEMENT = "element"
    ATTRIBUTE = "attribute"
    TEXT = "text"
    MIXED = "mixed"


class Privacy(Enum):
    """The privacy rating published in the schema.

    ``UNRATED`` means the schema gives no rating. It does not mean safe.
    """

    UNRATED = ""
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"
    EXTREME = "Extreme"


@dataclass(frozen=True, slots=True, kw_only=True)
class FieldSpec:
    """How one field is read, written and validated.

    Attributes:
        wire: Element or attribute name in the document.
        scalar: Text conversion, if the field holds a scalar or a code.
        code: Code set, if the field holds a code.
        open_code: Whether values outside the code set are allowed.
        model: Nested model, if the field holds one.
        kind: Where the field lives in the XML.
        item: Element name of each item, if the field is a flattened list.
        items_required: Whether a flattened list must have at least one item.
        required: Whether the field is mandatory in a complete object.
        nillable: Whether the field may be explicitly empty.
        one_of: Whether the field is one of a set of which exactly one is used.
        single_element: Whether mixed content must be exactly one element.
        pattern: Regular expression the text must match in full.
        minimum: Smallest allowed number.
        maximum: Largest allowed number.
        max_length: Longest allowed text.
        privacy: Published privacy rating.
        name: Python attribute name. Filled in by `specs_of`.
    """

    wire: str
    scalar: Scalar | None = None
    code: type[Code] | None = None
    open_code: bool = False
    model: type[SifModel] | None = None
    kind: Kind = Kind.ELEMENT
    item: str | None = None
    items_required: bool = False
    required: bool = False
    nillable: bool = False
    one_of: bool = False
    single_element: bool = False
    pattern: str | None = None
    minimum: int | None = None
    maximum: int | None = None
    max_length: int | None = None
    privacy: Privacy = Privacy.UNRATED
    name: str = ""


def sif_field(spec: FieldSpec) -> Any:  # noqa: ANN401 - mirrors dataclasses.field
    """Declare a model field.

    Args:
        spec: How the field maps to the document.

    Returns:
        A dataclass field that defaults to None.
    """
    return dataclasses.field(default=None, metadata={_METADATA_KEY: spec})


@cache
def specs_of(model: type[SifModel]) -> tuple[FieldSpec, ...]:
    """List the specs of a model in schema order.

    Args:
        model: The model class.

    Returns:
        One spec per SIF field, each with its Python name filled in.
    """
    return tuple(
        dataclasses.replace(field.metadata[_METADATA_KEY], name=field.name)
        for field in dataclasses.fields(class_or_instance=model)
        if _METADATA_KEY in field.metadata
    )
