# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: collection status."""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
from typing import ClassVar

from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import (
    AGReportingObjectResponse,
    LocalCode,
    SifExtendedElement,
    SifMetadata,
)


@dataclass(slots=True, kw_only=True, repr=False)
class CollectionStatus(SifObject):
    """SIF ``CollectionStatus``.

    Object reporting the processing status of a collection object submitted to the Australian
    Government. Object is published by the Australian Government collections hub.

    Attributes:
        ref_id: GUID for this Status Report. The application that owns this object is
            responsible for generating this unique Id.
        reporting_authority: Authority who submitted the collection data.
        reporting_authority_system: System of Reporting Authority if Systemic.
        reporting_authority_commonwealth_id: Commonwealth identifier for the submitting entity.
        submitted_by: Extra information about submitter.
        submission_timestamp: Timestamp of the original collection submission that these
            entities were reported on.
        ag_collection: The type of AG Collection being reported on.
        collection_year: Data Year
        round_code: Which Round of the collection is this submission for?
        ag_reporting_object_response_list: A list of the Reporting Objects being responded to.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "CollectionStatus"
    sif_collection: ClassVar[str] = "CollectionStatuss"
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
    reporting_authority: str | None = sif_field(
        spec=FieldSpec(
            wire="ReportingAuthority",
            scalar=Scalar.NORMALIZED_STRING,
            required=True,
            privacy=Privacy.HIGH,
        )
    )
    reporting_authority_system: str | None = sif_field(
        spec=FieldSpec(
            wire="ReportingAuthoritySystem",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    reporting_authority_commonwealth_id: str | None = sif_field(
        spec=FieldSpec(
            wire="ReportingAuthorityCommonwealthId",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    submitted_by: str | None = sif_field(
        spec=FieldSpec(
            wire="SubmittedBy", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.HIGH
        )
    )
    submission_timestamp: dt.datetime | None = sif_field(
        spec=FieldSpec(
            wire="SubmissionTimestamp", scalar=Scalar.DATE_TIME, nillable=True, privacy=Privacy.LOW
        )
    )
    ag_collection: str | None = sif_field(
        spec=FieldSpec(
            wire="AGCollection", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    collection_year: int | None = sif_field(
        spec=FieldSpec(
            wire="CollectionYear", scalar=Scalar.G_YEAR, required=True, privacy=Privacy.LOW
        )
    )
    round_code: str | None = sif_field(
        spec=FieldSpec(
            wire="RoundCode", scalar=Scalar.NORMALIZED_STRING, required=True, privacy=Privacy.LOW
        )
    )
    ag_reporting_object_response_list: list[AGReportingObjectResponse] | None = sif_field(
        spec=FieldSpec(
            wire="AGReportingObjectResponseList",
            model=AGReportingObjectResponse,
            item="AGReportingObjectResponse",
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
