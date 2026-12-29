# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: learning standard document."""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
from typing import ClassVar

from pysifau import codes
from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import (
    AbstractContentElement,
    ACStrandSubjectArea,
    CopyRightContainer,
    LocalCode,
    SifExtendedElement,
    SifMetadata,
    YearLevel,
)


@dataclass(slots=True, kw_only=True, repr=False)
class LearningStandardDocument(SifObject):
    """SIF ``LearningStandardDocument``.

    A curriculum standards document or the like published by a national, state, district, school
    site, professional association or other interested party. The LearningStandardDocument
    reflects an expectation of student work.

    Attributes:
        ref_id: Id for the standards document
        title: Name of curriculum document, i.e., "NSW History Curriculum K-10."
        description: Description of the standards document.
        rich_description: Description of the curriculum document that allows pictures as well as
            text..
        source: Defines source of standard document. This is the descriptive type of the
            organization listed in Organization. It serves to describe the type of the standards
            contained within the document.
        organizations: Name of organization represented by the document, i.e., "National Council
            of Teachers of Mathematics (NCTM)"," "ACARA", "NSW DET".
        authors: A list of the organisations of the curriculum document, i.e. "ACARA". May be
            the same as "Organization" above.
        organization_contact_point: A brief description of how to contact the organization
            maintaining the standards. It could be a phone number, email address, or URL.
        subject_areas: SIF ``SubjectAreas``.
        document_status: Current status of the document.
        document_date: The date the current status was achieved.
        local_adoption_date: The date the local organization adopted this standard document
        local_archive_date: The date the local organization stopped using this standard document
            and superseded by a new document.
        end_of_life_date: This is the date that the governing organization retired this
            document.
        copyright: Copyright for document.
        year_levels: SIF common YearLevels element
        repository_date: Date document data was added to the repository
        learning_standard_item_ref_id: Link to the first/top LearningStandardItem in the
            standard hierarchy
        related_learning_standards: References to Learning Standard Documents.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "LearningStandardDocument"
    sif_collection: ClassVar[str] = "LearningStandardDocuments"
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
    title: str | None = sif_field(
        spec=FieldSpec(
            wire="Title", scalar=Scalar.NORMALIZED_STRING, required=True, privacy=Privacy.LOW
        )
    )
    description: str | None = sif_field(
        spec=FieldSpec(wire="Description", scalar=Scalar.STRING, nillable=True, privacy=Privacy.LOW)
    )
    rich_description: AbstractContentElement | None = sif_field(
        spec=FieldSpec(
            wire="RichDescription", model=AbstractContentElement, nillable=True, privacy=Privacy.LOW
        )
    )
    source: codes.LearningStandardDocumentSource | str | None = sif_field(
        spec=FieldSpec(
            wire="Source",
            scalar=Scalar.TOKEN,
            code=codes.LearningStandardDocumentSource,
            required=True,
            privacy=Privacy.LOW,
        )
    )
    organizations: list[str] | None = sif_field(
        spec=FieldSpec(
            wire="Organizations",
            scalar=Scalar.NORMALIZED_STRING,
            item="Organization",
            items_required=True,
            required=True,
            privacy=Privacy.LOW,
        )
    )
    authors: list[str] | None = sif_field(
        spec=FieldSpec(
            wire="Authors",
            scalar=Scalar.NORMALIZED_STRING,
            item="Author",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    organization_contact_point: str | None = sif_field(
        spec=FieldSpec(
            wire="OrganizationContactPoint",
            scalar=Scalar.STRING,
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
            required=True,
            privacy=Privacy.LOW,
        )
    )
    document_status: codes.LearningStandardDocumentDocumentStatus | str | None = sif_field(
        spec=FieldSpec(
            wire="DocumentStatus",
            scalar=Scalar.TOKEN,
            code=codes.LearningStandardDocumentDocumentStatus,
            required=True,
            privacy=Privacy.LOW,
        )
    )
    document_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="DocumentDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.LOW)
    )
    local_adoption_date: dt.date | None = sif_field(
        spec=FieldSpec(
            wire="LocalAdoptionDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.LOW
        )
    )
    local_archive_date: dt.date | None = sif_field(
        spec=FieldSpec(
            wire="LocalArchiveDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.LOW
        )
    )
    end_of_life_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="EndOfLifeDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.LOW)
    )
    copyright: CopyRightContainer | None = sif_field(
        spec=FieldSpec(
            wire="Copyright", model=CopyRightContainer, nillable=True, privacy=Privacy.LOW
        )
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
    repository_date: dt.date | None = sif_field(
        spec=FieldSpec(
            wire="RepositoryDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.LOW
        )
    )
    learning_standard_item_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="LearningStandardItemRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            required=True,
            privacy=Privacy.LOW,
        )
    )
    related_learning_standards: list[str] | None = sif_field(
        spec=FieldSpec(
            wire="RelatedLearningStandards",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            item="LearningStandardDocumentRefId",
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
