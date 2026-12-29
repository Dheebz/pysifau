"""Public description of models."""

from __future__ import annotations

import datetime as dt
import pickle
import re
import typing
from decimal import Decimal

import pytest

import pysifau
from pysifau import Code, FieldInfo, Privacy, SifModel, codes, models
from pysifau.models import (
    ElectronicId,
    PhoneNumber,
    SifMetadata,
    StudentDailyAttendance,
    StudentPersonal,
)


def _field(model: type[SifModel], name: str) -> FieldInfo:
    return next(info for info in pysifau.describe(model=model) if info.name == name)


def _types_in(annotation: object) -> set[object]:
    """List the types in an annotation, without None."""
    return set(typing.get_args(tp=annotation) or [annotation]) - {type(None)}


class Test_Describe:
    """The ``describe`` function."""

    def test_a_scalar_field_is_described_in_full(self) -> None:
        assert _field(model=StudentDailyAttendance, name="absence_value") == FieldInfo(
            name="absence_value",
            sif_name="AbsenceValue",
            type=Decimal,
            is_list=False,
            item_name=None,
            is_attribute=False,
            required=False,
            nillable=True,
            one_of=False,
            items_required=False,
            codes=None,
            open_codes=False,
            pattern=None,
            max_length=None,
            minimum=0,
            maximum=1,
            privacy=Privacy.LOW,
            description='Must be provided if the DayValue is "Partial" or "Other". The amount of '
            "absence represented by AttendanceCode, up to three decimal places.",
        )

    def test_a_nested_list_gives_the_type_of_its_items(self) -> None:
        info: FieldInfo = _field(model=StudentPersonal, name="electronic_id_list")

        assert (info.type, info.is_list) == (ElectronicId, True)

    def test_codes_are_described_by_their_code_set(self) -> None:
        info: FieldInfo = _field(model=StudentPersonal, name="esl")

        assert info.type is str
        assert info.codes is codes.YesOrNoCategory
        assert issubclass(codes.YesOrNoCategory, Code)

    def test_limits_include_those_of_the_type(self) -> None:
        info: FieldInfo = _field(model=PhoneNumber, name="preference")

        assert (info.minimum, info.maximum) == (0, 2**32 - 1)

    def test_fields_without_limits_have_none(self) -> None:
        for model, name in (
            (StudentPersonal, "esl_date_assessed"),
            (StudentPersonal, "most_recent"),
        ):
            info: FieldInfo = _field(model=model, name=name)
            assert (info.minimum, info.maximum) == (None, None)
        assert _field(model=StudentPersonal, name="esl_date_assessed").type is dt.date

    def test_formats_of_text_are_given_as_a_pattern(self) -> None:
        ref_id: str | None = _field(model=StudentPersonal, name="ref_id").pattern
        lapsed: str | None = _field(
            model=models.NAPEventStudentLink, name="lapsed_time_test"
        ).pattern

        assert ref_id
        assert re.fullmatch(pattern=ref_id, string="00000000-0000-4000-8000-000000000000")
        assert lapsed
        assert re.fullmatch(pattern=lapsed, string="PT50S")
        assert _field(model=StudentPersonal, name="local_id").pattern is None
        assert _field(model=StudentPersonal, name="esl_date_assessed").pattern is None

    def test_the_longest_valid_text_is_given(self) -> None:
        assert _field(model=models.AssociatedObject, name="sif_ref_object").max_length == 64
        assert _field(model=StudentPersonal, name="local_id").max_length is None

    def test_a_model_without_documentation_has_empty_descriptions(self) -> None:
        class Undocumented(StudentPersonal):
            pass

        assert {info.description for info in pysifau.describe(model=Undocumented)} == {""}

    def test_open_code_sets_are_marked(self) -> None:
        rated: set[bool] = {
            info.open_codes
            for name in models.__all__
            for info in pysifau.describe(model=getattr(models, name))
            if info.codes is not None
        }

        assert rated == {True, False}
        assert not _field(model=StudentPersonal, name="esl").open_codes

    @pytest.mark.parametrize(argnames="name", argvalues=models.__all__)
    def test_every_field_has_a_description(self, name: str) -> None:
        for info in pysifau.describe(model=getattr(models, name)):
            assert info.description
            assert "\n" not in info.description

    def test_privacy_ratings_are_published(self) -> None:
        assert _field(model=StudentPersonal, name="alert_messages").privacy is Privacy.EXTREME
        assert _field(model=SifMetadata, name="e_tag").privacy is Privacy.UNRATED

    def test_objects_have_a_rating_of_their_own(self) -> None:
        assert StudentDailyAttendance.sif_privacy is Privacy.EXTREME
        assert models.SchoolInfo.sif_privacy is Privacy.LOW

    def test_descriptions_survive_pickling_between_processes(self) -> None:
        described: tuple[FieldInfo, ...] = pysifau.describe(model=StudentPersonal)

        assert pickle.loads(pickle.dumps(described)) == described  # noqa: S301 - our own data

    @pytest.mark.parametrize(argnames="name", argvalues=models.__all__)
    def test_descriptions_agree_with_the_annotations_of_every_model(self, name: str) -> None:
        model: type[SifModel] = getattr(models, name)
        hints: dict[str, object] = typing.get_type_hints(obj=model)
        described: tuple[FieldInfo, ...] = pysifau.describe(model=model)

        for info in described:
            found: set[object] = _types_in(annotation=hints[info.name])
            if info.is_list:
                assert [typing.get_origin(tp=item) for item in found] == [list]
                found = _types_in(annotation=typing.get_args(tp=found.pop())[0])
            assert found == {info.type, info.codes} - {None}
        assert hints.keys() - {info.name for info in described} <= {
            "nil_fields",
            "sif_name",
            "sif_collection",
            "sif_privacy",
        }
