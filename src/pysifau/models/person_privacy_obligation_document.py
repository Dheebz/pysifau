# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: person privacy obligation document."""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
from typing import ClassVar

from pysifau import codes
from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import (
    ApplicableLaw,
    ConsentToSharingOfDataContainer,
    LocalCode,
    PermissionToParticipate,
    SettingLocation,
    SifExtendedElement,
    SifMetadata,
)


@dataclass(slots=True, kw_only=True, repr=False)
class PersonPrivacyObligationDocument(SifObject):
    """SIF ``PersonPrivacyObligationDocument``.

    This object contains information about the person's data and privacy obligations as well as
    permissions and consent associated with it.

    Attributes:
        ref_id: The ID (GUID) that uniquely identifies this object.
        parent_ref_id: The GUID of the personal object to which this privacy obligation object
            is linked
        parent_object_type_name: The name of the object reference.
        school_year: School year for which this information is applicable, expressed as the
            four-digit year in which the school year ends (e.g. 2020).
        start_date: Start Date applicabile if not applicable for the whole School Year.
        end_date: End Date applicabile if not applicable for the whole School Year.
        setting_location_list: List of locations where this privacy list applies.
        contact_for_requests_ref_id: The GUID of the personal object for the person who needs to
            be contacted for data sharing requests.
        contact_for_requests_object_type_name: The name of the object reference.
        consent_to_sharing_of_data: SIF ``ConsentToSharingOfData``.
        permission_to_participate_list: SIF ``PermissionToParticipateList``.
        applicable_law_list: SIF ``ApplicableLawList``.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "PersonPrivacyObligationDocument"
    sif_collection: ClassVar[str] = "PersonPrivacyObligationDocuments"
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
    parent_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="ParentRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            required=True,
            privacy=Privacy.HIGH,
        )
    )
    parent_object_type_name: (
        codes.PersonPrivacyObligationDocumentParentObjectTypeName | str | None
    ) = sif_field(
        spec=FieldSpec(
            wire="ParentObjectTypeName",
            scalar=Scalar.TOKEN,
            code=codes.PersonPrivacyObligationDocumentParentObjectTypeName,
            required=True,
            privacy=Privacy.HIGH,
        )
    )
    school_year: int | None = sif_field(
        spec=FieldSpec(
            wire="SchoolYear", scalar=Scalar.G_YEAR, required=True, privacy=Privacy.MEDIUM
        )
    )
    start_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="StartDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.MEDIUM)
    )
    end_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="EndDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.MEDIUM)
    )
    setting_location_list: list[SettingLocation] | None = sif_field(
        spec=FieldSpec(
            wire="SettingLocationList",
            model=SettingLocation,
            item="SettingLocation",
            items_required=True,
            nillable=True,
            privacy=Privacy.MEDIUM,
        )
    )
    contact_for_requests_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="ContactForRequestsRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            required=True,
            privacy=Privacy.MEDIUM,
        )
    )
    contact_for_requests_object_type_name: (
        codes.PersonPrivacyObligationDocumentContactForRequestsObjectTypeName | str | None
    ) = sif_field(
        spec=FieldSpec(
            wire="ContactForRequestsObjectTypeName",
            scalar=Scalar.TOKEN,
            code=codes.PersonPrivacyObligationDocumentContactForRequestsObjectTypeName,
            required=True,
            privacy=Privacy.HIGH,
        )
    )
    consent_to_sharing_of_data: ConsentToSharingOfDataContainer | None = sif_field(
        spec=FieldSpec(
            wire="ConsentToSharingOfData",
            model=ConsentToSharingOfDataContainer,
            required=True,
            privacy=Privacy.EXTREME,
        )
    )
    permission_to_participate_list: list[PermissionToParticipate] | None = sif_field(
        spec=FieldSpec(
            wire="PermissionToParticipateList",
            model=PermissionToParticipate,
            item="PermissionToParticipate",
            required=True,
            privacy=Privacy.EXTREME,
        )
    )
    applicable_law_list: list[ApplicableLaw] | None = sif_field(
        spec=FieldSpec(
            wire="ApplicableLawList",
            model=ApplicableLaw,
            item="ApplicableLaw",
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
