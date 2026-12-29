# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: student attendance time list."""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
from typing import ClassVar

from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import (
    AttendanceTime,
    LocalCode,
    PeriodAttendance,
    SifExtendedElement,
    SifMetadata,
)


@dataclass(slots=True, kw_only=True, repr=False)
class StudentAttendanceTimeList(SifObject):
    """SIF ``StudentAttendanceTimeList``.

    This object provides more detail about the attendance spans for a single student during the
    day: it provides more detailed information than the single TimeIn and TimeOut elements in
    StudentDailyAttendance.

    Attributes:
        ref_id: The ID (GUID) that uniquely identifies the instance of the object.
        student_personal_ref_id: The ID (GUID) of the student for whom this attendance
            information is being reported.
        school_info_ref_id: The ID (GUID) of the school for which this attendance information is
            being reported.
        date: The calendar date to which this attendance reporting period relates.
        school_year: School year for which this enrollment is applicable, expressed as the
            four-digit year in which the school year ends (e.g. 2007).
        attendance_times: Breakdown of times that the student entered or returned to school.
        period_attendances: List of any period attendances that need to be captured as part of a
            full list of student attendance types.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "StudentAttendanceTimeList"
    sif_collection: ClassVar[str] = "StudentAttendanceTimeLists"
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
    student_personal_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="StudentPersonalRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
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
    date: dt.date | None = sif_field(
        spec=FieldSpec(wire="Date", scalar=Scalar.DATE, required=True, privacy=Privacy.LOW)
    )
    school_year: int | None = sif_field(
        spec=FieldSpec(wire="SchoolYear", scalar=Scalar.G_YEAR, required=True, privacy=Privacy.LOW)
    )
    attendance_times: list[AttendanceTime] | None = sif_field(
        spec=FieldSpec(
            wire="AttendanceTimes",
            model=AttendanceTime,
            item="AttendanceTime",
            items_required=True,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    period_attendances: list[PeriodAttendance] | None = sif_field(
        spec=FieldSpec(
            wire="PeriodAttendances",
            model=PeriodAttendance,
            item="PeriodAttendance",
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
