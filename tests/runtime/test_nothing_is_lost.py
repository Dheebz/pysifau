"""Behaviour that keeps data complete when a document has something unexpected."""

from __future__ import annotations

import datetime as dt
import io
import xml.etree.ElementTree as ET

import pytest

import pysifau
from pysifau import DecodeError, EncodeError, Rule, SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.codes import YesOrNoCategory
from pysifau.models import (
    AssociatedObject,
    Component,
    LearningResource,
    OtherId,
    OtherLEA,
    SchoolInfo,
    SifExtendedElement,
    StudentPersonal,
)
from tests.builders import GUID

NS: str = 'xmlns="http://www.sifassociation.org/datamodel/au/3.6"'


class Test_UnknownContent:
    """Reading goes on after unknown content has been reported."""

    def test_what_follows_it_in_xml_is_still_read(self) -> None:
        skipped: list[str] = []
        students: list[StudentPersonal] = pysifau.from_xml_collection(
            data=f"<StudentPersonals {NS}><Nope/><StudentPersonal><Nope/><LocalId>1</LocalId>"
            "<OtherIdList><Nope/><OtherId>2</OtherId></OtherIdList></StudentPersonal>"
            "</StudentPersonals>",
            model=StudentPersonal,
            on_unknown=skipped.append,
        )

        assert students == [StudentPersonal(local_id="1", other_id_list=[OtherId(value="2")])]
        assert skipped == [
            "StudentPersonals/Nope",
            "StudentPersonals/StudentPersonal[1]/Nope",
            "StudentPersonals/StudentPersonal[1]/OtherIdList/Nope",
        ]

    def test_text_inside_a_plain_value_is_reported(self) -> None:
        skipped: list[str] = []
        pysifau.from_xml(
            data=f"<StudentPersonal {NS}><LocalId>1<b/>stray</LocalId></StudentPersonal>",
            model=StudentPersonal,
            on_unknown=skipped.append,
        )

        assert sorted(skipped) == ["StudentPersonal/LocalId/b", "StudentPersonal/LocalId/text()"]

    def test_an_empty_element_with_attributes_has_empty_text(self) -> None:
        student: StudentPersonal = pysifau.from_xml(
            data=f'<StudentPersonal {NS}><OtherIdList><OtherId Type="a"/></OtherIdList>'
            "</StudentPersonal>",
            model=StudentPersonal,
        )

        assert student.other_id_list == [OtherId(type="a", value="")]

    def test_what_follows_it_in_json_is_still_read(self) -> None:
        skipped: list[str] = []
        students: list[StudentPersonal] = pysifau.from_json_collection(
            data='{"StudentPersonals": {"StudentPersonal": [{"Nope": 1, "LocalId": "1"}]}}',
            model=StudentPersonal,
            on_unknown=skipped.append,
        )

        assert students == [StudentPersonal(local_id="1")]
        assert skipped == ["StudentPersonals/StudentPersonal[1]/Nope"]

    def test_every_bad_record_in_a_stream_has_its_own_position(self) -> None:
        bad: str = "<StudentPersonal><Nope/></StudentPersonal>"
        document: str = f"<StudentPersonals {NS}>{bad * 3}</StudentPersonals>"
        paths: list[str] = [
            record.path
            for record in pysifau.iter_xml_collection(
                source=io.BytesIO(document.encode()), model=StudentPersonal
            )
            if isinstance(record, DecodeError)
        ]

        assert paths == [f"StudentPersonals/StudentPersonal[{n}]/Nope" for n in (1, 2, 3)]


class Test_Values:
    """Values keep their exact meaning."""

    def test_known_codes_become_members(self) -> None:
        student: StudentPersonal = pysifau.from_xml(
            data=f"<StudentPersonal {NS}><ESL>Y</ESL></StudentPersonal>", model=StudentPersonal
        )

        assert student.esl is YesOrNoCategory.Y

    def test_base64_may_have_spaces_but_no_other_characters(self) -> None:
        assert Scalar.BASE64.parse(text="ZGF0 YQ==") == b"data"
        assert Scalar.BASE64.parse(text="ZGF0*YQ==") is None

    def test_only_xml_white_space_is_trimmed(self) -> None:
        assert Scalar.TOKEN.parse(text=" \t\u00a0a\u00a0\n ") == "\u00a0a\u00a0"

    def test_the_year_zero_has_four_digits(self) -> None:
        assert Scalar.G_YEAR.format(value=0) == "0000"

    @pytest.mark.parametrize(
        argnames=("scalar", "value"),
        argvalues=[
            (Scalar.INTEGER, True),
            (Scalar.DATE, dt.datetime(year=2001, month=2, day=3, tzinfo=dt.UTC)),
        ],
        ids=["bool-as-int", "datetime-as-date"],
    )
    def test_subclasses_are_not_mistaken_for_the_type(self, scalar: Scalar, value: object) -> None:
        assert not scalar.accepts(value=value)

    def test_errors_keep_their_parts_for_other_processes(self) -> None:
        error: DecodeError = DecodeError(path="a/b", reason="is wrong")

        assert error.args == ("a/b", "is wrong")


