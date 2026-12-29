"""Small invented schemas for tests of the generator."""

from __future__ import annotations

from pathlib import Path

from tools.generate.complex_types import ComplexTypeReader
from tools.generate.ir import Model
from tools.generate.source import load_schema

XS: str = 'xmlns:xs="http://www.w3.org/2001/XMLSchema"'
THINGS: str = """
<xs:element name="Things" type="ThingsType"/>
<xs:complexType name="ThingsType"><xs:sequence>
  <xs:element name="Thing" type="ThingType" maxOccurs="unbounded"/>
</xs:sequence></xs:complexType>
"""


def thing(body: str) -> str:
    """Define the type of the ``Thing`` object."""
    return f'<xs:complexType name="ThingType">{body}</xs:complexType>'


def element(name: str, type_name: str) -> str:
    """Define ``Thing`` with one element of a named type."""
    return thing(body=f'<xs:sequence><xs:element name="{name}" type="{type_name}"/></xs:sequence>')


def inline(content: str) -> str:
    """Define ``Thing`` with one element, ``A``, that has a type of its own."""
    return thing(body=f'<xs:sequence><xs:element name="A">{content}</xs:element></xs:sequence>')


def document(definitions: str, key: str = "", before: str = "") -> str:
    """Build a schema with a ``Thing`` object and its collection."""
    return (
        f'<xs:schema {XS}>{before}<xs:element name="Thing" type="ThingType">{key}</xs:element>'
        f"{THINGS}{definitions}</xs:schema>"
    )


def read(folder: Path, definitions: str, key: str = "", before: str = "") -> Model:
    """Read ``Thing`` from a schema with the given definitions."""
    path: Path = folder / "schema.xsd"
    path.write_text(
        data=document(definitions=definitions, key=key, before=before), encoding="utf-8"
    )
    return ComplexTypeReader(schema=load_schema(root_file=path)).object(name="Thing")
