# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: nap testlet."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar

from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import (
    LocalCode,
    NAPTestItem2,
    NAPTestletContent,
    SifExtendedElement,
    SifMetadata,
)


@dataclass(slots=True, kw_only=True, repr=False)
class NAPTestlet(SifObject):
    """SIF ``NAPTestlet``.

    This object represents a student's attempt to undergo NAP assessment in a particular test.

    Attributes:
        ref_id: The GUID that uniquely identifies an instance of the object.
        nap_test_ref_id: The GUID for the test that the student is sitting. May be linking to
            prior codeframe download.
        nap_test_local_id: Local identifier of NAP test.
        testlet_content: Contents of a Testlet in the context of NAP.
        test_item_list: List of test items contained in the testlet.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "NAPTestlet"
    sif_collection: ClassVar[str] = "NAPTestlets"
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
    nap_test_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="NAPTestRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    nap_test_local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="NAPTestLocalId",
            scalar=Scalar.NORMALIZED_STRING,
            required=True,
            privacy=Privacy.LOW,
        )
    )
    testlet_content: NAPTestletContent | None = sif_field(
        spec=FieldSpec(
            wire="TestletContent", model=NAPTestletContent, required=True, privacy=Privacy.LOW
        )
    )
    test_item_list: list[NAPTestItem2] | None = sif_field(
        spec=FieldSpec(
            wire="TestItemList",
            model=NAPTestItem2,
            item="TestItem",
            required=True,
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
