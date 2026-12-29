# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: room info."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from typing import ClassVar

from pysifau import codes
from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import LocalCode, PhoneNumber, SifExtendedElement, SifMetadata


@dataclass(slots=True, kw_only=True, repr=False)
class RoomInfo(SifObject):
    """SIF ``RoomInfo``.

    This object contains all of the information about a school's room. This object may contain a
    reference to a room type so that it may represent anything from a gym, cafeteria, to a
    standard classroom. The StaffList element usually contains the homeroom teacher.

    Attributes:
        ref_id: GUID that identifies this room.
        school_info_ref_id: GUID that identifies the school that this room belongs to.
        local_id: The locally assigned identifier for the room.
        room_number: Room number as presented to the user/application. It is intended to be
            human readable and user-friendly corresponding to the physical label of the Room.
        staff_list: A list of GUIDs that identify the staff person assigned to this room (e.g.
            the homeroom teacher).
        description: Friendly name that can be assigned to the room (e.g. Staff Cafeteria).
        building: Extra building information. In the future Building could become its own object
            in which case this element will need to be changed to a RefId. Currently it is only
            required as a free text field.
        homeroom_number: When a room is designated as a homeroom it may have a different number.
            Usually blank when room is not a homeroom.
        size: Size in square meters.
        capacity: Number of persons (usually students) that this room can hold.
        phone_number: Phone number for the room
        room_type: Type of room, for use in timetabling.
        available_for_timetable: Is this Room available to be Timetabled?
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "RoomInfo"
    sif_collection: ClassVar[str] = "RoomInfos"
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
    school_info_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="SchoolInfoRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            required=True,
            privacy=Privacy.LOW,
        )
    )
    local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="LocalId", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    room_number: str | None = sif_field(
        spec=FieldSpec(
            wire="RoomNumber", scalar=Scalar.NORMALIZED_STRING, required=True, privacy=Privacy.LOW
        )
    )
    staff_list: list[str] | None = sif_field(
        spec=FieldSpec(
            wire="StaffList",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            item="StaffPersonalRefId",
            items_required=True,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    description: str | None = sif_field(
        spec=FieldSpec(
            wire="Description", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    building: str | None = sif_field(
        spec=FieldSpec(
            wire="Building", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    homeroom_number: str | None = sif_field(
        spec=FieldSpec(
            wire="HomeroomNumber",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    size: Decimal | None = sif_field(
        spec=FieldSpec(wire="Size", scalar=Scalar.DECIMAL, nillable=True, privacy=Privacy.LOW)
    )
    capacity: int | None = sif_field(
        spec=FieldSpec(
            wire="Capacity", scalar=Scalar.UNSIGNED_INT, nillable=True, privacy=Privacy.LOW
        )
    )
    phone_number: PhoneNumber | None = sif_field(
        spec=FieldSpec(wire="PhoneNumber", model=PhoneNumber, nillable=True, privacy=Privacy.LOW)
    )
    room_type: str | None = sif_field(
        spec=FieldSpec(wire="RoomType", scalar=Scalar.TOKEN, nillable=True, privacy=Privacy.LOW)
    )
    available_for_timetable: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="AvailableForTimetable",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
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
