"""What the generator makes of schemas that it understands."""

from __future__ import annotations

import hashlib
from pathlib import Path

import pytest

from tests.generate.schemas import THINGS, XS, element, inline, read, thing
from tools.generate.complex_types import ComplexTypeReader
from tools.generate.errors import GenerationError
from tools.generate.ir import Model, Simple
from tools.generate.naming import code_class_name
from tools.generate.source import Schema, load_schema, verify_checksums

CODES: str = (
    '<xs:simpleType><xs:restriction base="xs:token"><xs:enumeration value="1"/>'
    "</xs:restriction></xs:simpleType>"
)
NOTE: str = "<xs:annotation><xs:documentation>{}</xs:documentation></xs:annotation>"


def _code_name(model: Model) -> str | None:
    """Return the name of the code set of the first field."""
    kind: Simple | Model = model.fields[0].type
    assert isinstance(kind, Simple)
    return None if kind.code is None else kind.code.name


class Test_Fields:
    """Fields of a type."""

    def test_an_extended_type_has_the_fields_of_its_base_first(self, tmp_path: Path) -> None:
        model: Model = read(
            folder=tmp_path,
            definitions=thing(
                body='<xs:complexContent><xs:extension base="BaseType"><xs:sequence>'
                '<xs:element name="B" type="xs:date"/></xs:sequence>'
                '<xs:attribute name="C" type="xs:token"/></xs:extension></xs:complexContent>'
            )
            + '<xs:complexType name="BaseType"><xs:sequence>'
            '<xs:element name="A" type="xs:date"/></xs:sequence></xs:complexType>',
        )

        assert [field.name for field in model.fields] == ["c", "a", "b"]

    @pytest.mark.parametrize(
        argnames=("occurs", "required"), argvalues=[("", True), ('minOccurs="0"', False)]
    )
    def test_elements_and_items_are_required_unless_they_say_otherwise(
        self, tmp_path: Path, occurs: str, required: bool
    ) -> None:
        model: Model = read(
            folder=tmp_path,
            definitions=thing(
                body=f'<xs:sequence><xs:element name="AList" type="AListType" {occurs}/>'
                "</xs:sequence>"
            )
            + '<xs:complexType name="AListType"><xs:sequence>'
            f'<xs:element name="A" type="xs:date" maxOccurs="unbounded" {occurs}/>'
            "</xs:sequence></xs:complexType>",
        )

        assert model.fields[0].item == "A"
        assert model.fields[0].required == required
        assert model.fields[0].items_required == required

    def test_a_list_may_be_documented_inside(self, tmp_path: Path) -> None:
        model: Model = read(
            folder=tmp_path,
            definitions=element(name="AList", type_name="AListType")
            + f'<xs:complexType name="AListType">{NOTE.format("Outer.")}<xs:sequence>'
            f'{NOTE.format("Inner.")}<xs:element name="A" type="xs:date" maxOccurs="unbounded"/>'
            "</xs:sequence></xs:complexType>",
        )

        assert model.fields[0].item == "A"

    def test_several_descriptions_become_one(self, tmp_path: Path) -> None:
        notes: str = (
            "<xs:annotation><xs:documentation>First.</xs:documentation>"
            "<xs:documentation>Second.</xs:documentation></xs:annotation>"
        )
        model: Model = read(
            folder=tmp_path,
            definitions=thing(
                body=f'<xs:sequence><xs:element name="A" type="xs:date">{notes}</xs:element>'
                "</xs:sequence>"
            ),
        )

        assert model.fields[0].doc == "First. Second."


