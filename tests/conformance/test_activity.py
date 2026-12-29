"""Activity objects against the official schemas and examples."""

from __future__ import annotations

from typing import ClassVar

import pysifau
from pysifau import SifObject
from pysifau.models import (
    Activity,
    SchoolPrograms,
    StudentActivityInfo,
    StudentActivityParticipation,
    StudentParticipation,
)
from tests import official
from tests.builders import complete
from tests.conformance.suite import ConformanceSuite


class Test_Activity(ConformanceSuite):
    """The ``Activity`` object."""

    model: ClassVar[type[SifObject]] = Activity
    json_conflicts: ClassVar[tuple[str, ...]] = ("technical_requirements",)

    def test_json_schema_wants_a_list_where_the_xsd_allows_one_requirement(self) -> None:
        value: Activity = complete(model=Activity, extended=False)
        document: str = pysifau.to_json(value=value)

        assert official.xsd_accepts(document=pysifau.to_xml(value=value))
        assert not official.json_schema_accepts(document=document, name="Activity")
        assert pysifau.from_json(data=document, model=Activity) == value


class Test_SchoolPrograms(ConformanceSuite):
    """The ``SchoolPrograms`` object."""

    model: ClassVar[type[SifObject]] = SchoolPrograms


class Test_StudentActivityInfo(ConformanceSuite):
    """The ``StudentActivityInfo`` object."""

    model: ClassVar[type[SifObject]] = StudentActivityInfo


class Test_StudentActivityParticipation(ConformanceSuite):
    """The ``StudentActivityParticipation`` object."""

    model: ClassVar[type[SifObject]] = StudentActivityParticipation


class Test_StudentParticipation(ConformanceSuite):
    """The ``StudentParticipation`` object."""

    model: ClassVar[type[SifObject]] = StudentParticipation
