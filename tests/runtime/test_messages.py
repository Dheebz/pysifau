"""Where errors point, and what they say.

A path is how somebody finds a bad record, so these tests compare whole messages.
"""

from __future__ import annotations

import io

import pytest

import pysifau
from pysifau import DecodeError, EncodeError, Issue, Rule
from pysifau.models import (
    Invoice,
    LearningResourcePackage,
    OtherId,
    OtherLEA,
    PersonInfo,
    ScheduledActivity,
    SchoolInfo,
    SifExtendedElement,
    StudentPersonal,
    TextData,
    XMLData,
)
from tests.builders import GUID, minimal, minimal_student

NS: str = 'xmlns="http://www.sifassociation.org/datamodel/au/3.6"'
XSI: str = 'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"'
UNKNOWN: str = "not defined in the schema"
WRONG_OBJECT: str = "is not the expected type of object"


def _xml(body: str = "", attributes: str = NS) -> str:
    return f"<StudentPersonal {attributes} {XSI}>{body}</StudentPersonal>"


def _json(body: str) -> str:
    return f'{{"StudentPersonal": {body}}}'


class Test_XmlReading:
    """Errors from reading XML."""

    @pytest.mark.parametrize(
        argnames=("document", "message"),
        argvalues=[
            ("<!DOCTYPE a><a/>", "document type declarations are not allowed"),
            ("<a>\n<b></a>", "malformed XML at line 2, column 5"),
            (b"<?xml version='1.0' encoding='nope'?><a/>", "the text encoding is not supported"),
            (
                _xml(attributes='xmlns="urn:x"'),
                "StudentPersonal: is not in the SIF AU 3.6 namespace",
            ),
            (_xml(attributes=""), "StudentPersonal: has no namespace"),
            (f"<SchoolInfo {NS}/>", "SchoolInfo: expected StudentPersonal"),
            (
                f'<StudentPersonal {NS} {XSI} xsi:nil="true"/>',
                "StudentPersonal: is nil, which an object cannot be",
            ),
            (
                f'<StudentPersonal {NS} {XSI} xsi:nil="true">a</StudentPersonal>',
                "StudentPersonal: is nil but also has content",
            ),
        ],
        ids=[
            "dtd",
            "malformed",
            "encoding",
            "other-namespace",
            "no-namespace",
            "root",
            "nil",
            "nil-text",
        ],
    )
    def test_problems_with_the_document(self, document: str | bytes, message: str) -> None:
        with pytest.raises(expected_exception=DecodeError) as caught:
            pysifau.from_xml(data=document, model=StudentPersonal)

        assert str(object=caught.value) == message
        assert caught.value.path == message.rpartition(": ")[0]

    @pytest.mark.parametrize(
        argnames=("body", "message"),
        argvalues=[
            ("<Nope/>", f"Nope: {UNKNOWN}"),
            ("<LocalId>1</LocalId><LocalId>2</LocalId>", "LocalId: appears more than once"),
            ('<LocalId xsi:nil="true">1</LocalId>', "LocalId: is nil but also has content"),
            ('<LocalId xsi:nil="1">1</LocalId>', "LocalId: is nil but also has content"),
            (
                '<OtherIdList><OtherId/><OtherId xsi:nil="true"/></OtherIdList>',
                "OtherIdList/OtherId[2]: is nil, which list items cannot be",
            ),
            (
                '<OtherIdList><OtherId xsi:nil="true">1</OtherId></OtherIdList>',
                "OtherIdList/OtherId[1]: is nil but also has content",
            ),
            ("<ESLDateAssessed>x</ESLDateAssessed>", "ESLDateAssessed: not a valid DATE"),
            ("<PersonInfo>stray</PersonInfo>", f"PersonInfo/text(): {UNKNOWN}"),
            ("<PersonInfo><Name/>stray</PersonInfo>", f"PersonInfo/text(): {UNKNOWN}"),
            ("<OtherIdList><OtherId/>stray</OtherIdList>", f"OtherIdList/text(): {UNKNOWN}"),
            ("<OtherIdList><Nope/></OtherIdList>", f"OtherIdList/Nope: {UNKNOWN}"),
            ('<OtherIdList Nope="1"/>', f"OtherIdList/@Nope: {UNKNOWN}"),
            ('<LocalId Nope="1"/>', f"LocalId/@Nope: {UNKNOWN}"),
            ('<PersonInfo xsi:nil="true" Nope="1"/>', f"PersonInfo/@Nope: {UNKNOWN}"),
            (
                '<OtherIdList><OtherId Nope="1"/></OtherIdList>',
                f"OtherIdList/OtherId[1]/@Nope: {UNKNOWN}",
            ),
        ],
    )
    def test_problems_in_the_content(self, body: str, message: str) -> None:
        with pytest.raises(expected_exception=DecodeError) as caught:
            pysifau.from_xml(data=_xml(body=body), model=StudentPersonal)

        assert str(object=caught.value) == f"StudentPersonal/{message}"

    @pytest.mark.parametrize(
        argnames=("document", "message"),
        argvalues=[
            (f"<SchoolInfos {NS}/>", "SchoolInfos: expected StudentPersonals"),
            ("<StudentPersonals/>", "StudentPersonals: has no namespace"),
            (
                f"<StudentPersonals {NS}><StudentPersonal/><StudentPersonal><Nope/>"
                "</StudentPersonal></StudentPersonals>",
                f"StudentPersonals/StudentPersonal[2]/Nope: {UNKNOWN}",
            ),
        ],
        ids=["root", "no-namespace", "record"],
    )
    def test_problems_in_a_collection(self, document: str, message: str) -> None:
        with pytest.raises(expected_exception=DecodeError) as caught:
            pysifau.from_xml_collection(data=document, model=StudentPersonal)

        assert str(object=caught.value) == message

    def test_a_stream_with_the_wrong_root(self) -> None:
        with pytest.raises(expected_exception=DecodeError) as caught:
            next(
                pysifau.iter_xml_collection(
                    source=io.BytesIO(f"<SchoolInfos {NS}/>".encode()), model=StudentPersonal
                )
            )

        assert str(object=caught.value) == "SchoolInfos: expected StudentPersonals"

    def test_values_inside_attributes_and_text(self) -> None:
        activity: str = "<ScheduledActivity {}>{}</ScheduledActivity>"
        override: str = activity.format(NS, '<Override DateOfOverride="x">1</Override>')
        debtor: str = f"<Invoice {NS}><BilledAmount>x</BilledAmount></Invoice>"

        with pytest.raises(expected_exception=DecodeError) as attribute:
            pysifau.from_xml(data=override, model=ScheduledActivity)
        with pytest.raises(expected_exception=DecodeError) as text:
            pysifau.from_xml(data=debtor, model=Invoice)

        assert str(object=attribute.value) == (
            "ScheduledActivity/Override/@DateOfOverride: not a valid DATE"
        )
        assert str(object=text.value) == "Invoice/BilledAmount: not a valid DECIMAL"


