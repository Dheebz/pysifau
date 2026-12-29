# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: student contact personal."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar

from pysifau import codes
from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import (
    LocalCode,
    OtherId,
    PersonInfo,
    SifExtendedElement,
    SifMetadata,
    WorkingWithChildrenCheck,
)


@dataclass(slots=True, kw_only=True, repr=False)
class StudentContactPersonal(SifObject):
    """SIF ``StudentContactPersonal``.

    This object contains information about the people who are referenced as student contacts.

    Attributes:
        ref_id: The ID (GUID) that uniquely identifies the instance of the object.
        local_id: The locally-assigned identifier for this person. Note: LocalId may be used as
            a unique person identifier rather than a unique contact identifier. In this case
            there may be more than one StudentContactPersonal instance with the same LocalId.
        other_id_list: Lists all "other" identifiers associated with the contact.
        person_info: Personal Information
        employment_type: Code that defines employment type. This is compulsory for Parents or
            Guardians of the Student.
        school_educational_level: The highest level of education completed by the contact
            person.
        non_school_education: This reflects the level of the Contact's Non-School Education.
        employment: Text describing employment.
        workplace: Workplace of Contact.
        working_with_children_check: Eligibility of student contact to work with children. Used
            when student contact is engaged by school on an ad hoc basis to engage with
            students, e.g. in homestays.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "StudentContactPersonal"
    sif_collection: ClassVar[str] = "StudentContactPersonals"
    sif_privacy: ClassVar[Privacy] = Privacy.HIGH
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
    local_id: str | None = sif_field(
        spec=FieldSpec(
            wire="LocalId", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.MEDIUM
        )
    )
    other_id_list: list[OtherId] | None = sif_field(
        spec=FieldSpec(
            wire="OtherIdList",
            model=OtherId,
            item="OtherId",
            items_required=True,
            nillable=True,
            privacy=Privacy.MEDIUM,
        )
    )
    person_info: PersonInfo | None = sif_field(
        spec=FieldSpec(wire="PersonInfo", model=PersonInfo, required=True, privacy=Privacy.HIGH)
    )
    employment_type: codes.EmploymentType | str | None = sif_field(
        spec=FieldSpec(
            wire="EmploymentType",
            scalar=Scalar.TOKEN,
            code=codes.EmploymentType,
            nillable=True,
            privacy=Privacy.MEDIUM,
        )
    )
    school_educational_level: codes.SchoolEducationLevelType | str | None = sif_field(
        spec=FieldSpec(
            wire="SchoolEducationalLevel",
            scalar=Scalar.TOKEN,
            code=codes.SchoolEducationLevelType,
            nillable=True,
            privacy=Privacy.MEDIUM,
        )
    )
    non_school_education: codes.NonSchoolEducation | str | None = sif_field(
        spec=FieldSpec(
            wire="NonSchoolEducation",
            scalar=Scalar.TOKEN,
            code=codes.NonSchoolEducation,
            nillable=True,
            privacy=Privacy.MEDIUM,
        )
    )
    employment: str | None = sif_field(
        spec=FieldSpec(
            wire="Employment",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.MEDIUM,
        )
    )
    workplace: str | None = sif_field(
        spec=FieldSpec(
            wire="Workplace", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.MEDIUM
        )
    )
    working_with_children_check: WorkingWithChildrenCheck | None = sif_field(
        spec=FieldSpec(
            wire="WorkingWithChildrenCheck",
            model=WorkingWithChildrenCheck,
            nillable=True,
            privacy=Privacy.HIGH,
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
