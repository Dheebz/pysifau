# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: student school enrollment."""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
from typing import ClassVar

from pysifau import codes
from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifModel, SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import (
    CatchmentStatusContainer,
    Homeroom,
    LocalCode,
    PromotionInfo,
    PublishingPermission,
    SifExtendedElement,
    SifMetadata,
    StaffRefId,
    StudentEntryContainer,
    StudentExitContainer,
    StudentExitStatusContainer,
    StudentGroup,
    StudentSubjectChoice,
    TravelDetailsContainer,
    YearLevel,
)


@dataclass(slots=True, kw_only=True, repr=False)
class Calendar(SifModel):
    """SIF ``Calendar``.

    The calendar assigned to this enrollment.

    Attributes:
        sif_ref_object: The name of the object referenced.
        value: The text of the element.
    """

    sif_ref_object: codes.CalendarSifRefObject | str | None = sif_field(
        spec=FieldSpec(
            wire="SIF_RefObject",
            scalar=Scalar.TOKEN,
            code=codes.CalendarSifRefObject,
            kind=Kind.ATTRIBUTE,
            required=True,
            privacy=Privacy.LOW,
        )
    )
    value: str | None = sif_field(
        spec=FieldSpec(
            wire="",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            kind=Kind.TEXT,
            required=True,
        )
    )


