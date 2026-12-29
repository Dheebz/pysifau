"""Reading of models from XML."""

from __future__ import annotations

import xml.etree.ElementTree as ET
from dataclasses import dataclass
from typing import TypeVar

from pysifau._runtime.access import child_path, item_path
from pysifau._runtime.fields import FieldSpec, Kind, specs_of
from pysifau._runtime.model import SifModel, SifObject
from pysifau._runtime.unknown import UnknownHandler, report_unknown
from pysifau._runtime.values import decode_text
from pysifau._runtime.xml.fragment import content_to_text
from pysifau._runtime.xml.names import SCHEMA_HINTS, SIF_NAMESPACE, XSI_NIL, display_name
from pysifau._runtime.xml.parser import parse_document
from pysifau.errors import DecodeError

ModelT = TypeVar(name="ModelT", bound=SifModel)
ObjectT = TypeVar(name="ObjectT", bound=SifObject)


def _qualified(name: str) -> str:
    return f"{{{SIF_NAMESPACE}}}{name}"


def _is_nil(element: ET.Element, path: str) -> bool:
    """Report whether an element is nil, refusing a nil element with content."""
    nil: str | None = element.get(key=XSI_NIL)
    if nil is None or nil.strip() not in ("true", "1"):
        return False
    if len(element) or (element.text or "").strip():
        raise DecodeError(path, "is nil but also has content")
    return True


@dataclass(frozen=True, slots=True)
class XmlDecoder:
    """Reads models from parsed XML.

    Attributes:
        on_unknown: Handler for unknown content, or None to refuse it.
    """

    on_unknown: UnknownHandler | None = None

    def model(self, element: ET.Element, model: type[ModelT], path: str) -> ModelT:
        """Read one model.

        Args:
            element: The element to read.
            model: The class to create.
            path: Location, for errors.

        Returns:
            The new object.

        Raises:
            DecodeError: If the element does not fit the model.
        """
        result: ModelT = model()
        specs: tuple[FieldSpec, ...] = specs_of(model=model)
        self._attributes(element=element, result=result, specs=specs, path=path)
        inner: FieldSpec | None = next(
            (spec for spec in specs if spec.kind in (Kind.TEXT, Kind.MIXED)), None
        )
        if inner is not None and inner.kind is Kind.MIXED:
            setattr(result, inner.name, content_to_text(element=element, path=path))
            return result
        if inner is not None:
            setattr(result, inner.name, decode_text(spec=inner, text=element.text or "", path=path))
        else:
            self.check_text(text=element.text, path=path)
        self._children(element=element, result=result, specs=specs, path=path)
        return result

    def _attributes(
        self, element: ET.Element, result: SifModel, specs: tuple[FieldSpec, ...], path: str
    ) -> None:
        """Read the attributes of an element into a model."""
        known: dict[str, FieldSpec] = {
            spec.wire: spec for spec in specs if spec.kind is Kind.ATTRIBUTE
        }
        for name, text in element.attrib.items():
            spec: FieldSpec | None = known.get(name)
            if spec is not None:
                setattr(
                    result,
                    spec.name,
                    decode_text(spec=spec, text=text, path=child_path(parent=path, spec=spec)),
                )
            else:
                self._unknown_attribute(name=name, path=path)

    def _children(
        self, element: ET.Element, result: SifModel, specs: tuple[FieldSpec, ...], path: str
    ) -> None:
        """Read the child elements of an element into a model."""
        known: dict[str, FieldSpec] = {
            _qualified(name=spec.wire): spec for spec in specs if spec.kind is Kind.ELEMENT
        }
        seen: set[str] = set()
        for child in element:
            self.check_text(text=child.tail, path=path)
            spec: FieldSpec | None = known.get(child.tag)
            if spec is None:
                report_unknown(
                    path=f"{path}/{display_name(name=child.tag)}", handler=self.on_unknown
                )
                continue
            where: str = child_path(parent=path, spec=spec)
            if child.tag in seen:
                raise DecodeError(where, "appears more than once")
            seen.add(child.tag)
            if _is_nil(element=child, path=where):
                result.nil_fields.add(spec.name)
                setattr(
                    result, spec.name, self._nil_attributes(element=child, spec=spec, path=where)
                )
            elif spec.item is not None:
                setattr(result, spec.name, self.items(element=child, spec=spec, path=where))
            else:
                setattr(result, spec.name, self._value(element=child, spec=spec, path=where))

    def items(self, element: ET.Element, spec: FieldSpec, path: str) -> list[object]:
        """Read a list wrapper.

        Args:
            element: The wrapper.
            spec: The list field.
            path: Location, for errors.

        Returns:
            The items.

        Raises:
            DecodeError: If an item does not fit the field.
        """
        self._only_schema_attributes(element=element, path=path)
        self.check_text(text=element.text, path=path)
        items: list[object] = []
        for child in element:
            self.check_text(text=child.tail, path=path)
            if not self.is_item(element=child, spec=spec, path=path):
                continue
            where: str = item_path(path=path, spec=spec, index=len(items))
            self.refuse_nil(element=child, path=where)
            items.append(self._value(element=child, spec=spec, path=where))
        return items

    def _value(self, element: ET.Element, spec: FieldSpec, path: str) -> object:
        """Read one value, which is either a nested model or a scalar."""
        if spec.model is not None:
            return self.model(element=element, model=spec.model, path=path)
        self._only_schema_attributes(element=element, path=path)
        for child in element:
            self.check_text(text=child.tail, path=path)
            report_unknown(path=f"{path}/{display_name(name=child.tag)}", handler=self.on_unknown)
        return decode_text(spec=spec, text=element.text or "", path=path)

    def _nil_attributes(self, element: ET.Element, spec: FieldSpec, path: str) -> SifModel | None:
        """Read the attributes of a nil element, if it has any."""
        if spec.model is None or spec.item is not None:
            self._only_schema_attributes(element=element, path=path)
            return None
        result: SifModel = spec.model()
        self._attributes(
            element=element, result=result, specs=specs_of(model=spec.model), path=path
        )
        return None if result == spec.model() else result

    def _only_schema_attributes(self, element: ET.Element, path: str) -> None:
        """Report attributes on an element that should have none."""
        for name in element.attrib:
            self._unknown_attribute(name=name, path=path)

    def _unknown_attribute(self, name: str, path: str) -> None:
        """Report an attribute, unless it only serves XML Schema."""
        if name != XSI_NIL and name not in SCHEMA_HINTS:
            report_unknown(path=f"{path}/@{name}", handler=self.on_unknown)

    def is_item(self, element: ET.Element, spec: FieldSpec, path: str) -> bool:
        """Report whether an element is an item of a list.

        Args:
            element: The element.
            spec: The list field.
            path: Location of the list, for errors.

        Returns:
            True if it is. Any other element is unknown content.

        Raises:
            DecodeError: If it is not and unknown content is refused.
        """
        if element.tag == f"{{{SIF_NAMESPACE}}}{spec.item}":
            return True
        report_unknown(path=f"{path}/{display_name(name=element.tag)}", handler=self.on_unknown)
        return False

    def refuse_nil(self, element: ET.Element, path: str) -> None:
        """Refuse an item that is nil.

        Args:
            element: The item.
            path: Location, for errors.

        Raises:
            DecodeError: If the item is nil.
        """
        if _is_nil(element=element, path=path):
            raise DecodeError(path, "is nil, which list items cannot be")

    def check_text(self, text: str | None, path: str) -> None:
        """Report text that sits between elements.

        Args:
            text: The text.
            path: Location, for errors.

        Raises:
            DecodeError: If there is any text and unknown content is refused.
        """
        if text and text.strip():
            report_unknown(path=f"{path}/text()", handler=self.on_unknown)

    def check_root(self, root: ET.Element, name: str) -> None:
        """Check the start tag of a collection.

        Args:
            root: The root element.
            name: The name it should have.

        Raises:
            DecodeError: If it has another name or unknown attributes.
        """
        if root.tag != _qualified(name=name):
            raise DecodeError(display_name(name=root.tag), f"expected {name}")
        self._only_schema_attributes(element=root, path=name)


