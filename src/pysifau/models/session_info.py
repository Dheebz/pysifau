# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: session info."""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
from typing import ClassVar

from pysifau import codes
from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import LocalCode, SifExtendedElement, SifMetadata


@dataclass(slots=True, kw_only=True, repr=False)
class SessionInfo(SifObject):
    """SIF ``SessionInfo``.

    This object provides the link between Period Attendance and the school's timetable. It
    allows subject and teaching group information to be communicated to/from the attendance
    system.

    Attributes:
        ref_id: The GUID of the Object
        school_info_ref_id: The ID (GUID) of the school for which this attendance information is
            being reported.
        time_table_cell_ref_id: The (GUID) of the piece of Curriculum (TT Grid) scheduled
        school_year: School year for which the information is applicable, expressed as the
            four-digit year in which the school year ends (e.g., "2007").
        local_id: Session Local Identifier
        time_table_subject_local_id: TimeTableSubject Local Identifier
        teaching_group_local_id: Teaching Group Local Identifier
        school_local_id: School Local Identifier
        staff_personal_local_id: Staff Local Identifier
        room_number: Room number as presented to the user or application. Needs to be provided
            if changed from TimeTableCell.
        day_id: Day Id.
        period_id: Period Id within the Day Id
        session_date: Date of Session
        start_time: Optional Start Time
        finish_time: Optional End Time
        roll_marked: Was the Roll Marked for this Period?
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "SessionInfo"
    sif_collection: ClassVar[str] = "SessionInfos"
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
            required=True,
            privacy=Privacy.LOW,
        )
    )
    school_year: int | None = sif_field(
        spec=FieldSpec(wire="SchoolYear", scalar=Scalar.G_YEAR, required=True, privacy=Privacy.LOW)
    )
    local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="LocalId", scalar=Scalar.NORMALIZED_STRING, required=True, privacy=Privacy.LOW
        )
    )
    time_table_subject_local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="TimeTableSubjectLocalId",
            scalar=Scalar.NORMALIZED_STRING,
            required=True,
            privacy=Privacy.LOW,
        )
    )
    teaching_group_local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="TeachingGroupLocalId",
            scalar=Scalar.NORMALIZED_STRING,
            required=True,
            privacy=Privacy.LOW,
        )
    )
    school_local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="SchoolLocalId",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    staff_personal_local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="StaffPersonalLocalId",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    room_number: str | None = sif_field(
        spec=FieldSpec(
            wire="RoomNumber", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    day_id: str | None = sif_field(
        spec=FieldSpec(
            wire="DayId", scalar=Scalar.NORMALIZED_STRING, required=True, privacy=Privacy.LOW
        )
    )
    period_id: str | None = sif_field(
        spec=FieldSpec(
            wire="PeriodId", scalar=Scalar.NORMALIZED_STRING, required=True, privacy=Privacy.LOW
        )
    )
    session_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="SessionDate", scalar=Scalar.DATE, required=True, privacy=Privacy.LOW)
    )
    start_time: dt.time | None = sif_field(
        spec=FieldSpec(wire="StartTime", scalar=Scalar.TIME, nillable=True, privacy=Privacy.LOW)
    )
    finish_time: dt.time | None = sif_field(
        spec=FieldSpec(wire="FinishTime", scalar=Scalar.TIME, nillable=True, privacy=Privacy.LOW)
    )
    roll_marked: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="RollMarked",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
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
