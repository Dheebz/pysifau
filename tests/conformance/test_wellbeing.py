"""Wellbeing objects against the official schemas and examples."""

from __future__ import annotations

from typing import ClassVar

from pysifau import SifObject
from pysifau.models import (
    PersonalisedPlan,
    StudentDataTransferNote,
    WellbeingAlert,
    WellbeingAppeal,
    WellbeingCharacteristic,
    WellbeingEvent,
    WellbeingPersonLink,
    WellbeingResponse,
)
from tests.conformance.suite import ConformanceSuite


class Test_PersonalisedPlan(ConformanceSuite):
    """The ``PersonalisedPlan`` object."""

    model: ClassVar[type[SifObject]] = PersonalisedPlan


class Test_StudentDataTransferNote(ConformanceSuite):
    """The ``StudentDataTransferNote`` object."""

    model: ClassVar[type[SifObject]] = StudentDataTransferNote


class Test_WellbeingAlert(ConformanceSuite):
    """The ``WellbeingAlert`` object."""

    model: ClassVar[type[SifObject]] = WellbeingAlert


class Test_WellbeingAppeal(ConformanceSuite):
    """The ``WellbeingAppeal`` object."""

    model: ClassVar[type[SifObject]] = WellbeingAppeal


class Test_WellbeingCharacteristic(ConformanceSuite):
    """The ``WellbeingCharacteristic`` object."""

    model: ClassVar[type[SifObject]] = WellbeingCharacteristic


class Test_WellbeingEvent(ConformanceSuite):
    """The ``WellbeingEvent`` object."""

    model: ClassVar[type[SifObject]] = WellbeingEvent


class Test_WellbeingPersonLink(ConformanceSuite):
    """The ``WellbeingPersonLink`` object."""

    model: ClassVar[type[SifObject]] = WellbeingPersonLink


class Test_WellbeingResponse(ConformanceSuite):
    """The ``WellbeingResponse`` object."""

    model: ClassVar[type[SifObject]] = WellbeingResponse
