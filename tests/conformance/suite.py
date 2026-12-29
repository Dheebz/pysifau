"""The conformance tests that every data object must pass.

A test class for an object inherits from `ConformanceSuite` and names its model, or from
`SchemaSuite` if the specification has no examples of it.
The official schemas and examples act as the referee.
"""

from __future__ import annotations

import io
from collections.abc import Callable, Iterator
from decimal import Decimal
from functools import cache
from typing import ClassVar, TypeAlias

import pytest

import pysifau
from pysifau import SifModel, SifObject, models
from pysifau._runtime.fields import FieldSpec, Kind, specs_of
from tests import official
from tests.builders import choose, complete, is_free_form, minimal
from tools.generate.config import OBJECTS

Steps: TypeAlias = tuple[str | int, ...]
Case: TypeAlias = tuple[Steps, FieldSpec]

CASES: dict[str, Callable[[FieldSpec], bool]] = {
    "removable": lambda spec: spec.kind is not Kind.MIXED,
    "element": lambda spec: spec.kind is Kind.ELEMENT,
    "listed": lambda spec: spec.item is not None,
    "limited": lambda spec: spec.minimum is not None or spec.maximum is not None,
    "alternative": lambda spec: spec.one_of,
    "restricted": lambda spec: spec.code is not None or spec.pattern is not None,
}
"""Which fields each kind of test applies to, by the name of its argument."""


def _models_in(model: SifModel, steps: Steps = ()) -> Iterator[tuple[Steps, SifModel]]:
    """List every model inside an object, with the steps that lead to it."""
    yield steps, model
    for spec in specs_of(model=type(model)):
        value: object = getattr(model, spec.name)
        if isinstance(value, SifModel):
            yield from _models_in(model=value, steps=(*steps, spec.name))
        elif isinstance(value, list) and isinstance(value[0], SifModel):
            yield from _models_in(model=value[0], steps=(*steps, spec.name, 0))
        elif spec.one_of and spec.model is not None:
            yield from _models_in(model=complete(model=spec.model), steps=(*steps, spec.name))


@cache
def _tested_types() -> dict[type[SifModel], tuple[type[SifObject], Steps]]:
    """Choose one object, and one place in it, to test each type.

    Many types are shared by most objects. Testing each once covers every field
    without repeating the same checks for every object.
    """
    chosen: dict[type[SifModel], tuple[type[SifObject], Steps]] = {}
    for name in OBJECTS:
        owner: type[SifObject] = getattr(models, name)
        for steps, model in _models_in(model=complete(model=owner)):
            chosen.setdefault(type(model), (owner, steps))
    return chosen


def cases(owner: type[SifObject], kind: str) -> dict[str, Case]:
    """List the fields to test through one object.

    Args:
        owner: The object.
        kind: A key of `CASES`.

    Returns:
        The way to each field, by a readable name.
    """
    return {
        f"{model.__name__}.{spec.name}": (steps, spec)
        for model, (tested_by, steps) in _tested_types().items()
        if tested_by is owner
        for spec in specs_of(model=model)
        if CASES[kind](spec)
    }


def _spec(model: SifModel, name: str) -> FieldSpec:
    """Return the description of one field."""
    return next(spec for spec in specs_of(model=type(model)) if spec.name == name)


def _follow(root: SifModel, steps: Steps, spec: FieldSpec) -> SifModel:
    """Return the model that some steps lead to, ready to test one of its fields.

    Wherever the way leads through a choice, that alternative is put to use.
    """
    value: object = root
    for step in steps:
        if isinstance(step, int):
            assert isinstance(value, list)
            value = value[step]
        else:
            assert isinstance(value, SifModel)
            choose(model=value, spec=_spec(model=value, name=step))
            value = getattr(value, step)
    assert isinstance(value, SifModel)
    choose(model=value, spec=spec)
    return value


