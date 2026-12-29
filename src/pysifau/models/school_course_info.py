# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: school course info."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar

from pysifau import codes
from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import LocalCode, SifExtendedElement, SifMetadata, SubjectArea


@dataclass(slots=True, kw_only=True, repr=False)
class SchoolCourseInfo(SifObject):
    """SIF ``SchoolCourseInfo``.

    This object is for course information.

    Attributes:
        ref_id: The ID (GUID) that uniquely identifies the school course.
        school_info_ref_id: The ID (GUID) that identifies the school where the course is
            offered.
        school_local_id: The locally-assigned identifier for this school/campus.
        school_year: School year for which the information is applicable, expressed as the
            four-digit year in which the school year ends (e.g. 2007).
        term_info_ref_id: The ID (GUID) that uniquely identifies this TermInfo (reportable time
            period). Either SchoolYear or TermInfoRefId must be provided.
        course_code: School-defined local code for the course.
        state_course_code: State-defined standard course code used to report information about
            courses.
        district_course_code: The corresponding district course code.
        subject_area_list: Subject matter areas.
        course_title: Title of the course.
        description: Textual description of the course.
        instructional_level: An indication of the general nature and difficulty of instruction
            provided.
        course_credits: The number of credits awarded upon course completion.
        core_academic_course: Does the course meet the state definition of a core academic
            course?
        graduation_requirement: Does the state require that the course be completed for
            graduation?
        department: Department with jurisdiction over this course.
        course_content: Description of course content.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "SchoolCourseInfo"
    sif_collection: ClassVar[str] = "SchoolCourseInfos"
    sif_privacy: ClassVar[Privacy] = Privacy.LOW
    ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="RefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            kind=Kind.ATTRIBUTE,
            required=True,
            privacy=Privacy.LOW,
        )
    )
    school_info_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="SchoolInfoRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            required=True,
            privacy=Privacy.LOW,
        )
    )
    school_local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="SchoolLocalId",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    school_year: int | None = sif_field(
        spec=FieldSpec(wire="SchoolYear", scalar=Scalar.G_YEAR, nillable=True, privacy=Privacy.LOW)
    )
    term_info_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="TermInfoRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    course_code: str | None = sif_field(
        spec=FieldSpec(
            wire="CourseCode", scalar=Scalar.NORMALIZED_STRING, required=True, privacy=Privacy.LOW
        )
    )
    state_course_code: str | None = sif_field(
        spec=FieldSpec(
            wire="StateCourseCode",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    district_course_code: str | None = sif_field(
        spec=FieldSpec(
            wire="DistrictCourseCode",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    subject_area_list: list[SubjectArea] | None = sif_field(
        spec=FieldSpec(
            wire="SubjectAreaList",
            model=SubjectArea,
            item="SubjectArea",
            items_required=True,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    course_title: str | None = sif_field(
        spec=FieldSpec(
            wire="CourseTitle", scalar=Scalar.NORMALIZED_STRING, required=True, privacy=Privacy.LOW
        )
    )
    description: str | None = sif_field(
        spec=FieldSpec(
            wire="Description", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    instructional_level: str | None = sif_field(
        spec=FieldSpec(
            wire="InstructionalLevel",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    course_credits: str | None = sif_field(
        spec=FieldSpec(
            wire="CourseCredits",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    core_academic_course: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="CoreAcademicCourse",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    graduation_requirement: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="GraduationRequirement",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    department: str | None = sif_field(
        spec=FieldSpec(
            wire="Department", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    course_content: str | None = sif_field(
        spec=FieldSpec(
            wire="CourseContent",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    local_code_list: list[LocalCode] | None = sif_field(
        spec=FieldSpec(
            wire="LocalCodeList",
            model=LocalCode,
            item="LocalCode",
            items_required=True,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    sif_metadata: SifMetadata | None = sif_field(
        spec=FieldSpec(wire="SIF_Metadata", model=SifMetadata, nillable=True, privacy=Privacy.LOW)
    )
    sif_extended_elements: list[SifExtendedElement] | None = sif_field(
        spec=FieldSpec(
            wire="SIF_ExtendedElements",
            model=SifExtendedElement,
            item="SIF_ExtendedElement",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
