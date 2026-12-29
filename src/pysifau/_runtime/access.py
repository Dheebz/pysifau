"""Reading of model state for writers and the validator."""

from __future__ import annotations

from collections.abc import Iterator
from dataclasses import dataclass

from pysifau._runtime.fields import FieldSpec, Kind, specs_of
from pysifau._runtime.model import SifModel
from pysifau.errors import EncodeError


@dataclass(frozen=True, slots=True)
class FieldState:
    """The current state of one field that is present on a model.

    Attributes:
        spec: The field.
        value: Its value. A nil field has None, or a model with only attributes.
        path: Its location.
        nil: Whether the field is explicitly empty.
    """

    spec: FieldSpec
    value: object
    path: str
    nil: bool = False


def is_nil(model: SifModel, spec: FieldSpec) -> bool:
    """Report whether a field is explicitly empty.

    Args:
        model: The object that has the field.
        spec: The field.

    Returns:
        True if the field is marked as nil and has no content. Attributes do not
        count as content, because the XSD allows them on a nil element.
    """
    if spec.name not in model.nil_fields:
        return False
    value: object = getattr(model, spec.name)
    if not isinstance(value, SifModel):
        return value is None
    return not value.nil_fields and all(
        getattr(value, inner.name) is None
        for inner in specs_of(model=type(value))
        if inner.kind is not Kind.ATTRIBUTE
    )


def child_path(parent: str, spec: FieldSpec) -> str:
    """Build the path of a field.

    Args:
        parent: Path of the containing element.
        spec: The field.

    Returns:
        The field's path. Attributes are marked with ``@``.
    """
    if spec.kind is Kind.ATTRIBUTE:
        return f"{parent}/@{spec.wire}"
    if spec.kind is Kind.ELEMENT:
        return f"{parent}/{spec.wire}"
    return parent


def item_path(path: str, spec: FieldSpec, index: int) -> str:
    """Build the path of one list item.

    Args:
        path: Path of the list.
        spec: The list field.
        index: Zero-based position.

    Returns:
        The item's path, numbered from one as XPath does.
    """
    return f"{path}/{spec.item}[{index + 1}]"


def present_fields(model: SifModel, path: str) -> Iterator[FieldState]:
    """List the fields to write, in schema order.

    Args:
        model: The object being written.
        path: Its location.

    Yields:
        Each field that has a value or is nil.

    Raises:
        EncodeError: If ``nil_fields`` holds a name that cannot be written as nil.
    """
    specs: tuple[FieldSpec, ...] = specs_of(model=type(model))
    elements: set[str] = {spec.name for spec in specs if spec.kind is Kind.ELEMENT}
    if not model.nil_fields <= elements:
        raise EncodeError(path, "nil_fields names something that is not an element field")
    for spec in specs:
        value: object = getattr(model, spec.name)
        nil: bool = is_nil(model=model, spec=spec)
        if value is not None or nil:
            yield FieldState(
                spec=spec, value=value, path=child_path(parent=path, spec=spec), nil=nil
            )


def list_items(state: FieldState) -> list[object]:
    """Return the items of a list field.

    Args:
        state: The list field.

    Returns:
        Its items.

    Raises:
        EncodeError: If the value is not a list.
    """
    if not isinstance(state.value, list):
        raise EncodeError(state.path, "must be a list")
    return state.value


def nested_model(spec: FieldSpec, value: object, path: str) -> SifModel:
    """Check that a value is the model the field expects.

    Args:
        spec: The field.
        value: The value.
        path: Its location.

    Returns:
        The same value, with its type known.

    Raises:
        EncodeError: If the value is something else.
    """
    if spec.model is None or type(value) is not spec.model:
        raise EncodeError(path, "is not the expected type of object")
    return value
