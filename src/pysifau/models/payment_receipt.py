# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: payment receipt."""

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
    DebitOrCreditAmount,
    LocalCode,
    MonetaryAmount,
    PaymentReceiptLine,
    SifExtendedElement,
    SifMetadata,
)


@dataclass(slots=True, kw_only=True, repr=False)
class PaymentReceipt(SifObject):
    """SIF ``PaymentReceipt``.

    This object complements the Invoice object, and contains information about the payment of an
    Invoice object.

    Attributes:
        ref_id: GUID for this payment or receipt. The application that owns this object is
            responsible for generating this unique Id.
        local_id: The Local Id of this payment or receipt.
        transaction_type: Type of transaction.
        invoice_ref_id: A pointer back to the Invoice object corresponding to this payment. Is
            omitted for general ledger transactions, creditor receipts and debtor payments. To
            be used if this payment is only for one invoice.
        payment_receipt_line_list: A List of pointers back to the Invoice object corresponding
            to this payment. Is omitted for general ledger transactions, creditor receipts and
            debtor payments. To be used when this payment is associated with more than one
            invoice.
        vendor_info_ref_id: A pointer back to the vendor associated with the Invoice object, if
            applicable.
        debtor_ref_id: A pointer back to the debtor associated with the Invoice object, if
            applicable.
        charged_location_info_ref_id: Id of the location billed for this transaction.
        transaction_date: Date transaction was made.
        transaction_amount: Amount received.
        received_transaction_id: Memo transaction Id from other vendor software.
        financial_account_ref_id_list: List of RefIds of financial account codes.
        account_code_list: List of financial account codes.
        transaction_description: Description of the transaction.
        tax_rate: Rate of tax included in the billed amount.
        tax_amount: Amount of tax included in the billed amount.
        transaction_method: Method through which transaction was made (e.g. cash, credit card).
            If a receipt is made using two receipt methods (e.g. $20 in cash and $80 on credit),
            two PaymentReceipt objects are expected to be created, rather than a single object
            with mixed receipt method.
        cheque_number: The cheque number issued, if paying creditors by cheque.
        transaction_note: Note about the receipt or payment.
        accounting_period: The accounting period against which the transaction is billed.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "PaymentReceipt"
    sif_collection: ClassVar[str] = "PaymentReceipts"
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
    local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="LocalId", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    transaction_type: codes.PaymentReceiptTransactionType | str | None = sif_field(
        spec=FieldSpec(
            wire="TransactionType",
            scalar=Scalar.TOKEN,
            code=codes.PaymentReceiptTransactionType,
            required=True,
            privacy=Privacy.HIGH,
        )
    )
    invoice_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="InvoiceRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    payment_receipt_line_list: list[PaymentReceiptLine] | None = sif_field(
        spec=FieldSpec(
            wire="PaymentReceiptLineList",
            model=PaymentReceiptLine,
            item="PaymentReceiptLine",
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    vendor_info_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="VendorInfoRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    debtor_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="DebtorRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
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
    transaction_date: dt.date | None = sif_field(
        spec=FieldSpec(
            wire="TransactionDate", scalar=Scalar.DATE, required=True, privacy=Privacy.HIGH
        )
    )
    transaction_amount: DebitOrCreditAmount | None = sif_field(
        spec=FieldSpec(
            wire="TransactionAmount", model=DebitOrCreditAmount, required=True, privacy=Privacy.HIGH
        )
    )
    received_transaction_id: str | None = sif_field(
        spec=FieldSpec(
            wire="ReceivedTransactionId",
            scalar=Scalar.NORMALIZED_STRING,
            required=True,
            privacy=Privacy.HIGH,
        )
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
    transaction_description: str | None = sif_field(
        spec=FieldSpec(
            wire="TransactionDescription",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    tax_rate: Decimal | None = sif_field(
        spec=FieldSpec(wire="TaxRate", scalar=Scalar.DECIMAL, nillable=True, privacy=Privacy.HIGH)
    )
    tax_amount: MonetaryAmount | None = sif_field(
        spec=FieldSpec(wire="TaxAmount", model=MonetaryAmount, nillable=True, privacy=Privacy.HIGH)
    )
    transaction_method: str | None = sif_field(
        spec=FieldSpec(
            wire="TransactionMethod",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    cheque_number: str | None = sif_field(
        spec=FieldSpec(
            wire="ChequeNumber",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    transaction_note: str | None = sif_field(
        spec=FieldSpec(
            wire="TransactionNote",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    accounting_period: str | None = sif_field(
        spec=FieldSpec(
            wire="AccountingPeriod",
            scalar=Scalar.NORMALIZED_STRING,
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
