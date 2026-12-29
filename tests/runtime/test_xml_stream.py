"""Reading of XML collections, one record at a time."""

from __future__ import annotations

import io
from collections.abc import Iterator

import pytest

import pysifau
from pysifau import DecodeError
from pysifau.models import StudentPersonal

NS: str = 'xmlns="http://www.sifassociation.org/datamodel/au/3.6"'
XSI: str = 'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"'
MARKER: str = "Confidential"


class _Trickle(io.BytesIO):
    """A stream that gives one byte at a time, whatever is asked for."""

    def read(self, size: int | None = -1, /) -> bytes:
        return super().read(1)


class _Recorder(io.BytesIO):
    """A stream that notes how much is asked for."""

    def __init__(self, content: bytes) -> None:
        super().__init__(content)
        self.sizes: list[int | None] = []

    def read(self, size: int | None = -1, /) -> bytes:
        self.sizes.append(size)
        return super().read(size)

    def reads_in_parts(self) -> bool:
        """Report whether every read asked for a part of limited size."""
        return all(size is not None and 0 < size <= 2**20 for size in self.sizes)


def _student(local_id: str) -> str:
    return f"<StudentPersonal><LocalId>{local_id}</LocalId></StudentPersonal>"


def _document(*records: str, attributes: str = NS) -> bytes:
    return f"<StudentPersonals {attributes}>{''.join(records)}</StudentPersonals>".encode()


def _read(
    document: bytes, *, allow_missing_namespace: bool = False
) -> list[StudentPersonal | DecodeError]:
    """Read a document in one piece and byte by byte, which must not differ."""
    whole: list[StudentPersonal | DecodeError] = list(
        pysifau.iter_xml_collection(
            source=io.BytesIO(document),
            model=StudentPersonal,
            allow_missing_namespace=allow_missing_namespace,
        )
    )
    pieces: list[StudentPersonal | DecodeError] = list(
        pysifau.iter_xml_collection(
            source=_Trickle(document),
            model=StudentPersonal,
            allow_missing_namespace=allow_missing_namespace,
        )
    )
    assert [str(item) for item in whole] == [str(item) for item in pieces]
    return whole


def _until_error(document: bytes) -> tuple[list[StudentPersonal | DecodeError], DecodeError]:
    """Read until the document itself fails, and keep what came before."""
    found: list[StudentPersonal | DecodeError] = []
    records: Iterator[StudentPersonal | DecodeError] = pysifau.iter_xml_collection(
        source=io.BytesIO(document), model=StudentPersonal
    )
    try:
        for record in records:
            found.append(record)
    except DecodeError as error:
        return found, error
    pytest.fail(reason="the document was accepted")


