"""Finding where each record of a collection is, without changing a byte of it."""

from __future__ import annotations

from collections.abc import Iterator
from typing import IO, NoReturn
from xml.parsers import expat

from pysifau._runtime.xml.parser import refuse_dtd, refusing_bad_xml
from pysifau.errors import DecodeError

_CHUNK_SIZE: int = 64 * 1024


class _Finder:
    """Parser that notes where the children of the root start and end.

    The parser tells where things start, but not where they end. A child ends where
    the next thing starts, whatever that is.

    Attributes:
        complete: Start and end of the children that have not been collected yet.
    """

    def __init__(self) -> None:
        """Create the parser."""
        self.complete: list[tuple[int, int]] = []
        self._depth: int = 0
        self._start: int
        self._closed: int | None = None
        # Without a separator, a prefix that is not declared would be accepted.
        self._parser: expat.XMLParserType = expat.ParserCreate(namespace_separator="}")
        self._parser.StartDoctypeDeclHandler = self._doctype
        self._parser.StartElementHandler = self._open
        self._parser.EndElementHandler = self._close
        # Everything else: text, comments and processing instructions.
        self._parser.DefaultHandler = self._other

    def feed(self, chunk: bytes) -> None:
        """Parse the next part of the document.

        Args:
            chunk: The part. It is empty at the end of the document.

        Raises:
            DecodeError: If the XML is unusable or has a DTD.
        """
        try:
            with refusing_bad_xml():
                self._parser.Parse(chunk, not chunk)
        except DecodeError:
            # A child that was complete before the damage is still good.
            self._finish()
            raise

    def _doctype(self, *_: object) -> NoReturn:
        refuse_dtd()

    def _open(self, *_: object) -> None:
        self._finish()
        if self._depth == 1:
            self._start = self._parser.CurrentByteIndex
        self._depth += 1

    def _close(self, *_: object) -> None:
        self._finish()
        self._depth -= 1
        if self._depth == 1:
            self._closed = self._start

    def _other(self, *_: object) -> None:
        self._finish()

    def _finish(self) -> None:
        """Note the end of a child, if one has just been closed."""
        if self._closed is not None:
            self.complete.append((self._closed, self._parser.CurrentByteIndex))
            self._closed = None


def record_spans(source: IO[bytes]) -> Iterator[tuple[int, int]]:
    """Find the records of a collection.

    Args:
        source: The document, open for reading in binary.

    Yields:
        Where each child of the root starts and ends, in bytes.

    Raises:
        DecodeError: If the XML is unusable or has a DTD.
    """
    finder: _Finder = _Finder()
    failure: DecodeError | None = None
    more: bool = True
    while more and failure is None:
        chunk: bytes = source.read(_CHUNK_SIZE)
        more = bool(chunk)
        try:
            finder.feed(chunk=chunk)
        except DecodeError as error:
            failure = error
        ready: list[tuple[int, int]] = finder.complete
        finder.complete = []
        yield from ready
    if failure is not None:
        raise failure
