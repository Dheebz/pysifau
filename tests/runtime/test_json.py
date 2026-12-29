"""PESC JSON codec."""

from __future__ import annotations

import json
from decimal import Decimal
from typing import Any

import pytest

import pysifau
from pysifau import DecodeError, EncodeError
from pysifau.models import Address, GridLocation, PersonInfo, SifExtendedElement, StudentPersonal

MARKER: str = "Confidential"


def _located(latitude: Decimal) -> StudentPersonal:
    location: GridLocation = GridLocation(latitude=latitude, longitude=Decimal(value="1"))
    return StudentPersonal(person_info=PersonInfo(address_list=[Address(grid_location=location)]))


def _latitude(document: str) -> object:
    person: Any = json.loads(s=document)["StudentPersonal"]["PersonInfo"]
    return person["AddressList"]["Address"][0]["GridLocation"]["Latitude"]


class Test_ToJson:
    """Writing of JSON."""

    @pytest.mark.parametrize(argnames="latitude", argvalues=["23.9876", "-90", "0.1", "1.10"])
    def test_decimals_are_written_as_numbers_and_read_exactly(self, latitude: str) -> None:
        student: StudentPersonal = _located(latitude=Decimal(value=latitude))
        document: str = pysifau.to_json(value=student)

        assert isinstance(_latitude(document=document), int | float)
        assert pysifau.from_json(data=document, model=StudentPersonal) == student

    def test_decimals_a_json_number_would_round_are_refused(self) -> None:
        with pytest.raises(expected_exception=EncodeError) as caught:
            pysifau.to_json(value=_located(latitude=Decimal(value="1.12345678901234567890")))

        assert str(object=caught.value) == (
            "StudentPersonal/PersonInfo/AddressList/Address[1]/GridLocation/Latitude: "
            "has more digits than a JSON number can hold exactly"
        )

    def test_collections_survive(self) -> None:
        students: list[StudentPersonal] = [
            StudentPersonal(local_id="1"),
            StudentPersonal(local_id="é"),
        ]

        for expected in (students, []):
            document: str = pysifau.to_json_collection(values=expected, model=StudentPersonal)
            assert pysifau.from_json_collection(data=document, model=StudentPersonal) == expected

    def test_extended_elements_cannot_be_written(self) -> None:
        element: SifExtendedElement = SifExtendedElement(name="n", content="x")

        with pytest.raises(expected_exception=EncodeError, match="not supported in JSON"):
            pysifau.to_json(value=StudentPersonal(sif_extended_elements=[element]))


