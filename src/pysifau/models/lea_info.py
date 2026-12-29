# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: lea info."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar

from pysifau import codes
from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import (
    Address,
    Agency,
    LEAContact,
    LocalCode,
    PhoneNumber,
    SifExtendedElement,
    SifMetadata,
)


@dataclass(slots=True, kw_only=True, repr=False)
class LEAInfo(SifObject):
    """SIF ``LEAInfo``.

    This object contains information about a school district, region, or other Local, State or
    Jurisdiction Educational Authority.

    Attributes:
        ref_id: The GUID of the LEA whose information this is.
        local_id: The locally-assigned identifier for this LEA.
        state_province_id: The state-assigned identifier for this LEA.
        commonwealth_id: Commonwealth Identifier for this Entity.
        lea_name: Name of LEA.
        leaurl: URL for the LEA.
        education_agency_type: The classification of the education agency within the geographic
            boundaries of a state according to the level of administrative and operational
            control.
        lea_contact_list: A list of information on contact persons for this LEA.
        phone_number_list: The LEA's phone number(s).
        address_list: The LEA's address(es).
        operational_status: Operational condition of a school.
        jurisdiction_lower_house: Lower House area that the school/campus belongs to.
        sla: Statistical Local Area that the school/campus belongs to. Legacy element, uses the
            Australian Bureau of Statistics' Australian Standard Geographical Classification.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "LEAInfo"
    sif_collection: ClassVar[str] = "LEAInfos"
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
    local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="LocalId", scalar=Scalar.NORMALIZED_STRING, required=True, privacy=Privacy.LOW
        )
    )
    state_province_id: str | None = sif_field(
        spec=FieldSpec(
            wire="StateProvinceId",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    commonwealth_id: str | None = sif_field(
        spec=FieldSpec(
            wire="CommonwealthId",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    lea_name: str | None = sif_field(
        spec=FieldSpec(
            wire="LEAName", scalar=Scalar.NORMALIZED_STRING, required=True, privacy=Privacy.LOW
        )
    )
    leaurl: str | None = sif_field(
        spec=FieldSpec(wire="LEAURL", scalar=Scalar.TOKEN, nillable=True, privacy=Privacy.LOW)
    )
    education_agency_type: Agency | None = sif_field(
        spec=FieldSpec(wire="EducationAgencyType", model=Agency, nillable=True, privacy=Privacy.LOW)
    )
    lea_contact_list: list[LEAContact] | None = sif_field(
        spec=FieldSpec(
            wire="LEAContactList",
            model=LEAContact,
            item="LEAContact",
            items_required=True,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    phone_number_list: list[PhoneNumber] | None = sif_field(
        spec=FieldSpec(
            wire="PhoneNumberList",
            model=PhoneNumber,
            item="PhoneNumber",
            items_required=True,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    address_list: list[Address] | None = sif_field(
        spec=FieldSpec(
            wire="AddressList",
            model=Address,
            item="Address",
            items_required=True,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    operational_status: codes.OperationalStatus | str | None = sif_field(
        spec=FieldSpec(
            wire="OperationalStatus",
            scalar=Scalar.TOKEN,
            code=codes.OperationalStatus,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    jurisdiction_lower_house: str | None = sif_field(
        spec=FieldSpec(
            wire="JurisdictionLowerHouse",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    sla: str | None = sif_field(
        spec=FieldSpec(wire="SLA", scalar=Scalar.TOKEN, nillable=True, privacy=Privacy.LOW)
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