def decode_object(
    data: bytes | str,
    model: type[ObjectT],
    *,
    on_unknown: UnknownHandler | None,
    allow_missing_namespace: bool,
) -> ObjectT:
    """Read a document that holds one object.

    Args:
        data: The document.
        model: The class to create.
        on_unknown: Handler for unknown content, or None to refuse it.
        allow_missing_namespace: Whether to accept a document with no namespace.

    Returns:
        The new object.

    Raises:
        DecodeError: If the document cannot be read as this object.
    """
    root: ET.Element = parse_document(data=data, allow_missing_namespace=allow_missing_namespace)
    if root.tag != _qualified(name=model.sif_name):
        raise DecodeError(display_name(name=root.tag), f"expected {model.sif_name}")
    if _is_nil(element=root, path=model.sif_name):
        raise DecodeError(model.sif_name, "is nil, which an object cannot be")
    return XmlDecoder(on_unknown=on_unknown).model(element=root, model=model, path=model.sif_name)


def decode_collection(
    data: bytes | str,
    model: type[ObjectT],
    *,
    on_unknown: UnknownHandler | None,
    allow_missing_namespace: bool,
) -> list[ObjectT]:
    """Read a document that holds a collection of objects.

    Args:
        data: The document.
        model: The class of each object.
        on_unknown: Handler for unknown content, or None to refuse it.
        allow_missing_namespace: Whether to accept a document with no namespace.

    Returns:
        The objects, in document order.

    Raises:
        DecodeError: If the document cannot be read as this collection.
    """
    root: ET.Element = parse_document(data=data, allow_missing_namespace=allow_missing_namespace)
    if root.tag != _qualified(name=model.sif_collection):
        raise DecodeError(display_name(name=root.tag), f"expected {model.sif_collection}")
    spec: FieldSpec = FieldSpec(wire=model.sif_collection, item=model.sif_name, model=model)
    items: list[object] = XmlDecoder(on_unknown=on_unknown).items(
        element=root, spec=spec, path=spec.wire
    )
    return [item for item in items if isinstance(item, model)]
