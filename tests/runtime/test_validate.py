"""Validation."""

from __future__ import annotations

from decimal import Decimal

import pytest

import pysifau
from pysifau import Issue, Rule
from pysifau.models import Address, GridLocation, MapReference, PhoneNumber, StudentPersonal
from tests import official
from tests.builders import complete, minimal_student


class Test_Validate_Mode:
    """Creates compared with updates."""

    def test_an_empty_object_lacks_its_mandatory_fields(self) -> None:
        assert pysifau.validate(value=StudentPersonal()) == [
            Issue(path="StudentPersonal/@RefId", rule=Rule.REQUIRED),
            Issue(path="StudentPersonal/LocalId", rule=Rule.REQUIRED),
            Issue(path="StudentPersonal/PersonInfo", rule=Rule.REQUIRED),
        ]

    def test_an_update_may_leave_out_mandatory_fields(self) -> None:
        assert pysifau.validate(value=StudentPersonal(), mode="update") == []

    def test_an_update_must_still_hold_valid_values(self) -> None:
        issues: list[Issue] = pysifau.validate(
            value=StudentPersonal(esl="maybe"), mode=pysifau.Mode.UPDATE
        )

        assert issues == [Issue(path="StudentPersonal/ESL", rule=Rule.UNKNOWN_CODE)]

    def test_an_unknown_mode_is_refused(self) -> None:
        with pytest.raises(expected_exception=ValueError, match="nope"):
            pysifau.validate(value=StudentPersonal(), mode="nope")


class Test_Validate_Values:
    """Rules for field values."""

    def test_paths_number_list_items_from_one(self) -> None:
        student: StudentPersonal = minimal_student()
        assert student.person_info is not None
        student.person_info.phone_number_list = [
            PhoneNumber(type="0096", number="1"),
            PhoneNumber(type="0096"),
        ]

        path: str = "StudentPersonal/PersonInfo/PhoneNumberList/PhoneNumber[2]/Number"
        assert pysifau.validate(value=student) == [Issue(path=path, rule=Rule.REQUIRED)]
        assert str(object=pysifau.validate(value=student)[0]) == f"{path}: required"

    @pytest.mark.parametrize(
        argnames=("latitude", "valid"),
        argvalues=[("-90", True), ("90", True), ("-90.01", False), ("90.01", False)],
    )
    def test_numbers_must_be_within_the_limits_of_the_field(
        self, latitude: str, valid: bool
    ) -> None:
        student: StudentPersonal = complete(model=StudentPersonal)
        assert student.person_info is not None
        assert student.person_info.address_list is not None
        student.person_info.address_list[0].grid_location = GridLocation(
            latitude=Decimal(value=latitude), longitude=Decimal(value=0)
        )

        assert [issue.rule for issue in pysifau.validate(value=student)] == (
            [] if valid else [Rule.RANGE]
        )

    def test_numbers_must_be_within_the_limits_of_the_type(self) -> None:
        phone: PhoneNumber = PhoneNumber(type="0096", number="1", preference=-1)
        student: StudentPersonal = minimal_student()
        assert student.person_info is not None
        student.person_info.phone_number_list = [phone]

        assert [issue.rule for issue in pysifau.validate(value=student)] == [Rule.RANGE]

    @pytest.mark.parametrize(
        argnames=("name", "value"),
        argvalues=[
            ("local_id", 1),
            ("person_info", "x"),
            ("other_id_list", "x"),
            ("other_id_list", ["x"]),
        ],
    )
    def test_values_of_the_wrong_type_are_reported(self, name: str, value: object) -> None:
        student: StudentPersonal = minimal_student()
        setattr(student, name, value)

        assert [issue.rule for issue in pysifau.validate(value=student)] == [Rule.WRONG_TYPE]

    def test_a_nil_element_must_still_have_its_required_attributes(self) -> None:
        student: StudentPersonal = complete(model=StudentPersonal)
        assert student.person_info is not None
        assert student.person_info.address_list is not None
        address: Address = student.person_info.address_list[0]
        address.nil_fields.add("map_reference")

        address.map_reference = None
        assert [str(object=issue) for issue in pysifau.validate(value=student)] == [
            "StudentPersonal/PersonInfo/AddressList/Address[1]/MapReference/@Type: required"
        ]
        assert not official.xsd_accepts(document=pysifau.to_xml(value=student))

        address.map_reference = MapReference(type="grid")
        assert pysifau.validate(value=student) == []
        assert official.xsd_accepts(document=pysifau.to_xml(value=student))

    def test_nil_names_that_are_not_fields_are_reported(self) -> None:
        student: StudentPersonal = minimal_student()
        student.nil_fields.add("nope")

        assert pysifau.validate(value=student) == [
            Issue(path="StudentPersonal", rule=Rule.UNKNOWN_FIELD)
        ]
