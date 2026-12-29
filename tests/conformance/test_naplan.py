"""NAPLAN objects against the official schemas and examples."""

from __future__ import annotations

from typing import ClassVar

from pysifau import SifObject
from pysifau.models import (
    NAPCodeFrame,
    NAPEventStudentLink,
    NAPStudentResponseSet,
    NAPTest,
    NAPTestItem,
    NAPTestlet,
    NAPTestScoreSummary,
)
from tests.conformance.suite import ConformanceSuite


class Test_NAPCodeFrame(ConformanceSuite):
    """The ``NAPCodeFrame`` object."""

    model: ClassVar[type[SifObject]] = NAPCodeFrame


class Test_NAPEventStudentLink(ConformanceSuite):
    """The ``NAPEventStudentLink`` object."""

    model: ClassVar[type[SifObject]] = NAPEventStudentLink


class Test_NAPStudentResponseSet(ConformanceSuite):
    """The ``NAPStudentResponseSet`` object."""

    model: ClassVar[type[SifObject]] = NAPStudentResponseSet


class Test_NAPTest(ConformanceSuite):
    """The ``NAPTest`` object."""

    model: ClassVar[type[SifObject]] = NAPTest


class Test_NAPTestItem(ConformanceSuite):
    """The ``NAPTestItem`` object."""

    model: ClassVar[type[SifObject]] = NAPTestItem


class Test_NAPTestScoreSummary(ConformanceSuite):
    """The ``NAPTestScoreSummary`` object."""

    model: ClassVar[type[SifObject]] = NAPTestScoreSummary


class Test_NAPTestlet(ConformanceSuite):
    """The ``NAPTestlet`` object."""

    model: ClassVar[type[SifObject]] = NAPTestlet