class Test_IterXmlCollection:
    """The ``iter_xml_collection`` function."""

    def test_objects_are_given_in_order(self) -> None:
        document: bytes = _document(_student(local_id="1"), "\n  ", _student(local_id="2"), "\n")

        assert _read(document=document) == [
            StudentPersonal(local_id="1"),
            StudentPersonal(local_id="2"),
        ]

    def test_a_large_file_is_never_read_in_one_piece(self) -> None:
        source: _Recorder = _Recorder(_document(_student(local_id="1")))
        list(pysifau.iter_xml_collection(source=source, model=StudentPersonal))

        assert source.reads_in_parts()

    def test_an_empty_collection_gives_nothing(self) -> None:
        assert _read(document=_document()) == []

    @pytest.mark.parametrize(
        argnames=("bad", "path"),
        argvalues=[
            ("<StudentPersonal><Nope>Confidential</Nope></StudentPersonal>", "/Nope"),
            (
                "<StudentPersonal><ESLDateAssessed>Confidential</ESLDateAssessed>"
                "</StudentPersonal>",
                "/ESLDateAssessed",
            ),
            (f'<StudentPersonal {XSI} xsi:nil="true"/>', ""),
        ],
        ids=["unknown", "invalid", "nil"],
    )
    def test_a_bad_record_does_not_stop_the_others(self, bad: str, path: str) -> None:
        first, error, last = _read(
            document=_document(_student(local_id="1"), bad, _student(local_id="3"))
        )

        assert (first, last) == (StudentPersonal(local_id="1"), StudentPersonal(local_id="3"))
        assert isinstance(error, DecodeError)
        assert error.path == f"StudentPersonals/StudentPersonal[2]{path}"
        assert MARKER not in repr(error)
        assert error.__traceback__ is None

    def test_objects_are_given_before_the_whole_document_is_read(self) -> None:
        source: _Trickle = _Trickle(
            _document(*(_student(local_id=str(number)) for number in range(100)))
        )
        next(pysifau.iter_xml_collection(source=source, model=StudentPersonal))

        assert source.tell() < len(source.getvalue()) / 10

    @pytest.mark.parametrize(
        argnames="ending",
        argvalues=["", "<StudentPersonal><LocalId>2", "</Wrong>", "<Nope/></StudentPersonals>"],
        ids=["cut-between", "cut-within", "mismatched", "foreign-element"],
    )
    def test_a_damaged_document_gives_the_good_objects_and_then_fails(self, ending: str) -> None:
        document: bytes = f"<StudentPersonals {NS}>{_student(local_id='1')}{ending}".encode()

        found, _ = _until_error(document=document)

        assert found == [StudentPersonal(local_id="1")]

    @pytest.mark.parametrize(
        argnames="document",
        argvalues=[
            b"",
            b"<!DOCTYPE a [<!ENTITY x 'hi'>]><a/>",
            b"<StudentPersonals/>",
            b'<StudentPersonals xmlns="urn:other"/>',
            f"<SchoolInfos {NS}/>".encode(),
            _document(attributes=f'{NS} Nope="1"'),
            _document("text"),
        ],
        ids=["empty", "dtd", "no-ns", "other-ns", "wrong-root", "attribute", "text"],
    )
    def test_unusable_documents_are_refused(self, document: bytes) -> None:
        found, _ = _until_error(document=document)

        assert found == []

    def test_unknown_content_can_be_reported_and_skipped(self) -> None:
        document: bytes = _document(
            "stray",
            "<StudentPersonal><Nope/></StudentPersonal>",
            "stray",
            "<Other/>",
            attributes=f'{NS} Nope="1"',
        )
        skipped: list[str] = []
        records: list[StudentPersonal | DecodeError] = list(
            pysifau.iter_xml_collection(
                source=io.BytesIO(document), model=StudentPersonal, on_unknown=skipped.append
            )
        )

        assert records == [StudentPersonal()]
        assert sorted(skipped) == [
            "StudentPersonals/@Nope",
            "StudentPersonals/Other",
            "StudentPersonals/StudentPersonal[1]/Nope",
            "StudentPersonals/text()",
            "StudentPersonals/text()",
        ]

    def test_a_missing_namespace_can_be_accepted(self) -> None:
        document: bytes = _document(_student(local_id="1"), attributes="")

        assert _read(document=document, allow_missing_namespace=True) == [
            StudentPersonal(local_id="1")
        ]


class Test_DeclaredVersion:
    """The version that a document says it follows."""

    @pytest.mark.parametrize(
        argnames=("attributes", "version"),
        argvalues=[
            (NS, "3.6"),
            ('xmlns="http://www.sifassociation.org/datamodel/au/3.4"', "3.4"),
            ('xmlns="http://www.sifassociation.org/datamodel/au/"', None),
            ('xmlns="http://www.sifassociation.org/datamodel/na/3.3"', None),
            ('xmlns="urn:x:http://www.sifassociation.org/datamodel/au/3.6"', None),
            ("", None),
        ],
    )
    def test_it_comes_from_the_namespace(self, attributes: str, version: str | None) -> None:
        document: bytes = _document(_student(local_id="1"), attributes=attributes)

        assert pysifau.declared_version(source=io.BytesIO(document)) == version
        assert pysifau.declared_version(source=_Trickle(document)) == version

    def test_a_prefix_makes_no_difference(self) -> None:
        document: bytes = f"<a:StudentPersonals {NS.replace('xmlns', 'xmlns:a')}/>".encode()

        assert pysifau.declared_version(source=io.BytesIO(document)) == "3.6"

    def test_only_the_start_is_read(self) -> None:
        source: io.BytesIO = io.BytesIO(_document(*[_student(local_id="1")] * 10_000) + b"<oops")

        assert pysifau.declared_version(source=source) == "3.6"
        assert source.tell() < len(source.getvalue()) / 2

    def test_a_document_that_is_not_xml_is_refused(self) -> None:
        with pytest.raises(expected_exception=DecodeError):
            pysifau.declared_version(source=io.BytesIO(b"LocalId,Name"))


