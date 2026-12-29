# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: staff personal."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar

from pysifau import codes
from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import (
    ElectronicId,
    LocalCode,
    OtherId,
    PersonInfo,
    SifExtendedElement,
    SifMetadata,
    StaffMostRecentContainer,
)


@dataclass(slots=True, kw_only=True, repr=False)
class StaffPersonal(SifObject):
    """SIF ``StaffPersonal``.

    This object contains all the personal information relating to a staff member, who might be a
    teacher or other employee of the school or district.

    Attributes:
        ref_id: The GUID of the staff member.
        local_id: The locally-assigned identifier for this staff member.
        state_province_id: The state-assigned identifier for this staff member.
        electronic_id_list: Electronic identifier(s) associated with this entity.
        other_id_list: Lists all "other" identifiers associated with the staff member.
        person_info: Personal Information
        title: The staff member's title.
        employment_status: Status of staff member within employing organisation. Not for NSSC
            Reporting
        most_recent: Container for elements reflecting the most recent assignment of a staff
            member. If the staff member is currently assigned, the elements contain current
            information.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "StaffPersonal"
    sif_collection: ClassVar[str] = "StaffPersonals"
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
            wire="LocalId", scalar=Scalar.NORMALIZED_STRING, required=True, privacy=Privacy.MEDIUM
        )
    )
    state_province_id: str | None = sif_field(
        spec=FieldSpec(
            wire="StateProvinceId",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.MEDIUM,
        )
    )
    electronic_id_list: list[ElectronicId] | None = sif_field(
        spec=FieldSpec(
            wire="ElectronicIdList",
            model=ElectronicId,
            item="ElectronicId",
            items_required=True,
            nillable=True,
            privacy=Privacy.MEDIUM,
        )
    )
    other_id_list: list[OtherId] | None = sif_field(
        spec=FieldSpec(
            wire="OtherIdList",
            model=OtherId,
            item="OtherId",
            items_required=True,
            nillable=True,
            privacy=Privacy.MEDIUM,
        )
    )
    person_info: PersonInfo | None = sif_field(
        spec=FieldSpec(wire="PersonInfo", model=PersonInfo, required=True, privacy=Privacy.HIGH)
    )
    title: str | None = sif_field(
        spec=FieldSpec(
            wire="Title", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    employment_status: codes.StaffStatus | str | None = sif_field(
        spec=FieldSpec(
            wire="EmploymentStatus",
            scalar=Scalar.TOKEN,
            code=codes.StaffStatus,
            nillable=True,
            privacy=Privacy.MEDIUM,
        )
    )
    most_recent: StaffMostRecentContainer | None = sif_field(
        spec=FieldSpec(
            wire="MostRecent", model=StaffMostRecentContainer, nillable=True, privacy=Privacy.MEDIUM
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
