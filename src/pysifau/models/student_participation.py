# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: student participation."""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
from typing import ClassVar

from pysifau import codes
from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifModel, SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import (
    LocalCode,
    ProgramAvailability,
    ProgramFundingSource,
    ProgramStatus,
    ReferralSource,
    SifExtendedElement,
    SifMetadata,
)


@dataclass(slots=True, kw_only=True, repr=False)
class ManagingSchool(SifModel):
    """SIF ``ManagingSchool``.

    The GUID of the school responsible for coordinating the student's program participation.

    Attributes:
        sif_ref_object: SIF ``SIF_RefObject``.
        value: The text of the element.
    """

    sif_ref_object: codes.ManagingSchoolSifRefObject | str | None = sif_field(
        spec=FieldSpec(
            wire="SIF_RefObject",
            scalar=Scalar.TOKEN,
            code=codes.ManagingSchoolSifRefObject,
            kind=Kind.ATTRIBUTE,
            required=True,
            privacy=Privacy.EXTREME,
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
class StudentParticipation(SifObject):
    """SIF ``StudentParticipation``.

    This object contains information pertaining to student eligibility for and participation in
    an individualized special program such as special education, ESL, etc.

    Attributes:
        ref_id: This is the unique identification code
        student_personal_ref_id: The GUID of the student that this object is linked to.
        student_participation_as_of_date: Effective date (NOT the entry date) of this
            StudentParticipation instance for the identified student and program. Each time
            there is a change to the student's program participation profile, a new instance of
            this object is to be generated with the appropriate StudentParticipationAsOfDate and
            a new RefId.
        program_type: Identifies the individualised program for which the student's
            participation is described in this instance
        program_funding_sources: List of funding sources
        managing_school: The GUID of the school responsible for coordinating the student's
            program participation.
        referral_date: Date student was referred for evaluation/program participation.
        referral_source: The method by which a student was identified for referral to a
            particular program.
        program_status: The current status of the student's program participation.
        gifted_eligibility_criteria: Eligible for Gifted / Talented program?
        evaluation_parental_consent_date: Date parent(s) consented to completion of evaluation
            of child for program participation.
        evaluation_date: Date the evaluation/assessment process for student was completed.
        evaluation_extension_date: Actual date by which evaluation must be completed (for state
            use in determining timeliness in event that parent and LEA agreed to an extension
            beyond normal state deadline).
        extension_comments: Contains any comments on the extension. Optional even if an
            EvaluationExtensionDate is present.
        reevaluation_date: Date students will be reevaluated for continued placement in a
            support program(s).
        program_eligibility_date: Date student is eligible for beginning the support program(s).
        program_plan_date: Date the most recent program plan was completed and approved by the
            team responsible for developing it. The date the parent consented to placement is
            NOREPDate.
        program_plan_effective_date: Date by which the plan must be implemented for the student.
        norep_date: Date the Notice of Recommended Educational Placement was signed and approved
            by the parent / guardian of the student.
        placement_parental_consent_date: Date the parent(s) consented to the proposed placement.
        program_placement_date: Date student began the support program.
        extended_school_year: For special education, indicates whether Extended School Year
            (ESY) / summer services have been determined as necessary
        extended_day: For special education, indicates whether Extended School Day (ESD)
            services have been determined as necessary.
        program_availability: Describes the availability of the program.
        entry_person: Identification / name of the person who created the transaction that led
            to the creation of this instance of the object.
        student_special_education_fte: Calculated ratio of time the student is in a special ed
            setting. Values range from 0.00 to 1.00. If the student is in a special ed setting
            25% of the time, the value is .25; if 100% of the time, the value is 1.00.
        participation_contact: Primary contact for this record.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "StudentParticipation"
    sif_collection: ClassVar[str] = "StudentParticipations"
    sif_privacy: ClassVar[Privacy] = Privacy.EXTREME
    ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="RefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            kind=Kind.ATTRIBUTE,
            required=True,
            privacy=Privacy.EXTREME,
        )
    )
    student_personal_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="StudentPersonalRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            required=True,
            privacy=Privacy.EXTREME,
        )
    )
    student_participation_as_of_date: dt.date | None = sif_field(
        spec=FieldSpec(
            wire="StudentParticipationAsOfDate",
            scalar=Scalar.DATE,
            required=True,
            privacy=Privacy.EXTREME,
        )
    )
    program_type: codes.StudentFamilyProgramType | str | None = sif_field(
        spec=FieldSpec(
            wire="ProgramType",
            scalar=Scalar.TOKEN,
            code=codes.StudentFamilyProgramType,
            nillable=True,
            privacy=Privacy.EXTREME,
        )
    )
    program_funding_sources: list[ProgramFundingSource] | None = sif_field(
        spec=FieldSpec(
            wire="ProgramFundingSources",
            model=ProgramFundingSource,
            item="ProgramFundingSource",
            items_required=True,
            nillable=True,
            privacy=Privacy.EXTREME,
        )
    )
    managing_school: ManagingSchool | None = sif_field(
        spec=FieldSpec(
            wire="ManagingSchool", model=ManagingSchool, required=True, privacy=Privacy.EXTREME
        )
    )
    referral_date: dt.date | None = sif_field(
        spec=FieldSpec(
            wire="ReferralDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.EXTREME
        )
    )
    referral_source: ReferralSource | None = sif_field(
        spec=FieldSpec(
            wire="ReferralSource", model=ReferralSource, nillable=True, privacy=Privacy.EXTREME
        )
    )
    program_status: ProgramStatus | None = sif_field(
        spec=FieldSpec(
            wire="ProgramStatus", model=ProgramStatus, nillable=True, privacy=Privacy.EXTREME
        )
    )
    gifted_eligibility_criteria: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="GiftedEligibilityCriteria",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
            privacy=Privacy.EXTREME,
        )
    )
    evaluation_parental_consent_date: dt.date | None = sif_field(
        spec=FieldSpec(
            wire="EvaluationParentalConsentDate",
            scalar=Scalar.DATE,
            nillable=True,
            privacy=Privacy.EXTREME,
        )
    )
    evaluation_date: dt.date | None = sif_field(
        spec=FieldSpec(
            wire="EvaluationDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.EXTREME
        )
    )
    evaluation_extension_date: dt.date | None = sif_field(
        spec=FieldSpec(
            wire="EvaluationExtensionDate",
            scalar=Scalar.DATE,
            nillable=True,
            privacy=Privacy.EXTREME,
        )
    )
    extension_comments: str | None = sif_field(
        spec=FieldSpec(
            wire="ExtensionComments", scalar=Scalar.STRING, nillable=True, privacy=Privacy.EXTREME
        )
    )
    reevaluation_date: dt.date | None = sif_field(
        spec=FieldSpec(
            wire="ReevaluationDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.EXTREME
        )
    )
    program_eligibility_date: dt.date | None = sif_field(
        spec=FieldSpec(
            wire="ProgramEligibilityDate",
            scalar=Scalar.DATE,
            nillable=True,
            privacy=Privacy.EXTREME,
        )
    )
    program_plan_date: dt.date | None = sif_field(
        spec=FieldSpec(
            wire="ProgramPlanDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.EXTREME
        )
    )
    program_plan_effective_date: dt.date | None = sif_field(
        spec=FieldSpec(
            wire="ProgramPlanEffectiveDate",
            scalar=Scalar.DATE,
            nillable=True,
            privacy=Privacy.EXTREME,
        )
    )
    norep_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="NOREPDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.EXTREME)
    )
    placement_parental_consent_date: dt.date | None = sif_field(
        spec=FieldSpec(
            wire="PlacementParentalConsentDate",
            scalar=Scalar.DATE,
            nillable=True,
            privacy=Privacy.EXTREME,
        )
    )
    program_placement_date: dt.date | None = sif_field(
        spec=FieldSpec(
            wire="ProgramPlacementDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.EXTREME
        )
    )
    extended_school_year: bool | None = sif_field(
        spec=FieldSpec(
            wire="ExtendedSchoolYear", scalar=Scalar.BOOLEAN, nillable=True, privacy=Privacy.EXTREME
        )
    )
    extended_day: bool | None = sif_field(
        spec=FieldSpec(
            wire="ExtendedDay", scalar=Scalar.BOOLEAN, nillable=True, privacy=Privacy.EXTREME
        )
    )
    program_availability: ProgramAvailability | None = sif_field(
        spec=FieldSpec(
            wire="ProgramAvailability",
            model=ProgramAvailability,
            nillable=True,
            privacy=Privacy.EXTREME,
        )
    )
    entry_person: str | None = sif_field(
        spec=FieldSpec(
            wire="EntryPerson",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.EXTREME,
        )
    )
    student_special_education_fte: str | None = sif_field(
        spec=FieldSpec(
            wire="StudentSpecialEducationFTE",
            scalar=Scalar.TOKEN,
            pattern="0|1|1\\.00?|0\\.[0-9][0-9]?",
            nillable=True,
            privacy=Privacy.EXTREME,
        )
    )
    participation_contact: str | None = sif_field(
        spec=FieldSpec(
            wire="ParticipationContact",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.EXTREME,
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