class Test_IterRecordSpans:
    """The ``iter_record_spans`` function."""

    @staticmethod
    def _texts(document: bytes) -> list[bytes]:
        """Cut out the records, read in one piece and byte by byte."""
        whole: list[tuple[int, int]] = list(pysifau.iter_record_spans(source=io.BytesIO(document)))
        pieces: list[tuple[int, int]] = list(pysifau.iter_record_spans(source=_Trickle(document)))
        assert whole == pieces
        return [document[start:end] for start, end in whole]

    @pytest.mark.parametrize(argnames="encoding", argvalues=["utf-8", "utf-16", "iso-8859-1"])
    def test_records_are_found_exactly_as_they_were_sent(self, encoding: str) -> None:
        records: list[str] = [
            "<StudentPersonal  RefId='a>b' />",
            "<StudentPersonal><!-- é --><LocalId>1</LocalId >\r\n</StudentPersonal >",
            "<x:Other xmlns:x='urn:x'><![CDATA[</StudentPersonal>]]></x:Other>",
        ]
        text: str = (
            f"<?xml version='1.0' encoding='{encoding}'?>\n<StudentPersonals {NS}>\n"
            f"{records[0]}{records[1]}<!-- between -->{records[2]} </StudentPersonals>\n"
        )

        found: list[bytes] = self._texts(document=text.encode(encoding=encoding))

        # Only the start of a UTF-16 document says which byte comes first.
        plain: str = "utf-16-le" if encoding == "utf-16" else encoding
        assert [each.decode(encoding=plain) for each in found] == records

    def test_a_large_file_is_never_read_in_one_piece(self) -> None:
        source: _Recorder = _Recorder(_document(_student(local_id="1")))
        list(pysifau.iter_record_spans(source=source))

        assert source.reads_in_parts()

    def test_a_document_type_is_refused_by_name(self) -> None:
        with pytest.raises(expected_exception=DecodeError) as caught:
            self._texts(document=b"<!DOCTYPE a><a/>")

        assert str(object=caught.value) == "document type declarations are not allowed"
        assert caught.value.path == ""

    def test_an_empty_collection_has_none(self) -> None:
        assert self._texts(document=_document()) == []

    @pytest.mark.parametrize(argnames="ending", argvalues=["", "<Stud", "</Wrong>", "&bad;"])
    def test_records_before_the_damage_come_first(self, ending: str) -> None:
        good: str = _student(local_id="1")
        document: bytes = f"<StudentPersonals {NS}>{good}{ending}".encode()
        spans: Iterator[tuple[int, int]] = pysifau.iter_record_spans(source=io.BytesIO(document))

        start, end = next(spans)

        # The parser may only notice part of the way into what is damaged.
        assert document[start:end].startswith(good.encode())
        assert end <= start + len(good) + len(ending)
        with pytest.raises(expected_exception=DecodeError, match="malformed XML at line 1"):
            next(spans)

    @pytest.mark.parametrize(
        argnames="document",
        argvalues=[
            b"<!DOCTYPE a [<!ENTITY b 'c'>]><a>&b;</a>",
            b"<a><x:b/></a>",
            b"<?xml version='1.0' encoding='nonsense'?><a/>",
            b"",
        ],
    )
    def test_unusable_documents_are_refused(self, document: bytes) -> None:
        with pytest.raises(expected_exception=DecodeError):
            self._texts(document=document)

    def test_every_object_has_a_span_even_if_it_is_refused(self) -> None:
        bad: str = "<StudentPersonal><Secret/></StudentPersonal>"
        document: bytes = _document(_student(local_id="1"), bad, _student(local_id="3"))

        items: list[StudentPersonal | DecodeError] = _read(document=document)

        assert len(self._texts(document=document)) == len(items) == 3
