# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: scheduled activity."""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
from typing import ClassVar

from pysifau import codes
from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import (
    Address,
    LocalCode,
    ScheduledActivityOverride,
    SifExtendedElement,
    SifMetadata,
    TeacherCover,
    TimeTableChangeReason,
    YearLevel,
)


@dataclass(slots=True, kw_only=True, repr=False)
class ScheduledActivity(SifObject):
    """SIF ``ScheduledActivity``.

    This object provides a broader range of scheduled activities than just normal teaching
    classes (as covered by SessionInfo). It allows both cyclical and non-cyclical events to be
    created and shared, with optional alignment to a cyclical timetable grid (TimeTable,
    TimeTableCell)

    Attributes:
        ref_id: The GUID of the Object
        school_info_ref_id: The ID (GUID) of the school for which this attendance information is
            being reported.
        time_table_cell_ref_id: An optional Id (GUID) for the timetable cell that this activity
            is scheduled in. Instances of cyclical classroom sessions will have this element,
            but one-off events such as excursions will not use this element.
        day_id: Day Id, for recurring cyclical days in a timetable: aligns to
            TimeTableCell/DayId. If TimeTableChangeReasonList/TimeTableChangeReason is given as
            Mapping (i.e. the object is being published in order to align a cyclical timetable
            to a calendar date), then the DayId must be provided, since that is what is being
            aligned to ActivityDate.
        period_id: Period Id within the Day Id, for recurring cyclical days in a timetable:
            aligns to TimeTableCell/PeriodId.
        time_table_ref_id: The GUID of the TimeTable to which this Cell belongs
        activity_date: Date for which the activity is scheduled. This element is mandatory even
            if the object is used for preplanning excursions: a tentative or notional date and
            time should be provided if a finalised date is not available.
        activity_end_date: Date for which a multi-day activity is scheduled to end.
        start_time: Starting time for activity. This element is mandatory even if the object is
            used for preplanning excursions: a tentative or notional date and time should be
            provided if a finalised date is not available, or applicable (e.g. 0:00 AM).
        finish_time: Finish time for activity. This element is mandatory even if the object is
            used for preplanning excursions: a tentative or notional date and time should be
            provided if a finalised date is not available, or applicable (e.g. 0:00 AM).
        cell_type: Type of Lesson/Session eg Teaching, Lunch etc.
        time_table_subject_ref_id: Optional to link the GUID of the Subject, if this is a piece
            of curriculum being scheduled.
        teacher_list: A listing of the teachers assigned to the activity, and the type of
            supervision they are credited with. If no teachers are listed, the activity is
            assumed to be unsupervised.
        room_list: List of rooms in which the scheduled activity is held. Used for onsite venues
            which are represented in the source system as rooms. Can include large venues
            (ovals, library, etc), if they have been represented as rooms; source system
            practice varies.
        address_list: The address(es) associated with the scheduled activity.
        location: Text description of venue. Can be used for either onsite or offsite venues.
            Can be used if neither RoomList nor AddressList is appropriate or supported by the
            source system. (E.g. the venue is the oval, which is not represented as a room; the
            venue is a specific part of the park). If RoomList, AddressList, and Location
            conflict, the order of priority in interpreting the object is RoomList, then
            AddressList, then Location.
        activity_type: The type of activity undertaken.
        activity_name: This element is required if this is a one-off event, i.e. there is no
            TimeTableCellRefId provided, in order for excursions to be uniquely identified.
        activity_comment: Allows free-text information, e.g. for excursions. Comment should not
            be used to identify the location of the venue, since the contents of Comment are
            open-ended.
        student_list: Students who are scheduled to attend the event. Not required for cyclical
            events, as this would be expected to be provided from TimeTableCell/TeachingGroup
            instead.
        teaching_group_list: Teaching groups which are scheduled to attend the event. Not
            required for cyclical events, as this would be expected to be provided from
            TimeTableCell/TeachingGroup instead.
        year_levels: List of year levels offered by the school.
        override: This flag should be used to indicate whether or not this ScheduledActivity
            overrides a previous ScheduledActivity (as a replacement instance, instead of a PUT
            update to an existing ScheduledActivity object). In any initial provisioning this
            element should NOT be provided.
        override_patch: If this ScheduledActivity overrides a previous ScheduledActivity, this
            flag indicates whether the object contents are interpeted as a patch, or an
            replacement of the previous object's elements. In the former case, any elements not
            provided in this instance are preserved from the previous instance; in the latter,
            none of the previous object's elements are preserved. As is standard with patches,
            if this flag is true, a list needs to be updated in its entirety, and can only be
            deleted via an empty list instance (e.g. <RoomList/> to delete the list of rooms
            from the object.)
        time_table_change_reason_list: Rationale behind the updates provided in this object, if
            this object instance is used to update a previous ScheduledActivity or
            TimeTableCell. The reasons given will help the receiving system make sense of the
            update.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "ScheduledActivity"
    sif_collection: ClassVar[str] = "ScheduledActivitys"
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
    time_table_cell_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="TimeTableCellRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    day_id: str | None = sif_field(
        spec=FieldSpec(
            wire="DayId", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    period_id: str | None = sif_field(
        spec=FieldSpec(
            wire="PeriodId", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    time_table_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="TimeTableRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    activity_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="ActivityDate", scalar=Scalar.DATE, required=True, privacy=Privacy.LOW)
    )
    activity_end_date: dt.date | None = sif_field(
        spec=FieldSpec(
            wire="ActivityEndDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.LOW
        )
    )
    start_time: dt.time | None = sif_field(
        spec=FieldSpec(wire="StartTime", scalar=Scalar.TIME, required=True, privacy=Privacy.LOW)
    )
    finish_time: dt.time | None = sif_field(
        spec=FieldSpec(wire="FinishTime", scalar=Scalar.TIME, required=True, privacy=Privacy.LOW)
    )
    cell_type: str | None = sif_field(
        spec=FieldSpec(
            wire="CellType", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    time_table_subject_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="TimeTableSubjectRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    teacher_list: list[TeacherCover] | None = sif_field(
        spec=FieldSpec(
            wire="TeacherList",
            model=TeacherCover,
            item="TeacherCover",
            items_required=True,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    room_list: list[str] | None = sif_field(
        spec=FieldSpec(
            wire="RoomList",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            item="RoomInfoRefId",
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
    location: str | None = sif_field(
        spec=FieldSpec(
            wire="Location", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    activity_type: codes.ScheduledActivityType | str | None = sif_field(
        spec=FieldSpec(
            wire="ActivityType",
            scalar=Scalar.TOKEN,
            code=codes.ScheduledActivityType,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    activity_name: str | None = sif_field(
        spec=FieldSpec(
            wire="ActivityName", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    activity_comment: str | None = sif_field(
        spec=FieldSpec(
            wire="ActivityComment",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    student_list: list[str] | None = sif_field(
        spec=FieldSpec(
            wire="StudentList",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            item="StudentPersonalRefId",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    teaching_group_list: list[str] | None = sif_field(
        spec=FieldSpec(
            wire="TeachingGroupList",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            item="TeachingGroupRefId",
            items_required=True,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    year_levels: list[YearLevel] | None = sif_field(
        spec=FieldSpec(
            wire="YearLevels",
            model=YearLevel,
            item="YearLevel",
            items_required=True,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    override: ScheduledActivityOverride | None = sif_field(
        spec=FieldSpec(
            wire="Override", model=ScheduledActivityOverride, nillable=True, privacy=Privacy.LOW
        )
    )
    override_patch: bool | None = sif_field(
        spec=FieldSpec(
            wire="OverridePatch", scalar=Scalar.BOOLEAN, nillable=True, privacy=Privacy.LOW
        )
    )
    time_table_change_reason_list: list[TimeTableChangeReason] | None = sif_field(
        spec=FieldSpec(
            wire="TimeTableChangeReasonList",
            model=TimeTableChangeReason,
            item="TimeTableChangeReason",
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