class Test_FromJson:
    """Reading of JSON."""

    @pytest.mark.parametrize(argnames="latitude", argvalues=['"23.9876"', "23.9876"])
    def test_numbers_are_read_as_text_or_natively(self, latitude: str) -> None:
        document: str = (
            '{"StudentPersonal": {"PersonInfo": {"AddressList": {"Address": '
            f'[{{"GridLocation": {{"Latitude": {latitude}, "Longitude": 1}}}}]}}}}}}}}'
        )

        assert pysifau.from_json(data=document, model=StudentPersonal) == _located(
            latitude=Decimal(value="23.9876")
        )

    def test_numbers_may_have_an_exponent(self) -> None:
        document: str = (
            '{"StudentPersonal": {"PersonInfo": {"AddressList": {"Address": '
            '[{"GridLocation": {"Latitude": 1E+1, "Longitude": 1}}]}}}}'
        )

        assert pysifau.from_json(data=document, model=StudentPersonal) == _located(
            latitude=Decimal(value=10)
        )

    @pytest.mark.parametrize(
        argnames=("value", "expected"),
        argvalues=[
            ("true", True),
            ('"true"', True),
            ('"1"', True),
            ("false", False),
            ('"false"', False),
            ('"0"', False),
        ],
    )
    def test_booleans_are_read_as_text_or_natively(self, value: str, expected: bool) -> None:
        document: str = (
            '{"StudentPersonal": {"SIF_Metadata": {"TimeElements": {"TimeElement": '
            f'[{{"IsCurrent": {value}}}]}}}}}}}}'
        )
        student: StudentPersonal = pysifau.from_json(data=document, model=StudentPersonal)

        assert student.sif_metadata is not None
        assert student.sif_metadata.time_elements is not None
        assert student.sif_metadata.time_elements[0].is_current is expected

    def test_absent_nil_and_empty_are_all_different(self) -> None:
        absent: StudentPersonal = pysifau.from_json(
            data='{"StudentPersonal": {}}', model=StudentPersonal
        )
        nil: StudentPersonal = pysifau.from_json(
            data='{"StudentPersonal": {"AlertMessages": null}}', model=StudentPersonal
        )
        empty: StudentPersonal = pysifau.from_json(
            data='{"StudentPersonal": {"AlertMessages": {}}}', model=StudentPersonal
        )

        assert (absent.alert_messages, absent.nil_fields) == (None, set())
        assert (nil.alert_messages, nil.nil_fields) == (None, {"alert_messages"})
        assert (empty.alert_messages, empty.nil_fields) == ([], set())
        for student in (absent, nil, empty):
            assert (
                pysifau.from_json(data=pysifau.to_json(value=student), model=StudentPersonal)
                == student
            )

    @pytest.mark.parametrize(
        argnames=("body", "path"),
        argvalues=[
            ('{"Nope": "Confidential"}', "StudentPersonal/Nope"),
            ('{"OtherIdList": {"Nope": 1}}', "StudentPersonal/OtherIdList/Nope"),
        ],
    )
    def test_unknown_content_is_refused_or_reported(self, body: str, path: str) -> None:
        document: str = f'{{"StudentPersonal": {body}}}'
        skipped: list[str] = []

        with pytest.raises(expected_exception=DecodeError) as caught:
            pysifau.from_json(data=document, model=StudentPersonal)
        pysifau.from_json(data=document, model=StudentPersonal, on_unknown=skipped.append)

        assert caught.value.path == path
        assert skipped == [path]
        assert MARKER not in repr(caught.value)

    @pytest.mark.parametrize(
        argnames="document",
        argvalues=[
            '{"StudentPersonal": {"LocalId": 1}}',
            '{"StudentPersonal": {"LocalId": true}}',
            '{"StudentPersonal": {"LocalId": 1.5}}',
            '{"StudentPersonal": {"LocalId": ["Confidential"]}}',
            '{"StudentPersonal": {"ESLDateAssessed": "Confidential"}}',
            '{"StudentPersonal": {"LocalId": "1", "LocalId": "2"}}',
            '{"StudentPersonal": {"RefId": null}}',
            '{"StudentPersonal": {"PersonInfo": "Confidential"}}',
            '{"StudentPersonal": {"OtherIdList": []}}',
            '{"StudentPersonal": {"OtherIdList": {"OtherId": {"value": "Confidential"}}}}',
            '{"StudentPersonal": {"OtherIdList": {"OtherId": [null]}}}',
            '{"StudentPersonal": {"SIF_ExtendedElements": '
            '{"SIF_ExtendedElement": [{"value": "x"}]}}}',
            '{"StudentPersonal": {"LocalId": NaN}}',
            '{"StudentPersonal": {}, "Other": {}}',
            '{"StudentPersonals": {}}',
            '["Confidential"]',
            '{"StudentPersonal": Confidential',
            "[" * 100_000,
            b"\xff\xfe\xfa",
        ],
    )
    def test_unusable_documents_are_refused_without_quoting_them(
        self, document: str | bytes
    ) -> None:
        with pytest.raises(expected_exception=DecodeError) as caught:
            pysifau.from_json(data=document, model=StudentPersonal)

        assert MARKER not in repr(caught.value)
        assert caught.value.__context__ is None
