"""XML codec."""

from __future__ import annotations

import pytest

import pysifau
from pysifau import DecodeError, EncodeError
from pysifau.models import (
    Address,
    AlertMessage,
    MapReference,
    PersonInfo,
    SifExtendedElement,
    StudentPersonal,
)
from tests.builders import minimal_student

NS: str = 'xmlns="http://www.sifassociation.org/datamodel/au/3.6"'
XSI: str = 'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"'
MARKER: str = "Confidential"


def _read(body: str, attributes: str = "") -> StudentPersonal:
    return pysifau.from_xml(
        data=f"<StudentPersonal {NS} {XSI} {attributes}>{body}</StudentPersonal>",
        model=StudentPersonal,
    )


class Test_FromXml:
    """Reading of XML."""

    def test_prefixed_documents_are_read(self) -> None:
        document: str = (
            f"<s:StudentPersonal {NS.replace('xmlns', 'xmlns:s')}>"
            "<s:LocalId>S1</s:LocalId></s:StudentPersonal>"
        )

        assert pysifau.from_xml(data=document, model=StudentPersonal) == StudentPersonal(
            local_id="S1"
        )

    def test_absent_nil_and_empty_are_all_different(self) -> None:
        absent: StudentPersonal = _read(body="")
        nil: StudentPersonal = _read(body='<AlertMessages xsi:nil="true"/>')
        empty: StudentPersonal = _read(body="<AlertMessages/>")

        assert (absent.alert_messages, absent.nil_fields) == (None, set())
        assert (nil.alert_messages, nil.nil_fields) == (None, {"alert_messages"})
        assert (empty.alert_messages, empty.nil_fields) == ([], set())

    def test_unknown_code_is_kept_as_text(self) -> None:
        assert _read(body="<ESL>maybe</ESL>").esl == "maybe"

    def test_comments_and_schema_hints_are_ignored(self) -> None:
        student: StudentPersonal = _read(
            body="<!-- note --><LocalId>S<!-- note -->1</LocalId>",
            attributes='xsi:schemaLocation="urn:a b.xsd"',
        )

        assert student == StudentPersonal(local_id="S1")

    @pytest.mark.parametrize(
        argnames=("body", "path"),
        argvalues=[
            ("<Nope>Confidential</Nope>", "StudentPersonal/Nope"),
            ('<o:Nope xmlns:o="urn:o"/>', "StudentPersonal/{urn:o}Nope"),
            ("Confidential", "StudentPersonal/text()"),
            ("<LocalId/>Confidential", "StudentPersonal/text()"),
            ('<LocalId Nope="Confidential">1</LocalId>', "StudentPersonal/LocalId/@Nope"),
            ("<LocalId>1<b>Confidential</b></LocalId>", "StudentPersonal/LocalId/b"),
            ("<LocalId>1<b/>Confidential</LocalId>", "StudentPersonal/LocalId/b"),
            ("<OtherIdList><Nope/></OtherIdList>", "StudentPersonal/OtherIdList/Nope"),
            ("<OtherIdList>Confidential</OtherIdList>", "StudentPersonal/OtherIdList/text()"),
            ('<OtherIdList Nope="1"/>', "StudentPersonal/OtherIdList/@Nope"),
        ],
    )
    def test_unknown_content_is_refused_or_reported_but_never_lost(
        self, body: str, path: str
    ) -> None:
        document: str = f"<StudentPersonal {NS}>{body}</StudentPersonal>"
        skipped: list[str] = []

        with pytest.raises(expected_exception=DecodeError) as caught:
            pysifau.from_xml(data=document, model=StudentPersonal)
        pysifau.from_xml(data=document, model=StudentPersonal, on_unknown=skipped.append)

        assert path in {caught.value.path, *skipped}
        assert path in skipped
        assert MARKER not in f"{caught.value!r} {skipped}"

    @pytest.mark.parametrize(
        argnames=("body", "path"),
        argvalues=[
            ("<LocalId>1</LocalId><LocalId>2</LocalId>", "StudentPersonal/LocalId"),
            ("<ESLDateAssessed>Confidential</ESLDateAssessed>", "StudentPersonal/ESLDateAssessed"),
            ('<ESL xsi:nil="true">Y</ESL>', "StudentPersonal/ESL"),
            ('<ESL xsi:nil="true" Nope="1"/>', "StudentPersonal/ESL/@Nope"),
            (
                '<OtherIdList><OtherId xsi:nil="true"/></OtherIdList>',
                "StudentPersonal/OtherIdList/OtherId[1]",
            ),
        ],
    )
    def test_content_that_would_lose_data_is_refused(self, body: str, path: str) -> None:
        with pytest.raises(expected_exception=DecodeError) as caught:
            _read(body=body)

        assert caught.value.path == path
        assert MARKER not in repr(caught.value)
        assert caught.value.__context__ is None

    @pytest.mark.parametrize(
        argnames="document",
        argvalues=[
            "<!DOCTYPE a [<!ENTITY x 'hi'>]>"
            f"<StudentPersonal {NS}><LocalId>&x;</LocalId></StudentPersonal>",
            f"<StudentPersonal {NS}><LocalId>&x;</LocalId></StudentPersonal>",
            "<StudentPersonal/>",
            '<StudentPersonal xmlns="urn:other"/>',
            f"<StudentPersonals {NS}/>",
            f'<StudentPersonal {NS} {XSI} xsi:nil="true"/>',
            "",
            "<a",
            b"<?xml version='1.0' encoding='nope'?><a/>",
        ],
        ids=["dtd", "entity", "no-ns", "other-ns", "wrong-root", "nil", "empty", "cut", "encoding"],
    )
    def test_unusable_documents_are_refused(self, document: str | bytes) -> None:
        with pytest.raises(expected_exception=DecodeError):
            pysifau.from_xml(data=document, model=StudentPersonal)

    def test_a_collection_must_have_the_right_root(self) -> None:
        with pytest.raises(expected_exception=DecodeError, match="expected StudentPersonals"):
            pysifau.from_xml_collection(data=f"<StudentPersonal {NS}/>", model=StudentPersonal)


