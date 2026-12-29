# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: nap event student link."""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
from typing import ClassVar

from pysifau import codes
from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import (
    AdjustmentContainer,
    LocalCode,
    SifExtendedElement,
    SifMetadata,
    TestDisruption,
)


@dataclass(slots=True, kw_only=True, repr=False)
class NAPEventStudentLink(SifObject):
    """SIF ``NAPEventStudentLink``.

    This object represents a student's attempt to undergo NAP assessment in a particular test.

    Attributes:
        ref_id: The GUID that uniquely identifies an instance of the object.
        student_personal_ref_id: The student associated with the NAP event.
        platform_student_identifier: Platform student identifier, allocated by the National
            Assessment Platform to the student registration for this school enrollment.
        school_info_ref_id: Optional reference to a school associated with the NAP Event.
        school_acara_id: The ACARA School Id for the school that the student sitting the test is
            enrolled in, as assigned in the Australian School List.
        nap_test_ref_id: The GUID for the test that the student is sitting. May be linking to
            prior codeframe download.
        nap_test_local_id: Local identifier of NAP test.
        school_sector: (Government, or Non-Government).
        system: System if a systemic school.
        school_geolocation: School Location
        reporting_school_name: Name of school where reports will be sent to, in case of walk-ups
        nap_jurisdiction: School Location
        participation_code: SIF ``ParticipationCode``.
        participation_text: Text added to reports indicating the participation status of the
            student for the NAP test. Determined by the Participation Code.
        device: Device used to do the test.
        date: Date test administered. Not provided unless the student was actually administered
            the test.
        start_time: Time student commenced test. Not provided unless the student was actually
            administered the test.
        lapsed_time_test: Time taken for student to complete test. Not provided unless the
            student was actually administered the test.
        exemption_reason: Reason given for student to be exempted from the NAP test.
        personal_details_changed: Flag that the personal details of the student have changed
            since registration.
        psi_other_id_match: Flag indicating possible Platform Student Identifier error.
        possible_duplicate: Flag indicating a possible duplicate record for a student.
        dob_range: Flag indicating whether a student's date of birth is in expected range.
        test_disruption_list: An event disrupting a test session.
        adjustment: Adjustment information.
        local_code_list: List of local codes.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "NAPEventStudentLink"
    sif_collection: ClassVar[str] = "NAPEventStudentLinks"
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
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    platform_student_identifier: str | None = sif_field(
        spec=FieldSpec(
            wire="PlatformStudentIdentifier",
            scalar=Scalar.NORMALIZED_STRING,
            required=True,
            privacy=Privacy.HIGH,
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
    school_acara_id: str | None = sif_field(
        spec=FieldSpec(
            wire="SchoolACARAId",
            scalar=Scalar.NORMALIZED_STRING,
            required=True,
            privacy=Privacy.LOW,
        )
    )
    nap_test_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="NAPTestRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    nap_test_local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="NAPTestLocalId",
            scalar=Scalar.NORMALIZED_STRING,
            required=True,
            privacy=Privacy.LOW,
        )
    )
    school_sector: codes.SchoolSectorCode | str | None = sif_field(
        spec=FieldSpec(
            wire="SchoolSector",
            scalar=Scalar.TOKEN,
            code=codes.SchoolSectorCode,
            required=True,
            privacy=Privacy.LOW,
        )
    )
    system: codes.SchoolSystem | str | None = sif_field(
        spec=FieldSpec(
            wire="System",
            scalar=Scalar.TOKEN,
            code=codes.SchoolSystem,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    school_geolocation: codes.SchoolLocation | str | None = sif_field(
        spec=FieldSpec(
            wire="SchoolGeolocation",
            scalar=Scalar.TOKEN,
            code=codes.SchoolLocation,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    reporting_school_name: str | None = sif_field(
        spec=FieldSpec(
            wire="ReportingSchoolName",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    nap_jurisdiction: codes.NAPJurisdiction | str | None = sif_field(
        spec=FieldSpec(
            wire="NAPJurisdiction",
            scalar=Scalar.TOKEN,
            code=codes.NAPJurisdiction,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    participation_code: codes.NAPParticipationCode | str | None = sif_field(
        spec=FieldSpec(
            wire="ParticipationCode",
            scalar=Scalar.TOKEN,
            code=codes.NAPParticipationCode,
            required=True,
            privacy=Privacy.HIGH,
        )
    )
    participation_text: str | None = sif_field(
        spec=FieldSpec(
            wire="ParticipationText",
            scalar=Scalar.NORMALIZED_STRING,
            required=True,
            privacy=Privacy.HIGH,
        )
    )
    device: str | None = sif_field(
        spec=FieldSpec(wire="Device", scalar=Scalar.TOKEN, nillable=True, privacy=Privacy.LOW)
    )
    date: dt.date | None = sif_field(
        spec=FieldSpec(wire="Date", scalar=Scalar.DATE, nillable=True, privacy=Privacy.LOW)
    )
    start_time: dt.time | None = sif_field(
        spec=FieldSpec(wire="StartTime", scalar=Scalar.TIME, nillable=True, privacy=Privacy.LOW)
    )
    lapsed_time_test: str | None = sif_field(
        spec=FieldSpec(
            wire="LapsedTimeTest", scalar=Scalar.DURATION, nillable=True, privacy=Privacy.HIGH
        )
    )
    exemption_reason: str | None = sif_field(
        spec=FieldSpec(
            wire="ExemptionReason",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    personal_details_changed: bool | None = sif_field(
        spec=FieldSpec(
            wire="PersonalDetailsChanged", scalar=Scalar.BOOLEAN, nillable=True, privacy=Privacy.LOW
        )
    )
    psi_other_id_match: bool | None = sif_field(
        spec=FieldSpec(
            wire="PSIOtherIdMatch", scalar=Scalar.BOOLEAN, nillable=True, privacy=Privacy.LOW
        )
    )
    possible_duplicate: bool | None = sif_field(
        spec=FieldSpec(
            wire="PossibleDuplicate", scalar=Scalar.BOOLEAN, nillable=True, privacy=Privacy.LOW
        )
    )
    dob_range: bool | None = sif_field(
        spec=FieldSpec(wire="DOBRange", scalar=Scalar.BOOLEAN, nillable=True, privacy=Privacy.HIGH)
    )
    test_disruption_list: list[TestDisruption] | None = sif_field(
        spec=FieldSpec(
            wire="TestDisruptionList",
            model=TestDisruption,
            item="TestDisruption",
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    adjustment: AdjustmentContainer | None = sif_field(
        spec=FieldSpec(
            wire="Adjustment", model=AdjustmentContainer, nillable=True, privacy=Privacy.HIGH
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
