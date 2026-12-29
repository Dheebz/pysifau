"""Learning standards objects against the official schemas and examples."""

from __future__ import annotations

from typing import ClassVar

from pysifau import SifObject
from pysifau.models import (
    LearningResource,
    LearningResourcePackage,
    LearningStandardDocument,
    LearningStandardItem,
)
from tests.conformance.suite import ConformanceSuite


class Test_LearningResource(ConformanceSuite):
    """The ``LearningResource`` object."""

    model: ClassVar[type[SifObject]] = LearningResource


class Test_LearningResourcePackage(ConformanceSuite):
    """The ``LearningResourcePackage`` object."""

    model: ClassVar[type[SifObject]] = LearningResourcePackage


class Test_LearningStandardDocument(ConformanceSuite):
    """The ``LearningStandardDocument`` object."""

    model: ClassVar[type[SifObject]] = LearningStandardDocument


class Test_LearningStandardItem(ConformanceSuite):
    """The ``LearningStandardItem`` object."""

    model: ClassVar[type[SifObject]] = LearningStandardItem
