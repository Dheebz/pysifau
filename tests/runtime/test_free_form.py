"""Content that may be any single XML element."""

from __future__ import annotations

import pytest

import pysifau
from pysifau import Issue, Rule
from pysifau.models import LearningResourcePackage, XMLData
from tests.builders import GUID


def _package(content: str) -> LearningResourcePackage:
    return LearningResourcePackage(ref_id=GUID, xml_data=XMLData(content=content))


class Test_FreeForm:
    """The ``XMLData`` type."""

    @pytest.mark.parametrize(
        argnames="content", argvalues=['<a xmlns="urn:x">1</a>', ' <a xmlns="urn:x"/>\n']
    )
    def test_one_element_is_valid_and_survives_xml(self, content: str) -> None:
        value: LearningResourcePackage = _package(content=content)
        read: LearningResourcePackage = pysifau.from_xml(
            data=pysifau.to_xml(value=value), model=LearningResourcePackage
        )

        assert pysifau.validate(value=value) == []
        assert read.xml_data is not None
        assert read.xml_data.content is not None
        assert "urn:x" in read.xml_data.content

    @pytest.mark.parametrize(
        argnames="content",
        argvalues=["", "text", "<a/><b/>", "<a/>text", "<a>"],
        ids=["empty", "text", "two", "text-after", "malformed"],
    )
    def test_anything_else_is_reported(self, content: str) -> None:
        issues: list[Issue] = pysifau.validate(value=_package(content=content))

        assert Rule.NOT_EXACTLY_ONE in [issue.rule for issue in issues]

    def test_an_update_may_leave_out_every_alternative(self) -> None:
        value: LearningResourcePackage = LearningResourcePackage(ref_id=GUID)

        assert [issue.rule for issue in pysifau.validate(value=value)] == [Rule.NOT_EXACTLY_ONE]
        assert pysifau.validate(value=value, mode="update") == []

    def test_json_cannot_hold_it(self) -> None:
        with pytest.raises(expected_exception=pysifau.EncodeError):
            pysifau.to_json(value=_package(content="<a/>"))
