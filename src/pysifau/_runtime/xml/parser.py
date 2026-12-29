"""The only place where XML text is parsed."""

from __future__ import annotations

import contextlib
import xml.etree.ElementTree as ET
from collections.abc import Generator
from typing import NoReturn
from xml.parsers import expat

from pysifau._runtime.xml.names import SIF_NAMESPACE, split_name
from pysifau.errors import DecodeError


def refuse_dtd() -> NoReturn:
    """Refuse a document that has a DTD.

    Raises:
        DecodeError: Always.
    """
    raise DecodeError("", "document type declarations are not allowed")


class NoDtdBuilder(ET.TreeBuilder):
    """Tree builder that refuses DTDs, and with them all custom entities."""

    def doctype(self, name: str, pubid: str | None, system: str | None) -> NoReturn:
        """Refuse the document.

        Args:
            name: Root element name.
            pubid: Public identifier.
            system: System identifier.

        Raises:
            DecodeError: Always.
        """
        refuse_dtd()


@contextlib.contextmanager
def refusing_bad_xml() -> Generator[None, None, None]:
    """Turn the errors of a parser into the library's own.

    Yields:
        Nothing. Use the parser inside the ``with`` block.

    Raises:
        DecodeError: If the XML is malformed, or is in an encoding that Python
            cannot read.
    """
    reason: str = "the text encoding is not supported"
    try:
        yield
    except ET.ParseError as error:
        line, column = error.position
        reason = f"malformed XML at line {line}, column {column}"
    except expat.ExpatError as error:
        reason = f"malformed XML at line {error.lineno}, column {error.offset}"
    except (LookupError, ValueError):
        # An encoding that Python does not know or cannot use.
        pass
    else:
        return
    raise DecodeError("", reason)


def parse_xml(data: bytes | str) -> ET.Element:
    """Parse untrusted XML.

    Args:
        data: The document.

    Returns:
        The root element.

    Raises:
        DecodeError: If the XML is unusable or has a DTD.
    """
    parser: ET.XMLParser = ET.XMLParser(target=NoDtdBuilder())  # noqa: S314 - DTDs are refused
    with refusing_bad_xml():
        parser.feed(data)
        return parser.close()


def lacks_namespace(root: ET.Element, *, allowed: bool) -> bool:
    """Check the namespace of a document.

    Args:
        root: The root element.
        allowed: Whether a document may have no namespace.

    Returns:
        True if the namespace is missing and has to be added.

    Raises:
        DecodeError: If the namespace is wrong, or is missing and must not be.
    """
    namespace, local = split_name(name=root.tag)
    if namespace == SIF_NAMESPACE:
        return False
    if namespace:
        raise DecodeError(local, "is not in the SIF AU 3.6 namespace")
    if not allowed:
        raise DecodeError(local, "has no namespace")
    return True


def add_namespace(root: ET.Element) -> None:
    """Put an element, and everything in it, in the SIF namespace.

    Args:
        root: The element. Names that already have a namespace are kept.
    """
    for element in root.iter():
        namespace, local = split_name(name=element.tag)
        if not namespace:
            element.tag = f"{{{SIF_NAMESPACE}}}{local}"


def parse_document(data: bytes | str, *, allow_missing_namespace: bool) -> ET.Element:
    """Parse a SIF document.

    Args:
        data: The document.
        allow_missing_namespace: Whether to accept a document with no namespace
            and treat it as SIF AU.

    Returns:
        The root element, with every SIF element in the SIF namespace.

    Raises:
        DecodeError: If the XML is unusable or the root is in another namespace.
    """
    root: ET.Element = parse_xml(data=data)
    if lacks_namespace(root=root, allowed=allow_missing_namespace):
        add_namespace(root=root)
    return root
