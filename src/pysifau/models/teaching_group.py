# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: teaching group."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar

from pysifau import codes
from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import (
    LocalCode,
    SifExtendedElement,
    SifMetadata,
    TeachingGroupPeriod,
    TeachingGroupStudent,
    TeachingGroupTeacher,
)


@dataclass(slots=True, kw_only=True, repr=False)
class TeachingGroup(SifObject):
    """SIF ``TeachingGroup``.

    This object identifies a particular Teaching Group or class in a particular a time table.

    Attributes:
        ref_id: The GUID of the TeachingGroup
        school_year: School year for which the information is applicable, expressed as the
            four-digit year in which the school year ends (e.g., "2007").
        local_id: LocalId of the Teaching Group (previously ClassIndicator).
        short_name: Short free format label that describes the group.
        long_name: Longer description if required.
        group_type: Added to allow local implementations to filter on categories of Teaching
            Group. Where there is a need to filter particular groups based on their types for
            particular functions; group type provides the means of identifying the type of group
            such as roll class or subject class for instance and treat them accordingly.
        set: Set Number (UK)
        block: Block (UK)
        curriculum_level: Assessment Stage eg VELS Level
        school_info_ref_id: GUID of SchoolInfo object this teaching group belongs to.
        school_local_id: Local School Id.
        school_course_info_ref_id: GUID of SchoolCourseInfo object this teaching group is part
            of.
        school_course_local_id: Local Course Id.
        time_table_subject_ref_id: GUID of TimeTableSubject object this teaching group belongs
            to.
        time_table_subject_local_id: Local subject Id.
        key_learning_area: Key Learning Area - map to ACStrand in Union with Religious Studies
            and Other.
        semester: Semester, Term, or Quarter subject offered.
        student_list: List of Students in this Teaching Group
        teacher_list: A List of teachers associated with the group - may or may not include the
            teacher timetabled in the schedule.
        min_class_size: Minimum class size.
        max_class_size: Maximum class size
        teaching_group_period_list: A List of schedule information that can be published by an
            SIS which is a subset of information available in the TimeTableCell object.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "TeachingGroup"
    sif_collection: ClassVar[str] = "TeachingGroups"
    sif_privacy: ClassVar[Privacy] = Privacy.MEDIUM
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
    school_year: int | None = sif_field(
        spec=FieldSpec(wire="SchoolYear", scalar=Scalar.G_YEAR, required=True, privacy=Privacy.LOW)
    )
    local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="LocalId", scalar=Scalar.NORMALIZED_STRING, required=True, privacy=Privacy.LOW
        )
    )
    short_name: str | None = sif_field(
        spec=FieldSpec(
            wire="ShortName", scalar=Scalar.NORMALIZED_STRING, required=True, privacy=Privacy.LOW
        )
    )
    long_name: str | None = sif_field(
        spec=FieldSpec(
            wire="LongName", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    group_type: str | None = sif_field(
        spec=FieldSpec(
            wire="GroupType", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    set: str | None = sif_field(
        spec=FieldSpec(
            wire="Set", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    block: str | None = sif_field(
        spec=FieldSpec(
            wire="Block", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    curriculum_level: str | None = sif_field(
        spec=FieldSpec(
            wire="CurriculumLevel",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    school_info_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="SchoolInfoRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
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
    school_course_info_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="SchoolCourseInfoRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    school_course_local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="SchoolCourseLocalId",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    time_table_subject_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="TimeTableSubjectRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    time_table_subject_local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="TimeTableSubjectLocalId",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    key_learning_area: codes.ACStrand | str | None = sif_field(
        spec=FieldSpec(
            wire="KeyLearningArea",
            scalar=Scalar.TOKEN,
            code=codes.ACStrand,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    semester: int | None = sif_field(
        spec=FieldSpec(
            wire="Semester", scalar=Scalar.UNSIGNED_INT, nillable=True, privacy=Privacy.LOW
        )
    )
    student_list: list[TeachingGroupStudent] | None = sif_field(
        spec=FieldSpec(
            wire="StudentList",
            model=TeachingGroupStudent,
            item="TeachingGroupStudent",
            items_required=True,
            nillable=True,
            privacy=Privacy.MEDIUM,
        )
    )
    teacher_list: list[TeachingGroupTeacher] | None = sif_field(
        spec=FieldSpec(
            wire="TeacherList",
            model=TeachingGroupTeacher,
            item="TeachingGroupTeacher",
            items_required=True,
            nillable=True,
            privacy=Privacy.MEDIUM,
        )
    )
    min_class_size: int | None = sif_field(
        spec=FieldSpec(
            wire="MinClassSize", scalar=Scalar.INTEGER, nillable=True, privacy=Privacy.LOW
        )
    )
    max_class_size: int | None = sif_field(
        spec=FieldSpec(
            wire="MaxClassSize", scalar=Scalar.INTEGER, nillable=True, privacy=Privacy.LOW
        )
    )
    teaching_group_period_list: list[TeachingGroupPeriod] | None = sif_field(
        spec=FieldSpec(
            wire="TeachingGroupPeriodList",
            model=TeachingGroupPeriod,
            item="TeachingGroupPeriod",
            items_required=True,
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
            privacy=Privacy.MEDIUM,
        )
    )
    sif_metadata: SifMetadata | None = sif_field(
        spec=FieldSpec(
            wire="SIF_Metadata", model=SifMetadata, nillable=True, privacy=Privacy.MEDIUM
        )
    )
    sif_extended_elements: list[SifExtendedElement] | None = sif_field(
        spec=FieldSpec(
            wire="SIF_ExtendedElements",
            model=SifExtendedElement,
            item="SIF_ExtendedElement",
            nillable=True,
            privacy=Privacy.MEDIUM,
        )
    )
