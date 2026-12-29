"""Reading of large collections, one record at a time."""

from __future__ import annotations

import xml.etree.ElementTree as ET
from collections.abc import Iterator
from typing import IO, TypeVar

from pysifau._runtime.access import item_path
from pysifau._runtime.fields import FieldSpec
from pysifau._runtime.model import SifObject
from pysifau._runtime.unknown import UnknownHandler
from pysifau._runtime.xml.decode import XmlDecoder
from pysifau._runtime.xml.names import SIF_NAMESPACES, split_name
from pysifau._runtime.xml.parser import (
    NoDtdBuilder,
    add_namespace,
    lacks_namespace,
    refusing_bad_xml,
)
from pysifau.errors import DecodeError

ObjectT = TypeVar(name="ObjectT", bound=SifObject)

_CHUNK_SIZE: int = 64 * 1024


class _RecordBuilder(NoDtdBuilder):
    """Tree builder that hands over each child of the root when it is complete.

    The root itself comes first, as soon as its start tag has been read. Children
    are taken out of it, so memory use does not grow with the size of the document.

    Attributes:
        root: The root element. It is set when its start tag has been read.
        complete: The root, and finished children, that have not been collected
            yet. A child is only finished once the text after it has been read.
    """

    def __init__(self) -> None:
        """Create the builder."""
        super().__init__()
        self.root: ET.Element
        self.complete: list[ET.Element] = []
        self._depth: int = 0
        self._previous: ET.Element | None = None

    def start(self, tag: str, attrs: dict[str, str], /) -> ET.Element:
        """Open an element.

        Args:
            tag: Its name.
            attrs: Its attributes.

        Returns:
            The element.
        """
        element: ET.Element = super().start(tag, attrs)
        if self._depth == 0:
            self.root = element
            self.complete.append(element)
        elif self._depth == 1:
            self.release()
        self._depth += 1
        return element

    def end(self, tag: str, /) -> ET.Element:
        """Close an element.

        Args:
            tag: Its name.

        Returns:
            The element.
        """
        # The parser has already matched the tag, and the base class ignores it.
        element: ET.Element = super().end(tag)  # pragma: no mutate
        self._depth -= 1
        if self._depth == 0:
            self.release()
        elif self._depth == 1:
            self.root.remove(element)
            self._previous = element
        return element

    def release(self) -> None:
        """Hand over the previous child, if there is one."""
        if self._previous is not None:
            self.complete.append(self._previous)
            self._previous = None


def _parts(source: IO[bytes]) -> Iterator[ET.Element]:
    """Parse a stream and give its root, and then each child as it is completed."""
    builder: _RecordBuilder = _RecordBuilder()
    parser: ET.XMLParser = ET.XMLParser(target=builder)  # noqa: S314 - DTDs are refused
    failure: DecodeError | None = None
    more: bool = True
    while more and failure is None:
        chunk: bytes = source.read(_CHUNK_SIZE)
        more = bool(chunk)
        try:
            with refusing_bad_xml():
                if more:
                    parser.feed(chunk)
                else:
                    parser.close()
        except DecodeError as error:
            # Children completed before the damage are still good.
            failure = error
            builder.release()
        ready: list[ET.Element] = builder.complete
        builder.complete = []
        yield from ready
    if failure is not None:
        raise failure


def declared_version(source: IO[bytes]) -> str | None:
    """Read the version that a document says it follows.

    Args:
        source: The document, open for reading in binary.

    Returns:
        The end of its namespace, such as ``3.6``, or None if it is not a SIF AU one.

    Raises:
        DecodeError: If the start of the document is not valid XML.
    """
    root: ET.Element = next(_parts(source=source))
    namespace, _ = split_name(name=root.tag)
    if not namespace.startswith(SIF_NAMESPACES):
        return None
    return namespace.removeprefix(SIF_NAMESPACES) or None


def _read_record(
    decoder: XmlDecoder, element: ET.Element, model: type[ObjectT], path: str
) -> ObjectT | DecodeError:
    """Read one record, or return the reason why it cannot be read."""
    try:
        decoder.refuse_nil(element=element, path=path)
        return decoder.model(element=element, model=model, path=path)
    except DecodeError as error:
        # The traceback would keep the whole record in memory.
        return error.with_traceback(None)


def iter_collection(
    source: IO[bytes],
    model: type[ObjectT],
    *,
    on_unknown: UnknownHandler | None,
    allow_missing_namespace: bool,
) -> Iterator[ObjectT | DecodeError]:
    """Read a collection from a stream, one record at a time.

    Args:
        source: The document, open for reading in binary.
        model: The class of each object.
        on_unknown: Handler for unknown content, or None to refuse it.
        allow_missing_namespace: Whether to accept a document with no namespace.

    Yields:
        Each object, or the error for a record that cannot be read.

    Raises:
        DecodeError: If the problem is in the document and not in one record.
    """
    spec: FieldSpec = FieldSpec(wire=model.sif_collection, item=model.sif_name)
    decoder: XmlDecoder = XmlDecoder(on_unknown=on_unknown)
    parts: Iterator[ET.Element] = _parts(source=source)
    root: ET.Element = next(parts)
    add_missing: bool = lacks_namespace(root=root, allowed=allow_missing_namespace)
    if add_missing:
        add_namespace(root=root)
    decoder.check_root(root=root, name=spec.wire)
    position: int = 0
    for element in parts:
        if add_missing:
            add_namespace(root=element)
        if decoder.is_item(element=element, spec=spec, path=spec.wire):
            yield _read_record(
                decoder=decoder,
                element=element,
                model=model,
                path=item_path(path=spec.wire, spec=spec, index=position),
            )
            position += 1
        decoder.check_text(text=element.tail, path=spec.wire)
    decoder.check_text(text=root.text, path=spec.wire)
