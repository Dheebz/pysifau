# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: nap student response set."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar

from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import (
    DomainScore,
    LocalCode,
    NAPTestletResponse,
    SifExtendedElement,
    SifMetadata,
)


@dataclass(slots=True, kw_only=True, repr=False)
class NAPStudentResponseSet(SifObject):
    """SIF ``NAPStudentResponseSet``.

    Capture of student's responses to a NAP test.

    Attributes:
        ref_id: The GUID that uniquely identifies an instance of the object.
        report_exclusion_flag: Flag to exclude this student's responses from National Reporting.
            If absent, student response is assumed to be excluded.
        calibration_sample_flag: Flags at student level that the test responses given are to be
            treated as part of the Calibration Sample.
        equating_sample_flag: Flags at student level that the test responses given are to be
            treated as part of the Equating Sample.
        path_taken_for_domain: Student's trajectory through adaptive test for the domain.
            Expressed as a sequence of node identifiers. Not provided if test is not adaptive
            (e.g. Writing).
        parallel_test: Student's trajectory through adaptive test for the domain. Expressed as a
            sequence of testlet identifiers. Not provided if test is not adaptive (e.g.
            Writing).
        student_personal_ref_id: The student associated with the NAP event.
        platform_student_identifier: Platform student identifier, allocated by the National
            Assessment Platform to the student registration for this school enrollment.
        nap_test_ref_id: The GUID for the test that the student is sitting. May be linking to
            prior codeframe download.
        nap_test_local_id: Local identifier of NAP test.
        domain_score: Overall score received in the NAP test. Contents are not populated if this
            is an empty object (sanctioned abandonment or refusal).
        testlet_list: Conditional on Participation Code.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "NAPStudentResponseSet"
    sif_collection: ClassVar[str] = "NAPStudentResponseSets"
    sif_privacy: ClassVar[Privacy] = Privacy.HIGH
    ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="RefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            kind=Kind.ATTRIBUTE,
            required=True,
        )
    )
    report_exclusion_flag: bool | None = sif_field(
        spec=FieldSpec(
            wire="ReportExclusionFlag", scalar=Scalar.BOOLEAN, required=True, privacy=Privacy.HIGH
        )
    )
    calibration_sample_flag: str | None = sif_field(
        spec=FieldSpec(
            wire="CalibrationSampleFlag", scalar=Scalar.TOKEN, nillable=True, privacy=Privacy.HIGH
        )
    )
    equating_sample_flag: str | None = sif_field(
        spec=FieldSpec(
            wire="EquatingSampleFlag", scalar=Scalar.TOKEN, nillable=True, privacy=Privacy.HIGH
        )
    )
    path_taken_for_domain: str | None = sif_field(
        spec=FieldSpec(
            wire="PathTakenForDomain",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    parallel_test: str | None = sif_field(
        spec=FieldSpec(
            wire="ParallelTest",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.HIGH,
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
    domain_score: DomainScore | None = sif_field(
        spec=FieldSpec(wire="DomainScore", model=DomainScore, nillable=True, privacy=Privacy.HIGH)
    )
    testlet_list: list[NAPTestletResponse] | None = sif_field(
        spec=FieldSpec(
            wire="TestletList",
            model=NAPTestletResponse,
            item="Testlet",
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