class Test_Content:
    """Content is kept, checked and located."""

    @pytest.mark.parametrize(argnames=("length", "valid"), argvalues=[(64, True), (65, False)])
    def test_text_may_be_as_long_as_the_specification_allows(
        self, length: int, valid: bool
    ) -> None:
        value: LearningResource = LearningResource(
            components=[
                Component(
                    associated_objects=[AssociatedObject(sif_ref_object="a" * length, value=GUID)]
                )
            ]
        )
        rules: list[Rule] = [issue.rule for issue in pysifau.validate(value=value)]

        assert (Rule.MAX_LENGTH not in rules) == valid

    def test_an_object_with_content_is_written_even_if_it_is_marked_nil(self) -> None:
        school: SchoolInfo = SchoolInfo(other_lea=OtherLEA(value=GUID), nil_fields={"other_lea"})
        read: SchoolInfo = pysifau.from_xml(data=pysifau.to_xml(value=school), model=SchoolInfo)

        assert read.other_lea == OtherLEA(value=GUID)
        assert read.nil_fields == set()

    def test_other_namespaces_are_kept_when_the_sif_namespace_is_missing(self) -> None:
        student: StudentPersonal = pysifau.from_xml(
            data="<StudentPersonal><SIF_ExtendedElements><SIF_ExtendedElement>"
            '<a xmlns="urn:x"/></SIF_ExtendedElement></SIF_ExtendedElements></StudentPersonal>',
            model=StudentPersonal,
            allow_missing_namespace=True,
        )

        assert student.sif_extended_elements is not None
        content: str | None = student.sif_extended_elements[0].content
        assert content is not None
        assert ET.fromstring(text=content).tag == "{urn:x}a"  # noqa: S314 - written above

    @pytest.mark.parametrize(
        argnames=("value", "path"),
        argvalues=[
            (
                StudentPersonal(sif_extended_elements=[SifExtendedElement(content="\0")]),
                "StudentPersonal/SIF_ExtendedElements/SIF_ExtendedElement[1]",
            ),
            (
                SchoolInfo(other_lea=OtherLEA(sif_ref_object="\0"), nil_fields={"other_lea"}),
                "SchoolInfo/OtherLEA/@SIF_RefObject",
            ),
        ],
        ids=["extended-content", "attribute-of-nil"],
    )
    def test_bad_characters_are_located(self, value: SifObject, path: str) -> None:
        with pytest.raises(expected_exception=EncodeError) as caught:
            pysifau.to_xml(value=value)

        assert caught.value.path == path


class Test_Depth:
    """Extended content may be nested, but only so far."""

    @pytest.mark.parametrize(argnames=("levels", "allowed"), argvalues=[(101, True), (102, False)])
    def test_content_may_be_nested_up_to_the_limit(self, levels: int, allowed: bool) -> None:
        content: str = "<a>" * levels + "</a>" * levels
        student: StudentPersonal = StudentPersonal(
            sif_extended_elements=[SifExtendedElement(name="n", content=content)]
        )
        document: str = (
            f'<StudentPersonal {NS}><SIF_ExtendedElements><SIF_ExtendedElement Name="n">{content}'
            "</SIF_ExtendedElement></SIF_ExtendedElements></StudentPersonal>"
        )
        message: str = (
            "StudentPersonal/SIF_ExtendedElements/SIF_ExtendedElement[1]: "
            "content is nested more than 100 levels deep"
        )

        if allowed:
            pysifau.to_xml(value=student)
            pysifau.from_xml(data=document, model=StudentPersonal)
            return
        with pytest.raises(expected_exception=EncodeError) as writing:
            pysifau.to_xml(value=student)
        with pytest.raises(expected_exception=DecodeError) as reading:
            pysifau.from_xml(data=document, model=StudentPersonal)
        assert str(object=writing.value) == message
        assert str(object=reading.value) == message


class Test_Output:
    """The form of written documents."""

    def test_xml_declares_utf_8_and_uses_it(self) -> None:
        document: bytes = pysifau.to_xml(value=StudentPersonal(local_id="Zoë"))

        assert document.startswith(b"<?xml version='1.0' encoding='utf-8'?>")
        assert "Zoë".encode() in document

    def test_the_sif_namespace_is_declared_only_once(self) -> None:
        student: StudentPersonal = StudentPersonal(
            sif_extended_elements=[SifExtendedElement(name="n", content=f"<LocalId {NS}/>")]
        )

        assert pysifau.to_xml(value=student).count(b"xmlns") == 1

    def test_json_keeps_characters_readable(self) -> None:
        assert "Zoë" in pysifau.to_json(value=StudentPersonal(local_id="Zoë"))

    def test_extended_content_with_several_elements_is_not_changed(self) -> None:
        content: str = "<a>1</a><b>2</b>"
        student: StudentPersonal = StudentPersonal(
            sif_extended_elements=[SifExtendedElement(name="n", content=content)]
        )
        read: StudentPersonal = pysifau.from_xml(
            data=pysifau.to_xml(value=student), model=StudentPersonal
        )

        assert read == student
