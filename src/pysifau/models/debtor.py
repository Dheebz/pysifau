# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: debtor."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar

from pysifau import codes
from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifModel, SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import Address, LocalCode, SifExtendedElement, SifMetadata


@dataclass(slots=True, kw_only=True, repr=False)
class BilledEntity(SifModel):
    """SIF ``BilledEntity``.

    Id of the entity referred to by this object (e.g., student, employee, organization).

    Attributes:
        sif_ref_object: SIF object referenced by BilledEntity.
        value: The text of the element.
    """

    sif_ref_object: codes.BilledEntitySifRefObject | str | None = sif_field(
        spec=FieldSpec(
            wire="SIF_RefObject",
            scalar=Scalar.TOKEN,
            code=codes.BilledEntitySifRefObject,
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
class Debtor(SifObject):
    """SIF ``Debtor``.

    This object is used to capture general information about debtors.

    Attributes:
        ref_id: Debtor Id.
        local_id: The Local Id of this debtor.
        billed_entity: Id of the entity referred to by this object (e.g., student, employee,
            organization).
        address_list: Addresses of the debtor to be used for billing. These addresses override
            any addresses found in the Billed Entity.
        billing_name: Name of the entity to be used for billing (e.g. company name rather than
            individual name).
        billing_note: Note about billing requirements.
        discount: Any discount amount applicable to this debtor (e.g. family discount for
            scholarship, number of children enrolled). Is a percentage.
        bsb: Debtor's BSB number.
        account_number: Debtor's account number.
        account_name: Debtor's account name.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "Debtor"
    sif_collection: ClassVar[str] = "Debtors"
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
    billed_entity: BilledEntity | None = sif_field(
        spec=FieldSpec(wire="BilledEntity", model=BilledEntity, required=True, privacy=Privacy.HIGH)
    )
    address_list: list[Address] | None = sif_field(
        spec=FieldSpec(
            wire="AddressList",
            model=Address,
            item="Address",
            items_required=True,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    billing_name: str | None = sif_field(
        spec=FieldSpec(
            wire="BillingName", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.HIGH
        )
    )
    billing_note: str | None = sif_field(
        spec=FieldSpec(
            wire="BillingNote", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.HIGH
        )
    )
    discount: str | None = sif_field(
        spec=FieldSpec(
            wire="Discount", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.HIGH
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
