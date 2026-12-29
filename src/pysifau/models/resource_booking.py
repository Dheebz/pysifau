# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: resource booking."""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
from typing import ClassVar

from pysifau import codes
from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifModel, SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import LocalCode, SifExtendedElement, SifMetadata


@dataclass(slots=True, kw_only=True, repr=False)
class ResourceRefId(SifModel):
    """SIF ``ResourceRefId``.

    The ID (GUID) of the resource being booked. Provided only if the resource being booked is a
    SIF object with a GUID.

    Attributes:
        sif_ref_object: The type of SIF object that the ResourceRefId element identifies.
        value: The text of the element.
    """

    sif_ref_object: codes.ResourceRefIdSifRefObject | str | None = sif_field(
        spec=FieldSpec(
            wire="SIF_RefObject",
            scalar=Scalar.TOKEN,
            code=codes.ResourceRefIdSifRefObject,
            kind=Kind.ATTRIBUTE,
            required=True,
            privacy=Privacy.LOW,
        )
    )
    value: str | None = sif_field(
        spec=FieldSpec(
            wire="",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            kind=Kind.TEXT,
            required=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class ResourceBooking(SifObject):
    """SIF ``ResourceBooking``.

    This object represents a booking for any resource for a single contiguous time period. This
    could be either a room or another resource, such as equipment.

    Attributes:
        ref_id: The GUID of the Object
        resource_ref_id: The ID (GUID) of the resource being booked. Provided only if the
            resource being booked is a SIF object with a GUID.
        resource_local_id: The Local Id of the resource being booked. Provided whether the
            resource is a SIF object or not.
        start_date_time: Starting date and time for booking.
        finish_date_time: Finish date and time for booking.
        from_period: Starting period for booking. If specified, the booking is intended to align
            with bell times.
        to_period: Finish period for booking. If specified, the booking is intended to align
            with bell times.
        booker: Indicates who booked the room. Points to a StaffPersonal record. This will
            normally (but not necessarily) be the teacher who will be occupying the room.
        reason: A free-text explanation of the reason for the room booking.
        scheduled_activity_ref_id: Links the room-booking to a ScheduledActivity.
        keep_old: If ScheduledActivity is provided, 'true' means the booker wishes to retain all
            rooms already specified for the ScheduledActivity. 'false' means that
            room(s)/resources are now available for other uses.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "ResourceBooking"
    sif_collection: ClassVar[str] = "ResourceBookings"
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
    resource_ref_id: ResourceRefId | None = sif_field(
        spec=FieldSpec(
            wire="ResourceRefId", model=ResourceRefId, nillable=True, privacy=Privacy.LOW
        )
    )
    resource_local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="ResourceLocalId",
            scalar=Scalar.NORMALIZED_STRING,
            required=True,
            privacy=Privacy.LOW,
        )
    )
    start_date_time: dt.datetime | None = sif_field(
        spec=FieldSpec(
            wire="StartDateTime", scalar=Scalar.DATE_TIME, required=True, privacy=Privacy.LOW
        )
    )
    finish_date_time: dt.datetime | None = sif_field(
        spec=FieldSpec(
            wire="FinishDateTime", scalar=Scalar.DATE_TIME, required=True, privacy=Privacy.LOW
        )
    )
    from_period: str | None = sif_field(
        spec=FieldSpec(
            wire="FromPeriod", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    to_period: str | None = sif_field(
        spec=FieldSpec(
            wire="ToPeriod", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    booker: str | None = sif_field(
        spec=FieldSpec(
            wire="Booker",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            required=True,
            privacy=Privacy.LOW,
        )
    )
    reason: str | None = sif_field(
        spec=FieldSpec(
            wire="Reason", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    scheduled_activity_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="ScheduledActivityRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    keep_old: bool | None = sif_field(
        spec=FieldSpec(wire="KeepOld", scalar=Scalar.BOOLEAN, nillable=True, privacy=Privacy.LOW)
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
