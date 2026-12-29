"""Naming rules of the generator."""

from __future__ import annotations

import pytest

from tools.generate import naming
from tools.generate.errors import GenerationError


class Test_Naming:
    """Python names for schema names."""

    @pytest.mark.parametrize(
        argnames=("wire", "name"),
        argvalues=[
            ("RefId", "ref_id"),
            ("ESLDateAssessed", "esl_date_assessed"),
            ("FirstAUSchoolEnrollment", "first_au_school_enrollment"),
            ("SIF_Metadata", "sif_metadata"),
            ("Class", "class_"),
        ],
    )
    def test_field_name(self, wire: str, name: str) -> None:
        assert naming.field_name(wire=wire) == name

    def test_field_names_that_would_hide_something_are_refused(self) -> None:
        with pytest.raises(expected_exception=GenerationError):
            naming.field_name(wire="Codes")

    @pytest.mark.parametrize(
        argnames=("code", "name"),
        argvalues=[
            ("Y", "Y"),
            ("0123A", "C_0123A"),
            ("K-2", "C_K_2"),
            ("title", "C_title"),
            ("None", "C_None"),
        ],
    )
    def test_member_name(self, code: str, name: str) -> None:
        assert naming.member_name(code=code) == name

    def test_class_names(self) -> None:
        assert naming.class_name(type_name="SIF_ExtendedElementType") == "SifExtendedElement"
        assert naming.code_class_name(type_name="AUCodeSetsSexCodeType") == "SexCode"
        assert naming.module_name(file_stem="CommonTypes") == "common"
        assert naming.module_name(file_stem="StudentPersonal") == "student_personal"
