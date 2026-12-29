# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: student contact relationship."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar

from pysifau import codes
from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import (
    ContactFlags,
    LocalCode,
    Relationship,
    SifExtendedElement,
    SifMetadata,
    StudentContactFeePercentage,
)


@dataclass(slots=True, kw_only=True, repr=False)
class StudentContactRelationship(SifObject):
    """SIF ``StudentContactRelationship``.

    This object defines a relationship between a contact person and a student.

    Attributes:
        student_contact_relationship_ref_id: An ID (GUID) for this particular student-contact
            relationship. This GUID would be used to form a REST URL.
        student_personal_ref_id: GUID that identifies the student for the relationship.
        student_contact_personal_ref_id: GUID that identifies the contact person for the
            relationship.
        relationship: Defines the relationship of the contact to the student.
        parent_relationship_status: Confirms whether or not this contact defined in the
            relationship is to be tracked for MCEECDYA Data Implementation Manual Reporting.
        household_list: List of households.
        contact_flags: Contains Yes/No characteristics of the contact person's role. Provide a
            Yes value for all that apply. At least one of the child elements of ContactFlags
            must have a Yes value. Do not publish the StudentContactRelationship instance if one
            of the child elements does not have a Yes value.
        mainly_speaks_english_at_home: Is English the main language spoken at home?
        contact_sequence: Number indicating the order in which the person should be contacted.
        contact_sequence_source: Indicates the source who provided the contact sequence order.
        contact_method: Preferred correspondence method nominated by parent to send invoices,
            statements and so forth.
        fee_percentage: Percentage of school fees paid by the specified student contact for the
            specified student.
        school_info_ref_id: GUID that identifies a school associated with the relationship.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "StudentContactRelationship"
    sif_collection: ClassVar[str] = "StudentContactRelationships"
    sif_privacy: ClassVar[Privacy] = Privacy.HIGH
    student_contact_relationship_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="StudentContactRelationshipRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            kind=Kind.ATTRIBUTE,
            required=True,
            privacy=Privacy.MEDIUM,
        )
    )
    student_personal_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="StudentPersonalRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            required=True,
            privacy=Privacy.MEDIUM,
        )
    )
    student_contact_personal_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="StudentContactPersonalRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            required=True,
            privacy=Privacy.MEDIUM,
        )
    )
    relationship: Relationship | None = sif_field(
        spec=FieldSpec(
            wire="Relationship", model=Relationship, required=True, privacy=Privacy.MEDIUM
        )
    )
    parent_relationship_status: (
        codes.StudentContactRelationshipParentRelationshipStatus | str | None
    ) = sif_field(
        spec=FieldSpec(
            wire="ParentRelationshipStatus",
            scalar=Scalar.TOKEN,
            code=codes.StudentContactRelationshipParentRelationshipStatus,
            nillable=True,
            privacy=Privacy.MEDIUM,
        )
    )
    household_list: list[str] | None = sif_field(
        spec=FieldSpec(
            wire="HouseholdList",
            scalar=Scalar.NORMALIZED_STRING,
            item="Household",
            items_required=True,
            nillable=True,
            privacy=Privacy.MEDIUM,
        )
    )
    contact_flags: ContactFlags | None = sif_field(
        spec=FieldSpec(wire="ContactFlags", model=ContactFlags, nillable=True, privacy=Privacy.HIGH)
    )
    mainly_speaks_english_at_home: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="MainlySpeaksEnglishAtHome",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
            privacy=Privacy.MEDIUM,
        )
    )
    contact_sequence: int | None = sif_field(
        spec=FieldSpec(
            wire="ContactSequence", scalar=Scalar.UNSIGNED_INT, nillable=True, privacy=Privacy.LOW
        )
    )
    contact_sequence_source: codes.SourceCodeType | str | None = sif_field(
        spec=FieldSpec(
            wire="ContactSequenceSource",
            scalar=Scalar.TOKEN,
            code=codes.SourceCodeType,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    contact_method: codes.ContactMethod | str | None = sif_field(
        spec=FieldSpec(
            wire="ContactMethod",
            scalar=Scalar.TOKEN,
            code=codes.ContactMethod,
            nillable=True,
            privacy=Privacy.MEDIUM,
        )
    )
    fee_percentage: StudentContactFeePercentage | None = sif_field(
        spec=FieldSpec(
            wire="FeePercentage",
            model=StudentContactFeePercentage,
            nillable=True,
            privacy=Privacy.MEDIUM,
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
