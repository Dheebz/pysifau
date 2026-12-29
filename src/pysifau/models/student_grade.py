# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: student grade."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar

from pysifau import codes
from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import (
    ACStrandSubjectArea,
    AssignmentScore,
    Grade,
    LearningStandard,
    LocalCode,
    Marker,
    SifExtendedElement,
    SifMetadata,
    YearLevel,
)


@dataclass(slots=True, kw_only=True, repr=False)
class StudentGrade(SifObject):
    """SIF ``StudentGrade``.

    StudentGrade is a grade in isolation, not necessarily linked to an assessment, teaching
    group, class, or curriculum.

    Attributes:
        ref_id: The Id (GUID) that uniquely identifies this object.
        student_personal_ref_id: The Id (GUID) that uniquely identifies the StudentPersonal
            object that this item refers to.
        homegroup: Homegroup that the student belongs to.
        year_level: Year level of student.
        teaching_group_short_name: Short free format label that describes the teaching group.
        teaching_group_ref_id: The Id (GUID) that uniquely identifies the Teaching Group in
            which this Grade was assigned.
        staff_personal_ref_id: The main staff member who graded the student, and was responsible
            for any associated teacher judgement.
        markers: Any other staff members who were involved in the grading or the student or who
            were responsible for any associated teacher judgement/s.
        school_info_ref_id: The Id (GUID) that uniquely identifies the School that these values
            apply to.
        term_info_ref_id: Period over which grade is calculated. StudentGrade is intended to
            range over work done through a marking period; it is not intended for one-off pieces
            of formative assessment.
        description: The scope of the StudentGrade; e.g. subject matter. Should be used if no
            TeachingGroup is associated with the grade.
        learning_area: Learning area against which the grade was given.
        learning_standard_list: We will now allow this in 3.4.3 to be either a GUID to
            LearningStandardItem, or a URL to the National Curriculum. This can be a content
            description or a strand.
        grading_score_list: Assignments that the student went through to achieve this summative
            assessment.
        grade: Overall grade that the student has received.
        teacher_judgement: The teacher judgement of the student's performance as captured in
            this object.
        term_span: The term span that this grade was assigned for.
        school_year: The academic school year for which the grade was assigned.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "StudentGrade"
    sif_collection: ClassVar[str] = "StudentGrades"
    sif_privacy: ClassVar[Privacy] = Privacy.UNRATED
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
    student_personal_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="StudentPersonalRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            required=True,
            privacy=Privacy.LOW,
        )
    )
    homegroup: str | None = sif_field(
        spec=FieldSpec(
            wire="Homegroup", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    year_level: YearLevel | None = sif_field(
        spec=FieldSpec(wire="YearLevel", model=YearLevel, nillable=True, privacy=Privacy.LOW)
    )
    teaching_group_short_name: str | None = sif_field(
        spec=FieldSpec(
            wire="TeachingGroupShortName",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    teaching_group_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="TeachingGroupRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    staff_personal_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="StaffPersonalRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    markers: list[Marker] | None = sif_field(
        spec=FieldSpec(
            wire="Markers", model=Marker, item="Marker", nillable=True, privacy=Privacy.LOW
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
    term_info_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="TermInfoRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    description: str | None = sif_field(
        spec=FieldSpec(
            wire="Description", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    learning_area: ACStrandSubjectArea | None = sif_field(
        spec=FieldSpec(
            wire="LearningArea", model=ACStrandSubjectArea, nillable=True, privacy=Privacy.LOW
        )
    )
    learning_standard_list: list[LearningStandard] | None = sif_field(
        spec=FieldSpec(
            wire="LearningStandardList",
            model=LearningStandard,
            item="LearningStandard",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    grading_score_list: list[AssignmentScore] | None = sif_field(
        spec=FieldSpec(
            wire="GradingScoreList",
            model=AssignmentScore,
            item="GradingAssignmentScore",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    grade: Grade | None = sif_field(
        spec=FieldSpec(wire="Grade", model=Grade, nillable=True, privacy=Privacy.LOW)
    )
    teacher_judgement: str | None = sif_field(
        spec=FieldSpec(
            wire="TeacherJudgement", scalar=Scalar.STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    term_span: codes.SessionType | str | None = sif_field(
        spec=FieldSpec(
            wire="TermSpan",
            scalar=Scalar.TOKEN,
            code=codes.SessionType,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    school_year: int | None = sif_field(
        spec=FieldSpec(wire="SchoolYear", scalar=Scalar.G_YEAR, nillable=True, privacy=Privacy.LOW)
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
