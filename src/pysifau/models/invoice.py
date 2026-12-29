# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: invoice."""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
from decimal import Decimal
from typing import ClassVar

from pysifau import codes
from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifModel, SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import (
    DebitOrCreditAmount,
    LocalCode,
    MonetaryAmount,
    PurchasingItem,
    SifExtendedElement,
    SifMetadata,
)


@dataclass(slots=True, kw_only=True, repr=False)
class InvoicedEntity(SifModel):
    """SIF ``InvoicedEntity``.

    Id of the entity being billed for this billing activity.

    Attributes:
        sif_ref_object: RefId of SIF object referenced by Invoiced Entity.
        value: The text of the element.
    """

    sif_ref_object: codes.InvoicedEntitySifRefObject | str | None = sif_field(
        spec=FieldSpec(
            wire="SIF_RefObject",
            scalar=Scalar.TOKEN,
            code=codes.InvoicedEntitySifRefObject,
            kind=Kind.ATTRIBUTE,
            required=True,
            privacy=Privacy.HIGH,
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
class Invoice(SifObject):
    """SIF ``Invoice``.

    This object contains an amount to be invoiced to an outside entity (typically a creditor or
    debtor). This object can include school fees. The object is also used for payments to an
    outside entity (using debit amounts), where those payments are not for goods and services
    (PurchaseOrder object): e.g. credit notes, reimbursements, rebates.

    Attributes:
        ref_id: GUID for this transaction. The application that owns this object is responsible
            for generating this unique Id.
        local_id: The Local Id of this Invoice.
        invoiced_entity: Id of the entity being billed for this billing activity.
        form_number: Invoice number assigned locally by the system issuing the invoice.
        billing_date: Date of the transaction.
        transaction_description: Description of the transaction.
        billed_amount: Gross amount to be billed, including any tax. Can be credit (e.g. for
            family credit notes, reimbursements, rebates).
        ledger: The associated ledger for this transaction
        charged_location_info_ref_id: Id of the location billed for this billing activity.
        net_amount: Net amount billed, excluding any tax. Should be BilledAmount minus
            TaxAmount.
        tax_rate: Rate of tax included in the billed amount.
        tax_type: Tax type (e.g. G11 vs NP6)
        tax_amount: Amount of tax included in the billed amount
        created_by: Authority or person who created the invoice
        approved_by: Authority or person who approved the invoice
        item_detail: Details of items invoiced (free text)
        due_date: Due date for payment.
        financial_account_ref_id_list: List of RefIds of the Associated Financial Accounts.
        account_code_list: List of Codes of the Associated Financial Accounts.
        accounting_period: The accounting period against which the transaction is billed.
        related_purchase_order_ref_id: An invoice purchase order related to this invoice (e.g.
            an invoice raised for the delivery of goods on a purchase order).
        purchasing_items: Listing of line items from original purchase order. Included to
            indicate any variation between the items, item cost, or item quantity ordered, and
            what has been delivered.
        voluntary: Whether the billing is voluntary (applies to some school fees).
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "Invoice"
    sif_collection: ClassVar[str] = "Invoices"
    sif_privacy: ClassVar[Privacy] = Privacy.HIGH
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
    invoiced_entity: InvoicedEntity | None = sif_field(
        spec=FieldSpec(
            wire="InvoicedEntity", model=InvoicedEntity, required=True, privacy=Privacy.HIGH
        )
    )
    form_number: str | None = sif_field(
        spec=FieldSpec(
            wire="FormNumber", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.HIGH
        )
    )
    billing_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="BillingDate", scalar=Scalar.DATE, required=True, privacy=Privacy.HIGH)
    )
    transaction_description: str | None = sif_field(
        spec=FieldSpec(
            wire="TransactionDescription",
            scalar=Scalar.NORMALIZED_STRING,
            required=True,
            privacy=Privacy.HIGH,
        )
    )
    billed_amount: DebitOrCreditAmount | None = sif_field(
        spec=FieldSpec(
            wire="BilledAmount", model=DebitOrCreditAmount, required=True, privacy=Privacy.HIGH
        )
    )
    ledger: codes.InvoiceLedger | str | None = sif_field(
        spec=FieldSpec(
            wire="Ledger",
            scalar=Scalar.TOKEN,
            code=codes.InvoiceLedger,
            required=True,
            privacy=Privacy.HIGH,
        )
    )
    charged_location_info_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="ChargedLocationInfoRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    net_amount: MonetaryAmount | None = sif_field(
        spec=FieldSpec(wire="NetAmount", model=MonetaryAmount, nillable=True, privacy=Privacy.HIGH)
    )
    tax_rate: Decimal | None = sif_field(
        spec=FieldSpec(wire="TaxRate", scalar=Scalar.DECIMAL, nillable=True, privacy=Privacy.HIGH)
    )
    tax_type: str | None = sif_field(
        spec=FieldSpec(
            wire="TaxType", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.HIGH
        )
    )
    tax_amount: MonetaryAmount | None = sif_field(
        spec=FieldSpec(wire="TaxAmount", model=MonetaryAmount, nillable=True, privacy=Privacy.HIGH)
    )
    created_by: str | None = sif_field(
        spec=FieldSpec(
            wire="CreatedBy", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    approved_by: str | None = sif_field(
        spec=FieldSpec(
            wire="ApprovedBy", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    item_detail: str | None = sif_field(
        spec=FieldSpec(
            wire="ItemDetail", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.HIGH
        )
    )
    due_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="DueDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.HIGH)
    )
    financial_account_ref_id_list: list[str] | None = sif_field(
        spec=FieldSpec(
            wire="FinancialAccountRefIdList",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            item="FinancialAccountRefId",
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    account_code_list: list[str] | None = sif_field(
        spec=FieldSpec(
            wire="AccountCodeList",
            scalar=Scalar.TOKEN,
            item="AccountCode",
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    accounting_period: str | None = sif_field(
        spec=FieldSpec(
            wire="AccountingPeriod",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    related_purchase_order_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="RelatedPurchaseOrderRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    purchasing_items: list[PurchasingItem] | None = sif_field(
        spec=FieldSpec(
            wire="PurchasingItems",
            model=PurchasingItem,
            item="PurchasingItem",
            items_required=True,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    voluntary: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="Voluntary",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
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
