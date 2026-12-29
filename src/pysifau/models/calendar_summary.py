# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: calendar summary."""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
from typing import ClassVar

from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import LocalCode, SifExtendedElement, SifMetadata, YearLevel


@dataclass(slots=True, kw_only=True, repr=False)
class CalendarSummary(SifObject):
    """SIF ``CalendarSummary``.

    This object provides a summary of a school's calendar information for a given school year. A
    school may have more than one calendar per school year (e.g., one calendar for Kindergarten
    students, one for special education students, one for seniors, or one for each calendar
    track), and each may have different days in session, start and end dates, minutes per day,
    instructional minutes, etc.

    Attributes:
        ref_id: The ID (GUID) of the calendar to which this information relates.
        school_info_ref_id: The ID (GUID) of the school for which this calendar information is
            being reported.
        school_year: School year for which the information is applicable, expressed as the
            four-digit year in which the school year ends (e.g., "2007").
        local_id: The locally assigned identifier for this calendar.
        description: Textual description of the school calendar.
        days_in_session: The total number of days that the school was or is anticipated to be in
            session during the school year. Also included are days on which the education
            institution facility is closed and the student body as a whole is engaged in planned
            activities off-campus under the guidance and direction of staff members.
        start_date: The first calendar date, whether or not instruction was provided. If both
            CalendarSummary and CalendarDate objects are supported, StartDate must be the date
            of the first chronological instance of CalendarDate for the school's calendar.
        end_date: The last calendar date, whether or not instruction was provided. If both
            CalendarSummary and CalendarDate objects are supported, EndDate must be the last
            chronological instance of CalendarDate for the school's calendar.
        first_instruction_date: The first day of student instruction.
        last_instruction_date: The last day of student instruction (including days or times that
            students are present for purposes of testing and/or evaluation, but not including
            whole or part-days whose sole purposes is for distribution of report cards).
        graduation_date: Date of graduation ceremony.
        instructional_minutes: The total number of instructional minutes for this calendar for
            the school year.
        minutes_per_day: The number of minutes in the day in which the school is normally in
            session.
        year_levels: Collection of year levels applicable to this school calendar.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "CalendarSummary"
    sif_collection: ClassVar[str] = "CalendarSummarys"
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
    school_year: int | None = sif_field(
        spec=FieldSpec(wire="SchoolYear", scalar=Scalar.G_YEAR, required=True, privacy=Privacy.LOW)
    )
    local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="LocalId", scalar=Scalar.NORMALIZED_STRING, required=True, privacy=Privacy.LOW
        )
    )
    description: str | None = sif_field(
        spec=FieldSpec(wire="Description", scalar=Scalar.STRING, nillable=True, privacy=Privacy.LOW)
    )
    days_in_session: int | None = sif_field(
        spec=FieldSpec(
            wire="DaysInSession", scalar=Scalar.UNSIGNED_INT, required=True, privacy=Privacy.LOW
        )
    )
    start_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="StartDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.LOW)
    )
    end_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="EndDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.LOW)
    )
    first_instruction_date: dt.date | None = sif_field(
        spec=FieldSpec(
            wire="FirstInstructionDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.LOW
        )
    )
    last_instruction_date: dt.date | None = sif_field(
        spec=FieldSpec(
            wire="LastInstructionDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.LOW
        )
    )
    graduation_date: str | None = sif_field(
        spec=FieldSpec(
            wire="GraduationDate", scalar=Scalar.PARTIAL_DATE, nillable=True, privacy=Privacy.LOW
        )
    )
    instructional_minutes: int | None = sif_field(
        spec=FieldSpec(
            wire="InstructionalMinutes",
            scalar=Scalar.UNSIGNED_INT,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    minutes_per_day: int | None = sif_field(
        spec=FieldSpec(
            wire="MinutesPerDay", scalar=Scalar.UNSIGNED_INT, nillable=True, privacy=Privacy.LOW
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
