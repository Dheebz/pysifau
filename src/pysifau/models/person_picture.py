# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: person picture."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar

from pysifau import codes
from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifModel, SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import (
    LocalCode,
    PictureSource,
    PublishingPermission,
    SifExtendedElement,
    SifMetadata,
)


@dataclass(slots=True, kw_only=True, repr=False)
class ParentObjectRefId(SifModel):
    """SIF ``ParentObjectRefId``.

    The GUID of the personal object to which this picture is linked

    Attributes:
        sif_ref_object: The name of the object reference.
        value: The text of the element.
    """

    sif_ref_object: codes.ParentObjectRefIdSifRefObject | str | None = sif_field(
        spec=FieldSpec(
            wire="SIF_RefObject",
            scalar=Scalar.TOKEN,
            code=codes.ParentObjectRefIdSifRefObject,
            kind=Kind.ATTRIBUTE,
            required=True,
            privacy=Privacy.MEDIUM,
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
class PersonPicture(SifObject):
    """SIF ``PersonPicture``.

    This object contains information about the person's picture.

    Attributes:
        ref_id: The ID (GUID) that uniquely identifies the picture.
        parent_object_ref_id: The GUID of the personal object to which this picture is linked
        school_year: School year for which this enrollment is applicable, expressed as the
            four-digit year in which the school year ends (e.g. 2007).
        picture_source: This element defines the picture. If the Type attribute is URL, this is
            the location of the picture in [JPEG] format; if Type is JPEG, this is the [JPEG]
            image data encoded using the Base64 Content-Transfer-Encoding defined in Section 6.8
            of [RFC 2045].
        ok_to_publish: Can the picture be published?
        publishing_permission_list: List of Permissions Applicable.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "PersonPicture"
    sif_collection: ClassVar[str] = "PersonPictures"
    sif_privacy: ClassVar[Privacy] = Privacy.MEDIUM
    ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="RefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            kind=Kind.ATTRIBUTE,
            required=True,
            privacy=Privacy.MEDIUM,
        )
    )
    parent_object_ref_id: ParentObjectRefId | None = sif_field(
        spec=FieldSpec(
            wire="ParentObjectRefId", model=ParentObjectRefId, required=True, privacy=Privacy.MEDIUM
        )
    )
    school_year: int | None = sif_field(
        spec=FieldSpec(
            wire="SchoolYear", scalar=Scalar.G_YEAR, required=True, privacy=Privacy.MEDIUM
        )
    )
    picture_source: PictureSource | None = sif_field(
        spec=FieldSpec(
            wire="PictureSource", model=PictureSource, required=True, privacy=Privacy.MEDIUM
        )
    )
    ok_to_publish: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="OKToPublish",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
            privacy=Privacy.MEDIUM,
        )
    )
    publishing_permission_list: list[PublishingPermission] | None = sif_field(
        spec=FieldSpec(
            wire="PublishingPermissionList",
            model=PublishingPermission,
            item="PublishingPermission",
            nillable=True,
            privacy=Privacy.MEDIUM,
        )
    )
    local_code_list: list[LocalCode] | None = sif_field(
        spec=FieldSpec(
            wire="LocalCodeList",
            model=LocalCode,
            item="LocalCode",
            items_required=True,
            nillable=True,
            privacy=Privacy.MEDIUM,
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