class Test_JsonReading:
    """Errors from reading JSON."""

    @pytest.mark.parametrize(
        argnames=("document", "message"),
        argvalues=[
            ("{", "malformed JSON"),
            ("[]", "expected a JSON object"),
            ("{}", "expected an object with the single key StudentPersonal"),
            (_json(body='{"LocalId": "1", "LocalId": "2"}'), "an object has the same key twice"),
            (_json(body="NaN"), "NaN and Infinity are not allowed"),
        ],
        ids=["malformed", "array", "root", "same-key", "nan"],
    )
    def test_problems_with_the_document(self, document: str, message: str) -> None:
        with pytest.raises(expected_exception=DecodeError) as caught:
            pysifau.from_json(data=document, model=StudentPersonal)

        assert str(object=caught.value) == message
        assert caught.value.path == ""

    @pytest.mark.parametrize(
        argnames=("body", "message"),
        argvalues=[
            ("[]", ": expected a JSON object"),
            ('{"Nope": 1}', f"/Nope: {UNKNOWN}"),
            ('{"LocalId": 1}', "/LocalId: has the wrong JSON type, expected string"),
            ('{"ESLDateAssessed": "x"}', "/ESLDateAssessed: not a valid DATE"),
            ('{"RefId": null}', "/@RefId: is null, which only elements can be"),
            ('{"PersonInfo": []}', "/PersonInfo: expected a JSON object"),
            ('{"OtherIdList": []}', "/OtherIdList: expected a JSON object"),
            ('{"OtherIdList": {"OtherId": {}}}', "/OtherIdList/OtherId: expected a JSON array"),
            (
                '{"OtherIdList": {"OtherId": [{}, {"Nope": 1}]}}',
                f"/OtherIdList/OtherId[2]/Nope: {UNKNOWN}",
            ),
            (
                '{"SIF_ExtendedElements": {"SIF_ExtendedElement": [{"value": "a"}]}}',
                "/SIF_ExtendedElements/SIF_ExtendedElement[1]: "
                "free-form XML is not supported in JSON",
            ),
        ],
    )
    def test_problems_in_the_content(self, body: str, message: str) -> None:
        with pytest.raises(expected_exception=DecodeError) as caught:
            pysifau.from_json(data=_json(body=body), model=StudentPersonal)

        assert str(object=caught.value) == f"StudentPersonal{message}"

    def test_problems_in_a_collection(self) -> None:
        with pytest.raises(expected_exception=DecodeError) as caught:
            pysifau.from_json_collection(
                data='{"StudentPersonals": {"StudentPersonal": [{}, {"Nope": 1}]}}',
                model=StudentPersonal,
            )

        assert str(object=caught.value) == f"StudentPersonals/StudentPersonal[2]/Nope: {UNKNOWN}"


