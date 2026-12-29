# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: wellbeing event."""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
from typing import ClassVar

from pysifau import codes
from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import (
    FollowUpAction,
    LocalCode,
    PersonInvolvement,
    SifExtendedElement,
    SifMetadata,
    WellbeingDocument,
    WellbeingEventCategory,
    WellbeingEventLocationDetails,
)


@dataclass(slots=True, kw_only=True, repr=False)
class WellbeingEvent(SifObject):
    """SIF ``WellbeingEvent``.

    Event that impacts on a student's duty of care. This has been modelled by Sentral as an
    Incident, by CEOM as a behaviour support incident and by WA previously as an "Incident
    Report" but looking to move to terminology such as a "Wellbeing Event". There is an emphasis
    that this 'event' was needed to track both 'positive' and 'negative' behaviours and it not
    just the recording of a discipline incident or an accident. This event can be specific to a
    student, or a group of students, and is not global (e.g. a pandemic). Where an event
    involves more than one student, they can be listed in the person's involved or if part of a
    group, can be linked via a WellbeingPersonLink Object, new to the 3.4.5 Data Model. Where
    the event has an impact on a student's wellbeing an individual record for each student
    should be generated, or linked via WellbeingPersonLink. E.g. where a student is reporting
    that another student fell off his bike, then the reporting student is listed as a person
    involved, or where a student is part of a group, they can be connected via
    WellbeingPersonLink.

    Attributes:
        ref_id: The ID (GUID) assigned to uniquely identify this WellbeingEvent.
        student_personal_ref_id: The ID (GUID) of the student to whom this WellbeingEvent
            belongs. If StudentPersonalRefId is not provided, then at least one (1)
            WellbeingPersonLink must exist after processing concludes.
        group_indicator: Where there is more than one student or groups of students associated
            with this event, this is true. If true, to identify the groups, members and roles
            involved, query the WellbeingStudentLink Objects.
        school_info_ref_id: The ID (GUID) of the school for which this WellbeingEvent is being
            reported.
        event_id: A Local Identifier for the Event. It is expected to be unique to the reporting
            site.
        wellbeing_event_notes: Text relating to the particular WellbeingEvent.
        wellbeing_event_category_class: Category of WellbeingEvent.
        wellbeing_event_category_list: List of Categories of WellbeingEvent.
        reporting_staff_ref_id: The ID (GUID) of the staff member who logged the Wellbeing Event
            record.
        wellbeing_event_location_details: Details of Event Location.
        wellbeing_event_creation_time_stamp: Date and time of the WellbeingEvent record
            creation.
        wellbeing_event_date: The calendar date on which this WellbeingEvent occurred.
        wellbeing_event_time: The time when WellbeingEvent occurred.
        wellbeing_event_description: A description of the WellbeingEvent.
        wellbeing_event_time_period: Time period of when the event occurred.
        confidential_flag: Flag indicating if the incident is confidential or not. If 'Y' should
            not be shared with any other system/school.
        person_involvement_list: List of People involved in the Wellbeing event. Mandatory if
            more people than the student to which this event occurs is involved.
        follow_up_action_list: List of Actions where an action resulted and is known - maybe
            just a link to a WellbeingResponse Object
        status: Current Status.
        document_list: Describes the Location of any associated documents kept in relation to
            this Response.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "WellbeingEvent"
    sif_collection: ClassVar[str] = "WellbeingEvents"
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
    student_personal_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="StudentPersonalRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    group_indicator: bool | None = sif_field(
        spec=FieldSpec(
            wire="GroupIndicator", scalar=Scalar.BOOLEAN, nillable=True, privacy=Privacy.HIGH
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
    event_id: str | None = sif_field(
        spec=FieldSpec(
            wire="EventId", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    wellbeing_event_notes: str | None = sif_field(
        spec=FieldSpec(
            wire="WellbeingEventNotes", scalar=Scalar.STRING, nillable=True, privacy=Privacy.HIGH
        )
    )
    wellbeing_event_category_class: codes.WellbeingEventCategoryClass | str | None = sif_field(
        spec=FieldSpec(
            wire="WellbeingEventCategoryClass",
            scalar=Scalar.TOKEN,
            code=codes.WellbeingEventCategoryClass,
            required=True,
            privacy=Privacy.HIGH,
        )
    )
    wellbeing_event_category_list: list[WellbeingEventCategory] | None = sif_field(
        spec=FieldSpec(
            wire="WellbeingEventCategoryList",
            model=WellbeingEventCategory,
            item="WellbeingEventCategory",
            items_required=True,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    reporting_staff_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="ReportingStaffRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    wellbeing_event_location_details: WellbeingEventLocationDetails | None = sif_field(
        spec=FieldSpec(
            wire="WellbeingEventLocationDetails",
            model=WellbeingEventLocationDetails,
            nillable=True,
            privacy=Privacy.MEDIUM,
        )
    )
    wellbeing_event_creation_time_stamp: dt.datetime | None = sif_field(
        spec=FieldSpec(
            wire="WellbeingEventCreationTimeStamp",
            scalar=Scalar.DATE_TIME,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    wellbeing_event_date: dt.date | None = sif_field(
        spec=FieldSpec(
            wire="WellbeingEventDate", scalar=Scalar.DATE, required=True, privacy=Privacy.HIGH
        )
    )
    wellbeing_event_time: dt.time | None = sif_field(
        spec=FieldSpec(
            wire="WellbeingEventTime", scalar=Scalar.TIME, nillable=True, privacy=Privacy.HIGH
        )
    )
    wellbeing_event_description: str | None = sif_field(
        spec=FieldSpec(
            wire="WellbeingEventDescription",
            scalar=Scalar.STRING,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    wellbeing_event_time_period: codes.WellbeingEventTimePeriod | str | None = sif_field(
        spec=FieldSpec(
            wire="WellbeingEventTimePeriod",
            scalar=Scalar.TOKEN,
            code=codes.WellbeingEventTimePeriod,
            required=True,
            privacy=Privacy.HIGH,
        )
    )
    confidential_flag: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="ConfidentialFlag",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
            privacy=Privacy.HIGH,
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
    follow_up_action_list: list[FollowUpAction] | None = sif_field(
        spec=FieldSpec(
            wire="FollowUpActionList",
            model=FollowUpAction,
            item="FollowUpAction",
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    status: codes.WellbeingStatus | str | None = sif_field(
        spec=FieldSpec(
            wire="Status",
            scalar=Scalar.TOKEN,
            code=codes.WellbeingStatus,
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
