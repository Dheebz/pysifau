# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: financial questionnaire collection."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar

from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import (
    FQReporting,
    LocalCode,
    SifExtendedElement,
    SifMetadata,
    SoftwareVendorInfoContainer,
)


@dataclass(slots=True, kw_only=True, repr=False)
class FinancialQuestionnaireCollection(SifObject):
    """SIF ``FinancialQuestionnaireCollection``.

    Object for Australian Government collection submission collecting financial information from
    schools and school authorities.

    Attributes:
        ref_id: GUID for this Report. The application that owns this object is responsible for
            generating this unique Id.
        fq_year: Data Year
        round_code: Which Round of the collection is this submission for?
        software_vendor_info: Container for elements containing information on the Software
            Product and Vendor.
        fq_reporting_list: A list of Financial Reports in this Financial Questionnaire AG
            Collection.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "FinancialQuestionnaireCollection"
    sif_collection: ClassVar[str] = "FinancialQuestionnaireCollections"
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
    fq_year: int | None = sif_field(
        spec=FieldSpec(wire="FQYear", scalar=Scalar.G_YEAR, required=True, privacy=Privacy.LOW)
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
            required=True,
            privacy=Privacy.LOW,
        )
    )
    fq_reporting_list: list[FQReporting] | None = sif_field(
        spec=FieldSpec(
            wire="FQReportingList",
            model=FQReporting,
            item="FQReporting",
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
