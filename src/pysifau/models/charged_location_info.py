# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: charged location info."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar

from pysifau import codes
from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import Address, LocalCode, PhoneNumber, SifExtendedElement, SifMetadata


@dataclass(slots=True, kw_only=True, repr=False)
class ChargedLocationInfo(SifObject):
    """SIF ``ChargedLocationInfo``.

    ChargedLocationInfo represents a location in a school system. It can be used to associate
    accounts and purchase orders with particular schools or other cost centres.

    Attributes:
        ref_id: The SIF unique identifier for the location.
        location_type: Defines whether the location is a school or a non-school location.
        site_category: Specific site category.
        name: Text name of the location.
        description: Description about the location.
        local_id: The locally-assigned identifier for this location.
        state_province_id: The state-assigned identifier for this location.
        parent_charged_location_info_ref_id: A ChargedLocationInfo instance could be related to
            another ChargedLocationInfo. This element will help create that relation.
        school_info_ref_id: The RefId of a corresponding SchoolInfo object.
        address_list: This element has the ChargedLocationInfo address information.
        phone_number_list: The location's phone numbers.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "ChargedLocationInfo"
    sif_collection: ClassVar[str] = "ChargedLocationInfos"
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
    location_type: codes.ChargedLocationInfoLocationType | str | None = sif_field(
        spec=FieldSpec(
            wire="LocationType",
            scalar=Scalar.TOKEN,
            code=codes.ChargedLocationInfoLocationType,
            required=True,
            privacy=Privacy.LOW,
        )
    )
    site_category: str | None = sif_field(
        spec=FieldSpec(
            wire="SiteCategory", scalar=Scalar.NORMALIZED_STRING, required=True, privacy=Privacy.LOW
        )
    )
    name: str | None = sif_field(
        spec=FieldSpec(
            wire="Name", scalar=Scalar.NORMALIZED_STRING, required=True, privacy=Privacy.LOW
        )
    )
    description: str | None = sif_field(
        spec=FieldSpec(
            wire="Description", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="LocalId", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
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
    parent_charged_location_info_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="ParentChargedLocationInfoRefId",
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
