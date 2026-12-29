# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: wellbeing appeal."""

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
class WellbeingAppeal(SifObject):
    """SIF ``WellbeingAppeal``.

    A WellbeingAppeal is information about an "appeal" or a "request" in regard to a
    (negative/punitive) WellbeingResponse to a student event.

    Attributes:
        ref_id: The ID (GUID) assigned to uniquely identify this WellbeingAppeal.
        local_id: The Local Id of this this WellbeingAppeal.
        student_personal_ref_id: The ID (GUID) of the student to whom this WellbeingAppeal
            belongs.
        school_info_ref_id: The ID (GUID) of the school for which this WellbeingAppeal is being
            reported.
        wellbeing_response_ref_id: The ID (GUID) of the WellbeingResponse for which this
            WellbeingAppeal is in response to.
        local_appeal_id: Local system Id of the Appeal.
        appeal_status_code: Status of WellbeingAppeal.
        date: The calendar date on which this WellbeingAppeal was registered.
        appeal_notes: Text relating to the particular WellbeingAppeal.
        appeal_outcome: Outcome of the particular WellbeingAppeal if known.
        document_list: Describes the Location of any associated documents kept in relation to
            this Appeal.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "WellbeingAppeal"
    sif_collection: ClassVar[str] = "WellbeingAppeals"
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
    wellbeing_response_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="WellbeingResponseRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            required=True,
            privacy=Privacy.HIGH,
        )
    )
    local_appeal_id: str | None = sif_field(
        spec=FieldSpec(
            wire="LocalAppealId",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    appeal_status_code: codes.WellbeingAppealStatus | str | None = sif_field(
        spec=FieldSpec(
            wire="AppealStatusCode",
            scalar=Scalar.TOKEN,
            code=codes.WellbeingAppealStatus,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    date: dt.date | None = sif_field(
        spec=FieldSpec(wire="Date", scalar=Scalar.DATE, nillable=True, privacy=Privacy.LOW)
    )
    appeal_notes: str | None = sif_field(
        spec=FieldSpec(
            wire="AppealNotes", scalar=Scalar.STRING, nillable=True, privacy=Privacy.HIGH
        )
    )
    appeal_outcome: str | None = sif_field(
        spec=FieldSpec(
            wire="AppealOutcome", scalar=Scalar.STRING, nillable=True, privacy=Privacy.HIGH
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
