# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: wellbeing response."""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
from typing import ClassVar

from pysifau import codes
from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import (
    AwardContainer,
    DetentionContainer,
    LocalCode,
    OtherWellbeingResponseContainer,
    PersonInvolvement,
    PlanRequiredContainer,
    SifExtendedElement,
    SifMetadata,
    SuspensionContainer,
    WellbeingDocument,
)


@dataclass(slots=True, kw_only=True, repr=False)
class WellbeingResponse(SifObject):
    """SIF ``WellbeingResponse``.

    An outcome of a Student Wellbeing Event - or more often referred to in discussions as an
    'Incident' usually will have a WellbeingResponse, action or an outcome. Many events may have
    WellbeingResponses that need to be reported to other systems or agencies. This may be a
    Suspension, an Expulsion/Exclusion, or an experience which requires reward or recognition.
    WA has specific language around categories of suspension—e.g. they are legally constrained
    not to refer to expulsion of students.

    Attributes:
        ref_id: The ID (GUID) assigned to uniquely identify this WellbeingResponse.
        local_id: The Local Id of this WellbeingResponse.
        student_personal_ref_id: The ID (GUID) of the student to whom this WellbeingResponse
            belongs.
        school_info_ref_id: The ID (GUID) of the school for which this WellbeingResponse is
            being reported.
        date: The calendar date on which this WellbeingResponse was published.
        wellbeing_response_start_date: The date the WellbeingResponse period commenced.
        wellbeing_response_end_date: The date the WellbeingResponse is due to finish.
        wellbeing_response_category: Category of WellbeingResponse.
        wellbeing_response_notes: Text relating to the particular WellbeingResponse.
        person_involvement_list: >A person (additional to the student) involved in a Wellbeing
            event/response where required to be known.
        suspension: Container for details of a Suspension or Expulsion.
        detention: Container for details of a Detention.
        plan_required: Container for Information to define the need for a Plan.
        award: Container for details of an Award.
        other_response: Container for details of another type of Response.
        document_list: Describes the Location of any associated documents kept in relation to
            this Response.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "WellbeingResponse"
    sif_collection: ClassVar[str] = "WellbeingResponses"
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
    date: dt.date | None = sif_field(
        spec=FieldSpec(wire="Date", scalar=Scalar.DATE, required=True, privacy=Privacy.LOW)
    )
    wellbeing_response_start_date: dt.date | None = sif_field(
        spec=FieldSpec(
            wire="WellbeingResponseStartDate",
            scalar=Scalar.DATE,
            required=True,
            privacy=Privacy.LOW,
        )
    )
    wellbeing_response_end_date: dt.date | None = sif_field(
        spec=FieldSpec(
            wire="WellbeingResponseEndDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.LOW
        )
    )
    wellbeing_response_category: codes.WellbeingResponseCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="WellbeingResponseCategory",
            scalar=Scalar.TOKEN,
            code=codes.WellbeingResponseCategory,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    wellbeing_response_notes: str | None = sif_field(
        spec=FieldSpec(
            wire="WellbeingResponseNotes", scalar=Scalar.STRING, nillable=True, privacy=Privacy.HIGH
        )
    )
    person_involvement_list: list[PersonInvolvement] | None = sif_field(
        spec=FieldSpec(
            wire="PersonInvolvementList",
            model=PersonInvolvement,
            item="PersonInvolvement",
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    suspension: SuspensionContainer | None = sif_field(
        spec=FieldSpec(
            wire="Suspension", model=SuspensionContainer, nillable=True, privacy=Privacy.HIGH
        )
    )
    detention: DetentionContainer | None = sif_field(
        spec=FieldSpec(
            wire="Detention", model=DetentionContainer, nillable=True, privacy=Privacy.HIGH
        )
    )
    plan_required: PlanRequiredContainer | None = sif_field(
        spec=FieldSpec(
            wire="PlanRequired", model=PlanRequiredContainer, nillable=True, privacy=Privacy.HIGH
        )
    )
    award: AwardContainer | None = sif_field(
        spec=FieldSpec(wire="Award", model=AwardContainer, nillable=True, privacy=Privacy.HIGH)
    )
    other_response: OtherWellbeingResponseContainer | None = sif_field(
        spec=FieldSpec(
            wire="OtherResponse",
            model=OtherWellbeingResponseContainer,
            nillable=True,
            privacy=Privacy.HIGH,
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
