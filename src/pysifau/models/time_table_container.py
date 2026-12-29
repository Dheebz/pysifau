# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: time table container."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar

from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import (
    LocalCode,
    SifExtendedElement,
    SifMetadata,
    TeachingGroupSchedule,
    TimeTableSchedule,
    TimeTableScheduleCell,
)


@dataclass(slots=True, kw_only=True, repr=False)
class TimeTableContainer(SifObject):
    """SIF ``TimeTableContainer``.

    This object has been proposed as part of a solution for issues raised with the transmission
    of timetable information where the software vendor producing the cyclic timetable is not the
    source of truth for ongoing publishing. e.g. not the endpoint provider.

    Attributes:
        ref_id: GUID that identifies this TimeTable Container.
        time_table_schedule: SIF ``TimeTableSchedule``.
        time_table_schedule_cell_list: All the TimeTable Cells that belong to this TimeTable.
        teaching_group_schedule_list: All the Teaching Groups that belong to this TimeTable.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "TimeTableContainer"
    sif_collection: ClassVar[str] = "TimeTableContainers"
    sif_privacy: ClassVar[Privacy] = Privacy.MEDIUM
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
    time_table_schedule: TimeTableSchedule | None = sif_field(
        spec=FieldSpec(
            wire="TimeTableSchedule", model=TimeTableSchedule, nillable=True, privacy=Privacy.LOW
        )
    )
    time_table_schedule_cell_list: list[TimeTableScheduleCell] | None = sif_field(
        spec=FieldSpec(
            wire="TimeTableScheduleCellList",
            model=TimeTableScheduleCell,
            item="TimeTableScheduleCell",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    teaching_group_schedule_list: TeachingGroupSchedule | None = sif_field(
        spec=FieldSpec(
            wire="TeachingGroupScheduleList",
            model=TeachingGroupSchedule,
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
