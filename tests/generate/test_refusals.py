"""Schemas the generator refuses, and how it explains why.

When a new version of the specification uses something new, the message is all
that somebody has to go on. It must name the type and the problem.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from tests.generate.schemas import element, inline, read, thing
from tools.generate.errors import GenerationError

PLAIN_TEXT: str = '<xs:restriction base="xs:token"/>'


class Test_Refusals:
    """Constructs that are not understood."""

    @pytest.mark.parametrize(
        argnames=("definitions", "message"),
        argvalues=[
            pytest.param(
                thing(body='<xs:choice><xs:element name="A" type="xs:date"/></xs:choice>'),
                "complexType has unsupported parts: ['choice']",
                id="choice-outside-a-sequence",
            ),
            pytest.param(
                thing(body='<xs:sequence minOccurs="0"/>'),
                "sequence has unsupported parts: ['minOccurs']",
                id="optional-sequence",
            ),
            pytest.param(
                element(name="A", type_name="xs:float"),
                "unknown simple type xs:float",
                id="unknown-simple-type",
            ),
            pytest.param(
                element(name="A", type_name="ThingType"),
                "Thing contains itself",
                id="type-inside-itself",
            ),
            pytest.param(
                thing(
                    body='<xs:sequence><xs:element name="A" type="xs:date"/>'
                    '<xs:element name="B" type="xs:date" maxOccurs="unbounded"/></xs:sequence>'
                ),
                "Thing.B repeats outside a list wrapper",
                id="repeat-outside-a-list",
            ),
            pytest.param(
                thing(
                    body='<xs:sequence><xs:element name="A" type="xs:date"/></xs:sequence>'
                    '<xs:attribute name="A" type="xs:date"/>'
                ),
                "Thing has two fields with the same name",
                id="element-and-attribute-with-one-name",
            ),
            pytest.param(
                thing(
                    body='<xs:sequence><xs:choice><xs:element name="A" type="xs:date"/>'
                    '</xs:choice><xs:choice><xs:element name="B" type="xs:date"/></xs:choice>'
                    "</xs:sequence>"
                ),
                "Thing has more than one choice",
                id="two-choices",
            ),
            pytest.param(
                thing(
                    body='<xs:sequence><xs:choice minOccurs="0">'
                    '<xs:element name="A" type="xs:date"/></xs:choice></xs:sequence>'
                ),
                "choice has unsupported parts: ['minOccurs']",
                id="optional-choice",
            ),
            pytest.param(
                thing(
                    body='<xs:complexContent><xs:restriction base="xs:anyType"><xs:sequence>'
                    "<xs:any/></xs:sequence></xs:restriction></xs:complexContent>"
                ),
                "unsupported restriction in Thing",
                id="free-form-xml-that-is-not-mixed",
            ),
            pytest.param(
                thing(
                    body='<xs:complexContent mixed="true"><xs:restriction base="xs:anyType">'
                    "<xs:sequence/></xs:restriction></xs:complexContent>"
                ),
                "Thing must have exactly one child, found 0",
                id="free-form-xml-without-content",
            ),
            pytest.param(
                thing(
                    body='<xs:complexContent mixed="true"><xs:restriction base="xs:anyType"/>'
                    "</xs:complexContent>"
                ),
                "Thing must have exactly one child, found 0",
                id="restriction-without-content",
            ),
            pytest.param(
                thing(body="<xs:complexContent/>"),
                "Thing must have exactly one child, found 0",
                id="empty-complex-content",
            ),
            pytest.param(
                thing(body="<xs:simpleContent/>"),
                "Thing must have exactly one child, found 0",
                id="empty-simple-content",
            ),
            pytest.param(
                inline(content=f"<xs:simpleType>{PLAIN_TEXT}</xs:simpleType><xs:complexType/>"),
                "A must have exactly one child, found 2",
                id="element-with-two-types",
            ),
            pytest.param(
                thing(
                    body=f'<xs:attribute name="A"><xs:simpleType>{PLAIN_TEXT}</xs:simpleType>'
                    f"<xs:simpleType>{PLAIN_TEXT}</xs:simpleType></xs:attribute>"
                ),
                "A must have exactly one child, found 2",
                id="attribute-with-two-types",
            ),
            pytest.param(
                inline(content="<xs:simpleType/>"),
                "simple type ThingA must have exactly one child, found 0",
                id="empty-simple-type",
            ),
            pytest.param(
                inline(content='<xs:simpleType><xs:list itemType="xs:date"/></xs:simpleType>'),
                "simpleType has unsupported parts: ['list']",
                id="simple-list",
            ),
            pytest.param(
                inline(
                    content=f"<xs:simpleType><xs:restriction><xs:simpleType>{PLAIN_TEXT}"
                    f"</xs:simpleType><xs:simpleType>{PLAIN_TEXT}</xs:simpleType></xs:restriction>"
                    "</xs:simpleType>"
                ),
                "ThingA must have exactly one child, found 2",
                id="restriction-of-two-types",
            ),
            pytest.param(
                inline(
                    content='<xs:simpleType><xs:restriction base="xs:token">'
                    '<xs:pattern value="a"/><xs:pattern value="b"/></xs:restriction>'
                    "</xs:simpleType>"
                ),
                "ThingA has more than one pattern",
                id="two-patterns",
            ),
            pytest.param(
                inline(
                    content='<xs:simpleType><xs:restriction base="xs:decimal">'
                    '<xs:maxInclusive value="0.5"/></xs:restriction></xs:simpleType>'
                ),
                "limit 0.5 is not a whole number",
                id="fractional-limit",
            ),
            pytest.param(
                inline(
                    content="<xs:simpleType><xs:union><xs:simpleType>"
                    f'<xs:restriction base="xs:date"/></xs:simpleType><xs:simpleType>{PLAIN_TEXT}'
                    "</xs:simpleType></xs:union></xs:simpleType>"
                ),
                "unsupported union in ThingA",
                id="union-of-date-and-text",
            ),
            pytest.param(
                inline(
                    content="<xs:simpleType><xs:union><xs:simpleType>"
                    '<xs:restriction base="xs:token"><xs:enumeration value="1"/></xs:restriction>'
                    '</xs:simpleType><xs:simpleType><xs:restriction base="xs:date"/>'
                    "</xs:simpleType></xs:union></xs:simpleType>"
                ),
                "unsupported union in ThingA",
                id="union-of-codes-and-date",
            ),
            pytest.param(
                inline(
                    content="<xs:simpleType><xs:union><xs:simpleType>"
                    '<xs:restriction base="xs:token"><xs:enumeration value="1"/></xs:restriction>'
                    f"</xs:simpleType><xs:simpleType>{PLAIN_TEXT}</xs:simpleType>"
                    f"<xs:simpleType>{PLAIN_TEXT}</xs:simpleType></xs:union></xs:simpleType>"
                ),
                "unsupported union in ThingA",
                id="union-of-codes-and-two-texts",
            ),
            pytest.param(
                thing(
                    body='<xs:sequence><xs:element name="A"><xs:complexType/></xs:element>'
                    '<xs:element name="B" type="AType"/>'
                    '<xs:element name="C" type="ThingAType"/></xs:sequence>'
                )
                + '<xs:complexType name="AType"/><xs:complexType name="ThingAType"/>',
                "two types are named ThingA",
                id="two-classes-with-one-name",
            ),
            pytest.param(
                thing(
                    body='<xs:sequence><xs:element name="AA"><xs:simpleType>'
                    '<xs:restriction base="xs:token"><xs:enumeration value="1"/></xs:restriction>'
                    '</xs:simpleType></xs:element><xs:element name="B" type="ThingAAType"/>'
                    "</xs:sequence>"
                )
                + '<xs:simpleType name="ThingAAType"><xs:restriction base="xs:token">'
                '<xs:enumeration value="2"/></xs:restriction></xs:simpleType>',
                "two code sets are named ThingAA",
                id="two-code-sets-with-one-name",
            ),
            pytest.param(
                element(name="sif_name", type_name="xs:date"),
                "field name 'sif_name' is reserved",
                id="reserved-field-name",
            ),
            pytest.param(thing(body="") * 2, "ThingType is defined twice", id="defined-twice"),
            pytest.param(
                thing(body="") + '<xs:group name="G"/>',
                "unknown top-level construct {http://www.w3.org/2001/XMLSchema}group",
                id="unknown-top-level-construct",
            ),
        ],
    )
    def test_the_message_names_the_type_and_the_problem(
        self, tmp_path: Path, definitions: str, message: str
    ) -> None:
        with pytest.raises(expected_exception=GenerationError) as caught:
            read(folder=tmp_path, definitions=definitions)

        assert str(object=caught.value) == message

    @pytest.mark.parametrize(
        argnames=("key", "message"),
        argvalues=[
            ('<xs:field xpath="@Nope"/>', "Thing has a key that is not one of its attributes"),
            ("", "Thing must have exactly one child, found 0"),
        ],
        ids=["not-an-attribute", "no-field"],
    )
    def test_a_key_must_be_one_attribute(self, tmp_path: Path, key: str, message: str) -> None:
        with pytest.raises(expected_exception=GenerationError) as caught:
            read(
                folder=tmp_path,
                definitions=thing(body='<xs:attribute name="A" type="xs:token"/>'),
                key=f'<xs:key name="K"><xs:selector xpath="."/>{key}</xs:key>',
            )

        assert str(object=caught.value) == message
