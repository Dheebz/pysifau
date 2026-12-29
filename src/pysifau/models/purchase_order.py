# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: purchase order."""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
from decimal import Decimal
from typing import ClassVar

from pysifau import codes
from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import (
    LocalCode,
    MonetaryAmount,
    PurchasingItem,
    SifExtendedElement,
    SifMetadata,
)


@dataclass(slots=True, kw_only=True, repr=False)
class PurchaseOrder(SifObject):
    """SIF ``PurchaseOrder``.

    This object provides information down to the line item level for purchase orders.

    Attributes:
        ref_id: Transaction GUID for this purchasing activity. The application that owns this
            object and is responsible for generating this unique Id.
        local_id: The Local Id of this purchase order.
        form_number: Purchase order number.
        vendor_info_ref_id: This object references the VendorInfo object being billed.
        charged_location_info_ref_id: The location Id for this purchasing activity.
        employee_personal_ref_id: The employee Id for the originator of this purchasing
            activity.
        purchasing_items: Information about the item/s delivered.
        creation_date: Date on which purchase order was created.
        tax_rate: Rate of tax included in the billed amount.
        tax_amount: Amount of tax included in the billed amount.
        total_amount: Total amount billed.
        update_date: Date on which the object was last updated.
        fully_delivered: Flag that order has been fully delivered.
        original_purchase_order_ref_id: Original purchase order that this purchase order updates
            (e.g. to cancel line items).
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "PurchaseOrder"
    sif_collection: ClassVar[str] = "PurchaseOrders"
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
    local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="LocalId", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    form_number: str | None = sif_field(
        spec=FieldSpec(
            wire="FormNumber", scalar=Scalar.NORMALIZED_STRING, required=True, privacy=Privacy.LOW
        )
    )
    vendor_info_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="VendorInfoRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            required=True,
            privacy=Privacy.LOW,
        )
    )
    charged_location_info_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="ChargedLocationInfoRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    employee_personal_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="EmployeePersonalRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    purchasing_items: list[PurchasingItem] | None = sif_field(
        spec=FieldSpec(
            wire="PurchasingItems",
            model=PurchasingItem,
            item="PurchasingItem",
            items_required=True,
            required=True,
            privacy=Privacy.LOW,
        )
    )
    creation_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="CreationDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.LOW)
    )
    tax_rate: Decimal | None = sif_field(
        spec=FieldSpec(wire="TaxRate", scalar=Scalar.DECIMAL, nillable=True, privacy=Privacy.LOW)
    )
    tax_amount: MonetaryAmount | None = sif_field(
        spec=FieldSpec(wire="TaxAmount", model=MonetaryAmount, nillable=True, privacy=Privacy.LOW)
    )
    total_amount: MonetaryAmount | None = sif_field(
        spec=FieldSpec(wire="TotalAmount", model=MonetaryAmount, nillable=True, privacy=Privacy.LOW)
    )
    update_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="UpdateDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.LOW)
    )
    fully_delivered: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="FullyDelivered",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    original_purchase_order_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="OriginalPurchaseOrderRefId",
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
            privacy=Privacy.HIGH,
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
