# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: student attendance collection."""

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
    SoftwareVendorInfoContainer,
    StudentAttendanceCollectionReporting,
)


@dataclass(slots=True, kw_only=True, repr=False)
class StudentAttendanceCollection(SifObject):
    """SIF ``StudentAttendanceCollection``.

    Object for Australian Government collection submission collecting Student Attendance
    Information.The Student Attendance Collection captures attendance information for each
    school location by cohort. A cohort comprises the combination of year level, gender and
    indigeneity. There are a maximum of six possible cohorts per year level (see Cohort
    attribute in table below). Data is submitted to the collection at two reporting periods
    (Semester 1 and Term 3). Student Attendance data is only captured for full-time students in
    Years 1 to 10.

    Attributes:
        ref_id: GUID for this Report. The application that owns this object is responsible for
            generating this unique Id.
        student_attendance_collection_year: Data Year
        round_code: Identifies the reference period for the collection. Schools report each
            reference period as a separate submission at different times of the school year.
        software_vendor_info: Container for elements containing information on the Software
            Product and Vendor.
        student_attendance_collection_reporting_list: A list of identifying information for the
            location reporting to STATS collection.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "StudentAttendanceCollection"
    sif_collection: ClassVar[str] = "StudentAttendanceCollections"
    sif_privacy: ClassVar[Privacy] = Privacy.HIGH
    ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="RefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            kind=Kind.ATTRIBUTE,
            required=True,
            privacy=Privacy.HIGH,
        )
    )
    student_attendance_collection_year: int | None = sif_field(
        spec=FieldSpec(
            wire="StudentAttendanceCollectionYear",
            scalar=Scalar.G_YEAR,
            required=True,
            privacy=Privacy.LOW,
        )
    )
    round_code: str | None = sif_field(
        spec=FieldSpec(
            wire="RoundCode", scalar=Scalar.NORMALIZED_STRING, required=True, privacy=Privacy.LOW
        )
    )
    software_vendor_info: SoftwareVendorInfoContainer | None = sif_field(
        spec=FieldSpec(
            wire="SoftwareVendorInfo",
            model=SoftwareVendorInfoContainer,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    student_attendance_collection_reporting_list: (
        list[StudentAttendanceCollectionReporting] | None
    ) = sif_field(
        spec=FieldSpec(
            wire="StudentAttendanceCollectionReportingList",
            model=StudentAttendanceCollectionReporting,
            item="StudentAttendanceCollectionReporting",
            items_required=True,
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
            privacy=Privacy.HIGH,
        )
    )
    sif_metadata: SifMetadata | None = sif_field(
        spec=FieldSpec(wire="SIF_Metadata", model=SifMetadata, nillable=True, privacy=Privacy.HIGH)
    )
    sif_extended_elements: list[SifExtendedElement] | None = sif_field(
        spec=FieldSpec(
            wire="SIF_ExtendedElements",
            model=SifExtendedElement,
            item="SIF_ExtendedElement",
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
