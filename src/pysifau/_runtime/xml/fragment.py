"""Conversion of mixed content to and from self-contained XML text.

Extended elements may hold any XML. The library keeps it as text that carries
its own namespace declarations, so it can be stored and moved safely. Names keep
their namespaces, but prefixes may be renamed.
"""

from __future__ import annotations

import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape

from pysifau._runtime.xml.names import SIF_NAMESPACE, split_name
from pysifau._runtime.xml.parser import parse_xml
from pysifau.errors import DecodeError, EncodeError, SifError

_MAX_DEPTH: int = 100


def _with_default_namespace(
    element: ET.Element, inherited: str, path: str, error: type[SifError], depth: int = 0
) -> ET.Element:
    """Copy an element, using ``xmlns`` rather than prefixes for SIF names.

    Args:
        element: The element to copy.
        inherited: The default namespace in force where the copy will be placed.
        path: Location, for errors.
        error: The error to raise.
        depth: How many levels down this element is.

    Returns:
        The copy.

    Raises:
        SifError: If the content is nested too deeply.
    """
    if depth > _MAX_DEPTH:
        raise error(path, f"content is nested more than {_MAX_DEPTH} levels deep")
    namespace, local = split_name(name=element.tag)
    default: str = inherited
    if namespace in ("", SIF_NAMESPACE):
        default = namespace
        copy: ET.Element = ET.Element(local)
        if default != inherited:
            copy.set("xmlns", default)
    else:
        copy = ET.Element(element.tag)
    copy.attrib.update(element.attrib)
    copy.text = element.text
    copy.tail = element.tail
    for child in element:
        copy.append(
            _with_default_namespace(
                element=child, inherited=default, path=path, error=error, depth=depth + 1
            )
        )
    return copy


def content_to_text(element: ET.Element, path: str) -> str:
    """Serialise everything inside an element.

    Args:
        element: The containing element.
        path: Location, for errors.

    Returns:
        The inner XML.

    Raises:
        DecodeError: If the content is nested too deeply.
    """
    children: list[ET.Element] = [
        _with_default_namespace(element=child, inherited="", path=path, error=DecodeError)
        for child in element
    ]
    inner: str = "".join(ET.tostring(element=child, encoding="unicode") for child in children)
    return (escape(data=element.text or "") + inner).replace("\r", "&#13;")


def is_single_element(text: str) -> bool:
    """Report whether content is one well-formed element and nothing else.

    Args:
        text: The inner XML.

    Returns:
        True if it is. White space around the element is allowed.
    """
    try:
        wrapper: ET.Element = parse_xml(data=f"<content>{text}</content>")
    except DecodeError:
        return False
    around: list[str | None] = [wrapper.text, *(child.tail for child in wrapper)]
    return len(wrapper) == 1 and not any((part or "").strip() for part in around)


def text_to_content(text: str, element: ET.Element, path: str) -> None:
    """Parse inner XML and place it inside an element.

    Args:
        text: The inner XML.
        element: The element to fill. SIF must be its default namespace.
        path: Location, for errors.

    Raises:
        EncodeError: If the text is not well-formed or is nested too deeply.
    """
    try:
        wrapper: ET.Element = parse_xml(data=f"<content>{text}</content>")
    except DecodeError as error:
        raise EncodeError(path, f"content is unusable: {error.reason}") from None
    element.text = wrapper.text
    for child in wrapper:
        element.append(
            _with_default_namespace(
                element=child, inherited=SIF_NAMESPACE, path=path, error=EncodeError
            )
        )
