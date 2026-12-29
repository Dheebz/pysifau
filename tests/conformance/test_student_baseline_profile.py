"""Student Baseline Profile objects against the official schemas and examples."""

from __future__ import annotations

from typing import ClassVar

from pysifau import SifObject
from pysifau.models import (
    Identity,
    LEAInfo,
    PersonPicture,
    PersonPrivacyObligationDocument,
    SchoolInfo,
    StaffAssignment,
    StaffPersonal,
    StudentContactPersonal,
    StudentContactRelationship,
    StudentPersonal,
    StudentSchoolEnrollment,
)
from tests.conformance.suite import ConformanceSuite


class Test_StudentPersonal(ConformanceSuite):
    """The ``StudentPersonal`` object."""

    model: ClassVar[type[SifObject]] = StudentPersonal


class Test_StudentSchoolEnrollment(ConformanceSuite):
    """The ``StudentSchoolEnrollment`` object."""

    model: ClassVar[type[SifObject]] = StudentSchoolEnrollment


class Test_StudentContactPersonal(ConformanceSuite):
    """The ``StudentContactPersonal`` object."""

    model: ClassVar[type[SifObject]] = StudentContactPersonal


class Test_StudentContactRelationship(ConformanceSuite):
    """The ``StudentContactRelationship`` object."""

    model: ClassVar[type[SifObject]] = StudentContactRelationship


class Test_SchoolInfo(ConformanceSuite):
    """The ``SchoolInfo`` object."""

    model: ClassVar[type[SifObject]] = SchoolInfo


class Test_LEAInfo(ConformanceSuite):
    """The ``LEAInfo`` object."""

    model: ClassVar[type[SifObject]] = LEAInfo


class Test_StaffPersonal(ConformanceSuite):
    """The ``StaffPersonal`` object."""

    model: ClassVar[type[SifObject]] = StaffPersonal


class Test_StaffAssignment(ConformanceSuite):
    """The ``StaffAssignment`` object."""

    model: ClassVar[type[SifObject]] = StaffAssignment


class Test_Identity(ConformanceSuite):
    """The ``Identity`` object."""

    model: ClassVar[type[SifObject]] = Identity


class Test_PersonPicture(ConformanceSuite):
    """The ``PersonPicture`` object."""

    model: ClassVar[type[SifObject]] = PersonPicture


class Test_PersonPrivacyObligationDocument(ConformanceSuite):
    """The ``PersonPrivacyObligationDocument`` object."""

    model: ClassVar[type[SifObject]] = PersonPrivacyObligationDocument
