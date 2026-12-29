# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: collection round."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar

from pysifau import codes
from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import AGRound, LocalCode, SifExtendedElement, SifMetadata


@dataclass(slots=True, kw_only=True, repr=False)
class CollectionRound(SifObject):
    """SIF ``CollectionRound``.

    Object reporting the rounds available for submission of a particular Australian Government
    (AG) Collection. Object is published by the Australian Government Schools hub.

    Attributes:
        ref_id: GUID for this Status Report. The application that owns this object is
            responsible for generating this unique Id.
        ag_collection: The type of AG Collection.
        collection_year: Data Year
        ag_round_list: List of Rounds available for the particular collection.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "CollectionRound"
    sif_collection: ClassVar[str] = "CollectionRounds"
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
    ag_collection: codes.AGCollection | str | None = sif_field(
        spec=FieldSpec(
            wire="AGCollection",
            scalar=Scalar.TOKEN,
            code=codes.AGCollection,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    collection_year: int | None = sif_field(
        spec=FieldSpec(
            wire="CollectionYear", scalar=Scalar.G_YEAR, required=True, privacy=Privacy.LOW
        )
    )
    ag_round_list: list[AGRound] | None = sif_field(
        spec=FieldSpec(
            wire="AGRoundList", model=AGRound, item="AGRound", required=True, privacy=Privacy.LOW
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
