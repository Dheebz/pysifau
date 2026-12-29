# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: wellbeing characteristic."""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass
from typing import ClassVar

from pysifau import codes
from pysifau._runtime.fields import FieldSpec, Kind, Privacy, sif_field
from pysifau._runtime.model import SifObject
from pysifau._runtime.scalars import Scalar
from pysifau.models.common import (
    LocalCode,
    Medication,
    SifExtendedElement,
    SifMetadata,
    WellbeingDocument,
)


@dataclass(slots=True, kw_only=True, repr=False)
class WellbeingCharacteristic(SifObject):
    """SIF ``WellbeingCharacteristic``.

    Core Wellbeing Characteristic that is integral to the Student. This may be a Medical
    condition, special needs or a characteristic such as a known disability or any other
    characteristic or condition that is student specific and impacts their learning. Some
    characteristics are already captured in the Demographics container of StudentPersonal
    however this object allows for more complex and targeted information.

    Attributes:
        ref_id: The ID (GUID) assigned to uniquely identify this WellbeingCharacteristic.
        local_id: The Local Id of this WellbeingCharacteristic.
        student_personal_ref_id: The ID (GUID) of the student to whom this
            WellbeingCharacteristic belongs.
        school_info_ref_id: The ID (GUID) of the school for which this WellbeingCharacteristic
            is being reported.
        wellbeing_characteristic_classification: Category of WellbeingCharacteristic.
        wellbeing_characteristic_start_date: Starting Date for this Characteristic to be noted.
        wellbeing_characteristic_end_date: End date for this Characteristic to be noted, if
            there is one.
        wellbeing_characteristic_review_date: Date at which this information should be reviewed.
        wellbeing_characteristic_notes: Text relating to the particular WellbeingCharacteristic.
        wellbeing_characteristic_category: Category of WellbeingCharacteristic.
        wellbeing_characteristic_sub_category: Sub category of the WellbeingCharacteristic.
        local_characteristic_code: Local Code if required for Clarity.
        characteristic_severity: SIF ``CharacteristicSeverity``.
        symptom_list: List any symptoms that are deemed necessary to record; e.g. Symptoms of
            Asthma could be a cough or wheeze etc.
        daily_management: SIF ``DailyManagement``.
        emergency_management: SIF ``EmergencyManagement``.
        preferred_hospital: Hospital preference nominated for a particular medical condition.
        emergency_response_plan: SIF ``EmergencyResponsePlan``.
        trigger: SIF ``Trigger``.
        confidential_flag: Flag indicating if the characteristic is confidential or not. If 'Y'
            should not be shared with any other system/school.
        alert: Create an Alert for this Characteristic?
        medication_list: SIF ``MedicationList``.
        document_list: Describes the Location of any associated documents kept in relation to
            this Characteristic.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "WellbeingCharacteristic"
    sif_collection: ClassVar[str] = "WellbeingCharacteristics"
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
            wire="LocalId", scalar=Scalar.NORMALIZED_STRING, nillable=True, privacy=Privacy.LOW
        )
    )
    student_personal_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="StudentPersonalRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            required=True,
            privacy=Privacy.HIGH,
        )
    )
    school_info_ref_id: str | None = sif_field(
        spec=FieldSpec(
            wire="SchoolInfoRefId",
            scalar=Scalar.TOKEN,
            pattern="[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}",
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    wellbeing_characteristic_classification: (
        codes.WellbeingCharacteristicClassification | str | None
    ) = sif_field(
        spec=FieldSpec(
            wire="WellbeingCharacteristicClassification",
            scalar=Scalar.TOKEN,
            code=codes.WellbeingCharacteristicClassification,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    wellbeing_characteristic_start_date: dt.date | None = sif_field(
        spec=FieldSpec(
            wire="WellbeingCharacteristicStartDate",
            scalar=Scalar.DATE,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    wellbeing_characteristic_end_date: dt.date | None = sif_field(
        spec=FieldSpec(
            wire="WellbeingCharacteristicEndDate",
            scalar=Scalar.DATE,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    wellbeing_characteristic_review_date: dt.date | None = sif_field(
        spec=FieldSpec(
            wire="WellbeingCharacteristicReviewDate",
            scalar=Scalar.DATE,
            nillable=True,
            privacy=Privacy.LOW,
        )
    )
    wellbeing_characteristic_notes: str | None = sif_field(
        spec=FieldSpec(
            wire="WellbeingCharacteristicNotes",
            scalar=Scalar.STRING,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    wellbeing_characteristic_category: codes.WellbeingCharacteristicCategory | str | None = (
        sif_field(
            spec=FieldSpec(
                wire="WellbeingCharacteristicCategory",
                scalar=Scalar.STRING,
                code=codes.WellbeingCharacteristicCategory,
                open_code=True,
                nillable=True,
                privacy=Privacy.HIGH,
            )
        )
    )
    wellbeing_characteristic_sub_category: codes.WellbeingCharacteristicSubCategory | str | None = (
        sif_field(
            spec=FieldSpec(
                wire="WellbeingCharacteristicSubCategory",
                scalar=Scalar.STRING,
                code=codes.WellbeingCharacteristicSubCategory,
                open_code=True,
                nillable=True,
                privacy=Privacy.HIGH,
            )
        )
    )
    local_characteristic_code: str | None = sif_field(
        spec=FieldSpec(
            wire="LocalCharacteristicCode",
            scalar=Scalar.NORMALIZED_STRING,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    characteristic_severity: str | None = sif_field(
        spec=FieldSpec(
            wire="CharacteristicSeverity", scalar=Scalar.STRING, nillable=True, privacy=Privacy.HIGH
        )
    )
    symptom_list: list[str] | None = sif_field(
        spec=FieldSpec(
            wire="SymptomList",
            scalar=Scalar.NORMALIZED_STRING,
            item="Symptom",
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    daily_management: str | None = sif_field(
        spec=FieldSpec(
            wire="DailyManagement", scalar=Scalar.STRING, nillable=True, privacy=Privacy.HIGH
        )
    )
    emergency_management: str | None = sif_field(
        spec=FieldSpec(
            wire="EmergencyManagement", scalar=Scalar.STRING, nillable=True, privacy=Privacy.HIGH
        )
    )
    preferred_hospital: str | None = sif_field(
        spec=FieldSpec(
            wire="PreferredHospital", scalar=Scalar.STRING, nillable=True, privacy=Privacy.MEDIUM
        )
    )
    emergency_response_plan: str | None = sif_field(
        spec=FieldSpec(
            wire="EmergencyResponsePlan", scalar=Scalar.STRING, nillable=True, privacy=Privacy.HIGH
        )
    )
    trigger: str | None = sif_field(
        spec=FieldSpec(wire="Trigger", scalar=Scalar.STRING, nillable=True, privacy=Privacy.HIGH)
    )
    confidential_flag: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="ConfidentialFlag",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    alert: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="Alert",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    medication_list: list[Medication] | None = sif_field(
        spec=FieldSpec(
            wire="MedicationList",
            model=Medication,
            item="Medication",
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    document_list: list[WellbeingDocument] | None = sif_field(
        spec=FieldSpec(
            wire="DocumentList",
            model=WellbeingDocument,
            item="Document",
            items_required=True,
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
