"""Checking of models against the rules in the schema."""

from __future__ import annotations

import re
from collections.abc import Iterator
from dataclasses import dataclass
from decimal import Decimal
from enum import StrEnum

from pysifau._runtime.access import child_path, is_nil, item_path
from pysifau._runtime.fields import FieldSpec, Kind, specs_of
from pysifau._runtime.model import SifModel
from pysifau._runtime.scalars import Scalar
from pysifau._runtime.values import scalar_of
from pysifau._runtime.xml.fragment import is_single_element
from pysifau.issues import Issue, Rule


class Mode(StrEnum):
    """What the object is for.

    An update may leave out fields that a new object must have.
    """

    CREATE = "create"
    UPDATE = "update"


def _scalar_rules(spec: FieldSpec, value: object) -> Iterator[Rule]:
    """List the rules that a scalar breaks."""
    scalar: Scalar = scalar_of(spec=spec)
    text: str | None = scalar.format(value=value)
    if text is None:
        yield Rule.WRONG_TYPE
        return
    if spec.code is not None and not spec.open_code and spec.code.lookup(value=text) is None:
        yield Rule.UNKNOWN_CODE
    if spec.pattern is not None and re.fullmatch(pattern=spec.pattern, string=text) is None:
        yield Rule.PATTERN
    if spec.single_element and not is_single_element(text=text):
        yield Rule.NOT_EXACTLY_ONE
    if spec.max_length is not None and len(text) > spec.max_length:
        yield Rule.MAX_LENGTH
    if not scalar.in_range(value=value) or not _within(spec=spec, value=value):
        yield Rule.RANGE


def _within(spec: FieldSpec, value: object) -> bool:
    """Report whether a number is within the limits set on the field."""
    if not isinstance(value, int | Decimal):
        return True
    low: int | None = spec.minimum
    high: int | None = spec.maximum
    return (low is None or value >= low) and (high is None or value <= high)


@dataclass(frozen=True, slots=True)
class Validator:
    """Checks models.

    Attributes:
        mode: Whether mandatory fields must be present.
    """

    mode: Mode

    def model(self, model: SifModel, path: str) -> Iterator[Issue]:
        """Check one model and everything inside it.

        Args:
            model: The object.
            path: Its location.

        Yields:
            Each broken rule.
        """
        specs: tuple[FieldSpec, ...] = specs_of(model=type(model))
        known: set[str] = {spec.name for spec in specs}
        for _ in model.nil_fields - known:
            yield Issue(path=path, rule=Rule.UNKNOWN_FIELD)
        yield from self._choice(model=model, specs=specs, path=path)
        for spec in specs:
            yield from self._field(model=model, spec=spec, path=child_path(parent=path, spec=spec))

    def _choice(self, model: SifModel, specs: tuple[FieldSpec, ...], path: str) -> Iterator[Issue]:
        """Check that exactly one of a set of alternatives is present."""
        used: list[bool] = [
            getattr(model, spec.name) is not None or spec.name in model.nil_fields
            for spec in specs
            if spec.one_of
        ]
        if sum(used) > 1 or (used and not any(used) and self.mode is Mode.CREATE):
            yield Issue(path=path, rule=Rule.NOT_EXACTLY_ONE)

    def _field(self, model: SifModel, spec: FieldSpec, path: str) -> Iterator[Issue]:
        """Check one field."""
        value: object = getattr(model, spec.name)
        if is_nil(model=model, spec=spec):
            yield from self._nil(spec=spec, value=value, path=path)
        elif value is None:
            if spec.required and self.mode is Mode.CREATE:
                yield Issue(path=path, rule=Rule.REQUIRED)
        elif spec.item is not None:
            yield from self._items(spec=spec, value=value, path=path)
        else:
            yield from self._value(spec=spec, value=value, path=path)

    def _nil(self, spec: FieldSpec, value: object, path: str) -> Iterator[Issue]:
        """Check an explicitly empty field, which must still have its attributes."""
        if not spec.nillable:
            yield Issue(path=path, rule=Rule.NOT_NILLABLE)
        if spec.model is None or spec.item is not None:
            return
        holder: SifModel = value if isinstance(value, SifModel) else spec.model()
        for inner in specs_of(model=spec.model):
            if inner.kind is Kind.ATTRIBUTE:
                yield from self._field(
                    model=holder, spec=inner, path=child_path(parent=path, spec=inner)
                )

    def _items(self, spec: FieldSpec, value: object, path: str) -> Iterator[Issue]:
        """Check a list and each of its items."""
        if not isinstance(value, list):
            yield Issue(path=path, rule=Rule.WRONG_TYPE)
            return
        if spec.items_required and not value:
            yield Issue(path=path, rule=Rule.TOO_FEW_ITEMS)
        for index, item in enumerate(iterable=value):
            yield from self._value(
                spec=spec, value=item, path=item_path(path=path, spec=spec, index=index)
            )

    def _value(self, spec: FieldSpec, value: object, path: str) -> Iterator[Issue]:
        """Check one value, which is either a nested model or a scalar."""
        if spec.model is None:
            yield from (
                Issue(path=path, rule=rule) for rule in _scalar_rules(spec=spec, value=value)
            )
        elif isinstance(value, SifModel) and type(value) is spec.model:
            yield from self.model(model=value, path=path)
        else:
            yield Issue(path=path, rule=Rule.WRONG_TYPE)
