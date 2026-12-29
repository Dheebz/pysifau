# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: student activity info."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar

from pysifau import codes
from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import (
    LocalCode,
    Location,
    SifExtendedElement,
    SifMetadata,
    StudentActivity,
    YearLevel,
)


@dataclass(slots=True, kw_only=True, repr=False)
class StudentActivityInfo(SifObject):
    """SIF ``StudentActivityInfo``.

    Co-curricular or extra-curricular activities (e.g., student organizations, inter-school
    sports, athletics, publications, band, orchestra, and service activities) in which students
    may participate.

    Attributes:
        ref_id: The ID (GUID) that uniquely identifies the instance of the object.
        title: Name of the co-curricular or extra-curricular activity.
        description: The description of the co-curricular or extra-curricular activity.
        student_activity_type: Information regarding the co-curricular or extra-curricular
            activity.
        student_activity_level: A description of the separation of level in the activity (e.g.
            House, Inter-school, Club, State, National).
        year_levels: Collection of year levels applicable to this co-curricular or
            extra-curricular activity.
        curricular_status: An indication of the degree to which an activity is related to a
            student's curriculum.
        location: Location where the activity takes place.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "StudentActivityInfo"
    sif_collection: ClassVar[str] = "StudentActivityInfos"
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
    title: str | None = sif_field(
        spec=FieldSpec(
            wire="Title", scalar=Scalar.NORMALIZED_STRING, required=True, privacy=Privacy.LOW
        )
    )
    description: str | None = sif_field(
        spec=FieldSpec(
            wire="Description", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    student_activity_type: StudentActivity | None = sif_field(
        spec=FieldSpec(
            wire="StudentActivityType", model=StudentActivity, required=True, privacy=Privacy.LOW
        )
    )
    student_activity_level: str | None = sif_field(
        spec=FieldSpec(
            wire="StudentActivityLevel",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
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
    curricular_status: codes.ActivityType | str | None = sif_field(
        spec=FieldSpec(
            wire="CurricularStatus",
            scalar=Scalar.TOKEN,
            code=codes.ActivityType,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    location: Location | None = sif_field(
        spec=FieldSpec(wire="Location", model=Location, nillable=True, privacy=Privacy.LOW)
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
