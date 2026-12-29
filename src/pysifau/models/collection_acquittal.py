# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: collection acquittal."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar

from pysifau import codes
from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import (
    LocalCode,
    ReportingAuthority,
    SifExtendedElement,
    SifMetadata,
    Signatory,
)


@dataclass(slots=True, kw_only=True, repr=False)
class CollectionAcquittal(SifObject):
    """SIF ``CollectionAcquittal``.

    Object providing a record of the acquittal of a collection object submitted as part of
    vertical reporting. The object is in the first instance provided for the acquittal of the
    Australian Government Financial Questionnaire Collection, but is intended to be
    generalisable to other collections requiring acquittal.

    Attributes:
        ref_id: GUID for this Acquittal. The application that owns this object is responsible
            for generating this unique Id.
        reporting_authority_list: Authorities represented in the collection covered by the
            acquittal.
        submitting_authority: Authority submitting the data for acquittal on behalf of the
            reporting authorities, if distinct from the reporting authorities.
        submitted_by: Personal details and signature of submitter.
        audited_by: Personal details and signature of auditor.
        auditor_asic_number: ASIC number of auditor.
        recipient: Recipient of the acquittal. By default, this is inferrable from the
            Collection identifier.
        collection: The type of Collection being reported on. The value is set by the collection
            agency; for Commonwealth collections, it shall be AGCollectionType.
        collection_year: Data Year
        round_code: Which Round of the collection is this submission for?
        declaration: Declaration that is being made in the acquittal by the submitter, as
            legally binding text.
        auditor_statement: Declaration that is being made in the acquittal by the auditor, as
            legally binding text.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "CollectionAcquittal"
    sif_collection: ClassVar[str] = "CollectionAcquittals"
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
    reporting_authority_list: list[ReportingAuthority] | None = sif_field(
        spec=FieldSpec(
            wire="ReportingAuthorityList",
            model=ReportingAuthority,
            item="ReportingAuthority",
            items_required=True,
            required=True,
            privacy=Privacy.HIGH,
        )
    )
    submitting_authority: ReportingAuthority | None = sif_field(
        spec=FieldSpec(
            wire="SubmittingAuthority",
            model=ReportingAuthority,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    submitted_by: Signatory | None = sif_field(
        spec=FieldSpec(wire="SubmittedBy", model=Signatory, nillable=True, privacy=Privacy.HIGH)
    )
    audited_by: Signatory | None = sif_field(
        spec=FieldSpec(wire="AuditedBy", model=Signatory, nillable=True, privacy=Privacy.HIGH)
    )
    auditor_asic_number: str | None = sif_field(
        spec=FieldSpec(
            wire="AuditorASICNumber",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    recipient: str | None = sif_field(
        spec=FieldSpec(
            wire="Recipient", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    collection: codes.AGCollection | str | None = sif_field(
        spec=FieldSpec(
            wire="Collection",
            scalar=Scalar.NORMALIZED_STRING,
            code=codes.AGCollection,
            open_code=True,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    collection_year: int | None = sif_field(
        spec=FieldSpec(
            wire="CollectionYear", scalar=Scalar.G_YEAR, required=True, privacy=Privacy.LOW
        )
    )
    round_code: str | None = sif_field(
        spec=FieldSpec(
            wire="RoundCode", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    declaration: str | None = sif_field(
        spec=FieldSpec(
            wire="Declaration", scalar=Scalar.NORMALIZED_STRING, required=True, privacy=Privacy.LOW
        )
    )
    auditor_statement: str | None = sif_field(
        spec=FieldSpec(
            wire="AuditorStatement",
            scalar=Scalar.NORMALIZED_STRING,
            required=True,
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
