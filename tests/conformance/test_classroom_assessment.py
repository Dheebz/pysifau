"""Classroom assessment objects against the official schemas and examples."""

from __future__ import annotations

from typing import ClassVar

from pysifau import SifObject
from pysifau.models import (
    GradingAssignment,
    GradingAssignmentScore,
    MarkValueInfo,
    StudentGrade,
    StudentScoreJudgementAgainstStandard,
    TermInfo,
)
from tests.conformance.suite import ConformanceSuite


class Test_GradingAssignment(ConformanceSuite):
    """The ``GradingAssignment`` object."""

    model: ClassVar[type[SifObject]] = GradingAssignment


class Test_GradingAssignmentScore(ConformanceSuite):
    """The ``GradingAssignmentScore`` object."""

    model: ClassVar[type[SifObject]] = GradingAssignmentScore


class Test_MarkValueInfo(ConformanceSuite):
    """The ``MarkValueInfo`` object."""

    model: ClassVar[type[SifObject]] = MarkValueInfo


class Test_StudentGrade(ConformanceSuite):
    """The ``StudentGrade`` object."""

    model: ClassVar[type[SifObject]] = StudentGrade


class Test_StudentScoreJudgementAgainstStandard(ConformanceSuite):
    """The ``StudentScoreJudgementAgainstStandard`` object."""

    model: ClassVar[type[SifObject]] = StudentScoreJudgementAgainstStandard


class Test_TermInfo(ConformanceSuite):
    """The ``TermInfo`` object."""

    model: ClassVar[type[SifObject]] = TermInfo
