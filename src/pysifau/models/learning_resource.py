# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: learning resource."""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
from typing import ClassVar

from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import (
    ACStrandSubjectArea,
    Approval,
    Component,
    Contact,
    Evaluation,
    LearningResourceLocation,
    LocalCode,
    SifExtendedElement,
    SifMetadata,
    YearLevel,
)


@dataclass(slots=True, kw_only=True, repr=False)
class LearningResource(SifObject):
    """SIF ``LearningResource``.

    This object contains information related to learning resources that may be used in
    educational settings. These include textbooks, Internet content, educational software,
    videos and DVDs, supplemental print material, etc.

    Attributes:
        ref_id: GUID assigned to this LearningResource.
        name: Name of learning resource.
        author: Name of organization or company that created the resource.
        contacts: Contains contact information about resource authors.
        location: Description of location of resource, i.e. location in library or URL,
            community resource, outside resource supplier.
        status: Describes availability status of resource, e.g. "checked out."
        description: Description of the resource, e.g., "This textbook is intended for year 4
            social studies students and addresses..."
        year_levels: Year levels the resource is suitable for.
        subject_areas: Subject areas the resource is suitable for.
        media_types: Resource media types.
        use_agreement: Describes terms of use for resource.
        agreement_date: A date that defines the date of agreement.
        approvals: Authorizations to use this resource. For example, this resource may be
            included as part of the district's standard curriculum model.
        evaluations: Evaluations/review of the resource.
        components: Lesson or activity-sized portions of a resource.
        learning_standards: References to LearningStandardItems.
        learning_resource_package_ref_id: Reference to a LearningResourcePackage, a transport
            envelope for teaching and learning object files.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "LearningResource"
    sif_collection: ClassVar[str] = "LearningResources"
    sif_privacy: ClassVar[Privacy] = Privacy.LOW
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
    name: str | None = sif_field(
        spec=FieldSpec(
            wire="Name", scalar=Scalar.NORMALIZED_STRING, required=True, privacy=Privacy.LOW
        )
    )
    author: str | None = sif_field(
        spec=FieldSpec(
            wire="Author", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    contacts: list[Contact] | None = sif_field(
        spec=FieldSpec(
            wire="Contacts", model=Contact, item="Contact", nillable=True, privacy=Privacy.LOW
        )
    )
    location: LearningResourceLocation | None = sif_field(
        spec=FieldSpec(
            wire="Location", model=LearningResourceLocation, nillable=True, privacy=Privacy.LOW
        )
    )
    status: str | None = sif_field(
        spec=FieldSpec(
            wire="Status", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    description: str | None = sif_field(
        spec=FieldSpec(wire="Description", scalar=Scalar.STRING, nillable=True, privacy=Privacy.LOW)
    )
    year_levels: list[YearLevel] | None = sif_field(
        spec=FieldSpec(
            wire="YearLevels",
            model=YearLevel,
            item="YearLevel",
            items_required=True,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    subject_areas: list[ACStrandSubjectArea] | None = sif_field(
        spec=FieldSpec(
            wire="SubjectAreas",
            model=ACStrandSubjectArea,
            item="ACStrandSubjectArea",
            items_required=True,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    media_types: list[str] | None = sif_field(
        spec=FieldSpec(
            wire="MediaTypes",
            scalar=Scalar.TOKEN,
            item="MediaType",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    use_agreement: str | None = sif_field(
        spec=FieldSpec(
            wire="UseAgreement", scalar=Scalar.STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    agreement_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="AgreementDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.LOW)
    )
    approvals: list[Approval] | None = sif_field(
        spec=FieldSpec(
            wire="Approvals", model=Approval, item="Approval", nillable=True, privacy=Privacy.LOW
        )
    )
    evaluations: list[Evaluation] | None = sif_field(
        spec=FieldSpec(
            wire="Evaluations",
            model=Evaluation,
            item="Evaluation",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    components: list[Component] | None = sif_field(
        spec=FieldSpec(
            wire="Components",
            model=Component,
            item="Component",
            items_required=True,
            required=True,
            privacy=Privacy.LOW,
        )
    )
    learning_standards: list[str] | None = sif_field(
        spec=FieldSpec(
            wire="LearningStandards",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            item="LearningStandardItemRefId",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    learning_resource_package_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="LearningResourcePackageRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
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
            privacy=Privacy.LOW,
        )
    )
    sif_metadata: SifMetadata | None = sif_field(
        spec=FieldSpec(wire="SIF_Metadata", model=SifMetadata, nillable=True, privacy=Privacy.LOW)
    )
    sif_extended_elements: list[SifExtendedElement] | None = sif_field(
        spec=FieldSpec(
            wire="SIF_ExtendedElements",
            model=SifExtendedElement,
            item="SIF_ExtendedElement",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
