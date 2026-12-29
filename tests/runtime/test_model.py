"""Behaviour of model objects themselves."""

from __future__ import annotations

import pickle
import typing

import pytest

import pysifau
from pysifau import codes, models
from pysifau.models import NameOfRecord, StudentPersonal
from tests.builders import GUID, complete, minimal_student


class Test_SifModel:
    """Model objects."""

    def test_repr_shows_only_the_class_and_ref_id(self) -> None:
        assert repr(minimal_student()) == f"StudentPersonal(ref_id='{GUID}')"
        assert repr(NameOfRecord(family_name="Invented")) == "NameOfRecord()"

    def test_objects_do_not_share_nil_fields(self) -> None:
        first: StudentPersonal = StudentPersonal()
        second: StudentPersonal = StudentPersonal()
        first.nil_fields.add("esl")

        assert second.nil_fields == set()

    def test_misspelt_fields_are_refused(self) -> None:
        student: StudentPersonal = StudentPersonal()

        with pytest.raises(expected_exception=AttributeError):
            student.locl_id = "S1"  # ty: ignore[missing-attribute]

    @pytest.mark.parametrize(argnames="name", argvalues=models.__all__)
    def test_annotations_of_every_model_can_be_resolved(self, name: str) -> None:
        assert typing.get_type_hints(obj=getattr(models, name))


class Test_Pickling:
    """Transfer of objects between processes."""

    @pytest.mark.parametrize(
        argnames="value",
        argvalues=[
            complete(model=StudentPersonal),
            pysifau.Issue(path="StudentPersonal/LocalId", rule=pysifau.Rule.REQUIRED),
            codes.SexCode.C_1,
        ],
        ids=["model", "issue", "code"],
    )
    def test_values_survive_pickling_between_processes(self, value: object) -> None:
        assert pickle.loads(pickle.dumps(obj=value)) == value  # noqa: S301 - our own data

    def test_errors_survive_pickling_between_processes(self) -> None:
        error: object = pickle.loads(pickle.dumps(obj=pysifau.DecodeError("A/B", "is wrong")))  # noqa: S301

        assert isinstance(error, pysifau.DecodeError)
        assert (error.path, error.reason, str(object=error)) == ("A/B", "is wrong", "A/B: is wrong")


class Test_SifError:
    """Error messages."""

    def test_error_without_a_path_shows_only_the_reason(self) -> None:
        assert str(object=pysifau.DecodeError("", "malformed JSON")) == "malformed JSON"


class Test_Code:
    """Code sets."""

    def test_codes_are_strings_with_a_label(self) -> None:
        assert codes.SexCode.C_1 == "1"
        assert codes.SexCode.C_1.label == "Male"
        assert codes.SexCode.lookup(value="nope") is None
