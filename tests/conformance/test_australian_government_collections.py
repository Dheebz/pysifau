"""Australian Government collection objects against the official schemas and examples."""

from __future__ import annotations

from typing import ClassVar

from pysifau import SifObject
from pysifau.models import (
    AddressCollection,
    CensusCollection,
    CollectionAcquittal,
    CollectionDeclaration,
    CollectionRound,
    CollectionStatus,
    FinancialQuestionnaireCollection,
    StudentAttendanceCollection,
)
from tests.conformance.suite import ConformanceSuite


class Test_AddressCollection(ConformanceSuite):
    """The ``AddressCollection`` object."""

    model: ClassVar[type[SifObject]] = AddressCollection


class Test_CensusCollection(ConformanceSuite):
    """The ``CensusCollection`` object."""

    model: ClassVar[type[SifObject]] = CensusCollection


class Test_CollectionAcquittal(ConformanceSuite):
    """The ``CollectionAcquittal`` object."""

    model: ClassVar[type[SifObject]] = CollectionAcquittal


class Test_CollectionDeclaration(ConformanceSuite):
    """The ``CollectionDeclaration`` object."""

    model: ClassVar[type[SifObject]] = CollectionDeclaration


class Test_CollectionRound(ConformanceSuite):
    """The ``CollectionRound`` object."""

    model: ClassVar[type[SifObject]] = CollectionRound


class Test_CollectionStatus(ConformanceSuite):
    """The ``CollectionStatus`` object."""

    model: ClassVar[type[SifObject]] = CollectionStatus


class Test_FinancialQuestionnaireCollection(ConformanceSuite):
    """The ``FinancialQuestionnaireCollection`` object."""

    model: ClassVar[type[SifObject]] = FinancialQuestionnaireCollection


class Test_StudentAttendanceCollection(ConformanceSuite):
    """The ``StudentAttendanceCollection`` object."""

    model: ClassVar[type[SifObject]] = StudentAttendanceCollection
