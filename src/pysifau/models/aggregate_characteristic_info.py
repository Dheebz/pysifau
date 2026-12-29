# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: aggregate characteristic info."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar

from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import LocalCode, SifExtendedElement, SifMetadata


@dataclass(slots=True, kw_only=True, repr=False)
class AggregateCharacteristicInfo(SifObject):
    """SIF ``AggregateCharacteristicInfo``.

    This object defines the attribute of a group of objects that implicitly or explicitly
    defines a subset of the group for statistical purposes.

    Attributes:
        ref_id: Key for aggregate characteristic information.
        description: Describes the supercategory of the characteristic described in the
            Definition element below.
        definition: Defines the aggregate characteristic information.
        element_name: Reference to SIF elements or external authority (e.g.,
            StudentPersonal/PersonInfo/Demographics/Sex).
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "AggregateCharacteristicInfo"
    sif_collection: ClassVar[str] = "AggregateCharacteristicInfos"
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
    description: str | None = sif_field(
        spec=FieldSpec(wire="Description", scalar=Scalar.STRING, nillable=True, privacy=Privacy.LOW)
    )
    definition: str | None = sif_field(
        spec=FieldSpec(wire="Definition", scalar=Scalar.TOKEN, required=True, privacy=Privacy.LOW)
    )
    element_name: str | None = sif_field(
        spec=FieldSpec(wire="ElementName", scalar=Scalar.TOKEN, nillable=True, privacy=Privacy.LOW)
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
