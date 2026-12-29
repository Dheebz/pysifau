# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: journal."""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
from typing import ClassVar

from pysifau import codes
from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifModel, SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import (
    JournalAdjustment,
    LocalCode,
    MonetaryAmount,
    SifExtendedElement,
    SifMetadata,
)


@dataclass(slots=True, kw_only=True, repr=False)
class OriginatingTransactionRefId(SifModel):
    """SIF ``OriginatingTransactionRefId``.

    RefId of the originating transaction which requires adjustment. This could be an Invoice,
    PaymentReceipt or PurchaseOrder.

    Attributes:
        sif_ref_object: SIF ``SIF_RefObject``.
        value: The text of the element.
    """

    sif_ref_object: codes.OriginatingTransactionRefIdSifRefObject | str | None = sif_field(
        spec=FieldSpec(
            wire="SIF_RefObject",
            scalar=Scalar.TOKEN,
            code=codes.OriginatingTransactionRefIdSifRefObject,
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
class Journal(SifObject):
    """SIF ``Journal``.

    This object is used to adjust balances between accounts. It is typically used to correct
    chart of account coding errors (e.g. created invoices for parents against the maths chart of
    account code when it should have been English).

    Attributes:
        ref_id: Journal Id.
        local_id: The Local Id of the journal.
        debit_financial_account_ref_id: RefId of account to debit.
        credit_financial_account_ref_id: RefId of account to credit.
        debit_account_code: Account to debit.
        credit_account_code: Account to credit.
        originating_transaction_ref_id: RefId of the originating transaction which requires
            adjustment. This could be an Invoice, PaymentReceipt or PurchaseOrder.
        amount: Amount to transfer between the two accounts.
        gst_code_original: Original GST code for journal transfer (if required).
        gst_code_replacement: Replacement GST code for journal transfer (if required).
        note: Note about the journal.
        journal_adjustment_list: Details of the Adjustment if it requires more than one line.
        created_date: Date on which journal was created.
        approved_date: Date on which journal was approved.
        created_by: Authority or person who created the journal.
        approved_by: Authority or person who approved the journal.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "Journal"
    sif_collection: ClassVar[str] = "Journals"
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
    debit_financial_account_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="DebitFinancialAccountRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    credit_financial_account_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="CreditFinancialAccountRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    debit_account_code: str | None = sif_field(
        spec=FieldSpec(
            wire="DebitAccountCode", scalar=Scalar.TOKEN, nillable=True, privacy=Privacy.HIGH
        )
    )
    credit_account_code: str | None = sif_field(
        spec=FieldSpec(
            wire="CreditAccountCode", scalar=Scalar.TOKEN, nillable=True, privacy=Privacy.HIGH
        )
    )
    originating_transaction_ref_id: OriginatingTransactionRefId | None = sif_field(
        spec=FieldSpec(
            wire="OriginatingTransactionRefId",
            model=OriginatingTransactionRefId,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    amount: MonetaryAmount | None = sif_field(
        spec=FieldSpec(wire="Amount", model=MonetaryAmount, required=True, privacy=Privacy.HIGH)
    )
    gst_code_original: str | None = sif_field(
        spec=FieldSpec(
            wire="GSTCodeOriginal",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    gst_code_replacement: str | None = sif_field(
        spec=FieldSpec(
            wire="GSTCodeReplacement",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    note: str | None = sif_field(
        spec=FieldSpec(
            wire="Note", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.HIGH
        )
    )
    journal_adjustment_list: list[JournalAdjustment] | None = sif_field(
        spec=FieldSpec(
            wire="JournalAdjustmentList",
            model=JournalAdjustment,
            item="JournalAdjustment",
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    created_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="CreatedDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.LOW)
    )
    approved_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="ApprovedDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.LOW)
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