class Test_Writing:
    """Errors from writing either format."""

    @pytest.mark.parametrize(
        argnames=("student", "message"),
        argvalues=[
            (
                StudentPersonal(local_id=5),  # ty: ignore[invalid-argument-type]
                "/LocalId: cannot be written as NORMALIZED_STRING",
            ),
            (
                StudentPersonal(ref_id=5),  # ty: ignore[invalid-argument-type]
                "/@RefId: cannot be written as TOKEN",
            ),
            (
                StudentPersonal(other_id_list="a"),  # ty: ignore[invalid-argument-type]
                "/OtherIdList: must be a list",
            ),
            (
                StudentPersonal(other_id_list=[OtherId(), 5]),  # ty: ignore[invalid-argument-type]
                f"/OtherIdList/OtherId[2]: {WRONG_OBJECT}",
            ),
            (
                StudentPersonal(
                    other_id_list=[OtherId(type=5)]  # ty: ignore[invalid-argument-type]
                ),
                "/OtherIdList/OtherId[1]/@Type: cannot be written as NORMALIZED_STRING",
            ),
            (
                StudentPersonal(
                    other_id_list=[OtherId(value=5)]  # ty: ignore[invalid-argument-type]
                ),
                "/OtherIdList/OtherId[1]: cannot be written as NORMALIZED_STRING",
            ),
            (
                StudentPersonal(
                    person_info=PersonInfo(name=5)  # ty: ignore[invalid-argument-type]
                ),
                f"/PersonInfo/Name: {WRONG_OBJECT}",
            ),
            (
                StudentPersonal(nil_fields={"nope"}),
                ": nil_fields names something that is not an element field",
            ),
        ],
    )
    def test_problems_in_either_format(self, student: StudentPersonal, message: str) -> None:
        with pytest.raises(expected_exception=EncodeError) as in_xml:
            pysifau.to_xml(value=student)
        with pytest.raises(expected_exception=EncodeError) as in_json:
            pysifau.to_json(value=student)

        assert str(object=in_xml.value) == f"StudentPersonal{message}"
        assert str(object=in_json.value) == f"StudentPersonal{message}"

    def test_problems_in_a_collection(self) -> None:
        students: list[StudentPersonal] = [
            StudentPersonal(),
            StudentPersonal(local_id=5),  # ty: ignore[invalid-argument-type]
        ]
        message: str = (
            "StudentPersonals/StudentPersonal[2]/LocalId: cannot be written as NORMALIZED_STRING"
        )

        with pytest.raises(expected_exception=EncodeError) as in_xml:
            pysifau.to_xml_collection(values=students, model=StudentPersonal)
        with pytest.raises(expected_exception=EncodeError) as in_json:
            pysifau.to_json_collection(values=students, model=StudentPersonal)

        assert str(object=in_xml.value) == message
        assert str(object=in_json.value) == message

    def test_problems_that_only_xml_has(self) -> None:
        with pytest.raises(expected_exception=EncodeError) as character:
            pysifau.to_xml(value=StudentPersonal(local_id="\0"))
        with pytest.raises(expected_exception=EncodeError) as content:
            pysifau.to_xml(
                value=StudentPersonal(sif_extended_elements=[SifExtendedElement(content="<a>")])
            )

        assert str(object=character.value) == (
            "StudentPersonal/LocalId: contains a character that XML cannot represent"
        )
        assert str(object=content.value).startswith(
            "StudentPersonal/SIF_ExtendedElements/SIF_ExtendedElement[1]: "
            "content is unusable: malformed XML at line 1"
        )

    def test_problems_that_only_json_has(self) -> None:
        school: SchoolInfo = SchoolInfo(
            other_lea=OtherLEA(sif_ref_object="LEAInfo"), nil_fields={"other_lea"}
        )
        extended: StudentPersonal = StudentPersonal(
            sif_extended_elements=[SifExtendedElement(content="<a/>")]
        )

        with pytest.raises(expected_exception=EncodeError) as nil:
            pysifau.to_json(value=school)
        with pytest.raises(expected_exception=EncodeError) as free_form:
            pysifau.to_json(value=extended)

        assert str(object=nil.value) == (
            "SchoolInfo/OtherLEA: is nil with attributes, which JSON cannot express"
        )
        assert str(object=free_form.value) == (
            "StudentPersonal/SIF_ExtendedElements/SIF_ExtendedElement[1]: "
            "free-form XML is not supported in JSON"
        )


