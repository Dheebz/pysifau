# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: student daily attendance."""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
from decimal import Decimal
from typing import ClassVar

from pysifau import codes
from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import AttendanceCode, LocalCode, SifExtendedElement, SifMetadata


@dataclass(slots=True, kw_only=True, repr=False)
class StudentDailyAttendance(SifObject):
    """SIF ``StudentDailyAttendance``.

    This object provides daily attendance information for a particular student in a particular
    school on a particular date.

    Attributes:
        ref_id: The ID (GUID) assigned to uniquely identify this attendance record.
        student_personal_ref_id: The ID (GUID) of the student for whom this attendance
            information is being reported.
        school_info_ref_id: The ID (GUID) of the school for which this attendance information is
            being reported.
        date: The calendar date to which this attendance information relates.
        school_year: School year for which this enrollment is applicable, expressed as the
            four-digit year in which the school year ends (e.g. 2007).
        day_value: Value of a day this instance represents.
        attendance_code: Locally defined code for attendance.
        attendance_status: Approved or Unapproved status of this attendance code.
        time_in: The time the student entered or returned to school. Must be provided if
            'Partial' chosen for DayValue.
        time_out: The time the student left school. Must be provided if 'Partial' chosen for
            DayValue.
        absence_value: Must be provided if the DayValue is "Partial" or "Other". The amount of
            absence represented by AttendanceCode, up to three decimal places.
        attendance_note: Note related to this particular attendance.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "StudentDailyAttendance"
    sif_collection: ClassVar[str] = "StudentDailyAttendances"
    sif_privacy: ClassVar[Privacy] = Privacy.EXTREME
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
            privacy=Privacy.MEDIUM,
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
    day_value: codes.DayValueCode | str | None = sif_field(
        spec=FieldSpec(
            wire="DayValue",
            scalar=Scalar.TOKEN,
            code=codes.DayValueCode,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    attendance_code: AttendanceCode | None = sif_field(
        spec=FieldSpec(
            wire="AttendanceCode", model=AttendanceCode, required=True, privacy=Privacy.EXTREME
        )
    )
    attendance_status: codes.AttendanceStatus | str | None = sif_field(
        spec=FieldSpec(
            wire="AttendanceStatus",
            scalar=Scalar.TOKEN,
            code=codes.AttendanceStatus,
            required=True,
            privacy=Privacy.LOW,
        )
    )
    time_in: dt.time | None = sif_field(
        spec=FieldSpec(wire="TimeIn", scalar=Scalar.TIME, nillable=True, privacy=Privacy.LOW)
    )
    time_out: dt.time | None = sif_field(
        spec=FieldSpec(wire="TimeOut", scalar=Scalar.TIME, nillable=True, privacy=Privacy.LOW)
    )
    absence_value: Decimal | None = sif_field(
        spec=FieldSpec(
            wire="AbsenceValue",
            scalar=Scalar.DECIMAL,
            minimum=0,
            maximum=1,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    attendance_note: str | None = sif_field(
        spec=FieldSpec(
            wire="AttendanceNote",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.EXTREME,
        )
    )
    local_code_list: list[LocalCode] | None = sif_field(
        spec=FieldSpec(
            wire="LocalCodeList",
            model=LocalCode,
            item="LocalCode",
            items_required=True,
            nillable=True,
            privacy=Privacy.EXTREME,
        )
    )
    sif_metadata: SifMetadata | None = sif_field(
        spec=FieldSpec(
            wire="SIF_Metadata", model=SifMetadata, nillable=True, privacy=Privacy.EXTREME
        )
    )
    sif_extended_elements: list[SifExtendedElement] | None = sif_field(
        spec=FieldSpec(
            wire="SIF_ExtendedElements",
            model=SifExtendedElement,
            item="SIF_ExtendedElement",
            nillable=True,
            privacy=Privacy.EXTREME,
        )
    )
