# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: nap code frame."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar

from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import (
    LocalCode,
    NAPTestContent,
    NAPTestletCodeFrame,
    SifExtendedElement,
    SifMetadata,
)


@dataclass(slots=True, kw_only=True, repr=False)
class NAPCodeFrame(SifObject):
    """SIF ``NAPCodeFrame``.

    This object replicates the codeframe information about each NAPLAN test (per year level and
    domain), as a tree of GUIDs pointing to the relevant testlet and item/stimulus objects, so
    that the structure of the test can be traversed within one object.

    Attributes:
        ref_id: The GUID that uniquely identifies an instance of the object.
        nap_test_ref_id: The GUID that identifies the associated NAP test object.
        test_content: Contents of an assessment assigned in the context of NAP, targeted at a
            particular domain and year level.
        testlet_list: List of Testlets.
        local_code_list: List of Local Codes.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "NAPCodeFrame"
    sif_collection: ClassVar[str] = "NAPCodeFrames"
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
            required=True,
            privacy=Privacy.LOW,
        )
    )
    test_content: NAPTestContent | None = sif_field(
        spec=FieldSpec(wire="TestContent", model=NAPTestContent, required=True, privacy=Privacy.LOW)
    )
    testlet_list: list[NAPTestletCodeFrame] | None = sif_field(
        spec=FieldSpec(
            wire="TestletList",
            model=NAPTestletCodeFrame,
            item="Testlet",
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
