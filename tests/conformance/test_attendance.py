"""Attendance objects against the official schemas and examples."""

from __future__ import annotations

from typing import ClassVar

from pysifau import SifObject
from pysifau.models import (
    CalendarDate,
    CalendarSummary,
    SessionInfo,
    StudentAttendanceSummary,
    StudentAttendanceTimeList,
    StudentDailyAttendance,
    StudentPeriodAttendance,
)
from tests.conformance.suite import ConformanceSuite


class Test_CalendarSummary(ConformanceSuite):
    """The ``CalendarSummary`` object."""

    model: ClassVar[type[SifObject]] = CalendarSummary


class Test_CalendarDate(ConformanceSuite):
    """The ``CalendarDate`` object."""

    model: ClassVar[type[SifObject]] = CalendarDate


class Test_SessionInfo(ConformanceSuite):
    """The ``SessionInfo`` object."""

    model: ClassVar[type[SifObject]] = SessionInfo


class Test_StudentDailyAttendance(ConformanceSuite):
    """The ``StudentDailyAttendance`` object."""

    model: ClassVar[type[SifObject]] = StudentDailyAttendance


class Test_StudentPeriodAttendance(ConformanceSuite):
    """The ``StudentPeriodAttendance`` object."""

    model: ClassVar[type[SifObject]] = StudentPeriodAttendance


class Test_StudentAttendanceSummary(ConformanceSuite):
    """The ``StudentAttendanceSummary`` object."""

    model: ClassVar[type[SifObject]] = StudentAttendanceSummary


class Test_StudentAttendanceTimeList(ConformanceSuite):
    """The ``StudentAttendanceTimeList`` object."""

    model: ClassVar[type[SifObject]] = StudentAttendanceTimeList
