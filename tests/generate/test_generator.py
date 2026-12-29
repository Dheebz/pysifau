"""Reading schemas and writing files."""

from __future__ import annotations

import shutil
from pathlib import Path

import pytest

from tools.generate import __main__ as command
from tools.generate import build, output, render
from tools.generate.complex_types import ComplexTypeReader
from tools.generate.config import SPEC_DIR
from tools.generate.errors import GenerationError
from tools.generate.ir import CodeSet, Field, Model, Simple
from tools.generate.source import Schema, load_schema, verify_checksums

_THING: str = '<xs:element name="Thing" type="ThingType"/>'
_THINGS: str = """
<xs:element name="Things" type="ThingsType"/>
<xs:complexType name="ThingsType"><xs:sequence>
  <xs:element name="Thing" type="ThingType" maxOccurs="unbounded"/>
</xs:sequence></xs:complexType>
"""


def _read(tmp_path: Path, definitions: str) -> Model:
    path: Path = tmp_path / "schema.xsd"
    path.write_text(
        data='<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema">'
        f"{_THING}{_THINGS}{definitions}</xs:schema>",
        encoding="utf-8",
    )
    return ComplexTypeReader(schema=load_schema(root_file=path)).object(name="Thing")


def _thing(body: str) -> str:
    return f'<xs:complexType name="ThingType">{body}</xs:complexType>'


def _element(content: str) -> str:
    return _thing(body=f'<xs:sequence><xs:element name="A">{content}</xs:element></xs:sequence>')


