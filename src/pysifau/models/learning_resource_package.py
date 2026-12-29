# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: learning resource package."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar

from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import BinaryData, ReferenceData, TextData, XMLData


@dataclass(slots=True, kw_only=True, repr=False)
class LearningResourcePackage(SifObject):
    """SIF ``LearningResourcePackage``.

    Attributes:
        ref_id: The GUID of the Object
        xml_data: Contains an arbitrary XML element, encoded in UTF-8.
        text_data: Contains arbitrary text, encoded in UTF-8.
        binary_data: Contains the base64Binary encoding of binary or text data not encoded in
            UTF-8.
        reference: References external content via a URL.
    """

    sif_name: ClassVar[str] = "LearningResourcePackage"
    sif_collection: ClassVar[str] = "LearningResourcePackages"
    sif_privacy: ClassVar[Privacy] = Privacy.UNRATED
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
    xml_data: XMLData | None = sif_field(spec=FieldSpec(wire="XMLData", model=XMLData, one_of=True))
    text_data: TextData | None = sif_field(
        spec=FieldSpec(wire="TextData", model=TextData, one_of=True)
    )
    binary_data: BinaryData | None = sif_field(
        spec=FieldSpec(wire="BinaryData", model=BinaryData, one_of=True)
    )
    reference: ReferenceData | None = sif_field(
        spec=FieldSpec(wire="Reference", model=ReferenceData, one_of=True)
    )
