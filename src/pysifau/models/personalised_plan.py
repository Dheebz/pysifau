# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: personalised plan."""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
from typing import ClassVar

from pysifau import codes
from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import LocalCode, SifExtendedElement, SifMetadata, WellbeingDocument


@dataclass(slots=True, kw_only=True, repr=False)
class PersonalisedPlan(SifObject):
    """SIF ``PersonalisedPlan``.

    A Personalised Plan will be created as the result of a Core Characteristic, Legal order,
    Pastoral Care info, ability or Student Behaviour. Will be a document, and the community feel
    that SIF would most usefully capture metadata around the document. Plans can be specific to
    a domain, but are still expected to aggregate information gathered about student in
    disparate locations. This is an extensive area and it SIF needs to provide that information
    which needs to be transferred between systems or agencies. Broad categories of Learning
    Plans that have been identified so far are; Medical Plan, Learning Plan, Attendance Plan and
    Behavioural Plan.

    Attributes:
        ref_id: The ID (GUID) assigned to uniquely identify this PersonalisedPlan.
        local_id: The Local Id of this PersonalisedPlan.
        student_personal_ref_id: The ID (GUID) of the student to whom this PersonalisedPlan
            belongs.
        school_info_ref_id: The ID (GUID) of the school for which this PersonalisedPlan is being
            reported.
        personalised_plan_category: Category of PersonalisedPlan.
        personalised_plan_start_date: The date the PersonalisedPlan period commenced.
        personalised_plan_end_date: The date the PersonalisedPlan is due to finish.
        personalised_plan_review_date: The date the PersonalisedPlan is due to be reviewed.
        personalised_plan_notes: Text relating to the particular PersonalisedPlan.
        document_list: Describes the Location of any associated documents kept in relation to
            this Response.
        associated_attachment: Link to any attachment.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "PersonalisedPlan"
    sif_collection: ClassVar[str] = "PersonalisedPlans"
    sif_privacy: ClassVar[Privacy] = Privacy.HIGH
    ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="RefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            kind=Kind.ATTRIBUTE,
            required=True,
            privacy=Privacy.HIGH,
        )
    )
    local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="LocalId", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    student_personal_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="StudentPersonalRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            required=True,
            privacy=Privacy.HIGH,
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
    personalised_plan_category: codes.PersonalisedPlan | str | None = sif_field(
        spec=FieldSpec(
            wire="PersonalisedPlanCategory",
            scalar=Scalar.TOKEN,
            code=codes.PersonalisedPlan,
            required=True,
            privacy=Privacy.HIGH,
        )
    )
    personalised_plan_start_date: dt.date | None = sif_field(
        spec=FieldSpec(
            wire="PersonalisedPlanStartDate", scalar=Scalar.DATE, required=True, privacy=Privacy.LOW
        )
    )
    personalised_plan_end_date: dt.date | None = sif_field(
        spec=FieldSpec(
            wire="PersonalisedPlanEndDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.LOW
        )
    )
    personalised_plan_review_date: dt.date | None = sif_field(
        spec=FieldSpec(
            wire="PersonalisedPlanReviewDate",
            scalar=Scalar.DATE,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    personalised_plan_notes: str | None = sif_field(
        spec=FieldSpec(
            wire="PersonalisedPlanNotes", scalar=Scalar.STRING, nillable=True, privacy=Privacy.HIGH
        )
    )
    document_list: list[WellbeingDocument] | None = sif_field(
        spec=FieldSpec(
            wire="DocumentList",
            model=WellbeingDocument,
            item="Document",
            items_required=True,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    associated_attachment: str | None = sif_field(
        spec=FieldSpec(
            wire="AssociatedAttachment", scalar=Scalar.TOKEN, nillable=True, privacy=Privacy.HIGH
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
