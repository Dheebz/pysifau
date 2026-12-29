"""Writing of models to XML."""

from __future__ import annotations

import re
import xml.etree.ElementTree as ET
from collections.abc import Iterable

from pysifau._runtime.access import FieldState, item_path, list_items, nested_model, present_fields
from pysifau._runtime.fields import FieldSpec, Kind
from pysifau._runtime.model import SifModel, SifObject
from pysifau._runtime.values import encode_text
from pysifau._runtime.xml.fragment import text_to_content
from pysifau._runtime.xml.names import SIF_NAMESPACE, XSI_NIL
from pysifau.errors import EncodeError

_ILLEGAL: re.Pattern[str] = re.compile(
    pattern="[^\t\n\r\u0020-\ud7ff\ue000-\ufffd\U00010000-\U0010ffff]"
)
"""Characters that XML 1.0 cannot represent, even when escaped."""


def _text(spec: FieldSpec, value: object, path: str) -> str:
    """Convert a value to text that is safe to place in XML."""
    text: str = encode_text(spec=spec, value=value, path=path)
    if _ILLEGAL.search(string=text):
        raise EncodeError(path, "contains a character that XML cannot represent")
    return text


def _write_model(element: ET.Element, model: SifModel, path: str) -> None:
    """Fill an element from a model."""
    for state in present_fields(model=model, path=path):
        spec: FieldSpec = state.spec
        if spec.kind is Kind.ATTRIBUTE:
            element.set(spec.wire, _text(spec=spec, value=state.value, path=state.path))
        elif spec.kind is Kind.TEXT:
            element.text = _text(spec=spec, value=state.value, path=state.path)
        elif spec.kind is Kind.MIXED:
            text_to_content(
                text=_text(spec=spec, value=state.value, path=state.path),
                element=element,
                path=state.path,
            )
        else:
            _write_element(element=ET.SubElement(element, spec.wire), state=state)


def _write_element(element: ET.Element, state: FieldState) -> None:
    """Fill the element of one field."""
    if state.nil:
        element.set(XSI_NIL, "true")
        if state.value is not None:
            _write_value(element=element, spec=state.spec, value=state.value, path=state.path)
    elif state.spec.item is None:
        _write_value(element=element, spec=state.spec, value=state.value, path=state.path)
    else:
        for index, value in enumerate(iterable=list_items(state=state)):
            where: str = item_path(path=state.path, spec=state.spec, index=index)
            _write_value(
                element=ET.SubElement(element, state.spec.item),
                spec=state.spec,
                value=value,
                path=where,
            )


def _write_value(element: ET.Element, spec: FieldSpec, value: object, path: str) -> None:
    """Fill an element with a nested model or a scalar."""
    if spec.model is None:
        element.text = _text(spec=spec, value=value, path=path)
    else:
        _write_model(
            element=element, model=nested_model(spec=spec, value=value, path=path), path=path
        )


def _serialise(root: ET.Element) -> bytes:
    """Turn a tree into a UTF-8 document."""
    data: bytes = ET.tostring(element=root, encoding="utf-8", xml_declaration=True)
    # ElementTree writes carriage returns in text unescaped, and a parser would
    # then read them back as newlines. Markup never contains one.
    return data.replace(b"\r", b"&#13;")


def encode_object(value: SifObject) -> bytes:
    """Write one object as a document.

    Args:
        value: The object.

    Returns:
        UTF-8 XML.

    Raises:
        EncodeError: If the object cannot be written exactly.
    """
    root: ET.Element = ET.Element(value.sif_name, {"xmlns": SIF_NAMESPACE})
    _write_model(element=root, model=value, path=value.sif_name)
    return _serialise(root=root)


def encode_collection(values: Iterable[SifObject], model: type[SifObject]) -> bytes:
    """Write objects as a collection document.

    Args:
        values: The objects.
        model: The class of every object.

    Returns:
        UTF-8 XML.

    Raises:
        EncodeError: If an object is of another class or cannot be written exactly.
    """
    spec: FieldSpec = FieldSpec(wire=model.sif_collection, item=model.sif_name, model=model)
    root: ET.Element = ET.Element(model.sif_collection, {"xmlns": SIF_NAMESPACE})
    _write_element(element=root, state=FieldState(spec=spec, value=list(values), path=spec.wire))
    return _serialise(root=root)