class SchemaSuite:
    """Tests for one data object with invented data, against the official schemas.

    Attributes:
        model: The object to test.
        json_conflicts: Fields where the official JSON Schema contradicts the
            official XSD. The library follows the XSD.
    """

    model: ClassVar[type[SifObject]]
    json_conflicts: ClassVar[tuple[str, ...]] = ()

    @pytest.mark.parametrize(argnames="build", argvalues=[minimal, complete])
    def test_xml_output_satisfies_the_xsd_and_reads_back_equal(
        self, build: Callable[..., SifObject]
    ) -> None:
        value: SifObject = build(model=self.model)
        document: bytes = pysifau.to_xml(value=value)

        assert pysifau.validate(value=value) == []
        assert official.xsd_accepts(document=document)
        assert pysifau.from_xml(data=document, model=self.model) == value

    @pytest.mark.parametrize(argnames="build", argvalues=[minimal, complete])
    def test_json_output_satisfies_the_json_schema_and_reads_back_equal(
        self, build: Callable[..., SifObject]
    ) -> None:
        value: SifObject = build(model=self.model, extended=False)
        for name in self.json_conflicts:
            setattr(value, name, None)
        document: str = pysifau.to_json(value=value)

        assert official.json_schema_accepts(document=document, name=self.model.sif_name)
        assert pysifau.from_json(data=document, model=self.model) == value

    def test_a_collection_satisfies_the_xsd_and_reads_back_equal(self) -> None:
        values: list[SifObject] = [minimal(model=self.model), complete(model=self.model)]
        document: bytes = pysifau.to_xml_collection(values=values, model=self.model)

        assert official.xsd_accepts(document=document)
        assert pysifau.from_xml_collection(data=document, model=self.model) == values
        streamed: list[SifObject | pysifau.DecodeError] = list(
            pysifau.iter_xml_collection(source=io.BytesIO(document), model=self.model)
        )
        assert streamed == values

    def test_removing_a_field_breaks_our_rules_exactly_when_it_breaks_the_xsd(
        self, removable: Case
    ) -> None:
        steps, spec = removable
        value: SifObject = complete(model=self.model)
        setattr(_follow(root=value, steps=steps, spec=spec), spec.name, None)

        # XML cannot tell missing text from empty text, so only we can object to it.
        accepted: bool = spec.kind is not Kind.TEXT and official.xsd_accepts(
            document=pysifau.to_xml(value=value)
        )
        assert (pysifau.validate(value=value) == []) == accepted

    def test_nil_breaks_our_rules_exactly_when_it_breaks_the_xsd(self, element: Case) -> None:
        steps, spec = element
        value: SifObject = complete(model=self.model)
        parent: SifModel = _follow(root=value, steps=steps, spec=spec)
        setattr(parent, spec.name, None)
        parent.nil_fields.add(spec.name)
        document: bytes = pysifau.to_xml(value=value)

        assert (pysifau.validate(value=value) == []) == official.xsd_accepts(document=document)
        assert pysifau.from_xml(data=document, model=self.model) == value

    def test_empty_list_breaks_our_rules_exactly_when_it_breaks_the_xsd(self, listed: Case) -> None:
        steps, spec = listed
        value: SifObject = complete(model=self.model)
        setattr(_follow(root=value, steps=steps, spec=spec), spec.name, [])

        accepted: bool = official.xsd_accepts(document=pysifau.to_xml(value=value))
        assert (pysifau.validate(value=value) == []) == accepted

    def test_numbers_beyond_a_limit_break_our_rules_and_the_xsd(self, limited: Case) -> None:
        steps, spec = limited
        beyond: list[Decimal] = []
        if spec.minimum is not None:
            beyond.append(Decimal(value=spec.minimum) - Decimal(value="0.01"))
        if spec.maximum is not None:
            beyond.append(Decimal(value=spec.maximum) + Decimal(value="0.01"))

        for number in beyond:
            value: SifObject = complete(model=self.model)
            setattr(_follow(root=value, steps=steps, spec=spec), spec.name, number)

            assert [issue.rule for issue in pysifau.validate(value=value)] == [pysifau.Rule.RANGE]
            assert not official.xsd_accepts(document=pysifau.to_xml(value=value))

    def test_unlisted_text_breaks_our_rules_exactly_when_it_breaks_the_xsd(
        self, restricted: Case
    ) -> None:
        steps, spec = restricted
        value: SifObject = complete(model=self.model)
        text: object = "not-a-code" if spec.item is None else ["not-a-code"]
        setattr(_follow(root=value, steps=steps, spec=spec), spec.name, text)

        accepted: bool = official.xsd_accepts(document=pysifau.to_xml(value=value))
        assert (pysifau.validate(value=value) == []) == accepted

    def test_exactly_one_alternative_may_be_used(self, alternative: Case) -> None:
        steps, spec = alternative
        value: SifObject = complete(model=self.model, extended=False)
        parent: SifModel = _follow(root=value, steps=steps, spec=spec)
        document: bytes = pysifau.to_xml(value=value)

        assert pysifau.validate(value=value) == []
        assert official.xsd_accepts(document=document)
        assert pysifau.from_xml(data=document, model=self.model) == value
        if not is_free_form(spec=spec):
            text: str = pysifau.to_json(value=value)
            assert official.json_schema_accepts(document=text, name=self.model.sif_name)
            assert pysifau.from_json(data=text, model=self.model) == value

        other: FieldSpec = next(
            item for item in specs_of(model=type(parent)) if item.one_of and item.name != spec.name
        )
        extra: SifModel = type(parent)()
        choose(model=extra, spec=other)
        setattr(parent, other.name, getattr(extra, other.name))

        assert [issue.rule for issue in pysifau.validate(value=value)] == [
            pysifau.Rule.NOT_EXACTLY_ONE
        ]
        assert not official.xsd_accepts(document=pysifau.to_xml(value=value))


class ConformanceSuite(SchemaSuite):
    """The same tests, and those that use the official examples of the object."""

    def test_official_examples_give_the_same_object_in_both_formats(self) -> None:
        name: str = self.model.sif_name
        from_xml: SifObject = pysifau.from_xml(
            data=official.example_xml(name=name), model=self.model, allow_missing_namespace=True
        )
        from_json: SifObject = pysifau.from_json(
            data=official.example_json(name=name), model=self.model
        )

        assert from_xml == from_json
        assert pysifau.validate(value=from_xml) == []
        assert official.xsd_accepts(document=pysifau.to_xml(value=from_xml))
        assert official.json_schema_accepts(document=pysifau.to_json(value=from_xml), name=name)

    def test_official_collections_give_the_same_objects_in_both_formats(self) -> None:
        name: str = self.model.sif_collection
        from_xml: list[SifObject] = pysifau.from_xml_collection(
            data=official.example_xml(name=name), model=self.model, allow_missing_namespace=True
        )
        from_json: list[SifObject] = pysifau.from_json_collection(
            data=official.example_json(name=name), model=self.model
        )

        assert from_xml
        assert from_xml == from_json
        document: bytes = pysifau.to_xml_collection(values=from_xml, model=self.model)
        assert official.xsd_accepts(document=document)
        streamed: list[SifObject | pysifau.DecodeError] = list(
            pysifau.iter_xml_collection(source=io.BytesIO(document), model=self.model)
        )
        assert streamed == from_xml
