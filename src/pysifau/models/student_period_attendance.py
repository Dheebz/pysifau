# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: student period attendance."""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
from typing import ClassVar

from pysifau import codes
from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import (
    AttendanceCode,
    AuditInfo,
    LocalCode,
    SifExtendedElement,
    SifMetadata,
)


@dataclass(slots=True, kw_only=True, repr=False)
class StudentPeriodAttendance(SifObject):
    """SIF ``StudentPeriodAttendance``.

    This object allows recording of period level attendance for a student. The Australian
    StudentPeriodAttendance object differs to the US StudentPeriodAttendance object in the
    following ways: Student Period Attendance object is usually linked to a SessionInfo object
    (see below), but it is possible, for simple period attendance packages, to not link period
    attendance to a session or timetable.There will be one provider of the
    StudentPeriodAttendance within a SIF Zone in Australia. The US, in contrast, has specified
    objects and events to allow for multiple providers of the StudentPeriodAttendance object in
    a zone.

    Attributes:
        ref_id: The ID (GUID) assigned to uniquely identify this attendance record.
        student_personal_ref_id: The GUID of the student that this attendance applies to.
        school_info_ref_id: The school where the attendance was recorded. Somewhat redundant,
            needed for requests.
        date: The date of the attendance event.
        session_info_ref_id: The GUID of the session that this attendance applies to.
        scheduled_activity_ref_id: The GUID of the ScheduledActivity Object attendance applies
            to.
        timetable_period: The period within which attendance is being reported, e.g. "4D".
        time_in: The time the student entered or returned to this class.
        time_out: The time the student left this class.
        attendance_code: Code that describes the absence or attendance
        attendance_status: Approved or Unapproved status of this attendance code.
        school_year: School year for which this enrollment is applicable, expressed as the
            four-digit year in which the school year ends (e.g. 2007).
        audit_info: An audit trail to help determine who entered this attendance event and when.
        attendance_comment: This element contains the comments that are relevant to this
            attendance record.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "StudentPeriodAttendance"
    sif_collection: ClassVar[str] = "StudentPeriodAttendances"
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
    session_info_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="SessionInfoRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.LOW,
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
    timetable_period: str | None = sif_field(
        spec=FieldSpec(
            wire="TimetablePeriod",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    time_in: dt.time | None = sif_field(
        spec=FieldSpec(wire="TimeIn", scalar=Scalar.TIME, nillable=True, privacy=Privacy.LOW)
    )
    time_out: dt.time | None = sif_field(
        spec=FieldSpec(wire="TimeOut", scalar=Scalar.TIME, nillable=True, privacy=Privacy.LOW)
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
    school_year: int | None = sif_field(
        spec=FieldSpec(wire="SchoolYear", scalar=Scalar.G_YEAR, nillable=True, privacy=Privacy.LOW)
    )
    audit_info: AuditInfo | None = sif_field(
        spec=FieldSpec(wire="AuditInfo", model=AuditInfo, nillable=True, privacy=Privacy.LOW)
    )
    attendance_comment: str | None = sif_field(
        spec=FieldSpec(
            wire="AttendanceComment", scalar=Scalar.STRING, nillable=True, privacy=Privacy.EXTREME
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