class Test_Names:
    """Names of types that the schema leaves unnamed."""

    @pytest.mark.parametrize(
        argnames="content",
        argvalues=[
            CODES,
            f"<xs:simpleType><xs:restriction>{CODES}</xs:restriction></xs:simpleType>",
            f"<xs:simpleType><xs:union>{CODES}<xs:simpleType>"
            '<xs:restriction base="xs:token"/></xs:simpleType></xs:union></xs:simpleType>',
        ],
        ids=["plain", "restricted-again", "open"],
    )
    def test_codes_are_named_after_their_owner_and_element(
        self, tmp_path: Path, content: str
    ) -> None:
        model: Model = read(folder=tmp_path, definitions=inline(content=content))

        assert _code_name(model=model) == "ThingA"

    def test_codes_in_an_extension_are_named_after_the_extended_type(self, tmp_path: Path) -> None:
        model: Model = read(
            folder=tmp_path,
            definitions=thing(
                body='<xs:complexContent><xs:extension base="BaseType"><xs:sequence>'
                f'<xs:element name="A">{CODES}</xs:element></xs:sequence></xs:extension>'
                "</xs:complexContent>"
            )
            + '<xs:complexType name="BaseType"/>',
        )

        assert _code_name(model=model) == "ThingA"

    def test_codes_in_a_choice_are_named_after_their_owner(self, tmp_path: Path) -> None:
        model: Model = read(
            folder=tmp_path,
            definitions=thing(
                body=f'<xs:sequence><xs:choice><xs:element name="A">{CODES}</xs:element>'
                "</xs:choice></xs:sequence>"
            ),
        )

        assert _code_name(model=model) == "ThingA"

    @pytest.mark.parametrize(
        argnames=("definitions", "name"),
        argvalues=[
            (
                element(name="AList", type_name="AListType")
                + '<xs:complexType name="AListType"><xs:sequence>'
                f'<xs:element name="A" maxOccurs="unbounded">{CODES}</xs:element>'
                "</xs:sequence></xs:complexType>",
                "AListA",
            ),
            (
                thing(
                    body='<xs:sequence><xs:element name="AList"><xs:complexType><xs:sequence>'
                    f'<xs:element name="A" maxOccurs="unbounded">{CODES}</xs:element>'
                    "</xs:sequence></xs:complexType></xs:element></xs:sequence>"
                ),
                "ThingA",
            ),
        ],
        ids=["named-list", "unnamed-list"],
    )
    def test_codes_in_a_list_are_named_after_the_nearest_named_type(
        self, tmp_path: Path, definitions: str, name: str
    ) -> None:
        assert _code_name(model=read(folder=tmp_path, definitions=definitions)) == name

    @pytest.mark.parametrize(
        argnames=("type_name", "name"),
        argvalues=[
            ("AUCodeSetsSexCodeType", "SexCode"),
            ("AUCodeSets0211AvailabilityType", "AUCodeSets0211Availability"),
            ("AUCodeSets1stLanguageType", "AUCodeSets1stLanguage"),
            ("AUCodeSetsA1Type", "A1"),
        ],
    )
    def test_the_common_prefix_goes_unless_the_name_would_start_with_a_digit(
        self, type_name: str, name: str
    ) -> None:
        assert code_class_name(type_name=type_name) == name


class Test_Collections:
    """Finding the element that holds a list of objects."""

    def test_unrelated_elements_do_not_get_in_the_way(self, tmp_path: Path) -> None:
        model: Model = read(
            folder=tmp_path,
            definitions=thing(body=""),
            before='<xs:element name="Version" type="xs:token"/>',
        )

        assert model.sif_collection == "Things"


class Test_Files:
    """Schemas and manifests that consist of several files."""

    def test_a_file_that_is_included_twice_is_read_once(self, tmp_path: Path) -> None:
        include: str = '<xs:include schemaLocation="{}.xsd"/>'
        contents: dict[str, str] = {
            "main": include.format("last") + include.format("shared") + include.format("shared"),
            "shared": include.format("main") + thing(body=""),
            "last": '<xs:element name="Thing" type="ThingType"/>' + THINGS,
        }
        for name, content in contents.items():
            (tmp_path / f"{name}.xsd").write_text(
                data=f"<xs:schema {XS}>{content}</xs:schema>", encoding="utf-8"
            )
        schema: Schema = load_schema(root_file=tmp_path / "main.xsd")

        assert ComplexTypeReader(schema=schema).object(name="Thing").module == "shared"

    def test_a_pinned_file_may_have_spaces_in_its_name(self, tmp_path: Path) -> None:
        file: Path = tmp_path / "a long name.xsd"
        file.write_bytes(data=b"content")
        manifest: bytes = f"{hashlib.sha256(b'content').hexdigest()}  {file.name}\n".encode()
        (tmp_path / "SHA256SUMS").write_bytes(data=manifest)

        assert verify_checksums(spec_dir=tmp_path) == hashlib.sha256(manifest).hexdigest()

        file.write_bytes(data=b"changed")
        with pytest.raises(expected_exception=GenerationError, match=r"a long name\.xsd"):
            verify_checksums(spec_dir=tmp_path)
