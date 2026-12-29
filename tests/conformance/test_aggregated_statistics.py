"""Aggregated statistics objects against the official schemas and examples."""

from __future__ import annotations

from typing import ClassVar

from pysifau import SifObject
from pysifau.models import (
    AggregateCharacteristicInfo,
    AggregateStatisticFact,
    AggregateStatisticInfo,
)
from tests.conformance.suite import ConformanceSuite


class Test_AggregateCharacteristicInfo(ConformanceSuite):
    """The ``AggregateCharacteristicInfo`` object."""

    model: ClassVar[type[SifObject]] = AggregateCharacteristicInfo


class Test_AggregateStatisticFact(ConformanceSuite):
    """The ``AggregateStatisticFact`` object."""

    model: ClassVar[type[SifObject]] = AggregateStatisticFact


class Test_AggregateStatisticInfo(ConformanceSuite):
    """The ``AggregateStatisticInfo`` object."""

    model: ClassVar[type[SifObject]] = AggregateStatisticInfo
