# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: activity."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from typing import ClassVar

from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import (
    ActivityEvaluation,
    ActivityTime,
    LocalCode,
    SifExtendedElement,
    SifMetadata,
    SoftwareRequirement,
    SourceObject,
    SubjectArea,
    TechnicalRequirements,
)


@dataclass(slots=True, kw_only=True, repr=False)
class Activity(SifObject):
    """SIF ``Activity``.

    The work assigned to students, an educational event planned by a teacher to deliver a
    particular educational concept or skill.

    Attributes:
        ref_id: SIF ``RefId``.
        title: Descriptive name of the activity.
        preamble: Description and context for the activity.
        technical_requirements: List of Operating system, network, and other technical
            requirements for the activity, if applicable.
        software_requirement_list: Contains information about required software.
        essential_materials: Essential materials required to engage in this activity.
        learning_objectives: Educational objectives of the activity.
        learning_standards: Associated LearningStandardItemobjects.
        subject_area: SIF ``SubjectArea``.
        prerequisites: Skills or competencies the student must have to engage in activity.
        students: Links to any students or group or category of students that this activity is
            for.
        source_objects: Source objects assigned to students.
        points: Number of possible points for an activity.
        activity_time: Time structures for the activity.
        assessment_ref_id: Link to the SIF Assessment object containing the evaluation
            information for this activity.
        max_attempts_allowed: How many tries allowed.
        activity_weight: The percentage weight of the activity during the particular course or
            term.
        evaluation: Field for non-numeric types of grading and evaluation such as "narrative."
        learning_resources: Learning resources that support this activity.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "Activity"
    sif_collection: ClassVar[str] = "Activitys"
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
    title: str | None = sif_field(
        spec=FieldSpec(
            wire="Title", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    preamble: str | None = sif_field(
        spec=FieldSpec(wire="Preamble", scalar=Scalar.STRING, nillable=True, privacy=Privacy.LOW)
    )
    technical_requirements: TechnicalRequirements | None = sif_field(
        spec=FieldSpec(
            wire="TechnicalRequirements",
            model=TechnicalRequirements,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    software_requirement_list: list[SoftwareRequirement] | None = sif_field(
        spec=FieldSpec(
            wire="SoftwareRequirementList",
            model=SoftwareRequirement,
            item="SoftwareRequirement",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    essential_materials: list[str] | None = sif_field(
        spec=FieldSpec(
            wire="EssentialMaterials",
            scalar=Scalar.STRING,
            item="EssentialMaterial",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    learning_objectives: list[str] | None = sif_field(
        spec=FieldSpec(
            wire="LearningObjectives",
            scalar=Scalar.STRING,
            item="LearningObjective",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    learning_standards: list[str] | None = sif_field(
        spec=FieldSpec(
            wire="LearningStandards",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            item="LearningStandardItemRefId",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    subject_area: SubjectArea | None = sif_field(
        spec=FieldSpec(wire="SubjectArea", model=SubjectArea, nillable=True, privacy=Privacy.LOW)
    )
    prerequisites: list[str] | None = sif_field(
        spec=FieldSpec(
            wire="Prerequisites",
            scalar=Scalar.STRING,
            item="Prerequisite",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    students: list[str] | None = sif_field(
        spec=FieldSpec(
            wire="Students",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            item="StudentPersonalRefId",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    source_objects: list[SourceObject] | None = sif_field(
        spec=FieldSpec(
            wire="SourceObjects",
            model=SourceObject,
            item="SourceObject",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    points: int | None = sif_field(
        spec=FieldSpec(
            wire="Points", scalar=Scalar.UNSIGNED_INT, nillable=True, privacy=Privacy.LOW
        )
    )
    activity_time: ActivityTime | None = sif_field(
        spec=FieldSpec(wire="ActivityTime", model=ActivityTime, required=True, privacy=Privacy.LOW)
    )
    assessment_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="AssessmentRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    max_attempts_allowed: int | None = sif_field(
        spec=FieldSpec(
            wire="MaxAttemptsAllowed",
            scalar=Scalar.UNSIGNED_INT,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    activity_weight: Decimal | None = sif_field(
        spec=FieldSpec(
            wire="ActivityWeight", scalar=Scalar.DECIMAL, nillable=True, privacy=Privacy.LOW
        )
    )
    evaluation: ActivityEvaluation | None = sif_field(
        spec=FieldSpec(
            wire="Evaluation", model=ActivityEvaluation, nillable=True, privacy=Privacy.LOW
        )
    )
    learning_resources: list[str] | None = sif_field(
        spec=FieldSpec(
            wire="LearningResources",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            item="LearningResourceRefId",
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
