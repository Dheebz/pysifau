# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: student personal."""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
from typing import ClassVar

from pysifau import codes
from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import (
    AlertMessage,
    ElectronicId,
    LocalCode,
    MedicalAlertMessage,
    OtherId,
    PersonInfo,
    SifExtendedElement,
    SifMetadata,
    StudentMostRecentContainer,
)


@dataclass(slots=True, kw_only=True, repr=False)
class StudentPersonal(SifObject):
    """SIF ``StudentPersonal``.

    This object contains all the personal information related to the student.

    Attributes:
        ref_id: The GUID of the student.
        alert_messages: A list of Alert message/s associated with the student.
        medical_alert_messages: A list of Medical alert/s associated with the student.
        local_id: The locally-assigned identifier for this student.
        state_province_id: The state-assigned identifier for this student.
        national_unique_student_identifier: The Commonwealth-assigned National Unique Student
            Identifier (USI) for this student.
        electronic_id_list: Electronic identifier(s) associated with this entity.
        other_id_list: Lists all "other" identifiers associated with the student.
        person_info: Personal Information
        projected_graduation_year: Currently projected graduation year.
        on_time_graduation_year: First projected graduation year, usually determined when
            student is accepted into 9th grade.
        graduation_date: Date student officially graduated from secondary education.
        most_recent: Container for elements reflecting the most recent enrollment of a student.
            If the student is currently enrolled in the district, the elements contain current
            information.
        acceptable_use_policy: Does the student have a current signed Acceptable Use Policy
            document for system access?
        gifted_talented: Is the student in Gifted/Talented programs?
        economic_disadvantage: Does the student meet the State criteria for classification as
            having an economic disadvantage?
        esl: Does the student meet 'English as a Second Language Criteria'?
        esl_date_assessed: Date ESL eligibility was assessed. Having access to the date the last
            ESL assessment took place enables a school or the department to initiate a new
            assessment if required.
        young_carers_role: Is the student a carer of other family members?
        disability: Does the student have funding for disability?
        category_of_disability: Category of disability for a student.
        integration_aide: Does the Student require an Integration Aide?
        education_support: Is the student in receipt of education support?
        home_schooled_student: Student is not attending any school registered in the Australian
            School List. Mandatory if true.
        independent_student: Student is living independently of any parent, guardian or carer,
            is able to make decisions on their own behalf, and is responsible for their own
            education.
        sensitive: For local use by jurisdictions where a court order, custody order or other
            restriction or risk exists and the student's record needs to be treated sensitively
            as restrictions on use apply.
        offline_delivery: Note that the student is unable to sit an assessment via an online
            delivery mode.
        esl_support: Is the student in receipt of ESL support?
        pre_primary_education: Care prior to kinder enrolment (eg. Family day care/home/extended
            care etc).
        pre_primary_education_hours: Hours of attendance at care prior to kinder enrolment
        first_au_school_enrollment: Date of the first enrolment in an Australian School
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "StudentPersonal"
    sif_collection: ClassVar[str] = "StudentPersonals"
    sif_privacy: ClassVar[Privacy] = Privacy.EXTREME
    ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="RefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            kind=Kind.ATTRIBUTE,
            required=True,
            privacy=Privacy.MEDIUM,
        )
    )
    alert_messages: list[AlertMessage] | None = sif_field(
        spec=FieldSpec(
            wire="AlertMessages",
            model=AlertMessage,
            item="AlertMessage",
            items_required=True,
            nillable=True,
            privacy=Privacy.EXTREME,
        )
    )
    medical_alert_messages: list[MedicalAlertMessage] | None = sif_field(
        spec=FieldSpec(
            wire="MedicalAlertMessages",
            model=MedicalAlertMessage,
            item="MedicalAlertMessage",
            items_required=True,
            nillable=True,
            privacy=Privacy.EXTREME,
        )
    )
    local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="LocalId", scalar=Scalar.NORMALIZED_STRING, required=True, privacy=Privacy.MEDIUM
        )
    )
    state_province_id: str | None = sif_field(
        spec=FieldSpec(
            wire="StateProvinceId",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.HIGH,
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
    electronic_id_list: list[ElectronicId] | None = sif_field(
        spec=FieldSpec(
            wire="ElectronicIdList",
            model=ElectronicId,
            item="ElectronicId",
            items_required=True,
            nillable=True,
            privacy=Privacy.MEDIUM,
        )
    )
    other_id_list: list[OtherId] | None = sif_field(
        spec=FieldSpec(
            wire="OtherIdList",
            model=OtherId,
            item="OtherId",
            items_required=True,
            nillable=True,
            privacy=Privacy.MEDIUM,
        )
    )
    person_info: PersonInfo | None = sif_field(
        spec=FieldSpec(wire="PersonInfo", model=PersonInfo, required=True, privacy=Privacy.HIGH)
    )
    projected_graduation_year: int | None = sif_field(
        spec=FieldSpec(
            wire="ProjectedGraduationYear", scalar=Scalar.G_YEAR, nillable=True, privacy=Privacy.LOW
        )
    )
    on_time_graduation_year: int | None = sif_field(
        spec=FieldSpec(
            wire="OnTimeGraduationYear", scalar=Scalar.G_YEAR, nillable=True, privacy=Privacy.LOW
        )
    )
    graduation_date: str | None = sif_field(
        spec=FieldSpec(
            wire="GraduationDate", scalar=Scalar.PARTIAL_DATE, nillable=True, privacy=Privacy.LOW
        )
    )
    most_recent: StudentMostRecentContainer | None = sif_field(
        spec=FieldSpec(
            wire="MostRecent",
            model=StudentMostRecentContainer,
            nillable=True,
            privacy=Privacy.MEDIUM,
        )
    )
    acceptable_use_policy: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="AcceptableUsePolicy",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    gifted_talented: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="GiftedTalented",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    economic_disadvantage: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="EconomicDisadvantage",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    esl: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="ESL",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    esl_date_assessed: dt.date | None = sif_field(
        spec=FieldSpec(
            wire="ESLDateAssessed", scalar=Scalar.DATE, nillable=True, privacy=Privacy.MEDIUM
        )
    )
    young_carers_role: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="YoungCarersRole",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    disability: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="Disability",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    category_of_disability: codes.NCCDDisability | str | None = sif_field(
        spec=FieldSpec(
            wire="CategoryOfDisability",
            scalar=Scalar.TOKEN,
            code=codes.NCCDDisability,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    integration_aide: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="IntegrationAide",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    education_support: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="EducationSupport",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    home_schooled_student: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="HomeSchooledStudent",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
            privacy=Privacy.MEDIUM,
        )
    )
    independent_student: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="IndependentStudent",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
            privacy=Privacy.MEDIUM,
        )
    )
    sensitive: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="Sensitive",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    offline_delivery: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="OfflineDelivery",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    esl_support: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="ESLSupport",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    pre_primary_education: str | None = sif_field(
        spec=FieldSpec(
            wire="PrePrimaryEducation",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    pre_primary_education_hours: codes.PrePrimaryHours | str | None = sif_field(
        spec=FieldSpec(
            wire="PrePrimaryEducationHours",
            scalar=Scalar.TOKEN,
            code=codes.PrePrimaryHours,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    first_au_school_enrollment: dt.date | None = sif_field(
        spec=FieldSpec(
            wire="FirstAUSchoolEnrollment", scalar=Scalar.DATE, nillable=True, privacy=Privacy.LOW
        )
    )
    local_code_list: list[LocalCode] | None = sif_field(
        spec=FieldSpec(
            wire="LocalCodeList",
            model=LocalCode,
            item="LocalCode",
            items_required=True,
            nillable=True,
            privacy=Privacy.EXTREME,
        )
    )
    sif_metadata: SifMetadata | None = sif_field(
        spec=FieldSpec(
            wire="SIF_Metadata", model=SifMetadata, nillable=True, privacy=Privacy.EXTREME
        )
    )
    sif_extended_elements: list[SifExtendedElement] | None = sif_field(
        spec=FieldSpec(
            wire="SIF_ExtendedElements",
            model=SifExtendedElement,
            item="SIF_ExtendedElement",
            nillable=True,
            privacy=Privacy.EXTREME,
        )
    )
