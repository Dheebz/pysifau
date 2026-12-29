# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: nap test score summary."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from typing import ClassVar

from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import LocalCode, SifExtendedElement, SifMetadata


@dataclass(slots=True, kw_only=True, repr=False)
class NAPTestScoreSummary(SifObject):
    """SIF ``NAPTestScoreSummary``.

    This object represents the summary of aggregate scores in a NAP test for a school.

    Attributes:
        ref_id: The GUID that uniquely identifies an instance of the object.
        school_info_ref_id: Optional reference to a school associated with the administration of
            the NAP Test.
        school_acara_id: The ACARA School Id as assigned in the Australian School List.
        nap_test_ref_id: The GUID for the NAP Test. May be linking to prior codeframe download.
        nap_test_local_id: Local identifier of NAP test.
        domain_national_average: The numeric value of the national student scaled score average
            for the NAP domain and test level.
        domain_school_average: The numeric value of the school student scaled score average for
            the NAP domain and test level.
        domain_jurisdiction_average: The numeric value of the jurisdiction student scaled score
            average for the NAP domain and test level.
        domain_top_national60_percent: The numeric value representing the top scaled score of
            the National 60% band graphic for this NAP domain and test level.
        domain_bottom_national60_percent: The numeric value representing the bottom scaled score
            of the National 60% band graphic for this NAP domain and test level.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "NAPTestScoreSummary"
    sif_collection: ClassVar[str] = "NAPTestScoreSummarys"
    sif_privacy: ClassVar[Privacy] = Privacy.MEDIUM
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
    domain_national_average: Decimal | None = sif_field(
        spec=FieldSpec(
            wire="DomainNationalAverage", scalar=Scalar.DECIMAL, nillable=True, privacy=Privacy.LOW
        )
    )
    domain_school_average: Decimal | None = sif_field(
        spec=FieldSpec(
            wire="DomainSchoolAverage", scalar=Scalar.DECIMAL, nillable=True, privacy=Privacy.MEDIUM
        )
    )
    domain_jurisdiction_average: Decimal | None = sif_field(
        spec=FieldSpec(
            wire="DomainJurisdictionAverage",
            scalar=Scalar.DECIMAL,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    domain_top_national60_percent: Decimal | None = sif_field(
        spec=FieldSpec(
            wire="DomainTopNational60Percent",
            scalar=Scalar.DECIMAL,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    domain_bottom_national60_percent: Decimal | None = sif_field(
        spec=FieldSpec(
            wire="DomainBottomNational60Percent",
            scalar=Scalar.DECIMAL,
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
            privacy=Privacy.HIGH,
        )
    )
    sif_metadata: SifMetadata | None = sif_field(
        spec=FieldSpec(
            wire="SIF_Metadata", model=SifMetadata, nillable=True, privacy=Privacy.MEDIUM
        )
    )
    sif_extended_elements: list[SifExtendedElement] | None = sif_field(
        spec=FieldSpec(
            wire="SIF_ExtendedElements",
            model=SifExtendedElement,
            item="SIF_ExtendedElement",
            nillable=True,
            privacy=Privacy.MEDIUM,
        )
    )
