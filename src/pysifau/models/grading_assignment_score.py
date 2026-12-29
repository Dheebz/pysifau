# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: grading assignment score."""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
from decimal import Decimal
from typing import ClassVar

from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import LocalCode, NAPSubscore, SifExtendedElement, SifMetadata


@dataclass(slots=True, kw_only=True, repr=False)
class GradingAssignmentScore(SifObject):
    """SIF ``GradingAssignmentScore``.

    This object provides score information about a particular assignment.

    Attributes:
        ref_id: A GUID that identifies an instance of this object.
        student_personal_ref_id: The GUID for the student whose score this is.
        student_personal_local_id: The Local Id for the student whose score this is.
        teaching_group_ref_id: The GUID for the TeachingGroup object in which this assignment
            has been set.
        school_info_ref_id: The Id (GUID) that uniquely identifies the School in which this
            assignment has been set.
        grading_assignment_ref_id: The grading assignment for which this is a score.
        staff_personal_ref_id: The staff member who marked the assignment, and was responsible
            for any associated teacher judgement.
        date_graded: Date the assignment was graded.
        expected_score: If true, this is the expected or calculated score for the assignment. If
            false, this is the score the student received through attempting the assignment. The
            expected score can be used to substitute for the received score, where the received
            score is unavailable; e.g. the student has not done the assessment, but will receive
            a default mark rather than be penalised with a zero grade.
        score_points: The score represented as points. Conditionally required that one or more
            of ScorePoints, ScorePercent or ScoreLetter must be filled in. For online
            assignments, ScorePoints should be used to the exclusion of other scores.
        score_percent: The score represented as a percent. Conditionally required that one or
            more of ScorePoints, ScorePercent or ScoreLetter must be filled in.
        score_letter: The score represented as a letter grade. Conditionally required that one
            or more of ScorePoints, ScorePercent or ScoreLetter must be filled in.
        score_description: Text description of the score.
        subscore_list: Subscores contributing to the total mark.
        teacher_judgement: Teacher judgement associated with the score.
        mark_info_ref_id: Interpretation of Grade.
        assignment_score_iteration: If this is a draft submission, or re-submission, iteration
            of the attempt.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "GradingAssignmentScore"
    sif_collection: ClassVar[str] = "GradingAssignmentScores"
    sif_privacy: ClassVar[Privacy] = Privacy.HIGH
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
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    student_personal_local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="StudentPersonalLocalId",
            scalar=Scalar.NORMALIZED_STRING,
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
    school_info_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="SchoolInfoRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    grading_assignment_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="GradingAssignmentRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            required=True,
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
    date_graded: dt.date | None = sif_field(
        spec=FieldSpec(wire="DateGraded", scalar=Scalar.DATE, nillable=True, privacy=Privacy.LOW)
    )
    expected_score: bool | None = sif_field(
        spec=FieldSpec(
            wire="ExpectedScore", scalar=Scalar.BOOLEAN, nillable=True, privacy=Privacy.LOW
        )
    )
    score_points: int | None = sif_field(
        spec=FieldSpec(
            wire="ScorePoints", scalar=Scalar.UNSIGNED_INT, nillable=True, privacy=Privacy.MEDIUM
        )
    )
    score_percent: Decimal | None = sif_field(
        spec=FieldSpec(
            wire="ScorePercent", scalar=Scalar.DECIMAL, nillable=True, privacy=Privacy.MEDIUM
        )
    )
    score_letter: str | None = sif_field(
        spec=FieldSpec(
            wire="ScoreLetter", scalar=Scalar.TOKEN, nillable=True, privacy=Privacy.MEDIUM
        )
    )
    score_description: str | None = sif_field(
        spec=FieldSpec(
            wire="ScoreDescription",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.MEDIUM,
        )
    )
    subscore_list: list[NAPSubscore] | None = sif_field(
        spec=FieldSpec(
            wire="SubscoreList",
            model=NAPSubscore,
            item="Subscore",
            nillable=True,
            privacy=Privacy.MEDIUM,
        )
    )
    teacher_judgement: str | None = sif_field(
        spec=FieldSpec(
            wire="TeacherJudgement", scalar=Scalar.STRING, nillable=True, privacy=Privacy.HIGH
        )
    )
    mark_info_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="MarkInfoRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    assignment_score_iteration: str | None = sif_field(
        spec=FieldSpec(
            wire="AssignmentScoreIteration", scalar=Scalar.TOKEN, nillable=True, privacy=Privacy.LOW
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
