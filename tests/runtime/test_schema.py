"""The schema of an object as plain data."""

from __future__ import annotations

import json
from typing import Any

import pytest

import pysifau
from pysifau import SifObject, models
from pysifau.models import (
    SchoolInfo,
    StudentDailyAttendance,
    StudentPersonal,
)

OBJECTS: list[type[SifObject]] = [
    model
    for model in vars(models).values()
    if isinstance(model, type) and issubclass(model, SifObject)
]


def _at(schema: dict[str, Any], *names: str) -> dict[str, Any]:
    """Follow names down from an exported object."""
    for name in names:
        schema = next(field for field in schema["fields"] if field["name"] == name)
    return schema


class Test_ToSchema:
    """The ``to_schema`` function."""

    def test_an_object_is_described_as_a_whole(self) -> None:
        schema: dict[str, object] = pysifau.to_schema(model=StudentDailyAttendance)

        assert {name: value for name, value in schema.items() if name != "fields"} == {
            "name": "StudentDailyAttendance",
            "collection": "StudentDailyAttendances",
            "spec_version": "3.6.4",
            "privacy": "extreme",
            "description": "This object provides daily attendance information for a particular "
            "student in a particular school on a particular date.",
        }

    def test_a_description_may_have_several_paragraphs(self) -> None:
        class Described(SchoolInfo):
            """SIF ``Described``.

            The first
            part.

            The second.

            Attributes:
                ref_id: Not part of it.
            """

        assert pysifau.to_schema(model=Described)["description"] == "The first part. The second."

    def test_a_field_says_all_that_is_known_about_it(self) -> None:
        field: dict[str, Any] = _at(
            pysifau.to_schema(model=StudentDailyAttendance), "absence_value"
        )

        assert field == {
            "name": "absence_value",
            "sif_name": "AbsenceValue",
            "path": "StudentDailyAttendance/AbsenceValue",
            "type": "decimal",
            "is_list": False,
            "item_name": None,
            "is_attribute": False,
            "required": False,
            "nillable": True,
            "one_of": False,
            "items_required": False,
            "codes": None,
            "open_codes": False,
            "pattern": None,
            "max_length": None,
            "minimum": 0,
            "maximum": 1,
            "privacy": "low",
            "description": field["description"],
            "fields": [],
        }

    def test_nested_fields_have_the_path_that_they_have_in_the_document(self) -> None:
        schema: dict[str, Any] = pysifau.to_schema(model=StudentPersonal)
        address: tuple[str, str] = ("person_info", "address_list")

        assert _at(schema, "ref_id")["path"] == "StudentPersonal/@RefId"
        assert _at(schema, *address)["path"] == "StudentPersonal/PersonInfo/AddressList"
        assert (
            _at(schema, *address, "street", "line1")["path"]
            == "StudentPersonal/PersonInfo/AddressList/Address/Street/Line1"
        )
        assert _at(schema, *address)["type"] == "object"

    def test_a_field_without_a_rating_says_so(self) -> None:
        field: dict[str, Any] = _at(pysifau.to_schema(model=StudentPersonal), "person_info")

        assert _at(field, "address_list")["privacy"] == "unrated"

    def test_codes_have_their_labels(self) -> None:
        field: dict[str, Any] = _at(pysifau.to_schema(model=StudentDailyAttendance), "day_value")

        assert {"code": "AM", "label": "Morning"} in field["codes"]

    @pytest.mark.parametrize(argnames="model", argvalues=OBJECTS)
    def test_every_object_can_be_written_as_json(self, model: type[SifObject]) -> None:
        schema: dict[str, object] = pysifau.to_schema(model=model)

        assert json.loads(s=json.dumps(obj=schema)) == schema
