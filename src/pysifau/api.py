"""The functions that make up the public API."""

from __future__ import annotations

from collections.abc import Iterable, Iterator
from typing import IO, TypeVar

from pysifau._runtime.json import decode as json_decode
from pysifau._runtime.json import encode as json_encode
from pysifau._runtime.model import SifObject
from pysifau._runtime.unknown import UnknownHandler
from pysifau._runtime.validate import Mode, Validator
from pysifau._runtime.xml import decode as xml_decode
from pysifau._runtime.xml import encode as xml_encode
from pysifau._runtime.xml import spans as xml_spans
from pysifau._runtime.xml import stream as xml_stream
from pysifau.errors import DecodeError
from pysifau.issues import Issue

ObjectT = TypeVar(name="ObjectT", bound=SifObject)


def from_xml(
    data: bytes | str,
    model: type[ObjectT],
    *,
    on_unknown: UnknownHandler | None = None,
    allow_missing_namespace: bool = False,
) -> ObjectT:
    """Read one object from XML.

    Args:
        data: The document.
        model: The class to create, such as ``StudentPersonal``.
        on_unknown: Called with the path of each piece of content that the
            schema does not define, which is then skipped. By default such
            content is an error.
        allow_missing_namespace: Whether to accept a document that does not
            declare the SIF namespace.

    Returns:
        The object. It may still break schema rules; see `validate`.

    Raises:
        DecodeError: If the document cannot be read without losing information.
    """
    return xml_decode.decode_object(
        data=data,
        model=model,
        on_unknown=on_unknown,
        allow_missing_namespace=allow_missing_namespace,
    )


def from_xml_collection(
    data: bytes | str,
    model: type[ObjectT],
    *,
    on_unknown: UnknownHandler | None = None,
    allow_missing_namespace: bool = False,
) -> list[ObjectT]:
    """Read a collection, such as ``StudentPersonals``, from XML.

    Args:
        data: The document.
        model: The class of each object.
        on_unknown: See `from_xml`.
        allow_missing_namespace: See `from_xml`.

    Returns:
        The objects, in document order.

    Raises:
        DecodeError: If the document cannot be read without losing information.
    """
    return xml_decode.decode_collection(
        data=data,
        model=model,
        on_unknown=on_unknown,
        allow_missing_namespace=allow_missing_namespace,
    )


def iter_xml_collection(
    source: IO[bytes],
    model: type[ObjectT],
    *,
    on_unknown: UnknownHandler | None = None,
    allow_missing_namespace: bool = False,
) -> Iterator[ObjectT | DecodeError]:
    """Read a large collection from XML, one object at a time.

    Only the current object is kept in memory. A record that cannot be read does
    not stop the ones after it.

    Args:
        source: The document, open for reading in binary. It is not closed.
        model: The class of each object.
        on_unknown: See `from_xml`.
        allow_missing_namespace: See `from_xml`.

    Yields:
        Each object, in document order. In place of a record that cannot be read
        comes its `DecodeError`, whose path includes the record's position.

    Raises:
        DecodeError: If the problem is in the document and not in one record, for
            example if it is cut short. Objects before that point have already
            been given.
    """
    yield from xml_stream.iter_collection(
        source=source,
        model=model,
        on_unknown=on_unknown,
        allow_missing_namespace=allow_missing_namespace,
    )


def declared_version(source: IO[bytes]) -> str | None:
    """Read which SIF AU version an XML document says it follows.

    The version is part of the namespace. It has no patch number, so documents for
    3.6.4 say ``3.6``. Versions that this library cannot read are reported too.

    Args:
        source: The document, open for reading in binary. Only its start is read, and
            it is left where reading stopped.

    Returns:
        The version, or None if the document has no SIF AU namespace.

    Raises:
        DecodeError: If the start of the document is not valid XML.
    """
    return xml_stream.declared_version(source=source)


def iter_record_spans(source: IO[bytes]) -> Iterator[tuple[int, int]]:
    """Find the bytes of each record in an XML collection.

    Use this to keep records exactly as they were sent, with their comments, prefixes
    and spacing. The spans match what :func:`iter_xml_collection` gives for the same
    document, one for one, and records that it refuses have a span too.

    Args:
        source: The document, open for reading in binary at its first byte.

    Yields:
        Where a record starts and ends, so that ``document[start:end]`` is its text in
        the encoding of the document. If the document is damaged right after a record,
        the end may be a few bytes late.

    Raises:
        DecodeError: If the XML is unusable. Records before the damage come first.
    """
    yield from xml_spans.record_spans(source=source)


def to_xml(value: SifObject) -> bytes:
    """Write one object as XML.

    Args:
        value: The object. It is not validated first.

    Returns:
        A UTF-8 document.

    Raises:
        EncodeError: If a value cannot be written exactly.
    """
    return xml_encode.encode_object(value=value)


def to_xml_collection(values: Iterable[ObjectT], model: type[ObjectT]) -> bytes:
    """Write objects as an XML collection.

    Args:
        values: The objects. They are not validated first.
        model: The class of every object. It names the collection even when
            there are no objects.

    Returns:
        A UTF-8 document.

    Raises:
        EncodeError: If a value cannot be written exactly.
    """
    return xml_encode.encode_collection(values=values, model=model)


def from_json(
    data: bytes | str, model: type[ObjectT], *, on_unknown: UnknownHandler | None = None
) -> ObjectT:
    """Read one object from PESC JSON.

    Args:
        data: The document.
        model: The class to create.
        on_unknown: See `from_xml`.

    Returns:
        The object. It may still break schema rules; see `validate`.

    Raises:
        DecodeError: If the document cannot be read without losing information.
    """
    return json_decode.decode_object(data=data, model=model, on_unknown=on_unknown)


def from_json_collection(
    data: bytes | str, model: type[ObjectT], *, on_unknown: UnknownHandler | None = None
) -> list[ObjectT]:
    """Read a collection from PESC JSON.

    Args:
        data: The document.
        model: The class of each object.
        on_unknown: See `from_xml`.

    Returns:
        The objects, in document order.

    Raises:
        DecodeError: If the document cannot be read without losing information.
    """
    return json_decode.decode_collection(data=data, model=model, on_unknown=on_unknown)


def to_json(value: SifObject) -> str:
    """Write one object as PESC JSON.

    Args:
        value: The object. It is not validated first.

    Returns:
        The JSON text.

    Raises:
        EncodeError: If a value cannot be written exactly, or the object has
            extended elements, which have no confirmed JSON form.
    """
    return json_encode.encode_object(value=value)


def to_json_collection(values: Iterable[ObjectT], model: type[ObjectT]) -> str:
    """Write objects as a PESC JSON collection.

    Args:
        values: The objects. They are not validated first.
        model: The class of every object.

    Returns:
        The JSON text.

    Raises:
        EncodeError: If a value cannot be written exactly.
    """
    return json_encode.encode_collection(values=values, model=model)


def validate(value: SifObject, *, mode: Mode | str = Mode.CREATE) -> list[Issue]:
    """Check an object against the schema.

    Args:
        value: The object.
        mode: ``create`` requires all mandatory fields. ``update`` does not.

    Returns:
        Every broken rule. An empty list means the object is valid.

    Raises:
        ValueError: If the mode is not known.
    """
    return list(Validator(mode=Mode(value=mode)).model(model=value, path=value.sif_name))
