# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: aggregate statistic fact."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from typing import ClassVar

from pysifau import codes
from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import LocalCode, SifExtendedElement, SifMetadata


@dataclass(slots=True, kw_only=True, repr=False)
class AggregateStatisticFact(SifObject):
    """SIF ``AggregateStatisticFact``.

    This object is the actual value of a statistical measurement. It is always associated with
    one statistic and one or more characteristics.

    Attributes:
        ref_id: SIF ``RefId``.
        aggregate_statistic_info_ref_id: Reference to statistic defined by
        characteristics: Reference to one or more AggregateCharacteristicInfo objects.
        excluded: Can the fact be excluded?
        value: Value of the fact.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "AggregateStatisticFact"
    sif_collection: ClassVar[str] = "AggregateStatisticFacts"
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
    aggregate_statistic_info_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="AggregateStatisticInfoRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            required=True,
            privacy=Privacy.LOW,
        )
    )
    characteristics: list[str] | None = sif_field(
        spec=FieldSpec(
            wire="Characteristics",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            item="AggregateCharacteristicInfoRefId",
            items_required=True,
            required=True,
            privacy=Privacy.LOW,
        )
    )
    excluded: codes.AggregateStatisticFactExcluded | str | None = sif_field(
        spec=FieldSpec(
            wire="Excluded",
            scalar=Scalar.TOKEN,
            code=codes.AggregateStatisticFactExcluded,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    value: Decimal | None = sif_field(
        spec=FieldSpec(wire="Value", scalar=Scalar.DECIMAL, required=True, privacy=Privacy.LOW)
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
