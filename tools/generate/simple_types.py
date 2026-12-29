"""Reading of XSD simple types."""

from __future__ import annotations

import dataclasses
import xml.etree.ElementTree as ET
from decimal import Decimal

from tools.generate.errors import GenerationError
from tools.generate.ir import CodeSet, Simple
from tools.generate.naming import code_class_name
from tools.generate.source import Definition, Schema
from tools.generate.xsd import documentation, only, parts, tag

_BUILT_IN: dict[str, str] = {
    "xs:string": "STRING",
    "xs:normalizedString": "NORMALIZED_STRING",
    "xs:token": "TOKEN",
    "xs:anyURI": "TOKEN",
    "xs:NCName": "TOKEN",
    "xs:duration": "DURATION",
    "xs:boolean": "BOOLEAN",
    "xs:decimal": "DECIMAL",
    "xs:integer": "INTEGER",
    "xs:int": "INT",
    "xs:unsignedInt": "UNSIGNED_INT",
    "xs:date": "DATE",
    "xs:time": "TIME",
    "xs:dateTime": "DATE_TIME",
    "xs:gYear": "G_YEAR",
    "xs:gYearMonth": "G_YEAR_MONTH",
    "xs:base64Binary": "BASE64",
}
_TEXT: tuple[str, ...] = ("STRING", "NORMALIZED_STRING", "TOKEN")
_FACETS: dict[str, str] = {
    "minInclusive": "minimum",
    "maxInclusive": "maximum",
    "maxLength": "max_length",
}


def _whole_number(text: str) -> int:
    """Read a limit, which may be written with decimals but is always whole."""
    number: Decimal = Decimal(value=text)
    if number != int(number):
        raise GenerationError(f"limit {text} is not a whole number")
    return int(number)


class SimpleTypeReader:
    """Resolves simple types, following restrictions and unions."""

    def __init__(self, schema: Schema) -> None:
        """Create the reader.

        Args:
            schema: The loaded schema.
        """
        self._schema: Schema = schema
        self._code_sets: dict[str, tuple[ET.Element, CodeSet]] = {}

    def named(self, name: str) -> Simple:
        """Resolve a type by name.

        Args:
            name: A built-in name such as ``xs:date``, or a schema type.

        Returns:
            The resolved type.

        Raises:
            GenerationError: If the type is not supported.
        """
        if name in _BUILT_IN:
            return Simple(scalar=_BUILT_IN[name])
        definition: Definition | None = self._schema.types.get(name)
        if definition is None:
            raise GenerationError(f"unknown simple type {name}")
        return self.inline(node=definition.node, name=code_class_name(type_name=name))

    def inline(self, node: ET.Element, name: str) -> Simple:
        """Resolve a ``simpleType`` node.

        Args:
            node: The node.
            name: Class name to use if the type turns out to be a code set.

        Returns:
            The resolved type.

        Raises:
            GenerationError: If the type is not supported.
        """
        content: ET.Element = only(
            nodes=parts(node=node, children={"restriction", "union"}, attributes={"name"}),
            what=f"simple type {name}",
        )
        if tag(node=content) == "union":
            return self._union(node=content, name=name)
        return self._restriction(node=content, name=name, doc=documentation(node=node))

    def _restriction(self, node: ET.Element, name: str, doc: str) -> Simple:
        """Resolve a restriction and apply its facets."""
        children: list[ET.Element] = parts(
            node=node,
            children={"simpleType", "enumeration", "pattern", *_FACETS},
            attributes={"base"},
        )
        nested: list[ET.Element] = [child for child in children if tag(node=child) == "simpleType"]
        if nested:
            result: Simple = self.inline(node=only(nodes=nested, what=name), name=name)
        else:
            result = self.named(name=node.attrib["base"])
        codes: list[ET.Element] = [child for child in children if tag(node=child) == "enumeration"]
        if codes:
            result = dataclasses.replace(
                result, code=self._code_set(node=node, codes=codes, name=name, doc=doc)
            )
        for child in children:
            if tag(node=child) in _FACETS:
                facet: dict[str, int] = {
                    _FACETS[tag(node=child)]: _whole_number(text=child.attrib["value"])
                }
                result = dataclasses.replace(result, **facet)
            elif tag(node=child) == "pattern":
                if result.pattern is not None:
                    raise GenerationError(f"{name} has more than one pattern")
                result = dataclasses.replace(result, pattern=child.attrib["value"])
        return result

    def _code_set(self, node: ET.Element, codes: list[ET.Element], name: str, doc: str) -> CodeSet:
        """Create a code set once, refusing two different sets with one name."""
        if name in self._code_sets:
            first, code_set = self._code_sets[name]
            if first is not node:
                raise GenerationError(f"two code sets are named {name}")
            return code_set
        pairs: tuple[tuple[str, str], ...] = tuple(
            (code.attrib["value"], documentation(node=code)) for code in codes
        )
        code_set = CodeSet(name=name, doc=doc, codes=pairs)
        self._code_sets[name] = (node, code_set)
        return code_set

    def _union(self, node: ET.Element, name: str) -> Simple:
        """Resolve the kinds of union that SIF AU uses."""
        members: list[Simple] = [
            self.inline(node=child, name=name)
            for child in parts(node=node, children={"simpleType"}, attributes=set())
        ]
        scalars: list[str] = [member.scalar for member in members]
        if scalars == ["DATE", "G_YEAR_MONTH", "G_YEAR"]:
            return Simple(scalar="PARTIAL_DATE")
        if scalars == ["TOKEN", "BASE64"]:
            # A URL or Base64 data. The text alone does not say which it is.
            return Simple(scalar="TOKEN")
        coded: list[Simple] = [member for member in members if member.code is not None]
        free: list[Simple] = [member for member in members if member.code is None]
        plain_text: list[Simple] = [Simple(scalar=scalar) for scalar in _TEXT]
        if len(coded) == len(free) == 1 and free[0] in plain_text:
            return dataclasses.replace(coded[0], scalar=free[0].scalar, open_code=True)
        raise GenerationError(f"unsupported union in {name}")
