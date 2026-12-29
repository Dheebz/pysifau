"""Checks that no generated object escapes the conformance suite."""

from __future__ import annotations

import importlib
from pathlib import Path
from types import ModuleType

import pytest

from pysifau import SifObject, models
from tests.conformance.suite import CASES, ConformanceSuite, SchemaSuite, cases
from tools.generate.config import OBJECTS


def _test_modules() -> list[ModuleType]:
    """Import every module of conformance tests."""
    return [
        importlib.import_module(name=f"{__package__}.{path.stem}")
        for path in sorted(Path(__file__).parent.glob(pattern="test_*.py"))
    ]


class Test_Coverage:
    """Coverage of the generated objects."""

    def test_every_generated_object_has_a_conformance_class(self) -> None:
        tested: set[type[SifObject]] = {
            value.model
            for module in _test_modules()
            for value in vars(module).values()
            if isinstance(value, type)
            and issubclass(value, SchemaSuite)
            and value not in (SchemaSuite, ConformanceSuite)
        }
        generated: set[type[SifObject]] = {
            value
            for value in (getattr(models, name) for name in models.__all__)
            if issubclass(value, SifObject)
        }

        assert tested == generated

    @pytest.mark.parametrize(argnames="kind", argvalues=list(CASES))
    def test_every_kind_of_field_is_tested_somewhere(self, kind: str) -> None:
        owners: list[type[SifObject]] = [getattr(models, name) for name in OBJECTS]

        assert any(cases(owner=owner, kind=kind) for owner in owners)
