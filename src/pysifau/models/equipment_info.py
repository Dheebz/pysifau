# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: equipment info."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar

from pysifau import codes
from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifModel, SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import LocalCode, SifExtendedElement, SifMetadata


@dataclass(slots=True, kw_only=True, repr=False)
class EquipmentInfoSifRefId(SifModel):
    """SIF ``EquipmentInfoSifRefId``.

    The SIF RefId of the owner/location of the equipment.

    Attributes:
        sif_ref_object: The type of SIF object that the SIF_RefId element identifies.
        value: The text of the element.
    """

    sif_ref_object: codes.EquipmentInfoSifRefIdSifRefObject | str | None = sif_field(
        spec=FieldSpec(
            wire="SIF_RefObject",
            scalar=Scalar.TOKEN,
            code=codes.EquipmentInfoSifRefIdSifRefObject,
            kind=Kind.ATTRIBUTE,
            required=True,
            privacy=Privacy.LOW,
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
class EquipmentInfo(SifObject):
    """SIF ``EquipmentInfo``.

    This object represents any resource object that is not already described in SIF AU by an
    existing object (such as RoomInfo or LearningResource). It is intended for use with
    ResourceBooking, so it can represent any bookable resource; but it is not limited to that
    usage. While the obvious type of equipment described for booking purposes are things like
    computers and projectors, the types of equipment that can be booked depends on the
    educational organisation, and can easily extend to things like vehicles or animals.

    Attributes:
        ref_id: The GUID of the Object
        name: Name of the equipment.
        description: Description of the equipment.
        local_id: The Local Id of the equipment.
        asset_number: Asset number of the equipment; may be distinct from Local Id.
        invoice_ref_id: The SIF RefId of the invoice for the equipment.
        purchase_order_ref_id: The SIF RefId of the purchase order for the equipment.
        equipment_type: Type of equipment.
        sif_ref_id: The SIF RefId of the owner/location of the equipment.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "EquipmentInfo"
    sif_collection: ClassVar[str] = "EquipmentInfos"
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
    description: str | None = sif_field(
        spec=FieldSpec(
            wire="Description", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="LocalId", scalar=Scalar.NORMALIZED_STRING, required=True, privacy=Privacy.LOW
        )
    )
    asset_number: str | None = sif_field(
        spec=FieldSpec(
            wire="AssetNumber", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    invoice_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="InvoiceRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    purchase_order_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="PurchaseOrderRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    equipment_type: codes.EquipmentType | str | None = sif_field(
        spec=FieldSpec(
            wire="EquipmentType",
            scalar=Scalar.TOKEN,
            code=codes.EquipmentType,
            open_code=True,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    sif_ref_id: EquipmentInfoSifRefId | None = sif_field(
        spec=FieldSpec(
            wire="SIF_RefId", model=EquipmentInfoSifRefId, nillable=True, privacy=Privacy.LOW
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
