# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: student attendance summary."""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
from decimal import Decimal
from typing import ClassVar

from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import LocalCode, SifExtendedElement, SifMetadata


@dataclass(slots=True, kw_only=True, repr=False)
class StudentAttendanceSummary(SifObject):
    """SIF ``StudentAttendanceSummary``.

    This object provides a summary of a student's daily attendance and membership information
    for a given school during the time period between the StartDate and EndDate, inclusive. As
    such, there may be multiple instances of this object for a student in a school over the
    course of a school year.

    Attributes:
        student_attendance_summary_ref_id: An ID (GUID) for this summary of attendance
            information being reported on. This GUID would be used to form a REST URL.
        student_personal_ref_id: The ID (GUID) of the student for whom this attendance
            information is being reported.
        school_info_ref_id: The ID (GUID) of the school for which this attendance information is
            being reported.
        school_year: School year for which the information is applicable.
        start_date: Starting date of this attendance reporting period.
        end_date: Ending date of this attendance reporting period.
        start_day: Number of the school day represented in StartDate.
        end_day: Number of the school day represented in EndDate.
        fte: Full time equivalent numeric value of the student's course load during this
            attendance period, expressed in decimal form, where 1.00 represents a full time
            enrollment.
        days_attended: The number of days the student attended school when school was in session
            between the StartDate and EndDate, inclusive.
        excused_absences: The number of days the student was absent from school with a valid
            excuse when school was in session between the StartDate and EndDate, inclusive.
        unexcused_absences: The number of days the student was absent from school without a
            valid excuse when school was in session between the StartDate and EndDate,
            inclusive.
        days_tardy: The number of days the student was tardy when school was in session between
            the StartDate and EndDate, inclusive.
        days_in_membership: The number of days the student was present plus the number of days
            the student was absent when school was in session during the period between the
            StartDate and EndDate, inclusive.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "StudentAttendanceSummary"
    sif_collection: ClassVar[str] = "StudentAttendanceSummarys"
    sif_privacy: ClassVar[Privacy] = Privacy.LOW
    student_attendance_summary_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="StudentAttendanceSummaryRefId",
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
    school_year: int | None = sif_field(
        spec=FieldSpec(wire="SchoolYear", scalar=Scalar.G_YEAR, required=True, privacy=Privacy.LOW)
    )
    start_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="StartDate", scalar=Scalar.DATE, required=True, privacy=Privacy.LOW)
    )
    end_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="EndDate", scalar=Scalar.DATE, required=True, privacy=Privacy.LOW)
    )
    start_day: int | None = sif_field(
        spec=FieldSpec(
            wire="StartDay", scalar=Scalar.UNSIGNED_INT, nillable=True, privacy=Privacy.LOW
        )
    )
    end_day: int | None = sif_field(
        spec=FieldSpec(
            wire="EndDay", scalar=Scalar.UNSIGNED_INT, nillable=True, privacy=Privacy.LOW
        )
    )
    fte: str | None = sif_field(
        spec=FieldSpec(
            wire="FTE",
            scalar=Scalar.TOKEN,
            pattern="0|1|1\\.00?|0\\.[0-9][0-9]?",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    days_attended: Decimal | None = sif_field(
        spec=FieldSpec(
            wire="DaysAttended", scalar=Scalar.DECIMAL, required=True, privacy=Privacy.LOW
        )
    )
    excused_absences: Decimal | None = sif_field(
        spec=FieldSpec(
            wire="ExcusedAbsences", scalar=Scalar.DECIMAL, required=True, privacy=Privacy.LOW
        )
    )
    unexcused_absences: Decimal | None = sif_field(
        spec=FieldSpec(
            wire="UnexcusedAbsences", scalar=Scalar.DECIMAL, required=True, privacy=Privacy.LOW
        )
    )
    days_tardy: Decimal | None = sif_field(
        spec=FieldSpec(wire="DaysTardy", scalar=Scalar.DECIMAL, nillable=True, privacy=Privacy.LOW)
    )
    days_in_membership: Decimal | None = sif_field(
        spec=FieldSpec(
            wire="DaysInMembership", scalar=Scalar.DECIMAL, required=True, privacy=Privacy.LOW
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
