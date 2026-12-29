"""Writing of models to PESC JSON."""

from __future__ import annotations

import json
from collections.abc import Iterable
from decimal import Decimal

from pysifau._runtime.access import FieldState, item_path, list_items, nested_model, present_fields
from pysifau._runtime.fields import FieldSpec, Kind
from pysifau._runtime.json.names import key_of
from pysifau._runtime.model import SifModel, SifObject
from pysifau._runtime.scalars import JsonType
from pysifau._runtime.values import encode_text, scalar_of
from pysifau.errors import EncodeError

_ENCODER: json.JSONEncoder = json.JSONEncoder(ensure_ascii=False)


def _number(text: str, path: str) -> int | float:
    """Convert decimal text to a JSON number without losing precision."""
    exact: Decimal = Decimal(value=text)
    if exact == exact.to_integral_value():
        return int(exact)
    number: float = float(text)
    if Decimal(value=repr(number)) != exact:
        raise EncodeError(path, "has more digits than a JSON number can hold exactly")
    return number


def _scalar(spec: FieldSpec, value: object, path: str) -> str | int | float | bool:
    """Convert a value to the JSON type that the official schema requires."""
    text: str = encode_text(spec=spec, value=value, path=path)
    json_type: JsonType = scalar_of(spec=spec).json_type
    if json_type is JsonType.BOOLEAN:
        return text == "true"
    if json_type is JsonType.INTEGER:
        return int(text)
    if json_type is JsonType.NUMBER:
        return _number(text=text, path=path)
    return text


def _value(spec: FieldSpec, value: object, path: str) -> object:
    """Convert a nested model or a scalar."""
    if spec.model is None:
        return _scalar(spec=spec, value=value, path=path)
    return _model(nested_model(spec=spec, value=value, path=path), path=path)


def _field(state: FieldState) -> object:
    """Convert the content of one field."""
    spec: FieldSpec = state.spec
    if spec.kind is Kind.MIXED:
        raise EncodeError(state.path, "free-form XML is not supported in JSON")
    if state.nil:
        if state.value is not None:
            raise EncodeError(state.path, "is nil with attributes, which JSON cannot express")
        return None
    if spec.item is None:
        return _value(spec=spec, value=state.value, path=state.path)
    items: list[object] = [
        _value(spec=spec, value=item, path=item_path(path=state.path, spec=spec, index=index))
        for index, item in enumerate(iterable=list_items(state=state))
    ]
    return {spec.item: items}


def _model(model: SifModel, path: str) -> dict[str, object]:
    """Convert a model to a JSON object."""
    return {
        key_of(spec=state.spec): _field(state=state)
        for state in present_fields(model=model, path=path)
    }


def _serialise(name: str, content: object) -> str:
    return _ENCODER.encode(o={name: content})


def encode_object(value: SifObject) -> str:
    """Write one object as a document.

    Args:
        value: The object.

    Returns:
        The JSON text.

    Raises:
        EncodeError: If the object cannot be written exactly.
    """
    return _serialise(value.sif_name, content=_model(model=value, path=value.sif_name))


def encode_collection(values: Iterable[SifObject], model: type[SifObject]) -> str:
    """Write objects as a collection document.

    Args:
        values: The objects.
        model: The class of every object.

    Returns:
        The JSON text.

    Raises:
        EncodeError: If an object is of another class or cannot be written exactly.
    """
    spec: FieldSpec = FieldSpec(wire=model.sif_collection, item=model.sif_name, model=model)
    state: FieldState = FieldState(spec=spec, value=list(values), path=spec.wire)
    return _serialise(name=model.sif_collection, content=_field(state=state))
