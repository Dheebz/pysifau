# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: learning standard item."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar

from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import (
    ACStrandSubjectArea,
    LocalCode,
    RelatedLearningStandardItemRefId,
    Resources,
    SifExtendedElement,
    SifMetadata,
    StandardHierarchyLevel,
    StandardIdentifier,
    StandardsSettingBody,
    YearLevel,
)


@dataclass(slots=True, kw_only=True, repr=False)
class LearningStandardItem(SifObject):
    """SIF ``LearningStandardItem``.

    This object contains information related to curriculum standards statements "standards" or
    "benchmarks" or the like within the document. Each LearningStandardItem reflects an
    individual standard statement and may occur at several levels within a hierarchially
    structured document.

    Attributes:
        ref_id: GUID assigned to each statement at each level within the document hierarchy
        resources: Container for related resources.
        standard_setting_body: The name of the state or organization that authored and manages
            updates to the curriculum document (i.e., ACARA, NSW DET).
        standard_hierarchy_level: Description of hierarchical level within standards tree.
        predecessor_items: GUID assigned to the LearningStandardItem directly above it in the
            hierarchy tree. This is a repeatable element because a single granular item may
            relate to multiple parent levels of the hierarchy.
        statement_codes: An alphanumeric Id code as defined by the organization to identify the
            statement.
        statements: The text of the "outcome", "standard", or other element within the
            structured curriculum document.
        year_levels: A list of academic level or years.
        ac_strand_subject_area: Subject matter of a student's study as codified under the
            Australian Curriculum.
        standard_identifier: This element describes the unique identifier for each
            LearningStandard.
        learning_standard_document_ref_id: The RefId of the item's parent
            LearningStandardDocument.
        related_learning_standard_items: Container for external relationships.
        level4: This is the second to most granular level of the learning or performance
            standard associated with the grade level.
        level5: This is the most granular level of the learning or performance standard
            associated with the grade level.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "LearningStandardItem"
    sif_collection: ClassVar[str] = "LearningStandardItems"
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
    resources: list[Resources] | None = sif_field(
        spec=FieldSpec(
            wire="Resources",
            model=Resources,
            item="LearningResourceRefId",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    standard_setting_body: StandardsSettingBody | None = sif_field(
        spec=FieldSpec(
            wire="StandardSettingBody",
            model=StandardsSettingBody,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    standard_hierarchy_level: StandardHierarchyLevel | None = sif_field(
        spec=FieldSpec(
            wire="StandardHierarchyLevel",
            model=StandardHierarchyLevel,
            required=True,
            privacy=Privacy.LOW,
        )
    )
    predecessor_items: list[str] | None = sif_field(
        spec=FieldSpec(
            wire="PredecessorItems",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            item="LearningStandardItemRefId",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    statement_codes: list[str] | None = sif_field(
        spec=FieldSpec(
            wire="StatementCodes",
            scalar=Scalar.TOKEN,
            item="StatementCode",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    statements: list[str] | None = sif_field(
        spec=FieldSpec(
            wire="Statements",
            scalar=Scalar.STRING,
            item="Statement",
            items_required=True,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    year_levels: list[YearLevel] | None = sif_field(
        spec=FieldSpec(
            wire="YearLevels",
            model=YearLevel,
            item="YearLevel",
            items_required=True,
            required=True,
            privacy=Privacy.LOW,
        )
    )
    ac_strand_subject_area: ACStrandSubjectArea | None = sif_field(
        spec=FieldSpec(
            wire="ACStrandSubjectArea",
            model=ACStrandSubjectArea,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    standard_identifier: StandardIdentifier | None = sif_field(
        spec=FieldSpec(
            wire="StandardIdentifier", model=StandardIdentifier, nillable=True, privacy=Privacy.LOW
        )
    )
    learning_standard_document_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="LearningStandardDocumentRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            required=True,
            privacy=Privacy.LOW,
        )
    )
    related_learning_standard_items: list[RelatedLearningStandardItemRefId] | None = sif_field(
        spec=FieldSpec(
            wire="RelatedLearningStandardItems",
            model=RelatedLearningStandardItemRefId,
            item="LearningStandardItemRefId",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    level4: str | None = sif_field(
        spec=FieldSpec(
            wire="Level4", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    level5: str | None = sif_field(
        spec=FieldSpec(
            wire="Level5", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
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
