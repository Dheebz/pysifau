# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: wellbeing person link."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar

from pysifau import codes
from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifModel, SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import FollowUpAction, LocalCode, SifExtendedElement, SifMetadata


@dataclass(slots=True, kw_only=True, repr=False)
class WellbeingPersonLinkPersonRefId(SifModel):
    """SIF ``WellbeingPersonLinkPersonRefId``.

    The RefId of the Person involved in the event, can be supplied if the Person is already a
    staff, student or student contact.

    Attributes:
        sif_ref_object: The type of SIF object that the PersonRefId attribute identifies.
        value: The text of the element.
    """

    sif_ref_object: codes.WellbeingPersonLinkPersonRefIdSifRefObject | str | None = sif_field(
        spec=FieldSpec(
            wire="SIF_RefObject",
            scalar=Scalar.TOKEN,
            code=codes.WellbeingPersonLinkPersonRefIdSifRefObject,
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
class WellbeingPersonLink(SifObject):
    """SIF ``WellbeingPersonLink``.

    Object intended to list one or more groups of involved parties to a WellbeingEvent and
    optionally a WellbeingResponse, when the primary involvement in that event is not restricted
    to a single student. Groups are identified through the GroupId element, whose value is
    repeated for a WellbeingPersonLink instance for each member of that group. Participants are
    not restricted to being students, and can be staff, student contacts, or other third
    parties.

    Attributes:
        ref_id: The ID (GUID) assigned to uniquely identify this WellbeingPersonLink.
        local_id: The Local Id of this this WellbeingPersonLink.
        wellbeing_event_ref_id: The ID (GUID) assigned to identify this Event that this object
            links to.
        wellbeing_response_ref_id: The ID (GUID) assigned to identify a Response that this
            object maybe linked to.
        group_id: An identifier of the group involved.
        person_ref_id: The RefId of the Person involved in the event, can be supplied if the
            Person is already a staff, student or student contact.
        short_name: Optional free text name for a person, usually only used where the person
            does not have a personal record with a RefId e.g Is not represented in a
            StudentPersonal, StaffPersonal or StudentContactPersonal object.
        how_involved: Optional free text detailing involvement.
        other_person_id: If this Link is to a person who does not have a Personal Object, this
            is a LocalId or another identifier.
        other_person_contact_details: If this Link is to a person who does not have a Personal
            Object, this is a more details about that person.
        person_role: If this Link is to a person who does not have a Personal Object, this is a
            more details about that person.
        follow_up_action_list: List of Actions where an action resulted and is known. This
            action list is added here in case follow up actions are specific to a member of the
            group.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "WellbeingPersonLink"
    sif_collection: ClassVar[str] = "WellbeingPersonLinks"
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
    wellbeing_event_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="WellbeingEventRefId",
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
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    group_id: str | None = sif_field(
        spec=FieldSpec(
            wire="GroupId", scalar=Scalar.NORMALIZED_STRING, required=True, privacy=Privacy.LOW
        )
    )
    person_ref_id: WellbeingPersonLinkPersonRefId | None = sif_field(
        spec=FieldSpec(
            wire="PersonRefId",
            model=WellbeingPersonLinkPersonRefId,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    short_name: str | None = sif_field(
        spec=FieldSpec(wire="ShortName", scalar=Scalar.STRING, nillable=True, privacy=Privacy.LOW)
    )
    how_involved: str | None = sif_field(
        spec=FieldSpec(
            wire="HowInvolved", scalar=Scalar.STRING, nillable=True, privacy=Privacy.HIGH
        )
    )
    other_person_id: str | None = sif_field(
        spec=FieldSpec(
            wire="OtherPersonId",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    other_person_contact_details: str | None = sif_field(
        spec=FieldSpec(
            wire="OtherPersonContactDetails",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    person_role: str | None = sif_field(
        spec=FieldSpec(
            wire="PersonRole", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.HIGH
        )
    )
    follow_up_action_list: list[FollowUpAction] | None = sif_field(
        spec=FieldSpec(
            wire="FollowUpActionList",
            model=FollowUpAction,
            item="FollowUpAction",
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
