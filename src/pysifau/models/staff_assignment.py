# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: staff assignment."""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
from typing import ClassVar

from pysifau import codes
from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import (
    LocalCode,
    SifExtendedElement,
    SifMetadata,
    StaffActivityExtension,
    StaffSubject,
    YearLevel,
)


@dataclass(slots=True, kw_only=True, repr=False)
class StaffAssignment(SifObject):
    """SIF ``StaffAssignment``.

    This object defines information related to a staff member's assignment(s); commonly, this
    will be a school assignment.

    Attributes:
        ref_id: The GUID that uniquely identifies a particular staff assignment.
        school_info_ref_id: The ID (GUID) that identifies the school where the staff member is
            assigned.
        school_year: School year for which the information is applicable, expressed as the
            four-digit year in which the school year ends (e.g., 2007). Release 1.2 allows this
            to be optional as JobStart and EndDate allow for this Object to be used over more
            than one year.
        staff_personal_ref_id: ID (GUID) of this staff member, as represented in the
            StaffPersonal object.
        description: Short assignment description
        primary_assignment: Is this the staff member's primary assignment? Note: There must be
            one and only one instance of the object with a Yes value in this element per
            StaffMember per school year.
        job_start_date: This is the date from which the staff assignment is valid (inclusive).
        job_end_date: This is the date through which the staff assignment is valid (inclusive).
        job_fte: Full-time job equivalent ratio for this assignment. (Format is x.xx; an
            employee who is full-time and who is 50% of their time on this assignment would be
            represented as 0.50)
        job_function: The purpose of the activities as related to students.
        employment_status: Status of staff member within this school. Where a Staff member is
            employed by an organisation that covers more than one school, employment status may
            be different at each school. Not for NSSC Reporting
        staff_subject_list: Subject(s) Staff member is eligible to teach.
        staff_activity: The purpose of the Teacher's role as related to students. Equivalent to
            'JobFunction' in US Object.
        year_levels: Year level(s) that the teacher is allowed to teach.
        casual_relief_teacher: Is this teacher a casual relief teacher CRT?
        homegroup: The name of the homegroup the staff member is assigned to.
        house: The name of the house the staff member is assigned to.
        calendar_summary_list: The ID (GUID) of a calendar summary to which this Staff Member is
            associated with.
        previous_school_name: If the staff member has previously been enrolled at a school, the
            previous school name.
        available_for_timetable: Active staff that are not teaching will have "N" here, active
            staff who are teachers and are available to be rostered will have a "Y" here.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "StaffAssignment"
    sif_collection: ClassVar[str] = "StaffAssignments"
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
        spec=FieldSpec(wire="SchoolYear", scalar=Scalar.G_YEAR, nillable=True, privacy=Privacy.LOW)
    )
    staff_personal_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="StaffPersonalRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            required=True,
            privacy=Privacy.LOW,
        )
    )
    description: str | None = sif_field(
        spec=FieldSpec(
            wire="Description", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    primary_assignment: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="PrimaryAssignment",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            required=True,
            privacy=Privacy.LOW,
        )
    )
    job_start_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="JobStartDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.LOW)
    )
    job_end_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="JobEndDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.LOW)
    )
    job_fte: str | None = sif_field(
        spec=FieldSpec(
            wire="JobFTE",
            scalar=Scalar.TOKEN,
            pattern="0|1|1\\.00?|0\\.[0-9][0-9]?",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    job_function: str | None = sif_field(
        spec=FieldSpec(wire="JobFunction", scalar=Scalar.STRING, nillable=True, privacy=Privacy.LOW)
    )
    employment_status: codes.StaffStatus | str | None = sif_field(
        spec=FieldSpec(
            wire="EmploymentStatus",
            scalar=Scalar.TOKEN,
            code=codes.StaffStatus,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    staff_subject_list: list[StaffSubject] | None = sif_field(
        spec=FieldSpec(
            wire="StaffSubjectList",
            model=StaffSubject,
            item="StaffSubject",
            items_required=True,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    staff_activity: StaffActivityExtension | None = sif_field(
        spec=FieldSpec(
            wire="StaffActivity", model=StaffActivityExtension, nillable=True, privacy=Privacy.LOW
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
    casual_relief_teacher: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="CasualReliefTeacher",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    homegroup: str | None = sif_field(
        spec=FieldSpec(
            wire="Homegroup", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    house: str | None = sif_field(
        spec=FieldSpec(
            wire="House", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    calendar_summary_list: list[str] | None = sif_field(
        spec=FieldSpec(
            wire="CalendarSummaryList",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            item="CalendarSummaryRefId",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    previous_school_name: str | None = sif_field(
        spec=FieldSpec(
            wire="PreviousSchoolName",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    available_for_timetable: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="AvailableForTimetable",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
            privacy=Privacy.HIGH,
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
