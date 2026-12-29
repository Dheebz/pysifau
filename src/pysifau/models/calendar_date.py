# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: calendar date."""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
from typing import ClassVar

from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import (
    AttendanceInfo,
    CalendarDateInfo,
    LocalCode,
    SifExtendedElement,
    SifMetadata,
)


@dataclass(slots=True, kw_only=True, repr=False)
class CalendarDate(SifObject):
    """SIF ``CalendarDate``.

    This object defines information related to a school calendar day in a given school calendar
    year. If both CalendarDate and CalendarSummary objects are supported, there must be an
    instance of this object for each date between CalendarSummary StartDate and EndDate,
    inclusive.

    Attributes:
        calendar_date_ref_id: An ID (GUID) for this day date of the calendar information that is
            being reported. This GUID would be used to form a REST URL.
        date: A specific school day that occurs within the school year.
        calendar_summary_ref_id: The ID (GUID) of the calendar summary in which this calendar
            date is.
        school_info_ref_id: The ID (GUID) of the school for which this calendar information is
            being reported.
        school_year: School year for which the information is applicable, expressed as the
            four-digit year in which the school year ends (e.g., "2009").
        calendar_date_type: Calendar date type information.
        calendar_date_number: Order in which the calendar date falls within the school calendar.
        student_attendance: Information describing how the day relates to student attendance.
        teacher_attendance: Information describing how the day relates to teacher attendance.
        administrator_attendance: Information describing how the day relates to administrator
            attendance.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "CalendarDate"
    sif_collection: ClassVar[str] = "CalendarDates"
    sif_privacy: ClassVar[Privacy] = Privacy.LOW
    calendar_date_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="CalendarDateRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            kind=Kind.ATTRIBUTE,
            required=True,
            privacy=Privacy.LOW,
        )
    )
    date: dt.date | None = sif_field(
        spec=FieldSpec(wire="Date", scalar=Scalar.DATE, required=True, privacy=Privacy.LOW)
    )
    calendar_summary_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="CalendarSummaryRefId",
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
            required=True,
            privacy=Privacy.LOW,
        )
    )
    school_year: int | None = sif_field(
        spec=FieldSpec(wire="SchoolYear", scalar=Scalar.G_YEAR, required=True, privacy=Privacy.LOW)
    )
    calendar_date_type: CalendarDateInfo | None = sif_field(
        spec=FieldSpec(
            wire="CalendarDateType", model=CalendarDateInfo, required=True, privacy=Privacy.LOW
        )
    )
    calendar_date_number: int | None = sif_field(
        spec=FieldSpec(
            wire="CalendarDateNumber",
            scalar=Scalar.UNSIGNED_INT,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    student_attendance: AttendanceInfo | None = sif_field(
        spec=FieldSpec(
            wire="StudentAttendance", model=AttendanceInfo, nillable=True, privacy=Privacy.LOW
        )
    )
    teacher_attendance: AttendanceInfo | None = sif_field(
        spec=FieldSpec(
            wire="TeacherAttendance", model=AttendanceInfo, nillable=True, privacy=Privacy.LOW
        )
    )
    administrator_attendance: AttendanceInfo | None = sif_field(
        spec=FieldSpec(
            wire="AdministratorAttendance", model=AttendanceInfo, nillable=True, privacy=Privacy.LOW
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