class Test_ToXml:
    """Writing of XML."""

    def test_an_empty_collection_survives(self) -> None:
        document: bytes = pysifau.to_xml_collection(values=[], model=StudentPersonal)

        assert pysifau.from_xml_collection(data=document, model=StudentPersonal) == []

    @pytest.mark.parametrize(
        argnames="text", argvalues=["<&>\"'", "a\rb", "a\r\nb", "\U0001f600 é", " a "]
    )
    def test_special_characters_survive(self, text: str) -> None:
        student: StudentPersonal = minimal_student()
        student.alert_messages = [AlertMessage(type="Legal", value=text)]

        assert (
            pysifau.from_xml(data=pysifau.to_xml(value=student), model=StudentPersonal) == student
        )

    @pytest.mark.parametrize(argnames="text", argvalues=["\x00", "\x1b", "\ud800", "\ufffe"])
    def test_characters_xml_cannot_hold_are_refused(self, text: str) -> None:
        with pytest.raises(expected_exception=EncodeError, match="cannot represent"):
            pysifau.to_xml(value=StudentPersonal(local_id=text))

    @pytest.mark.parametrize(
        argnames="student",
        argvalues=[
            StudentPersonal(local_id=1),  # ty: ignore[invalid-argument-type]
            StudentPersonal(person_info="x"),  # ty: ignore[invalid-argument-type]
            StudentPersonal(other_id_list="x"),  # ty: ignore[invalid-argument-type]
            StudentPersonal(nil_fields={"ref_id"}),
            StudentPersonal(nil_fields={"nope"}),
        ],
        ids=["scalar", "model", "list", "nil-attribute", "nil-unknown"],
    )
    def test_objects_that_cannot_be_written_are_refused(self, student: StudentPersonal) -> None:
        with pytest.raises(expected_exception=EncodeError):
            pysifau.to_xml(value=student)
        with pytest.raises(expected_exception=EncodeError):
            pysifau.to_json(value=student)

    def test_a_nil_element_keeps_its_attributes(self) -> None:
        nil: MapReference = MapReference(type="grid")
        address: Address = Address(map_reference=nil, nil_fields={"map_reference"})
        student: StudentPersonal = StudentPersonal(person_info=PersonInfo(address_list=[address]))
        document: bytes = pysifau.to_xml(value=student)

        assert b'xsi:nil="true"' in document
        assert pysifau.from_xml(data=document, model=StudentPersonal) == student
        with pytest.raises(expected_exception=EncodeError, match="nil with attributes"):
            pysifau.to_json(value=student)

    def test_a_value_takes_precedence_over_nil(self) -> None:
        student: StudentPersonal = StudentPersonal(esl="Y", nil_fields={"esl"})

        assert b"<ESL>Y</ESL>" in pysifau.to_xml(value=student)


class Test_ExtendedElements:
    """Extended elements, which hold any XML."""

    @pytest.mark.parametrize(
        argnames="content",
        argvalues=[
            "just text",
            "a &lt; b &amp; c",
            '<a xmlns="http://www.sifassociation.org/datamodel/au/3.6"><b>1</b></a>tail',
            "<a><b>1</b></a>",
            '<ns0:a xmlns:ns0="urn:o" k="v"><b>1</b></ns0:a>',
            "a&#13;b",
        ],
        ids=["text", "escapes", "sif", "no-namespace", "foreign", "carriage-return"],
    )
    def test_extended_content_survives(self, content: str) -> None:
        element: SifExtendedElement = SifExtendedElement(name="n", content=content)
        student: StudentPersonal = StudentPersonal(sif_extended_elements=[element])
        once: StudentPersonal = pysifau.from_xml(
            data=pysifau.to_xml(value=student), model=StudentPersonal
        )

        assert once == student

    def test_extended_content_must_be_well_formed(self) -> None:
        element: SifExtendedElement = SifExtendedElement(name="n", content=f"<a>{MARKER}")

        with pytest.raises(expected_exception=EncodeError) as caught:
            pysifau.to_xml(value=StudentPersonal(sif_extended_elements=[element]))

        assert MARKER not in repr(caught.value)

    def test_extended_content_cannot_close_its_own_element(self) -> None:
        element: SifExtendedElement = SifExtendedElement(name="n", content="</content><content>")

        with pytest.raises(expected_exception=EncodeError):
            pysifau.to_xml(value=StudentPersonal(sif_extended_elements=[element]))

    def test_deeply_nested_extended_content_is_refused(self) -> None:
        deep: str = "<a>" * 500 + "</a>" * 500
        element: str = f'<SIF_ExtendedElement Name="n">{deep}</SIF_ExtendedElement>'
        document: str = f"<SIF_ExtendedElements>{element}</SIF_ExtendedElements>"

        with pytest.raises(expected_exception=DecodeError, match="nested"):
            _read(body=document)
