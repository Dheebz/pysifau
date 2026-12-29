# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: grading assignment."""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
from decimal import Decimal
from typing import ClassVar

from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import (
    GenericRubric,
    LearningStandard,
    LocalCode,
    SifExtendedElement,
    SifMetadata,
)


@dataclass(slots=True, kw_only=True, repr=False)
class GradingAssignment(SifObject):
    """SIF ``GradingAssignment``.

    This object provides information about a particular assignment, allows applications to
    synchronize each other's assignment tables, gathers the definition for a
    GradingAssignmentScore object, etc.

    Attributes:
        ref_id: A GUID that identifies an instance of this object.
        teaching_group_ref_id: The GUID for the TeachingGroup object in which this assignment
            has been set.
        student_personal_ref_id_list: The GUIDs for individuals that this assignment has been
            set for.
        school_info_ref_id: The Id (GUID) that uniquely identifies the School in which this
            assignment has been set.
        grading_category: A particular grading category for the assignment, used to provide
            grouping and type information.
        description: The text-based description of the assignment.
        points_possible: The points possible on the assignment.
        create_date: Creation date of the assignment.
        due_date: Date the assignment is due.
        weight: The weight of the assignment.
        max_attempts_allowed: How many attempts the student is allowed on the assignment
            (applicable particularly to online activities).
        detailed_description_url: The location of the document that describes the assignment. If
            Type is PDF, this element will contain the Base64 encoding of the entire document.
            Preferred against DetailedDescriptionBinary for online assessment.
        detailed_description_binary: The Base64 encoding of a document (e.g. PDF) describing the
            assignment.
        assessment_type: Type of assessment (e.g. diagnostic vs pedagogical).
        level_assessed: Level at which assessment is aimed; may be year level.
        assignment_purpose: Purpose for assignment.
        sub_assignment_list: Assignments which this assignment is composed of.
        rubric_scoring_guide: Rubric Scoring information.
        prerequisite_list: Prerequisite conditions to be met for assessment.
        learning_standard_list: SIF ``LearningStandardList``.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "GradingAssignment"
    sif_collection: ClassVar[str] = "GradingAssignments"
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
    teaching_group_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="TeachingGroupRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    student_personal_ref_id_list: list[str] | None = sif_field(
        spec=FieldSpec(
            wire="StudentPersonalRefIdList",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            item="StudentPersonalRefId",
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
    grading_category: str | None = sif_field(
        spec=FieldSpec(
            wire="GradingCategory",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    description: str | None = sif_field(
        spec=FieldSpec(
            wire="Description", scalar=Scalar.NORMALIZED_STRING, required=True, privacy=Privacy.LOW
        )
    )
    points_possible: int | None = sif_field(
        spec=FieldSpec(
            wire="PointsPossible", scalar=Scalar.UNSIGNED_INT, required=True, privacy=Privacy.LOW
        )
    )
    create_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="CreateDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.LOW)
    )
    due_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="DueDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.LOW)
    )
    weight: Decimal | None = sif_field(
        spec=FieldSpec(wire="Weight", scalar=Scalar.DECIMAL, nillable=True, privacy=Privacy.LOW)
    )
    max_attempts_allowed: int | None = sif_field(
        spec=FieldSpec(
            wire="MaxAttemptsAllowed", scalar=Scalar.INTEGER, nillable=True, privacy=Privacy.LOW
        )
    )
    detailed_description_url: str | None = sif_field(
        spec=FieldSpec(
            wire="DetailedDescriptionURL", scalar=Scalar.TOKEN, nillable=True, privacy=Privacy.LOW
        )
    )
    detailed_description_binary: bytes | None = sif_field(
        spec=FieldSpec(
            wire="DetailedDescriptionBinary",
            scalar=Scalar.BASE64,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    assessment_type: str | None = sif_field(
        spec=FieldSpec(
            wire="AssessmentType", scalar=Scalar.TOKEN, nillable=True, privacy=Privacy.LOW
        )
    )
    level_assessed: str | None = sif_field(
        spec=FieldSpec(
            wire="LevelAssessed", scalar=Scalar.TOKEN, nillable=True, privacy=Privacy.LOW
        )
    )
    assignment_purpose: str | None = sif_field(
        spec=FieldSpec(
            wire="AssignmentPurpose",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    sub_assignment_list: list[str] | None = sif_field(
        spec=FieldSpec(
            wire="SubAssignmentList",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            item="GradingAssignmentRefId",
            items_required=True,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    rubric_scoring_guide: GenericRubric | None = sif_field(
        spec=FieldSpec(
            wire="RubricScoringGuide", model=GenericRubric, nillable=True, privacy=Privacy.LOW
        )
    )
    prerequisite_list: list[str] | None = sif_field(
        spec=FieldSpec(
            wire="PrerequisiteList",
            scalar=Scalar.STRING,
            item="Prerequisite",
            nillable=True,
            privacy=Privacy.LOW,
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
