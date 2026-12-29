"""Reading of XSD complex types."""

from __future__ import annotations

import dataclasses
import xml.etree.ElementTree as ET
from collections import Counter
from dataclasses import dataclass

from tools.generate.errors import GenerationError
from tools.generate.ir import Field, Model, Simple
from tools.generate.naming import class_name, field_name, module_name
from tools.generate.simple_types import SimpleTypeReader
from tools.generate.source import Definition, Schema
from tools.generate.xsd import XS, documentation, only, parts, privacy, tag

_ELEMENT_ATTRIBUTES: set[str] = {"name", "type", "minOccurs", "maxOccurs", "nillable"}
_BODY: set[str] = {"sequence", "attribute", "simpleContent", "complexContent"}


@dataclass(frozen=True, slots=True)
class _Context:
    """Where a type is being read.

    Attributes:
        owner: Class name used to name inline types.
        module: Module that receives inline types.
    """

    owner: str
    module: str


class ComplexTypeReader:
    """Turns complex types into models.

    Attributes:
        models: Every model read so far. A model always comes after the models
            it refers to.
    """

    def __init__(self, schema: Schema) -> None:
        """Create the reader.

        Args:
            schema: The loaded schema.
        """
        self.models: list[Model] = []
        self._schema: Schema = schema
        self._simple: SimpleTypeReader = SimpleTypeReader(schema=schema)
        self._by_node: dict[int, Model] = {}
        self._names: set[str] = set()
        self._shared_names: set[str] = self._find_shared_names()
        self._open: set[int] = set()

    def _find_shared_names(self) -> set[str]:
        """List class names that more than one type in the schema would have.

        The whole schema counts, not only the objects being read, so that adding
        an object never renames a class.
        """
        names: list[str] = [class_name(type_name=name) for name in self._schema.types]
        for definition in self._schema.types.values():
            for element in definition.node.iter():
                inline: ET.Element | None = element.find(path=f"{XS}complexType")
                if inline is not None and self._list_item(node=inline) is None:
                    names.append(class_name(type_name=element.attrib["name"]))
        return {name for name, count in Counter(names).items() if count > 1}

    def _inline_name(self, element_name: str, context: _Context) -> str:
        """Name an inline type, after its owner as well if it is not unique."""
        name: str = class_name(type_name=element_name)
        return context.owner + name if name in self._shared_names else name

    def object(self, name: str) -> Model:
        """Read a top-level data object.

        Args:
            name: Its element name.

        Returns:
            The model.

        Raises:
            GenerationError: If the object or its collection is missing.
        """
        element: Definition | None = self._schema.elements.get(name)
        if element is None:
            raise GenerationError(f"there is no object called {name}")
        type_name: str = element.node.attrib["type"]
        model: Model = self._named(type_name=type_name)
        model.sif_name = name
        model.sif_collection = self._collection_of(type_name=type_name)
        self._require_key(element=element.node, model=model)
        return model

    @staticmethod
    def _require_key(element: ET.Element, model: Model) -> None:
        """Make the attribute that identifies an object required.

        A key cannot be absent, even where the attribute itself is optional.
        """
        for key in parts(node=element, children={"key"}, attributes={"name", "type"}):
            field: ET.Element = only(nodes=key.findall(path=f"{XS}field"), what=model.name)
            wire: str = field.attrib["xpath"].removeprefix("@")
            found: list[int] = [
                index
                for index, item in enumerate(model.fields)
                if item.kind == "ATTRIBUTE" and item.wire == wire
            ]
            if len(found) != 1:
                raise GenerationError(f"{model.name} has a key that is not one of its attributes")
            model.fields[found[0]] = dataclasses.replace(model.fields[found[0]], required=True)

    def _collection_of(self, type_name: str) -> str:
        """Find the element that holds a list of the given type."""
        for name, definition in self._schema.elements.items():
            wrapper: Definition | None = self._schema.types.get(definition.node.attrib["type"])
            item: ET.Element | None = (
                None if wrapper is None else self._list_item(node=wrapper.node)
            )
            if item is not None and item.get(key="type") == type_name:
                return name
        raise GenerationError(f"{type_name} has no collection element")

    def _named(self, type_name: str) -> Model:
        """Read a complex type by name."""
        definition: Definition = self._schema.types[type_name]
        context: _Context = _Context(
            owner=class_name(type_name=type_name), module=module_name(file_stem=definition.file)
        )
        return self._model(node=definition.node, context=context)

    def _model(self, node: ET.Element, context: _Context) -> Model:
        """Read a complex type once."""
        if id(node) in self._by_node:
            return self._by_node[id(node)]
        if id(node) in self._open:
            raise GenerationError(f"{context.owner} contains itself")
        if context.owner in self._names:
            raise GenerationError(f"two types are named {context.owner}")
        self._open.add(id(node))
        self._names.add(context.owner)
        fields: list[Field] = self._fields(node=node, context=context)
        names: list[str] = [item.name for item in fields]
        if len(set(names)) != len(names):
            raise GenerationError(f"{context.owner} has two fields with the same name")
        model: Model = Model(
            name=context.owner,
            module=context.module,
            doc=documentation(node=node),
            privacy=privacy(node=node),
            fields=fields,
        )
        self._by_node[id(node)] = model
        self._open.remove(id(node))
        self.models.append(model)
        return model

    def _fields(self, node: ET.Element, context: _Context) -> list[Field]:
        """Read the fields of a complex type, attributes first."""
        attributes: list[Field] = []
        content: list[Field] = []
        for part in parts(node=node, children=_BODY, attributes={"name"}):
            if tag(node=part) == "attribute":
                attributes.append(self._attribute(node=part, context=context))
            elif tag(node=part) == "sequence":
                content.extend(self._sequence(node=part, context=context))
            elif tag(node=part) == "simpleContent":
                content.extend(self._simple_content(node=part, context=context))
            else:
                content.extend(self._complex_content(node=part, context=context))
        return self._attributes_first(fields=[*attributes, *content])

    @staticmethod
    def _attributes_first(fields: list[Field]) -> list[Field]:
        return sorted(fields, key=lambda item: item.kind != "ATTRIBUTE")

    def _attribute(self, node: ET.Element, context: _Context) -> Field:
        """Read an attribute."""
        inline: list[ET.Element] = parts(
            node=node, children={"simpleType"}, attributes={"name", "type", "use"}
        )
        return Field(
            name=field_name(wire=node.attrib["name"]),
            wire=node.attrib["name"],
            type=self._simple_of(node=node, inline=inline, context=context),
            kind="ATTRIBUTE",
            doc=documentation(node=node),
            privacy=privacy(node=node),
            required=node.get(key="use") == "required",
        )

    def _simple_of(self, node: ET.Element, inline: list[ET.Element], context: _Context) -> Simple:
        """Resolve the simple type of an attribute or element."""
        if inline:
            name: str = class_name(type_name=node.attrib["name"] + "Type")
            return self._simple.inline(
                node=only(nodes=inline, what=name), name=context.owner + name
            )
        return self._simple.named(name=node.attrib["type"])

    def _simple_content(self, node: ET.Element, context: _Context) -> list[Field]:
        """Read text with attributes."""
        extension: ET.Element = only(
            nodes=parts(node=node, children={"extension"}, attributes=set()), what=context.owner
        )
        attributes: list[ET.Element] = parts(
            node=extension, children={"attribute"}, attributes={"base"}
        )
        text: Field = Field(
            name="value",
            wire="",
            type=self._simple.named(name=extension.attrib["base"]),
            kind="TEXT",
            doc="The text of the element.",
            required=True,
        )
        return [*(self._attribute(node=item, context=context) for item in attributes), text]

    def _complex_content(self, node: ET.Element, context: _Context) -> list[Field]:
        """Read an extended type, or the mixed content of extended elements."""
        derivation: ET.Element = only(
            nodes=parts(node=node, children={"extension", "restriction"}, attributes={"mixed"}),
            what=context.owner,
        )
        if tag(node=derivation) == "restriction":
            return [self._mixed(node=node, restriction=derivation, context=context)]
        base: Definition = self._schema.types[derivation.attrib["base"]]
        fields: list[Field] = self._fields(node=base.node, context=context)
        for part in parts(node=derivation, children={"sequence", "attribute"}, attributes={"base"}):
            if tag(node=part) == "attribute":
                fields.append(self._attribute(node=part, context=context))
            else:
                fields.extend(self._sequence(node=part, context=context))
        return fields

    def _mixed(self, node: ET.Element, restriction: ET.Element, context: _Context) -> Field:
        """Read content that may be any XML."""
        sequence: ET.Element = only(
            nodes=parts(node=restriction, children={"sequence"}, attributes={"base"}),
            what=context.owner,
        )
        only(nodes=parts(node=sequence, children={"any"}, attributes=set()), what=context.owner)
        if node.get(key="mixed") != "true" or restriction.get(key="base") != "xs:anyType":
            raise GenerationError(f"unsupported restriction in {context.owner}")
        return Field(
            name="content",
            wire="",
            type=Simple(scalar="STRING"),
            kind="MIXED",
            doc="The inner XML, with its own namespace declarations.",
        )

    def _sequence(self, node: ET.Element, context: _Context) -> list[Field]:
        """Read the content of a sequence."""
        fields: list[Field] = []
        for part in parts(node=node, children={"element", "choice", "any"}, attributes=set()):
            if tag(node=part) == "element":
                fields.append(self._element(node=part, context=context))
            elif tag(node=part) == "any":
                parts(node=part, children=set(), attributes={"processContents"})
                fields.append(
                    Field(
                        name="content",
                        wire="",
                        type=Simple(scalar="STRING"),
                        kind="MIXED",
                        doc="One XML element of any kind, with its own namespace declarations.",
                        required=True,
                        single_element=True,
                    )
                )
            elif any(field.one_of for field in fields):
                raise GenerationError(f"{context.owner} has more than one choice")
            else:
                fields.extend(self._choice(node=part, context=context))
        return fields

    def _choice(self, node: ET.Element, context: _Context) -> list[Field]:
        """Read a choice, of which exactly one element is used."""
        return [
            dataclasses.replace(
                self._element(node=part, context=context), required=False, one_of=True
            )
            for part in parts(node=node, children={"element"}, attributes=set())
        ]

    def _element(self, node: ET.Element, context: _Context) -> Field:
        """Read an element."""
        name: str = node.attrib["name"]
        inline: list[ET.Element] = parts(
            node=node, children={"simpleType", "complexType"}, attributes=_ELEMENT_ATTRIBUTES
        )
        if node.get(key="maxOccurs", default="1") != "1":
            raise GenerationError(f"{context.owner}.{name} repeats outside a list wrapper")
        complex_node: ET.Element | None = self._complex_node(node=node, inline=inline)
        item: ET.Element | None = (
            None if complex_node is None else self._list_item(node=complex_node)
        )
        field: Field = Field(
            name=field_name(wire=name),
            wire=name,
            type=self._item_type(node=node, item=item, context=context)
            if item is not None
            else self._type_of(node=node, inline=inline, context=context),
            doc=documentation(node=node),
            privacy=privacy(node=node),
            required=node.get(key="minOccurs") != "0",
            nillable=node.get(key="nillable") == "true",
        )
        if item is None:
            return field
        return dataclasses.replace(
            field,
            item=item.attrib["name"],
            items_required=item.get(key="minOccurs") != "0",
        )

    def _item_type(self, node: ET.Element, item: ET.Element, context: _Context) -> Simple | Model:
        """Resolve the type of the items inside a list wrapper."""
        inline: list[ET.Element] = parts(
            node=item, children={"simpleType", "complexType"}, attributes=_ELEMENT_ATTRIBUTES
        )
        return self._type_of(
            node=item, inline=inline, context=self._wrapper_context(node=node, context=context)
        )

    def _wrapper_context(self, node: ET.Element, context: _Context) -> _Context:
        """Return the context for types defined inside a list wrapper."""
        type_name: str | None = node.get(key="type")
        if type_name is None:
            return context
        return _Context(
            owner=class_name(type_name=type_name),
            module=module_name(file_stem=self._schema.types[type_name].file),
        )

    def _complex_node(self, node: ET.Element, inline: list[ET.Element]) -> ET.Element | None:
        """Return the complex type of an element, if it has one."""
        if inline:
            candidate: ET.Element = only(nodes=inline, what=node.attrib["name"])
        else:
            definition: Definition | None = self._schema.types.get(node.attrib["type"])
            if definition is None:
                return None
            candidate = definition.node
        return candidate if tag(node=candidate) == "complexType" else None

    def _type_of(
        self, node: ET.Element, inline: list[ET.Element], context: _Context
    ) -> Simple | Model:
        """Resolve the type of an element."""
        complex_node: ET.Element | None = self._complex_node(node=node, inline=inline)
        if complex_node is None:
            return self._simple_of(node=node, inline=inline, context=context)
        if inline:
            return self._model(
                node=complex_node,
                context=_Context(
                    owner=self._inline_name(element_name=node.attrib["name"], context=context),
                    module=context.module,
                ),
            )
        return self._named(type_name=node.attrib["type"])

    @staticmethod
    def _list_item(node: ET.Element) -> ET.Element | None:
        """Return the repeating element, if a type only wraps a list."""
        body: list[ET.Element] = [part for part in node if tag(node=part) != "annotation"]
        if len(body) != 1 or tag(node=body[0]) != "sequence":
            return None
        items: list[ET.Element] = [part for part in body[0] if tag(node=part) != "annotation"]
        if len(items) == 1 and items[0].get(key="maxOccurs") == "unbounded":
            return items[0]
        return None
