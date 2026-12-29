"""Timetabling and resource objects against the official schemas and examples."""

from __future__ import annotations

from typing import ClassVar

import pytest

from pysifau import SifObject
from pysifau.models import (
    EquipmentInfo,
    LibraryPatronStatus,
    ResourceBooking,
    RoomInfo,
    ScheduledActivity,
    SchoolCourseInfo,
    SectionInfo,
    StudentSectionEnrollment,
    TeachingGroup,
    TimeTable,
    TimeTableCell,
    TimeTableContainer,
    TimeTableSubject,
)
from tests import official
from tests.conformance.suite import ConformanceSuite, SchemaSuite


class Test_EquipmentInfo(ConformanceSuite):
    """The ``EquipmentInfo`` object."""

    model: ClassVar[type[SifObject]] = EquipmentInfo


class Test_LibraryPatronStatus(ConformanceSuite):
    """The ``LibraryPatronStatus`` object."""

    model: ClassVar[type[SifObject]] = LibraryPatronStatus


class Test_ResourceBooking(ConformanceSuite):
    """The ``ResourceBooking`` object."""

    model: ClassVar[type[SifObject]] = ResourceBooking


class Test_RoomInfo(ConformanceSuite):
    """The ``RoomInfo`` object."""

    model: ClassVar[type[SifObject]] = RoomInfo


class Test_ScheduledActivity(ConformanceSuite):
    """The ``ScheduledActivity`` object."""

    model: ClassVar[type[SifObject]] = ScheduledActivity


class Test_SchoolCourseInfo(ConformanceSuite):
    """The ``SchoolCourseInfo`` object."""

    model: ClassVar[type[SifObject]] = SchoolCourseInfo


class Test_SectionInfo(ConformanceSuite):
    """The ``SectionInfo`` object."""

    model: ClassVar[type[SifObject]] = SectionInfo


class Test_StudentSectionEnrollment(ConformanceSuite):
    """The ``StudentSectionEnrollment`` object."""

    model: ClassVar[type[SifObject]] = StudentSectionEnrollment


class Test_TeachingGroup(ConformanceSuite):
    """The ``TeachingGroup`` object."""

    model: ClassVar[type[SifObject]] = TeachingGroup


class Test_TimeTable(ConformanceSuite):
    """The ``TimeTable`` object."""

    model: ClassVar[type[SifObject]] = TimeTable


class Test_TimeTableCell(ConformanceSuite):
    """The ``TimeTableCell`` object."""

    model: ClassVar[type[SifObject]] = TimeTableCell


class Test_TimeTableContainer(SchemaSuite):
    """The ``TimeTableContainer`` object."""

    model: ClassVar[type[SifObject]] = TimeTableContainer

    @pytest.mark.parametrize(
        argnames="name", argvalues=[TimeTableContainer.sif_name, TimeTableContainer.sif_collection]
    )
    def test_the_specification_leaves_its_examples_empty(self, name: str) -> None:
        # If this fails, there are examples now: inherit from ConformanceSuite instead.
        assert official.example_xml(name=name) == ""


class Test_TimeTableSubject(ConformanceSuite):
    """The ``TimeTableSubject`` object."""

    model: ClassVar[type[SifObject]] = TimeTableSubject