class Test_Command:
    """The command line."""

    def test_generated_files_are_up_to_date(self, capsys: pytest.CaptureFixture[str]) -> None:
        status: int = command.main(arguments=["--check"])

        assert capsys.readouterr().out == ""
        assert status == 0

    def test_the_command_reports_what_is_out_of_date(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        monkeypatch.setattr(target=command, name="PACKAGE_DIR", value=tmp_path)

        assert command.main(arguments=["--check"]) == 1
        assert list(tmp_path.iterdir()) == []
        assert "out of date: models/student_personal.py" in capsys.readouterr().out
        assert command.main(arguments=[]) == 0
        assert "updated: models/student_personal.py" in capsys.readouterr().out
        assert command.main(arguments=["--check"]) == 0

    def test_help_explains_the_command(self, capsys: pytest.CaptureFixture[str]) -> None:
        with pytest.raises(expected_exception=SystemExit):
            command.main(arguments=["--help"])

        shown: str = " ".join(capsys.readouterr().out.split())
        assert shown.startswith("usage: tools.generate [-h] [--check]")
        assert "Command line entry point" in shown
        assert "--check fail if any file would change" in shown


class Test_ComplexTypeReader:
    """Reading of schema types."""

    def test_a_simple_object_is_read(self, tmp_path: Path) -> None:
        model: Model = _read(
            tmp_path=tmp_path,
            definitions=_thing(
                body="<xs:sequence>"
                '<xs:element name="A" type="xs:date" minOccurs="0" nillable="true"/>'
                '</xs:sequence><xs:attribute name="B" type="xs:token" use="required"/>'
            ),
        )

        assert (model.sif_name, model.sif_collection) == ("Thing", "Things")
        assert [(item.name, item.kind, item.required, item.nillable) for item in model.fields] == [
            ("b", "ATTRIBUTE", True, False),
            ("a", "ELEMENT", False, True),
        ]
        assert model.fields[1].type == Simple(scalar="DATE")

    @pytest.mark.parametrize(
        argnames="content",
        argvalues=[
            '<xs:simpleType>{}<xs:restriction base="xs:token"/></xs:simpleType>',
            '<xs:simpleType><xs:restriction base="xs:token">{}</xs:restriction></xs:simpleType>',
            '<xs:complexType>{}<xs:sequence><xs:element name="B" type="xs:token"/></xs:sequence>'
            "</xs:complexType>",
        ],
        ids=["simple-type", "restriction", "complex-type"],
    )
    def test_annotations_of_inline_types_apply_to_the_field(
        self, tmp_path: Path, content: str
    ) -> None:
        annotation: str = (
            '<xs:annotation><xs:appinfo><privacyRating xmlns="urn:x">High</privacyRating>'
            "</xs:appinfo><xs:documentation>About A.</xs:documentation></xs:annotation>"
        )
        model: Model = _read(
            tmp_path=tmp_path, definitions=_element(content=content.format(annotation))
        )

        assert (model.fields[0].privacy, model.fields[0].doc) == ("High", "About A.")

    def test_inline_types_with_a_shared_name_are_named_after_their_owner(
        self, tmp_path: Path
    ) -> None:
        model: Model = _read(
            tmp_path=tmp_path,
            definitions=_element(content="<xs:complexType/>") + '<xs:complexType name="AType"/>',
        )

        assert isinstance(model.fields[0].type, Model)
        assert model.fields[0].type.name == "ThingA"

    def test_elements_of_a_choice_are_alternatives(self, tmp_path: Path) -> None:
        model: Model = _read(
            tmp_path=tmp_path,
            definitions=_thing(
                body='<xs:sequence><xs:element name="A" type="xs:date"/><xs:choice>'
                '<xs:element name="B" type="xs:date"/><xs:element name="C" type="xs:date"/>'
                "</xs:choice></xs:sequence>"
            ),
        )

        assert [(field.name, field.required, field.one_of) for field in model.fields] == [
            ("a", True, False),
            ("b", False, True),
            ("c", False, True),
        ]

    @pytest.mark.parametrize(argnames="attribute", argvalues=["A", "B"])
    def test_the_key_of_an_object_is_required(self, tmp_path: Path, attribute: str) -> None:
        path: Path = tmp_path / "schema.xsd"
        path.write_text(
            data='<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema">'
            '<xs:element name="Thing" type="ThingType"><xs:key name="K"><xs:selector xpath="."/>'
            f'<xs:field xpath="@{attribute}"/></xs:key></xs:element>'
            + _THINGS
            + _thing(body='<xs:attribute name="A" type="xs:token"/>')
            + "</xs:schema>",
            encoding="utf-8",
        )
        reader: ComplexTypeReader = ComplexTypeReader(schema=load_schema(root_file=path))

        if attribute == "A":
            assert reader.object(name="Thing").fields[0].required
        else:
            with pytest.raises(expected_exception=GenerationError):
                reader.object(name="Thing")

    def test_objects_must_exist_and_have_a_collection(self, tmp_path: Path) -> None:
        schema: Schema = load_schema(root_file=SPEC_DIR / "xsd" / "SIF_Message.xsd")
        with pytest.raises(expected_exception=GenerationError, match="no object"):
            ComplexTypeReader(schema=schema).object(name="Nope")

        path: Path = tmp_path / "schema.xsd"
        path.write_text(
            data=f'<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema">{_THING}{_thing(body="")}</xs:schema>',
            encoding="utf-8",
        )
        with pytest.raises(expected_exception=GenerationError, match="no collection"):
            ComplexTypeReader(schema=load_schema(root_file=path)).object(name="Thing")


class Test_Render:
    """Rendering of source."""

    def test_codes_that_clash_as_names_are_refused(self) -> None:
        with pytest.raises(expected_exception=GenerationError, match="clash"):
            render.code_module(
                code_set=CodeSet(name="C", doc="", codes=(("1-2", ""), ("1.2", ""))), header="#"
            )

    def test_official_text_cannot_break_out_of_a_docstring(self) -> None:
        source: str = render.code_module(
            code_set=CodeSet(name="C", doc='A \\N """ B', codes=(("a", "b"),)), header="#"
        )
        namespace: dict[str, object] = {"__name__": "generated"}
        exec(source, namespace)  # noqa: S102 - generated from the line above

        assert (namespace["C"].__doc__ or "").strip().endswith("A \\N ''' B")

    def test_a_module_imports_what_its_fields_need(self) -> None:
        def render_field(item: str | None) -> str:
            field: Field = Field(name="a", wire="A", type=Simple(scalar="DECIMAL"), item=item)
            model: Model = Model(name="Thing", module="thing", doc="", fields=[field])
            return render.model_module(models=[model], header="#")

        for source in (render_field(item=None), render_field(item="B")):
            assert "from decimal import Decimal" in source

    def test_source_that_is_not_valid_python_is_refused(self) -> None:
        with pytest.raises(expected_exception=GenerationError) as caught:
            build._format(files={"models/a.py": "a = 1\n", "models/b.py": "class :\n"})

        assert "the generated source is not valid" in str(object=caught.value)
        assert "b.py" in str(object=caught.value)

    def test_a_problem_with_ruff_itself_is_explained(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        monkeypatch.setattr(target=build, name="ROOT", value=tmp_path / "missing")

        with pytest.raises(expected_exception=GenerationError, match=r"missing.pyproject\.toml"):
            build._format(files={"models/a.py": "a = 1\n"})


class Test_Source:
    """Loading of the pinned files."""

    def test_a_changed_spec_file_is_refused(self, tmp_path: Path) -> None:
        copy: Path = tmp_path / "spec"
        shutil.copytree(src=SPEC_DIR, dst=copy)
        verify_checksums(spec_dir=copy)
        with (copy / "xsd" / "CommonTypes.xsd").open(mode="a", encoding="utf-8") as file:
            file.write(" ")

        with pytest.raises(expected_exception=GenerationError, match="CommonTypes"):
            verify_checksums(spec_dir=copy)


class Test_Output:
    """Comparison and writing of files."""

    def test_writing_updates_creates_and_removes_files(self, tmp_path: Path) -> None:
        marker: str = output.MARKER
        output.write(
            files={"codes/a.py": f"{marker} 1", "codes/b.py": f"{marker} 1"}, package_dir=tmp_path
        )
        changed: list[str] = output.write(
            files={"codes/a.py": f"{marker} 2", "models/c.py": marker}, package_dir=tmp_path
        )

        assert changed == ["codes/a.py", "codes/b.py", "models/c.py"]
        assert (
            output.differences(
                files={"codes/a.py": f"{marker} 2", "models/c.py": marker}, package_dir=tmp_path
            )
            == []
        )

    def test_hand_written_files_are_never_replaced(self, tmp_path: Path) -> None:
        (tmp_path / "models").mkdir()
        mine: Path = tmp_path / "models" / "mine.py"
        mine.write_text(data="# mine", encoding="utf-8")

        with pytest.raises(expected_exception=FileExistsError, match=r"models/mine\.py was not"):
            output.write(files={}, package_dir=tmp_path)

        assert mine.read_text(encoding="utf-8") == "# mine"