class Test_Issues:
    """Paths and rules from validation."""

    def test_an_empty_list_is_reported_where_an_item_is_needed(self) -> None:
        school: SchoolInfo = minimal(model=SchoolInfo)
        school.local_code_list = []

        assert pysifau.validate(value=school) == [
            Issue(path="SchoolInfo/LocalCodeList", rule=Rule.TOO_FEW_ITEMS)
        ]

    @pytest.mark.parametrize(
        argnames=("name", "value", "nil", "issue"),
        argvalues=[
            ("other_id_list", "a", False, Issue(path="/OtherIdList", rule=Rule.WRONG_TYPE)),
            ("person_info", OtherId(), False, Issue(path="/PersonInfo", rule=Rule.WRONG_TYPE)),
            ("person_info", None, True, Issue(path="/PersonInfo", rule=Rule.NOT_NILLABLE)),
        ],
        ids=["not-a-list", "other-object", "nil"],
    )
    def test_each_issue_names_its_field(
        self, name: str, value: object, nil: bool, issue: Issue
    ) -> None:
        student: StudentPersonal = minimal_student()
        setattr(student, name, value)
        if nil:
            student.nil_fields.add(name)

        assert pysifau.validate(value=student) == [
            Issue(path=f"StudentPersonal{issue.path}", rule=issue.rule)
        ]

    def test_a_choice_is_reported_on_its_owner(self) -> None:
        package: LearningResourcePackage = LearningResourcePackage(
            ref_id=GUID, xml_data=XMLData(content="<a/>"), text_data=TextData(value="a")
        )

        assert pysifau.validate(value=package) == [
            Issue(path="LearningResourcePackage", rule=Rule.NOT_EXACTLY_ONE)
        ]
