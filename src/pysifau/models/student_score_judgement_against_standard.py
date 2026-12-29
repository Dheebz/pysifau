# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: student score judgement against standard."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar

from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import (
    Grade,
    LearningStandard,
    LocalCode,
    SifExtendedElement,
    SifMetadata,
    YearLevel,
)


@dataclass(slots=True, kw_only=True, repr=False)
class StudentScoreJudgementAgainstStandard(SifObject):
    """SIF ``StudentScoreJudgementAgainstStandard``.

    This object serves to represent a student's score (score in the form of a teacher judgement
    against written achievement standards), which has been recorded against a curriculum node
    (the curriculum node belongs to a curriculum structure), which was taught as part of a
    school-defined class, during a specific reporting period.

    Attributes:
        ref_id: The GUID that uniquely identifies an instance of the object.
        school_year: The calendar year, where formal judgements are made.
        term_info_ref_id: The TermInfo Object, if one is published, in which the judgements are
            made. Either a TermInfoRefId or a LocalTermCode must be provided.
        local_term_code: Refers to a local time period, the reporting period, (e.g. mid or end)
            within the calendar year, where formal judgements are made. Either a TermInfoRefId
            or a LocalTermCode must be provided.
        student_personal_ref_id: The link to the student associated with this score. Either the
            StudentPersonalRefId or the StudentStateProvinceId, (in Vic = VSN), or
            StudentLocalId MUST BE provided.
        student_state_province_id: The state-assigned identifier for this student. Either the
            StudentPersonalRefId or the StudentStateProvinceId, (in Vic = VSN), or
            StudentLocalId MUST BE provided.
        student_local_id: The Local identifier for this student. Either the StudentPersonalRefId
            or the StudentStateProvinceId, (in Vic = VSN), or StudentLocalId MUST BE provided.
        year_level: The year level of the student in context of the judgement (i.e. year level
            relative to the SchoolYear and LocalTermCode).
        teaching_group_ref_id: The registration associated with this score. Either
            TeachingGroupRefId or ClassLocalId MUST BE provided.
        class_local_id: LocalId that identifies the class code of the class associated with the
            school-defined subject. Either TeachingGroupRefId or ClassLocalId MUST BE provided.
        staff_personal_ref_id: The Id (GUID) of the StaffPersonal record for the teacher who is
            primarily associated with the score. Either StaffPersonalRefId or StaffLocalId MUST
            BE provided.
        staff_local_id: LocalId of the StaffPersonal record for the teacher who is primarily
            associated with the score. Either StaffPersonalRefId or StaffLocalId MUST BE
            provided.
        learning_standard_list: Either a GUID to LearningStandardItem, LocalId or a URL to
            Curriculum . This can be a content description or a strand. Either a
            LearningStandardList or CurriculumCode AND CurriculumNodeCode Must be provided.
        curriculum_code: The curriculum code, associated with the Teacher Judgement. Either a
            LearningStandardList or CurriculumCode AND CurriculumNodeCode Must be provided.
        curriculum_node_code: The curriculum node code, associated with the Teacher Judgement.
            Each curriculum consists of a nested structure of nodes. Either a
            LearningStandardList or CurriculumCode AND CurriculumNodeCode Must be provided.
        score: The score reflecting the teacher judgement against standards. Boundaries
            determined by the system.
        grade: Overall grade that the student has received.
        teacher_judgement: The teacher judgement of the student's performance as captured in
            this object.
        special_circumstance_local_code: Any Special Circumstance, (or none), that needs to be
            taken into consideration.
        managed_pathway_local_code: Any Managed Pathway that needs to be recorded.
        school_info_ref_id: The RefId of the SchoolInfo Object. It can be used as the link to
            the school object associated with this score. Either the SchoolInfoRefId OR
            (SchoolLocalId AND SchoolCommonwealthId, (AGEID)), MUST BE provided.
        school_local_id: The link to the school associated with this score. Either the
            SchoolInfoRefId OR (SchoolLocalId AND SchoolCommonwealthId, (AGEID)), MUST BE
            provided.
        school_commonwealth_id: The Australian Government Education ID that can be used as a
            link to the school associated with this score. Either the SchoolInfoRefId OR
            (SchoolLocalId AND SchoolCommonwealthId, (AGEID)), MUST BE provided.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "StudentScoreJudgementAgainstStandard"
    sif_collection: ClassVar[str] = "StudentScoreJudgementAgainstStandards"
    sif_privacy: ClassVar[Privacy] = Privacy.HIGH
    ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="RefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            kind=Kind.ATTRIBUTE,
            required=True,
            privacy=Privacy.MEDIUM,
        )
    )
    school_year: int | None = sif_field(
        spec=FieldSpec(
            wire="SchoolYear", scalar=Scalar.G_YEAR, required=True, privacy=Privacy.MEDIUM
        )
    )
    term_info_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="TermInfoRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.MEDIUM,
        )
    )
    local_term_code: str | None = sif_field(
        spec=FieldSpec(
            wire="LocalTermCode",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.MEDIUM,
        )
    )
    student_personal_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="StudentPersonalRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    student_state_province_id: str | None = sif_field(
        spec=FieldSpec(
            wire="StudentStateProvinceId",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    student_local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="StudentLocalId",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    year_level: YearLevel | None = sif_field(
        spec=FieldSpec(wire="YearLevel", model=YearLevel, required=True, privacy=Privacy.MEDIUM)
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
    class_local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="ClassLocalId", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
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
    staff_local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="StaffLocalId", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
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
    curriculum_code: str | None = sif_field(
        spec=FieldSpec(
            wire="CurriculumCode",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    curriculum_node_code: str | None = sif_field(
        spec=FieldSpec(
            wire="CurriculumNodeCode",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    score: str | None = sif_field(
        spec=FieldSpec(
            wire="Score", scalar=Scalar.NORMALIZED_STRING, required=True, privacy=Privacy.LOW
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
    special_circumstance_local_code: str | None = sif_field(
        spec=FieldSpec(
            wire="SpecialCircumstanceLocalCode",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    managed_pathway_local_code: str | None = sif_field(
        spec=FieldSpec(
            wire="ManagedPathwayLocalCode",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.HIGH,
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
    school_commonwealth_id: str | None = sif_field(
        spec=FieldSpec(
            wire="SchoolCommonwealthId",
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
            privacy=Privacy.HIGH,
        )
    )
    sif_metadata: SifMetadata | None = sif_field(
        spec=FieldSpec(wire="SIF_Metadata", model=SifMetadata, nillable=True, privacy=Privacy.HIGH)
    )
    sif_extended_elements: list[SifExtendedElement] | None = sif_field(
        spec=FieldSpec(
            wire="SIF_ExtendedElements",
            model=SifExtendedElement,
            item="SIF_ExtendedElement",
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
