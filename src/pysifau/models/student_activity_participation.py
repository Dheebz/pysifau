# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: student activity participation."""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
from typing import ClassVar

from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import LocalCode, SifExtendedElement, SifMetadata


@dataclass(slots=True, kw_only=True, repr=False)
class StudentActivityParticipation(SifObject):
    """SIF ``StudentActivityParticipation``.

    This object provides information on a co-curricular or extra-curricular activity in which a
    student participates during a given school year.

    Attributes:
        ref_id: The ID (GUID) that uniquely identifies the instance of the object.
        student_personal_ref_id: GUID that identifies the student participating in the activity.
        student_activity_info_ref_id: GUID that identifies the activity in which the student
            participates.
        school_year: School year for which the information is applicable, expressed as the
            four-digit year in which the school year ends (e.g., "2009").
        participation_comment: Comment related to the student's participation in the activity.
        start_date: This is the date from which the activity participation is valid (inclusive).
        end_date: This is the date through which the activity participation is valid
            (inclusive). If element is supported by the publisher/responder, should contain a
            date if the student withdraws from the activity before the end of the school year.
        role: Specific role the student plays in the activity (e.g., band leader, student body
            president).
        recognition_list: List of awards and other types of recognition given to the student for
            this activity.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "StudentActivityParticipation"
    sif_collection: ClassVar[str] = "StudentActivityParticipations"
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
    student_personal_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="StudentPersonalRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            required=True,
            privacy=Privacy.LOW,
        )
    )
    student_activity_info_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="StudentActivityInfoRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            required=True,
            privacy=Privacy.LOW,
        )
    )
    school_year: int | None = sif_field(
        spec=FieldSpec(wire="SchoolYear", scalar=Scalar.G_YEAR, nillable=True, privacy=Privacy.LOW)
    )
    participation_comment: str | None = sif_field(
        spec=FieldSpec(
            wire="ParticipationComment", scalar=Scalar.STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    start_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="StartDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.LOW)
    )
    end_date: dt.date | None = sif_field(
        spec=FieldSpec(wire="EndDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.LOW)
    )
    role: str | None = sif_field(
        spec=FieldSpec(
            wire="Role", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    recognition_list: list[str] | None = sif_field(
        spec=FieldSpec(
            wire="RecognitionList",
            scalar=Scalar.NORMALIZED_STRING,
            item="Recognition",
            items_required=True,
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
