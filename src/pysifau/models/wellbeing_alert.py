# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""SIF AU types: wellbeing alert."""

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
class WellbeingAlert(SifObject):
    """SIF ``WellbeingAlert``.

    Alert indicating further intervention or knowledge required with regard to a student, which
    could be Medical, Legal or other. Can reflect both long-term attributes of a student
    (Characteristics) and short-term attributes (e.g. resulting from Events). They fulfil the
    need for something that can be sent, associated with the student to transfer information
    that carries basic, important information. Lightweight, it needs to alert teachers and
    systems that this student has a 'concern' that needs to be known for 'duty of care'.
    Currently in the SIF Model there exists the concept of 'medical alerts' and 'alerts', but
    these are lists of events that are carried with StudentPersonal: if anything is changed then
    for it to be recognised by consuming systems, they would need to re-consume StudentPersonal
    and ALL of the lists of alerts. It was noted that this information needs to travel as the
    result of an event or a concern, not necessarily as a by-product of a change in
    StudentPersonal.

    Attributes:
        ref_id: The ID (GUID) assigned to uniquely identify this WellbeingAlert.
        local_id: The Local Id of this this WellbeingAlert.
        student_personal_ref_id: The ID (GUID) of the student to whom this WellbeingAlert
            belongs.
        school_info_ref_id: The ID (GUID) of the school for which this WellbeingAlert is being
            reported.
        date: The calendar date on which this wellbeing alert was published.
        wellbeing_alert_start_date: The date the wellbeing alert period commenced.
        wellbeing_alert_end_date: The date the wellbeing alert is due to finish.
        wellbeing_alert_category: Category of WellbeingAlert.
        wellbeing_alert_description: Description of this particular wellbeing alert.
        enrolment_restricted: Is this Alert Restricted to a particular enrolment at a school?
        alert_audience: Audience for this particular wellbeing alert.
        alert_severity: Severity of this wellbeing alert.
        alert_key_contact: Key Contact to get information about this wellbeing alert from.
        local_code_list: SIF ``LocalCodeList``.
        sif_metadata: SIF ``SIF_Metadata``.
        sif_extended_elements: SIF ``SIF_ExtendedElements``.
    """

    sif_name: ClassVar[str] = "WellbeingAlert"
    sif_collection: ClassVar[str] = "WellbeingAlerts"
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
            required=True,
            privacy=Privacy.LOW,
        )
    )
    date: dt.date | None = sif_field(
        spec=FieldSpec(wire="Date", scalar=Scalar.DATE, required=True, privacy=Privacy.LOW)
    )
    wellbeing_alert_start_date: dt.date | None = sif_field(
        spec=FieldSpec(
            wire="WellbeingAlertStartDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.LOW
        )
    )
    wellbeing_alert_end_date: dt.date | None = sif_field(
        spec=FieldSpec(
            wire="WellbeingAlertEndDate", scalar=Scalar.DATE, nillable=True, privacy=Privacy.LOW
        )
    )
    wellbeing_alert_category: codes.WellbeingAlertCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="WellbeingAlertCategory",
            scalar=Scalar.TOKEN,
            code=codes.WellbeingAlertCategory,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    wellbeing_alert_description: str | None = sif_field(
        spec=FieldSpec(
            wire="WellbeingAlertDescription",
            scalar=Scalar.STRING,
            nillable=True,
            privacy=Privacy.HIGH,
        )
    )
    enrolment_restricted: codes.YesOrNoCategory | str | None = sif_field(
        spec=FieldSpec(
            wire="EnrolmentRestricted",
            scalar=Scalar.TOKEN,
            code=codes.YesOrNoCategory,
            nillable=True,
            privacy=Privacy.MEDIUM,
        )
    )
    alert_audience: str | None = sif_field(
        spec=FieldSpec(
            wire="AlertAudience", scalar=Scalar.STRING, nillable=True, privacy=Privacy.MEDIUM
        )
    )
    alert_severity: str | None = sif_field(
        spec=FieldSpec(
            wire="AlertSeverity", scalar=Scalar.STRING, nillable=True, privacy=Privacy.HIGH
        )
    )
    alert_key_contact: str | None = sif_field(
        spec=FieldSpec(
            wire="AlertKeyContact", scalar=Scalar.STRING, nillable=True, privacy=Privacy.MEDIUM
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
