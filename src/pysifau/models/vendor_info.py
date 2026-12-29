# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: vendor info."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar

from pysifau import codes
from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import ContactInfo, LocalCode, SifExtendedElement, SifMetadata


@dataclass(slots=True, kw_only=True, repr=False)
class VendorInfo(SifObject):
    """SIF ``VendorInfo``.

    This object contains basic vendor information (commonly known as creditors).

    Attributes:
        ref_id: Vendor Id.
        local_id: The Local Id of this vendor.
        name: Name of the vendor.
        contact_info: Contact information.
        customer_id: Account number or other Id.
        abn: Australian Business Number.
        registered_for_gst: The vendor is registered to collect GST.
        payment_terms: The vendors payment terms (typically expressed as number of days e.g. 14
            days).
        b_pay: BPay Id.
        bsb: Vendor's BSB number.
        account_number: Vendor's account number.
        account_name: Vendor's account name.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "VendorInfo"
    sif_collection: ClassVar[str] = "VendorInfos"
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
    name: str | None = sif_field(
        spec=FieldSpec(
            wire="Name", scalar=Scalar.NORMALIZED_STRING, required=True, privacy=Privacy.LOW
        )
    )
    contact_info: ContactInfo | None = sif_field(
        spec=FieldSpec(wire="ContactInfo", model=ContactInfo, nillable=True, privacy=Privacy.LOW)
    )
    customer_id: str | None = sif_field(
        spec=FieldSpec(
            wire="CustomerId", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    abn: str | None = sif_field(
        spec=FieldSpec(
            wire="ABN", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    registered_for_gst: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="RegisteredForGST",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    payment_terms: str | None = sif_field(
        spec=FieldSpec(
            wire="PaymentTerms", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    b_pay: str | None = sif_field(
        spec=FieldSpec(
            wire="BPay", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    bsb: str | None = sif_field(
        spec=FieldSpec(
            wire="BSB", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    account_number: str | None = sif_field(
        spec=FieldSpec(
            wire="AccountNumber",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    account_name: str | None = sif_field(
        spec=FieldSpec(
            wire="AccountName", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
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
