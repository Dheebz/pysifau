"""Reading of models from PESC JSON."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from typing import TypeVar

from pysifau._runtime.access import child_path, item_path
from pysifau._runtime.fields import FieldSpec, Kind, specs_of
from pysifau._runtime.json.names import key_of
from pysifau._runtime.json.parser import parse_json
from pysifau._runtime.model import SifModel, SifObject
from pysifau._runtime.scalars import JsonType
from pysifau._runtime.unknown import UnknownHandler, report_unknown
from pysifau._runtime.values import decode_text, scalar_of
from pysifau.errors import DecodeError

ModelT = TypeVar(name="ModelT", bound=SifModel)
ObjectT = TypeVar(name="ObjectT", bound=SifObject)


def _as_object(value: object, path: str) -> dict[str, object]:
    if not isinstance(value, dict):
        raise DecodeError(path, "expected a JSON object")
    return value


def _scalar_text(spec: FieldSpec, value: object, path: str) -> str:
    """Return the wire text of a JSON scalar.

    The official JSON Schema writes numbers and booleans natively, but the
    official examples write them as strings. Both are accepted.
    """
    json_type: JsonType = scalar_of(spec=spec).json_type
    if isinstance(value, str):
        return value
    if isinstance(value, bool):
        if json_type is JsonType.BOOLEAN:
            return "true" if value else "false"
    elif isinstance(value, int):
        if json_type in (JsonType.INTEGER, JsonType.NUMBER):
            return str(object=value)
    elif isinstance(value, Decimal) and json_type is JsonType.NUMBER:
        return f"{value:f}"
    raise DecodeError(path, f"has the wrong JSON type, expected {json_type.value}")


@dataclass(frozen=True, slots=True)
class JsonDecoder:
    """Reads models from parsed JSON.

    Attributes:
        on_unknown: Handler for unknown content, or None to refuse it.
    """

    on_unknown: UnknownHandler | None = None

    def model(self, value: object, model: type[ModelT], path: str) -> ModelT:
        """Read one model.

        Args:
            value: The JSON object to read.
            model: The class to create.
            path: Location, for errors.

        Returns:
            The new object.

        Raises:
            DecodeError: If the JSON does not fit the model.
        """
        result: ModelT = model()
        known: dict[str, FieldSpec] = {key_of(spec=spec): spec for spec in specs_of(model=model)}
        for key, item in _as_object(value=value, path=path).items():
            spec: FieldSpec | None = known.get(key)
            if spec is None:
                report_unknown(path=f"{path}/{key}", handler=self.on_unknown)
                continue
            where: str = child_path(parent=path, spec=spec)
            if spec.kind is Kind.MIXED:
                raise DecodeError(where, "free-form XML is not supported in JSON")
            if item is None:
                if spec.kind is not Kind.ELEMENT:
                    raise DecodeError(where, "is null, which only elements can be")
                result.nil_fields.add(spec.name)
            elif spec.item is not None:
                setattr(result, spec.name, self.items(value=item, spec=spec, path=where))
            else:
                setattr(result, spec.name, self._value(value=item, spec=spec, path=where))
        return result

    def items(self, value: object, spec: FieldSpec, path: str) -> list[object]:
        """Read a list wrapper.

        Args:
            value: The wrapper object.
            spec: The list field.
            path: Location, for errors.

        Returns:
            The items.

        Raises:
            DecodeError: If the wrapper does not hold an array.
        """
        items: object = []
        for key, content in _as_object(value=value, path=path).items():
            if key == spec.item:
                items = content
            else:
                report_unknown(path=f"{path}/{key}", handler=self.on_unknown)
        if not isinstance(items, list):
            raise DecodeError(f"{path}/{spec.item}", "expected a JSON array")
        return [
            self._value(value=item, spec=spec, path=item_path(path=path, spec=spec, index=index))
            for index, item in enumerate(iterable=items)
        ]

    def _value(self, value: object, spec: FieldSpec, path: str) -> object:
        """Read one value, which is either a nested model or a scalar."""
        if spec.model is not None:
            return self.model(value=value, model=spec.model, path=path)
        return decode_text(
            spec=spec, text=_scalar_text(spec=spec, value=value, path=path), path=path
        )


def _root(data: bytes | str, name: str) -> object:
    """Parse a document and return the content of its single root key."""
    document: dict[str, object] = _as_object(value=parse_json(data=data), path="")
    if list(document) != [name]:
        raise DecodeError("", f"expected an object with the single key {name}")
    return document[name]


def decode_object(
    data: bytes | str, model: type[ObjectT], *, on_unknown: UnknownHandler | None
) -> ObjectT:
    """Read a document that holds one object.

    Args:
        data: The document.
        model: The class to create.
        on_unknown: Handler for unknown content, or None to refuse it.

    Returns:
        The new object.

    Raises:
        DecodeError: If the document cannot be read as this object.
    """
    return JsonDecoder(on_unknown=on_unknown).model(
        value=_root(data=data, name=model.sif_name), model=model, path=model.sif_name
    )


def decode_collection(
    data: bytes | str, model: type[ObjectT], *, on_unknown: UnknownHandler | None
) -> list[ObjectT]:
    """Read a document that holds a collection of objects.

    Args:
        data: The document.
        model: The class of each object.
        on_unknown: Handler for unknown content, or None to refuse it.

    Returns:
        The objects, in document order.

    Raises:
        DecodeError: If the document cannot be read as this collection.
    """
    spec: FieldSpec = FieldSpec(wire=model.sif_collection, item=model.sif_name, model=model)
    root: object = _root(data=data, name=model.sif_collection)
    items: list[object] = JsonDecoder(on_unknown=on_unknown).items(
        value=root, spec=spec, path=spec.wire
    )
    return [item for item in items if isinstance(item, model)]
