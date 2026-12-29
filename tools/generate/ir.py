"""The generator's own description of what to write.

Reading produces these objects and rendering consumes them, so neither side
knows about the other.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True, slots=True)
class CodeSet:
    """A code set.

    Attributes:
        name: Python class name.
        doc: Published description.
        codes: Each code and its label.
    """

    name: str
    doc: str
    codes: tuple[tuple[str, str], ...]


@dataclass(frozen=True, slots=True, kw_only=True)
class Simple:
    """A resolved simple type.

    Attributes:
        scalar: Name of the runtime ``Scalar`` member.
        code: Code set that limits the value, if any.
        open_code: Whether other values are allowed as well.
        pattern: Regular expression for the whole text.
        minimum: Smallest number.
        maximum: Largest number.
        max_length: Longest text.
    """

    scalar: str
    code: CodeSet | None = None
    open_code: bool = False
    pattern: str | None = None
    minimum: int | None = None
    maximum: int | None = None
    max_length: int | None = None


@dataclass(frozen=True, slots=True, kw_only=True)
class Field:
    """A field of a model.

    Attributes:
        name: Python name.
        wire: Name in the document. Empty for text and mixed content.
        type: What the field holds.
        kind: Name of the runtime ``Kind`` member.
        doc: Published description.
        privacy: Published privacy rating.
        item: Element name of each item, if the field is a flattened list.
        items_required: Whether the list must have an item.
        required: Whether the field is mandatory.
        nillable: Whether the field may be explicitly empty.
        one_of: Whether the field is one of a set of which exactly one is used.
        single_element: Whether mixed content must be exactly one element.
    """

    name: str
    wire: str
    type: Simple | Model
    kind: str = "ELEMENT"
    doc: str = ""
    privacy: str = ""
    item: str | None = None
    items_required: bool = False
    required: bool = False
    nillable: bool = False
    one_of: bool = False
    single_element: bool = False


@dataclass(slots=True, kw_only=True)
class Model:
    """A complex type.

    Attributes:
        name: Python class name.
        module: Python module that holds it.
        doc: Published description.
        privacy: Published privacy rating of the type as a whole.
        fields: Its fields, in schema order.
        sif_name: Element name, for top-level objects only.
        sif_collection: Collection element name, for top-level objects only.
    """

    name: str
    module: str
    doc: str
    privacy: str = ""
    fields: list[Field] = field(default_factory=list)
    sif_name: str | None = None
    sif_collection: str | None = None
