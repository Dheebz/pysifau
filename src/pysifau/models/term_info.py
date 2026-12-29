# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: term info."""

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
class TermInfo(SifObject):
    """SIF ``TermInfo``.

    This object provides information about a term; i.e., a reportable period of time.

    Attributes:
        ref_id: The ID (GUID) that uniquely identifies this TermInfo entity.
        school_info_ref_id: The ID (GUID) that identifies the school where the term is used.
        school_year: School year for which the information is applicable, expressed as the
            four-digit year in which the school year ends (e.g., "2009").
        start_date: Starting date of the term.
        end_date: Ending date of the term.
        description: Text-based description of the term.
        relative_duration: Portion of the school year represented by this term, expressed in
            decimal form precise to 4 decimal places (e.g., 0.1333).
        term_code: Locally-defined code.
        track: The name, description, or code of the track that contains this term. This is used
            when there are multiple tracks within a school. For instance, kindergarten commonly
            has a different set of terms than other grades within the school.
        term_span: What sort of Session this TermSpan equates to.
        marking_term: Does this TermInfo represent a marking period?
        scheduling_term: Does this TermInfo represent a scheduling term?
        attendance_term: Does this TermInfo represent an attendance term?
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "TermInfo"
    sif_collection: ClassVar[str] = "TermInfos"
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
    school_info_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="SchoolInfoRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            required=True,
            privacy=Privacy.LOW,
        )
    )
    school_year: int | None = sif_field(
        spec=FieldSpec(wire="SchoolYear", scalar=Scalar.G_YEAR, required=True, privacy=Privacy.LOW)
    )
    start_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="StartDate", scalar=Scalar.DATE, required=True, privacy=Privacy.LOW)
    )
    end_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="EndDate", scalar=Scalar.DATE, required=True, privacy=Privacy.LOW)
    )
    description: str | None = sif_field(
        spec=FieldSpec(
            wire="Description", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    relative_duration: str | None = sif_field(
        spec=FieldSpec(
            wire="RelativeDuration",
            scalar=Scalar.TOKEN,
            pattern="0|1|1\\.0?0?0?0?|0\\.[0-9][0-9]?[0-9]?[0-9]?",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    term_code: str | None = sif_field(
        spec=FieldSpec(
            wire="TermCode", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    track: str | None = sif_field(
        spec=FieldSpec(
            wire="Track", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    term_span: codes.SessionType | str | None = sif_field(
        spec=FieldSpec(
            wire="TermSpan",
            scalar=Scalar.TOKEN,
            code=codes.SessionType,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    marking_term: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="MarkingTerm",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    scheduling_term: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="SchedulingTerm",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    attendance_term: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="AttendanceTerm",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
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
