"""Invented objects for tests. None of this is real data."""

from __future__ import annotations

import datetime as dt
import re
from decimal import Decimal
from typing import TypeVar

from pysifau import SifModel
from pysifau._runtime.fields import FieldSpec, Kind, specs_of
from pysifau._runtime.scalars import Scalar
from pysifau.models import StudentPersonal

ModelT = TypeVar(name="ModelT", bound=SifModel)

GUID: str = "00000000-0000-4000-8000-000000000000"
_PATTERN_SAMPLES: tuple[str, ...] = (GUID, "0.5")
_SAMPLES: dict[Scalar, object] = {
    Scalar.STRING: "text",
    Scalar.NORMALIZED_STRING: "text",
    Scalar.TOKEN: "text",
    Scalar.BOOLEAN: True,
    Scalar.DECIMAL: Decimal(value="0.5"),
    Scalar.INTEGER: 7,
    Scalar.INT: 7,
    Scalar.UNSIGNED_INT: 7,
    Scalar.DATE: dt.date(year=2001, month=2, day=3),
    Scalar.TIME: dt.time(hour=9, minute=30),
    Scalar.DATE_TIME: dt.datetime(
        year=2001, month=2, day=3, hour=4, minute=5, second=6, tzinfo=dt.UTC
    ),
    Scalar.G_YEAR: 2001,
    Scalar.PARTIAL_DATE: "2001-02",
    Scalar.DURATION: "PT50S",
    Scalar.BASE64: b"data",
}


def minimal_student() -> StudentPersonal:
    """Build a student with only the mandatory fields."""
    return minimal(model=StudentPersonal)


def minimal(model: type[ModelT], *, extended: bool = True) -> ModelT:
    """Build an object with only its mandatory fields, at every level.

    Args:
        model: The class to create.
        extended: Accepted so that this can stand in for `complete`. Extended
            elements are never mandatory.

    Returns:
        The object.
    """
    result: ModelT = model()
    for spec in specs_of(model=model):
        if spec.required:
            value: object = _sample(spec=spec) if spec.model is None else minimal(model=spec.model)
            setattr(result, spec.name, value if spec.item is None else [value])
    _choose_first(model=result)
    return result


def choose(model: SifModel, spec: FieldSpec) -> None:
    """Use one alternative of a choice, and clear the others.

    Args:
        model: The model with the choice. Nothing changes if the field is not
            part of one.
        spec: The field to use.
    """
    if not spec.one_of:
        return
    for other in specs_of(model=type(model)):
        if other.one_of and other.name != spec.name:
            setattr(model, other.name, None)
    if getattr(model, spec.name) is None:
        setattr(model, spec.name, _sample(spec=spec))


def is_free_form(spec: FieldSpec) -> bool:
    """Report whether a field holds XML of any kind, which JSON cannot hold."""
    return spec.model is not None and any(
        inner.kind is Kind.MIXED for inner in specs_of(model=spec.model)
    )


def _choose_first(model: SifModel) -> None:
    """Use the first alternative that JSON can hold as well."""
    for spec in specs_of(model=type(model)):
        if spec.one_of and not is_free_form(spec=spec):
            choose(model=model, spec=spec)
            return


def _sample(spec: FieldSpec) -> object:
    if spec.kind is Kind.MIXED:
        element: str = '<ns0:a xmlns:ns0="urn:test" k="1">in</ns0:a>'
        return element if spec.single_element else f"before{element}after"
    if spec.model is not None:
        return complete(model=spec.model)
    if spec.code is not None:
        return next(iter(spec.code))
    if spec.pattern is not None:
        return next(
            sample
            for sample in _PATTERN_SAMPLES
            if re.fullmatch(pattern=spec.pattern, string=sample)
        )
    assert spec.scalar is not None
    return _SAMPLES[spec.scalar]


def complete(model: type[ModelT], *, extended: bool = True) -> ModelT:
    """Build an object with every field filled in, at every level.

    Args:
        model: The class to create.
        extended: Whether to include extended elements, which JSON cannot hold.

    Returns:
        The object.
    """
    result: ModelT = model()
    for spec in specs_of(model=model):
        if spec.name == "sif_extended_elements" and not extended:
            continue
        if spec.one_of:
            continue
        value: object = _sample(spec=spec)
        setattr(result, spec.name, value if spec.item is None else [value, _sample(spec=spec)])
    _choose_first(model=result)
    return result