@dataclass(slots=True, kw_only=True, repr=False)
class StudentSchoolEnrollment(SifObject):
    """SIF ``StudentSchoolEnrollment``.

    This object defines information related to a student's enrollment. StudentSchoolEnrollment
    has typically been for one school year, however from 3.4.8, advice is that instances MAY
    span multiple school years. Due to this change, SchoolYear will now become optional.
    EntryDate and ExitDate will define the length of the particular school enrollment.

    Attributes:
        ref_id: The ID (GUID) that uniquely identifies a particular enrollment.
        student_personal_ref_id: The ID (GUID) of the student to whom this information is
            linked.
        school_info_ref_id: The ID (GUID) of the school to which this enrollment applies.
        membership_type: The type of this enrollment as it relates to the school identified in
            SchoolInfoRefId.
        local_id: The locally-assigned identifier for this student enrollment.
        time_frame: The timeframe of the enrollment based on the SIF_Date of last publication.
            For events, it is determined as of the date the event is generated. For requests and
            responses, it is calculated based on the date of the request.
        school_year: School year for which this enrollment is applicable, expressed as the
            four-digit year in which the school year ends (e.g. 2007). StudentSchoolEnrollment
            instances must not span multiple school years.
        intended_entry_date: The date when an enrollment is planned to be valid; this may be
            distinct from the actual entry date.
        entry_date: The date from when this enrollment is valid.
        entry_type: Container elements for EntryType information
        year_level: Year or academic level of student.
        homeroom: Homeroom for this enrollment.
        advisor: Staff member assigned as an advisor.
        counselor: Staff member assigned as counselor.
        homegroup: The name of the homegroup the student enrollment belongs to.
        acara_school_id: ACARA School Id.
        class_code: The name of the class code the student belongs to, for the purposes of
            NAPLAN registration.
        test_level: Values: 3,5,7,9. The test level that the student is registering for.
        reporting_school: Is this the school to which student's report is to be made available?
        house: The name of the house the student belongs to.
        individual_learning_plan: Does this student have an individual learning plan in place?
        calendar: The calendar assigned to this enrollment.
        exit_date: The last school calendar day of this enrollment. If the student has exited
            the school or the enrollment has a RecordClosureReason, ExitDate must have a value.
        exit_status: Container element for exit status codes.
        exit_type: The type of exit for this enrollment.
        fte: Full-time equivalent numeric value of the student's course load during this
            enrollment, expressed in decimal form, where 1.00 represents a full-time enrollment.
        ftpt_status: An indication of whether the student is enrolled full time or part time.
        ffpos: Enrolled Full-fee Paying Overseas Student (FFPOS) Status. Enrolment Frame Element
            10 NSCC Collection.
        catchment_status: Container element for location of an individual's legal residence
            relative to (within or outside) the boundaries of the school for this enrolment.
            Enrolment Catchment Status.
        record_closure_reason: The reason why this enrollment was closed. The EndOfYear option
            must be used to convey status change due to rollover activity.
        promotion_info: Information on a student's promotion, retention, or demotion related to
            this enrollment instance.
        previous_school: If the student has previously been enrolled at a school, i.e. student
            is transferring, the previous school number.
        previous_school_name: If the student has previously been enrolled at a school, i.e.
            student is transferring, the previous school name.
        destination_school: If the student has exited the school, the local id of the school to
            which the student has transferred to.
        destination_school_name: If the student has exited the school, the school name to which
            the student has transferred to, or is transferring to.
        student_subject_choice_list: List of Student Subject Choices where available.
        started_at_school_date: First date the student was enrolled at this school if known.
        student_group_list: List of groups that this student is a member of.
        publishing_permission_list: List of permissions applicable in general to publication of
            materials relating to the student.
        disability_level_of_adjustment: Level of Adjustment made for a student's disability.
        disability_category: Category of a student's disability.
        census_age: Age of the Student. Calculated for Non-gov Census reporting.
        distance_education_student: Is this student a Distance Education Student for Non-gov
            Census reporting.
        boarding_status: Is this student a Boarding or Day Student for AG Collection reporting?
        international_student: Is this student classified as an International Student?
        travel_details: Information on a student's travel to and from school.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "StudentSchoolEnrollment"
    sif_collection: ClassVar[str] = "StudentSchoolEnrollments"
    sif_privacy: ClassVar[Privacy] = Privacy.HIGH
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
    membership_type: codes.SchoolEnrollmentType | str | None = sif_field(
        spec=FieldSpec(
            wire="MembershipType",
            scalar=Scalar.TOKEN,
            code=codes.SchoolEnrollmentType,
            required=True,
            privacy=Privacy.LOW,
        )
    )
    local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="LocalId", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    time_frame: codes.EnrollmentTimeFrame | str | None = sif_field(
        spec=FieldSpec(
            wire="TimeFrame",
            scalar=Scalar.TOKEN,
            code=codes.EnrollmentTimeFrame,
            required=True,
            privacy=Privacy.LOW,
        )
    )
    school_year: int | None = sif_field(
        spec=FieldSpec(wire="SchoolYear", scalar=Scalar.G_YEAR, required=True, privacy=Privacy.LOW)
    )
    intended_entry_date: dt.date | None = sif_field(
        spec=FieldSpec(
            wire="IntendedEntryDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.LOW
        )
    )
    entry_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="EntryDate", scalar=Scalar.DATE, required=True, privacy=Privacy.LOW)
    )
    entry_type: StudentEntryContainer | None = sif_field(
        spec=FieldSpec(
            wire="EntryType", model=StudentEntryContainer, nillable=True, privacy=Privacy.LOW
        )
    )
    year_level: YearLevel | None = sif_field(
        spec=FieldSpec(wire="YearLevel", model=YearLevel, nillable=True, privacy=Privacy.LOW)
    )
    homeroom: Homeroom | None = sif_field(
        spec=FieldSpec(wire="Homeroom", model=Homeroom, nillable=True, privacy=Privacy.LOW)
    )
    advisor: StaffRefId | None = sif_field(
        spec=FieldSpec(wire="Advisor", model=StaffRefId, nillable=True, privacy=Privacy.LOW)
    )
    counselor: StaffRefId | None = sif_field(
        spec=FieldSpec(wire="Counselor", model=StaffRefId, nillable=True, privacy=Privacy.LOW)
    )
    homegroup: str | None = sif_field(
        spec=FieldSpec(
            wire="Homegroup", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    acara_school_id: str | None = sif_field(
        spec=FieldSpec(
            wire="ACARASchoolId",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    class_code: str | None = sif_field(
        spec=FieldSpec(
            wire="ClassCode", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    test_level: YearLevel | None = sif_field(
        spec=FieldSpec(wire="TestLevel", model=YearLevel, nillable=True, privacy=Privacy.LOW)
    )
    reporting_school: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="ReportingSchool",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    house: str | None = sif_field(
        spec=FieldSpec(
            wire="House", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    individual_learning_plan: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="IndividualLearningPlan",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
            privacy=Privacy.MEDIUM,
        )
    )
    calendar: Calendar | None = sif_field(
        spec=FieldSpec(wire="Calendar", model=Calendar, nillable=True, privacy=Privacy.LOW)
    )
    exit_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="ExitDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.LOW)
    )
    exit_status: StudentExitStatusContainer | None = sif_field(
        spec=FieldSpec(
            wire="ExitStatus", model=StudentExitStatusContainer, nillable=True, privacy=Privacy.HIGH
        )
    )
    exit_type: StudentExitContainer | None = sif_field(
        spec=FieldSpec(
            wire="ExitType", model=StudentExitContainer, nillable=True, privacy=Privacy.HIGH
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
    ftpt_status: codes.FTPTStatusCode | str | None = sif_field(
        spec=FieldSpec(
            wire="FTPTStatus",
            scalar=Scalar.TOKEN,
            code=codes.FTPTStatusCode,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    ffpos: codes.FFPOSStatusCode | str | None = sif_field(
        spec=FieldSpec(
            wire="FFPOS",
            scalar=Scalar.TOKEN,
            code=codes.FFPOSStatusCode,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    catchment_status: CatchmentStatusContainer | None = sif_field(
        spec=FieldSpec(
            wire="CatchmentStatus",
            model=CatchmentStatusContainer,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    record_closure_reason: codes.StudentSchoolEnrollmentRecordClosureReason | str | None = (
        sif_field(
            spec=FieldSpec(
                wire="RecordClosureReason",
                scalar=Scalar.TOKEN,
                code=codes.StudentSchoolEnrollmentRecordClosureReason,
                nillable=True,
                privacy=Privacy.HIGH,
            )
        )
    )
    promotion_info: PromotionInfo | None = sif_field(
        spec=FieldSpec(
            wire="PromotionInfo", model=PromotionInfo, nillable=True, privacy=Privacy.MEDIUM
        )
    )
    previous_school: str | None = sif_field(
        spec=FieldSpec(
            wire="PreviousSchool",
            scalar=Scalar.NORMALIZED_STRING,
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
    destination_school: str | None = sif_field(
        spec=FieldSpec(
            wire="DestinationSchool",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    destination_school_name: str | None = sif_field(
        spec=FieldSpec(
            wire="DestinationSchoolName",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    student_subject_choice_list: list[StudentSubjectChoice] | None = sif_field(
        spec=FieldSpec(
            wire="StudentSubjectChoiceList",
            model=StudentSubjectChoice,
            item="StudentSubjectChoice",
            items_required=True,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    started_at_school_date: dt.date | None = sif_field(
        spec=FieldSpec(
            wire="StartedAtSchoolDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.LOW
        )
    )
    student_group_list: list[StudentGroup] | None = sif_field(
        spec=FieldSpec(
            wire="StudentGroupList",
            model=StudentGroup,
            item="StudentGroup",
            nillable=True,
            privacy=Privacy.MEDIUM,
        )
    )
    publishing_permission_list: list[PublishingPermission] | None = sif_field(
        spec=FieldSpec(
            wire="PublishingPermissionList",
            model=PublishingPermission,
            item="PublishingPermission",
            nillable=True,
            privacy=Privacy.MEDIUM,
        )
    )
    disability_level_of_adjustment: codes.NCCDAdjustment | str | None = sif_field(
        spec=FieldSpec(
            wire="DisabilityLevelOfAdjustment",
            scalar=Scalar.TOKEN,
            code=codes.NCCDAdjustment,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    disability_category: codes.NCCDDisability | str | None = sif_field(
        spec=FieldSpec(
            wire="DisabilityCategory",
            scalar=Scalar.TOKEN,
            code=codes.NCCDDisability,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    census_age: int | None = sif_field(
        spec=FieldSpec(
            wire="CensusAge", scalar=Scalar.UNSIGNED_INT, nillable=True, privacy=Privacy.HIGH
        )
    )
    distance_education_student: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="DistanceEducationStudent",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    boarding_status: codes.Boarding | str | None = sif_field(
        spec=FieldSpec(
            wire="BoardingStatus",
            scalar=Scalar.TOKEN,
            code=codes.Boarding,
            nillable=True,
            privacy=Privacy.MEDIUM,
        )
    )
    international_student: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="InternationalStudent",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    travel_details: TravelDetailsContainer | None = sif_field(
        spec=FieldSpec(
            wire="TravelDetails", model=TravelDetailsContainer, nillable=True, privacy=Privacy.HIGH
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
