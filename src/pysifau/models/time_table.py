# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: time table."""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
from typing import ClassVar

from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import LocalCode, SifExtendedElement, SifMetadata, TimeTableDay


@dataclass(slots=True, kw_only=True, repr=False)
class TimeTable(SifObject):
    """SIF ``TimeTable``.

    The purpose of this object is to define a schedule or Time Table structure/skeleton for the
    school. The Time Table is produced by the Time Tabling software. Once the Time Table is
    produced, the time tabling software creates the schedule based on business rules and
    constraints to fit into the time table structure.

    Attributes:
        ref_id: GUID that identifies this TimeTable object.
        school_info_ref_id: Optional, the GUID of the SchoolInfo Object if this object is known
            in the zone.
        school_year: School year for which the information is applicable, expressed as the
            four-digit year in which the school year ends (e.g., "2007").
        local_id: Local TimeTable ID
        title: Unique Name of the proposed Time Table
        days_per_cycle: Max Number of days per Time Table cycle
        periods_per_day: Max Number of periods per Time Table Day
        teaching_periods_per_day: Teaching periods per day if different to PeriodsPerDay
        school_local_id: Optional Local School Id
        school_name: The school name in plain text.
        time_table_creation_date: Date Schedule was created or last edited.
        start_date: First day of TimeTable.
        end_date: Last day of the TimeTable.
        time_table_day_list: Container for TimeTableDays in Schedule
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "TimeTable"
    sif_collection: ClassVar[str] = "TimeTables"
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
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    school_year: int | None = sif_field(
        spec=FieldSpec(wire="SchoolYear", scalar=Scalar.G_YEAR, required=True, privacy=Privacy.LOW)
    )
    local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="LocalId", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    title: str | None = sif_field(
        spec=FieldSpec(
            wire="Title", scalar=Scalar.NORMALIZED_STRING, required=True, privacy=Privacy.LOW
        )
    )
    days_per_cycle: int | None = sif_field(
        spec=FieldSpec(
            wire="DaysPerCycle", scalar=Scalar.UNSIGNED_INT, required=True, privacy=Privacy.LOW
        )
    )
    periods_per_day: int | None = sif_field(
        spec=FieldSpec(
            wire="PeriodsPerDay", scalar=Scalar.UNSIGNED_INT, required=True, privacy=Privacy.LOW
        )
    )
    teaching_periods_per_day: int | None = sif_field(
        spec=FieldSpec(
            wire="TeachingPeriodsPerDay",
            scalar=Scalar.UNSIGNED_INT,
            nillable=True,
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
    school_name: str | None = sif_field(
        spec=FieldSpec(
            wire="SchoolName", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    time_table_creation_date: dt.date | None = sif_field(
        spec=FieldSpec(
            wire="TimeTableCreationDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.LOW
        )
    )
    start_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="StartDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.LOW)
    )
    end_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="EndDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.LOW)
    )
    time_table_day_list: list[TimeTableDay] | None = sif_field(
        spec=FieldSpec(
            wire="TimeTableDayList",
            model=TimeTableDay,
            item="TimeTableDay",
            items_required=True,
            required=True,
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
