# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: financial account."""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
from typing import ClassVar

from pysifau import codes
from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import LocalCode, SifExtendedElement, SifMetadata


@dataclass(slots=True, kw_only=True, repr=False)
class FinancialAccount(SifObject):
    """SIF ``FinancialAccount``.

    This object communicates information about a financial account.

    Attributes:
        ref_id: GUID that identifies this financial account.
        local_id: The Local Id of Financial Account.
        parent_account_ref_id: Identifier of a parent account of the account. Can be used to
            construct a hierarchical tree of nesting accounts, e.g. "Revenue" -- "Revenue-Grant"
            -- "Revenue-Grant-Commonwealth".
        charged_location_info_ref_id: Location associated with the account
        account_number: Account number used for ledger.
        name: Name of the account.
        description: Description of the account.
        class_type: The class of the account
        account_code: Account code charged to this item.
        creation_date: Account creation date.
        creation_time: Account creation time.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "FinancialAccount"
    sif_collection: ClassVar[str] = "FinancialAccounts"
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
    parent_account_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="ParentAccountRefId",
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
    account_number: str | None = sif_field(
        spec=FieldSpec(
            wire="AccountNumber",
            scalar=Scalar.NORMALIZED_STRING,
            required=True,
            privacy=Privacy.HIGH,
        )
    )
    name: str | None = sif_field(
        spec=FieldSpec(
            wire="Name", scalar=Scalar.NORMALIZED_STRING, required=True, privacy=Privacy.HIGH
        )
    )
    description: str | None = sif_field(
        spec=FieldSpec(
            wire="Description", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.HIGH
        )
    )
    class_type: codes.FinancialAccountClassType | str | None = sif_field(
        spec=FieldSpec(
            wire="ClassType",
            scalar=Scalar.TOKEN,
            code=codes.FinancialAccountClassType,
            required=True,
            privacy=Privacy.HIGH,
        )
    )
    account_code: str | None = sif_field(
        spec=FieldSpec(wire="AccountCode", scalar=Scalar.TOKEN, nillable=True)
    )
    creation_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="CreationDate", scalar=Scalar.DATE, required=True, privacy=Privacy.HIGH)
    )
    creation_time: dt.time | None = sif_field(
        spec=FieldSpec(wire="CreationTime", scalar=Scalar.TIME, required=True, privacy=Privacy.HIGH)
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
