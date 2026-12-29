# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: time table cell."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar

from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import LocalCode, SifExtendedElement, SifMetadata, TeacherCover


@dataclass(slots=True, kw_only=True, repr=False)
class TimeTableCell(SifObject):
    """SIF ``TimeTableCell``.

    The purpose of this object is to identify a specific cell within a particular TimeTable. A
    time table is a structure that represents all the available days and times (periods) for
    which a particular teaching group, or subject can be scheduled.

    Attributes:
        ref_id: The GUID of the TimeTableCell
        time_table_ref_id: The GUID of the TimeTable to which this Cell belongs
        time_table_subject_ref_id: The GUID of the Subject that this Cell is scheduling
        teaching_group_ref_id: The GUID of the TeachingGroup being scheduled
        room_info_ref_id: The GUID of the Resource being Scheduled
        staff_personal_ref_id: The GUID of the Staff Member being Scheduled
        time_table_local_id: Time Table Local Identifier
        subject_local_id: Subject Local Id
        teaching_group_local_id: Teaching Group
        room_number: Room number as presented to the user/application.
        staff_local_id: Staff LocalId
        day_id: Day Id
        period_id: Period Id within the Day Id
        cell_type: Type of Lesson/Session eg Teaching, Lunch etc
        school_info_ref_id: Optional, the GUID of the SchoolInfo Object if this object is known
            in the zone
        school_local_id: Optional, Local School Id
        teacher_list: A listing of the teachers assigned to the activity, and the type of
            supervision they are credited with. If no teachers are listed, the activity is
            assumed to be unsupervised.
        room_list: List of rooms in which the scheduled activity is held. Used for onsite venues
            which are represented in the source system as rooms. Can include large venues
            (ovals, library, etc), if they have been represented as rooms; source system
            practice varies.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "TimeTableCell"
    sif_collection: ClassVar[str] = "TimeTableCells"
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
    time_table_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="TimeTableRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            required=True,
            privacy=Privacy.LOW,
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
    teaching_group_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="TeachingGroupRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            required=True,
            privacy=Privacy.LOW,
        )
    )
    room_info_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="RoomInfoRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    staff_personal_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="StaffPersonalRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    time_table_local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="TimeTableLocalId",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    subject_local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="SubjectLocalId",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    teaching_group_local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="TeachingGroupLocalId",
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
    staff_local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="StaffLocalId", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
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
    cell_type: str | None = sif_field(
        spec=FieldSpec(
            wire="CellType", scalar=Scalar.NORMALIZED_STRING, required=True, privacy=Privacy.LOW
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
    school_local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="SchoolLocalId",
            scalar=Scalar.NORMALIZED_STRING,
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
