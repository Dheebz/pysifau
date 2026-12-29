# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: time table subject."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from typing import ClassVar

from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import (
    LocalCode,
    OtherCode,
    SifExtendedElement,
    SifMetadata,
    YearLevel,
    YearRange,
)


@dataclass(slots=True, kw_only=True, repr=False)
class TimeTableSubject(SifObject):
    """SIF ``TimeTableSubject``.

    This purpose of this object is to define and communicate the subject or distinct piece of
    curriculum that needs to be scheduled by the time table generator. This is a new object
    proposed to meet SIF-AU needs. Reviews of the existing specifications identified two
    relevant objects - SchoolCourseInfo, defined in SIF US 2.2 specification and SchoolGroup,
    defined within the SIF UK 1.1 specification. These objects appear to have some similar
    context but seem overly complex considering that Australian requirements, which are limited
    to the Student Administration System or Curriculum Delivery System providing base
    information to the Time Tabling application about what curriculum offerings are being
    proposed. When this data is sent in a Request/Response only those subjects that are relevant
    to be scheduled (or active), should be sent to the TimeTabling application.

    Attributes:
        ref_id: GUID that identifies this TimeTableSubject.
        subject_local_id: SubjectLocalID - Distinct piece of curriculum that is to be scheduled.
        academic_year: Subject Year Level. Either AcademicYear or AcademicYearRange must be
            provided.
        academic_year_range: Range of Academic Years subject spans. Either AcademicYear or
            AcademicYearRange must be provided.
        course_local_id: Local Course Id, if associated with a Course.
        school_course_info_ref_id: The GUID of the SchoolCourseInfo object.
        faculty: Faculty
        subject_short_name: SubjectShortName
        subject_long_name: SubjectLongName
        subject_type: Core or Elective or ?
        proposed_max_class_size: Suggested maximum class size for this subject.
        proposed_min_class_size: Suggested minimum class size for this subject.
        school_info_ref_id: Optional the GUID of the SchoolInfo Object if this object is known
            in the zone.
        school_local_id: Optional Local School Id
        semester: Semester, Term, or Quarter subject offered.
        school_year: School year for which the information is applicable, expressed as the
            four-digit year in which the school year ends (e.g., "2007").
        other_code_list: Any other codes this subject is known by; eg VASS code for VCE in Vic.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "TimeTableSubject"
    sif_collection: ClassVar[str] = "TimeTableSubjects"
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
    subject_local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="SubjectLocalId",
            scalar=Scalar.NORMALIZED_STRING,
            required=True,
            privacy=Privacy.LOW,
        )
    )
    academic_year: YearLevel | None = sif_field(
        spec=FieldSpec(wire="AcademicYear", model=YearLevel, nillable=True, privacy=Privacy.LOW)
    )
    academic_year_range: YearRange | None = sif_field(
        spec=FieldSpec(
            wire="AcademicYearRange", model=YearRange, nillable=True, privacy=Privacy.LOW
        )
    )
    course_local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="CourseLocalId",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    school_course_info_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="SchoolCourseInfoRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    faculty: str | None = sif_field(
        spec=FieldSpec(
            wire="Faculty", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    subject_short_name: str | None = sif_field(
        spec=FieldSpec(
            wire="SubjectShortName",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    subject_long_name: str | None = sif_field(
        spec=FieldSpec(
            wire="SubjectLongName",
            scalar=Scalar.NORMALIZED_STRING,
            required=True,
            privacy=Privacy.LOW,
        )
    )
    subject_type: str | None = sif_field(
        spec=FieldSpec(
            wire="SubjectType", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    proposed_max_class_size: Decimal | None = sif_field(
        spec=FieldSpec(
            wire="ProposedMaxClassSize", scalar=Scalar.DECIMAL, nillable=True, privacy=Privacy.LOW
        )
    )
    proposed_min_class_size: Decimal | None = sif_field(
        spec=FieldSpec(
            wire="ProposedMinClassSize", scalar=Scalar.DECIMAL, nillable=True, privacy=Privacy.LOW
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
    semester: int | None = sif_field(
        spec=FieldSpec(
            wire="Semester", scalar=Scalar.UNSIGNED_INT, nillable=True, privacy=Privacy.LOW
        )
    )
    school_year: int | None = sif_field(
        spec=FieldSpec(wire="SchoolYear", scalar=Scalar.G_YEAR, nillable=True, privacy=Privacy.LOW)
    )
    other_code_list: list[OtherCode] | None = sif_field(
        spec=FieldSpec(
            wire="OtherCodeList",
            model=OtherCode,
            item="OtherCode",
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
