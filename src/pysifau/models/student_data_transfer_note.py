# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: student data transfer note."""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
from typing import ClassVar

from pysifau import codes
from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import (
    NCCD,
    ArrivalSchool,
    DepartureSchool,
    EducationalAssessment,
    LocalCode,
    NameOfRecord,
    NAPLANScoreWithYears,
    OtherName,
    PreviousSchool,
    SifExtendedElement,
    SifMetadata,
    STDNAttachment,
    STDNGrade,
    STDNSupportNeeds,
    VisaSubClass,
    YearLevel,
)


@dataclass(slots=True, kw_only=True, repr=False)
class StudentDataTransferNote(SifObject):
    """SIF ``StudentDataTransferNote``.

    Object for Student Data Transfer Note, to communicate student movements between schools via
    a national Student Data Transfer Exchange.

    Attributes:
        ref_id: GUID for this object. The application that owns this object is responsible for
            generating this unique Id.
        request_id: System-generated identifier for request.
        name: The name of the person. Note: Type attribute value of LGL must be used here.
        gender: The distinction "male"/"female"/"intersex"/"self-described", as reported by the
            person.
        birth_date: The person's date of birth.
        place_of_birth: The person's place of birth -- such as village, town, city, etc.
        state_of_birth: The person's state of birth.
        country_of_birth: The person's country of birth.
        australian_citizenship: Whether the person has Australian Citizenship.
        arrival_school: The school that the student is arriving to. Mandatory in an initial
            request from the arrival school.
        departure_school: The school that the student has departed from. Mandatory in an initial
            request from the arrival school.
        previous_school_list: Previous schools that the student has attended.
        naplan_score_list: Scores student has attained in most recent NAPLAN assessment, with
            test levels and years tests were administered.
        nccd_list: List of applicable disability categories for the student from the Nationally
            Consistent Collection of Data.
        followup_request: Follow-up discussion with departure school is requested. Does not
            specify reason for request.
        child_subject_to_orders: Legal orders or arrangements that give child protection
            departments some responsibility for a child's welfare or more specifically, a child
            aged 0-17 on a care and protection order or other formal arrangement, or children
            aged 18 or under who were discharged from those care and protection
            orders/arrangements. Follow-up discussion with departure school is requested.
        attendance: Student has attendance under the 80% absences threshold tracked by existing
            Commonwealth reporting. Follow-up discussion with departure school is requested.
        healthcare: Student has healthcare needs. Follow-up discussion with departure school is
            requested.
        interest_talents: Areas of interest or talent for the student.
        disciplinary_absences: Student has had disciplinary absences, whether in or out of
            school, in the last 12 months.
        individual_behaviour_management_plan: Student has an individual behaviour management
            plan.
        support_needs: Flags for student support needs.
        national_unique_student_identifier: The Commonwealth-assigned National Unique Student
            Identifier (USI) for this student.
        year_level: Year or academic level of student at departure date.
        indigenous_status: Whether or not the person identifies themselves as being of
            Aboriginal and/or Torres Strait Islander descent.
        lbote: Language Background Other Than English.
        visa_status: Visa status of student.
        other_names: Other or previous names of student.
        educational_assessment_list: List of relevant educational assesssments the student has
            undertaken, other than NAPLAN.
        student_grade_list: List of grades most recently received by student.
        latest_report_available: Is the latest student report for the student available to be
            sent.
        additional_notes: Any additional notes added to request.
        consent: Confirmation that appropriate consent has been obtained by the student's parent
            or guardian to request or share information about the student; for the departure
            school, also consent to respond to further contact from the receiving school, and
            provide information within the constraints of relevant legislation and regulations.
        stdn_attachment_list: Description of file attachments.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "StudentDataTransferNote"
    sif_collection: ClassVar[str] = "StudentDataTransferNotes"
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
    request_id: str | None = sif_field(
        spec=FieldSpec(wire="RequestID", scalar=Scalar.TOKEN, nillable=True, privacy=Privacy.HIGH)
    )
    name: NameOfRecord | None = sif_field(
        spec=FieldSpec(wire="Name", model=NameOfRecord, required=True, privacy=Privacy.HIGH)
    )
    gender: codes.SexCode | str | None = sif_field(
        spec=FieldSpec(
            wire="Gender",
            scalar=Scalar.TOKEN,
            code=codes.SexCode,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    birth_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="BirthDate", scalar=Scalar.DATE, required=True, privacy=Privacy.HIGH)
    )
    place_of_birth: str | None = sif_field(
        spec=FieldSpec(
            wire="PlaceOfBirth",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    state_of_birth: codes.StateTerritoryCode | str | None = sif_field(
        spec=FieldSpec(
            wire="StateOfBirth",
            scalar=Scalar.TOKEN,
            code=codes.StateTerritoryCode,
            open_code=True,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    country_of_birth: codes.StandardAustralianClassificationOfCountriesSACC | str | None = (
        sif_field(
            spec=FieldSpec(
                wire="CountryOfBirth",
                scalar=Scalar.TOKEN,
                code=codes.StandardAustralianClassificationOfCountriesSACC,
                required=True,
                privacy=Privacy.HIGH,
            )
        )
    )
    australian_citizenship: bool | None = sif_field(
        spec=FieldSpec(
            wire="AustralianCitizenship", scalar=Scalar.BOOLEAN, nillable=True, privacy=Privacy.HIGH
        )
    )
    arrival_school: ArrivalSchool | None = sif_field(
        spec=FieldSpec(
            wire="ArrivalSchool", model=ArrivalSchool, nillable=True, privacy=Privacy.HIGH
        )
    )
    departure_school: DepartureSchool | None = sif_field(
        spec=FieldSpec(
            wire="DepartureSchool", model=DepartureSchool, nillable=True, privacy=Privacy.HIGH
        )
    )
    previous_school_list: list[PreviousSchool] | None = sif_field(
        spec=FieldSpec(
            wire="PreviousSchoolList",
            model=PreviousSchool,
            item="PreviousSchool",
            items_required=True,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    naplan_score_list: list[NAPLANScoreWithYears] | None = sif_field(
        spec=FieldSpec(
            wire="NAPLANScoreList",
            model=NAPLANScoreWithYears,
            item="NAPLANScore",
            items_required=True,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    nccd_list: list[NCCD] | None = sif_field(
        spec=FieldSpec(
            wire="NCCDList",
            model=NCCD,
            item="NCCD",
            items_required=True,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    followup_request: bool | None = sif_field(
        spec=FieldSpec(
            wire="FollowupRequest", scalar=Scalar.BOOLEAN, nillable=True, privacy=Privacy.HIGH
        )
    )
    child_subject_to_orders: bool | None = sif_field(
        spec=FieldSpec(
            wire="ChildSubjectToOrders", scalar=Scalar.BOOLEAN, nillable=True, privacy=Privacy.HIGH
        )
    )
    attendance: bool | None = sif_field(
        spec=FieldSpec(
            wire="Attendance", scalar=Scalar.BOOLEAN, nillable=True, privacy=Privacy.HIGH
        )
    )
    healthcare: bool | None = sif_field(
        spec=FieldSpec(
            wire="Healthcare", scalar=Scalar.BOOLEAN, nillable=True, privacy=Privacy.HIGH
        )
    )
    interest_talents: str | None = sif_field(
        spec=FieldSpec(
            wire="InterestTalents",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    disciplinary_absences: bool | None = sif_field(
        spec=FieldSpec(
            wire="DisciplinaryAbsences", scalar=Scalar.BOOLEAN, nillable=True, privacy=Privacy.HIGH
        )
    )
    individual_behaviour_management_plan: bool | None = sif_field(
        spec=FieldSpec(
            wire="IndividualBehaviourManagementPlan",
            scalar=Scalar.BOOLEAN,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    support_needs: STDNSupportNeeds | None = sif_field(
        spec=FieldSpec(
            wire="SupportNeeds", model=STDNSupportNeeds, nillable=True, privacy=Privacy.HIGH
        )
    )
    national_unique_student_identifier: str | None = sif_field(
        spec=FieldSpec(
            wire="NationalUniqueStudentIdentifier",
            scalar=Scalar.TOKEN,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    year_level: YearLevel | None = sif_field(
        spec=FieldSpec(wire="YearLevel", model=YearLevel, required=True, privacy=Privacy.HIGH)
    )
    indigenous_status: codes.IndigenousStatus | str | None = sif_field(
        spec=FieldSpec(
            wire="IndigenousStatus",
            scalar=Scalar.TOKEN,
            code=codes.IndigenousStatus,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    lbote: bool | None = sif_field(
        spec=FieldSpec(wire="LBOTE", scalar=Scalar.BOOLEAN, nillable=True, privacy=Privacy.HIGH)
    )
    visa_status: VisaSubClass | None = sif_field(
        spec=FieldSpec(wire="VisaStatus", model=VisaSubClass, nillable=True, privacy=Privacy.HIGH)
    )
    other_names: list[OtherName] | None = sif_field(
        spec=FieldSpec(
            wire="OtherNames",
            model=OtherName,
            item="Name",
            items_required=True,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    educational_assessment_list: list[EducationalAssessment] | None = sif_field(
        spec=FieldSpec(
            wire="EducationalAssessmentList",
            model=EducationalAssessment,
            item="EducationalAssessment",
            items_required=True,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    student_grade_list: list[STDNGrade] | None = sif_field(
        spec=FieldSpec(
            wire="StudentGradeList",
            model=STDNGrade,
            item="StudentGrade",
            items_required=True,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    latest_report_available: bool | None = sif_field(
        spec=FieldSpec(
            wire="LatestReportAvailable", scalar=Scalar.BOOLEAN, nillable=True, privacy=Privacy.HIGH
        )
    )
    additional_notes: str | None = sif_field(
        spec=FieldSpec(
            wire="AdditionalNotes", scalar=Scalar.STRING, nillable=True, privacy=Privacy.HIGH
        )
    )
    consent: bool | None = sif_field(
        spec=FieldSpec(wire="Consent", scalar=Scalar.BOOLEAN, nillable=True, privacy=Privacy.HIGH)
    )
    stdn_attachment_list: list[STDNAttachment] | None = sif_field(
        spec=FieldSpec(
            wire="STDNAttachmentList",
            model=STDNAttachment,
            item="STDNAttachment",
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
