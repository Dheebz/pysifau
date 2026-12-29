# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: mark value info."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from typing import ClassVar

from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import (
    LocalCode,
    SifExtendedElement,
    SifMetadata,
    ValidLetterMark,
    YearLevel,
)


@dataclass(slots=True, kw_only=True, repr=False)
class MarkValueInfo(SifObject):
    """SIF ``MarkValueInfo``.

    This object defines the types of values allowed for a mark and the domain for each mark
    value. At least one of the Percentage, Numeric, Letter or Narrative nodes must be used to
    create a valid MarkValueInfo.

    Attributes:
        ref_id: The Id (GUID) that uniquely identifies this MarkValueInfo entity.
        school_info_ref_id: The Id (GUID) that uniquely identifies the School that these Mark
            Values apply to.
        year_levels: The year levels that this MarkValueInfo applies to.
        name: The text name of the value list ("Letter Grades", "Letter Grades (+/-)", "ESU",
            "Pass/Fail", "Override Grades", "Citizenship Comment Codes", etc.).
        percentage_minimum: The minimum percent value accepted for this mark.
        percentage_maximum: The maximum percent value accepted for this mark.
        percentage_passing_grade: The threshold for a mark to be considered passing.
        numeric_precision: Number of significant digits.
        numeric_scale: Number of decimal places.
        numeric_low: Lowest Mark in the range (e.g., 98, 3.95).
        numeric_high: Highest Mark in the range (e.g., 100, 4.0).
        numeric_passing_grade: The threshold for a mark to be considered passing.
        valid_letter_mark_list: List of specific valid letter Marks.
        narrative: If present, indicates that a free-form text narrative is accepted.
        narrative_maximum_size: An integer value representing the maximum number of Unicode
            characters for the narrative, the UTF-8 encoding of which may be longer.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "MarkValueInfo"
    sif_collection: ClassVar[str] = "MarkValueInfos"
    sif_privacy: ClassVar[Privacy] = Privacy.MEDIUM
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
    school_info_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="SchoolInfoRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            required=True,
            privacy=Privacy.LOW,
        )
    )
    year_levels: list[YearLevel] | None = sif_field(
        spec=FieldSpec(
            wire="YearLevels",
            model=YearLevel,
            item="YearLevel",
            items_required=True,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    name: str | None = sif_field(
        spec=FieldSpec(wire="Name", scalar=Scalar.STRING, required=True, privacy=Privacy.LOW)
    )
    percentage_minimum: Decimal | None = sif_field(
        spec=FieldSpec(
            wire="PercentageMinimum", scalar=Scalar.DECIMAL, nillable=True, privacy=Privacy.LOW
        )
    )
    percentage_maximum: Decimal | None = sif_field(
        spec=FieldSpec(
            wire="PercentageMaximum", scalar=Scalar.DECIMAL, nillable=True, privacy=Privacy.LOW
        )
    )
    percentage_passing_grade: Decimal | None = sif_field(
        spec=FieldSpec(
            wire="PercentagePassingGrade", scalar=Scalar.DECIMAL, nillable=True, privacy=Privacy.LOW
        )
    )
    numeric_precision: int | None = sif_field(
        spec=FieldSpec(
            wire="NumericPrecision", scalar=Scalar.UNSIGNED_INT, nillable=True, privacy=Privacy.LOW
        )
    )
    numeric_scale: int | None = sif_field(
        spec=FieldSpec(
            wire="NumericScale", scalar=Scalar.UNSIGNED_INT, nillable=True, privacy=Privacy.LOW
        )
    )
    numeric_low: Decimal | None = sif_field(
        spec=FieldSpec(wire="NumericLow", scalar=Scalar.DECIMAL, nillable=True, privacy=Privacy.LOW)
    )
    numeric_high: Decimal | None = sif_field(
        spec=FieldSpec(
            wire="NumericHigh", scalar=Scalar.DECIMAL, nillable=True, privacy=Privacy.LOW
        )
    )
    numeric_passing_grade: Decimal | None = sif_field(
        spec=FieldSpec(
            wire="NumericPassingGrade", scalar=Scalar.DECIMAL, nillable=True, privacy=Privacy.LOW
        )
    )
    valid_letter_mark_list: list[ValidLetterMark] | None = sif_field(
        spec=FieldSpec(
            wire="ValidLetterMarkList",
            model=ValidLetterMark,
            item="ValidLetterMark",
            items_required=True,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    narrative: str | None = sif_field(
        spec=FieldSpec(wire="Narrative", scalar=Scalar.STRING, required=True, privacy=Privacy.LOW)
    )
    narrative_maximum_size: int | None = sif_field(
        spec=FieldSpec(
            wire="NarrativeMaximumSize",
            scalar=Scalar.UNSIGNED_INT,
            nillable=True,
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
