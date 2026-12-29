# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: aggregate statistic info."""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
from typing import ClassVar

from pysifau import codes
from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import (
    CalculationRule,
    ExclusionRule,
    LocalCode,
    Location,
    SifExtendedElement,
    SifMetadata,
)


@dataclass(slots=True, kw_only=True, repr=False)
class AggregateStatisticInfo(SifObject):
    """SIF ``AggregateStatisticInfo``.

    This object defines the data that is being aggregated as well as the type of measurement
    that is being performed.

    Attributes:
        ref_id: Key
        statistic_name: Name of Aggregate Statistic
        calculation_rule: Rule for calculating the aggregate statistic
        approval_date: Date for which the statistic is initially valid
        expiration_date: Date after which the statistic is no longer valid
        exclusion_rules: Rules for which statistic may not be reported.
        source: System providing the data: i.e., SIS, Transportation,
        effective_date: Effective date of the statistic
        discontinue_date: Discontinue date of the statistic
        location: Location where the activity takes place.
        measure: Type of the statistic.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "AggregateStatisticInfo"
    sif_collection: ClassVar[str] = "AggregateStatisticInfos"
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
    statistic_name: str | None = sif_field(
        spec=FieldSpec(
            wire="StatisticName", scalar=Scalar.TOKEN, required=True, privacy=Privacy.LOW
        )
    )
    calculation_rule: CalculationRule | None = sif_field(
        spec=FieldSpec(
            wire="CalculationRule", model=CalculationRule, nillable=True, privacy=Privacy.LOW
        )
    )
    approval_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="ApprovalDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.LOW)
    )
    expiration_date: dt.date | None = sif_field(
        spec=FieldSpec(
            wire="ExpirationDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.LOW
        )
    )
    exclusion_rules: list[ExclusionRule] | None = sif_field(
        spec=FieldSpec(
            wire="ExclusionRules",
            model=ExclusionRule,
            item="ExclusionRule",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    source: str | None = sif_field(
        spec=FieldSpec(wire="Source", scalar=Scalar.TOKEN, nillable=True, privacy=Privacy.LOW)
    )
    effective_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="EffectiveDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.LOW)
    )
    discontinue_date: dt.date | None = sif_field(
        spec=FieldSpec(
            wire="DiscontinueDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.LOW
        )
    )
    location: Location | None = sif_field(
        spec=FieldSpec(wire="Location", model=Location, nillable=True, privacy=Privacy.LOW)
    )
    measure: codes.AggregateStatisticInfoMeasure | str | None = sif_field(
        spec=FieldSpec(
            wire="Measure",
            scalar=Scalar.TOKEN,
            code=codes.AggregateStatisticInfoMeasure,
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
