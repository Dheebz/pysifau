# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: section info."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar

from pysifau import codes
from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import (
    LanguageOfInstruction,
    LocalCode,
    LocationOfInstruction,
    MediumOfInstruction,
    SchoolCourseInfoOverride,
    SifExtendedElement,
    SifMetadata,
)


@dataclass(slots=True, kw_only=True, repr=False)
class SectionInfo(SifObject):
    """SIF ``SectionInfo``.

    This object provides information about the section, the specific time period a session of
    the course meets. Australian Implementations have been using TeachingGroup as a
    representation of a class;

    Attributes:
        ref_id: The Id (GUID) that uniquely identifies this section entity.
        school_course_info_ref_id: The Id (GUID) that identifies the course being taught in this
            section.
        local_id: The locally-assigned identifier for this course section.
        description: Description of the course section.
        school_year: School year for which the information is applicable, expressed as the
            four-digit year in which the school year ends (e.g. 2013 for the 2013 school year).
            Either SchoolYear or TermInfoRefId must be provided.
        term_info_ref_id: The Id (GUID) of the term to which this schedule information relates.
            Either TermInfoRefId or SchoolYear must be provided.
        medium_of_instruction: Medium through which the student receives instructional
            communication from the teacher.
        language_of_instruction: Language in which the section is taught.
        location_of_instruction: Description of the location in which the section is taught.
        summer_school: Is this a summer school assignment?
        school_course_info_override: Optional overrides of the course information for this
            section.
        course_section_code: A section code that is linked to a course. This should be a unique
            identifier within the school year and course (i.e. the class instance number for a
            course). For example, Algebra I: Section 23 is different from English II: Section
            23.
        section_code: A unique identifier of the section for the school year and across courses
            (i.e. unique across all courses). For example, Algebra I sections range from 00122
            to 00140 and English II courses range from 00141 to 00152.
        count_for_attendance: Indicates if attendance in this section is collected and used in
            attendance calculations.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "SectionInfo"
    sif_collection: ClassVar[str] = "SectionInfos"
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
    school_course_info_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="SchoolCourseInfoRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            required=True,
            privacy=Privacy.LOW,
        )
    )
    local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="LocalId", scalar=Scalar.NORMALIZED_STRING, required=True, privacy=Privacy.LOW
        )
    )
    description: str | None = sif_field(
        spec=FieldSpec(
            wire="Description", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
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
    medium_of_instruction: MediumOfInstruction | None = sif_field(
        spec=FieldSpec(
            wire="MediumOfInstruction",
            model=MediumOfInstruction,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    language_of_instruction: LanguageOfInstruction | None = sif_field(
        spec=FieldSpec(
            wire="LanguageOfInstruction",
            model=LanguageOfInstruction,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    location_of_instruction: LocationOfInstruction | None = sif_field(
        spec=FieldSpec(
            wire="LocationOfInstruction",
            model=LocationOfInstruction,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    summer_school: codes.SectionInfoSummerSchool | str | None = sif_field(
        spec=FieldSpec(
            wire="SummerSchool",
            scalar=Scalar.TOKEN,
            code=codes.SectionInfoSummerSchool,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    school_course_info_override: SchoolCourseInfoOverride | None = sif_field(
        spec=FieldSpec(
            wire="SchoolCourseInfoOverride",
            model=SchoolCourseInfoOverride,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    course_section_code: str | None = sif_field(
        spec=FieldSpec(
            wire="CourseSectionCode",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    section_code: str | None = sif_field(
        spec=FieldSpec(
            wire="SectionCode", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    count_for_attendance: codes.SectionInfoCountForAttendance | str | None = sif_field(
        spec=FieldSpec(
            wire="CountForAttendance",
            scalar=Scalar.TOKEN,
            code=codes.SectionInfoCountForAttendance,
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
