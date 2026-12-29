"""Gives each conformance test class the fields of its object, and only tests that apply."""

from __future__ import annotations

import pytest

from tests.conformance.suite import CASES, Case, SchemaSuite, cases


def pytest_generate_tests(metafunc: pytest.Metafunc) -> None:
    """Create one test per field for tests that ask for a kind of field.

    Args:
        metafunc: The test being collected.
    """
    if metafunc.cls is None or not issubclass(metafunc.cls, SchemaSuite):
        return
    for kind in CASES.keys() & set(metafunc.fixturenames):
        found: dict[str, Case] = cases(owner=metafunc.cls.model, kind=kind)
        metafunc.parametrize(argnames=kind, argvalues=list(found.values()), ids=list(found))


def pytest_collection_modifyitems(items: list[pytest.Item]) -> None:
    """Leave out tests that have no field to test, which pytest would report as skipped.

    Args:
        items: Every collected test. Changed in place.
    """
    items[:] = [item for item in items if _applies(item=item)]


def _applies(item: pytest.Item) -> bool:
    """Report whether a test has something to test."""
    if not isinstance(item, pytest.Function) or item.cls is None:
        return True
    if not issubclass(item.cls, SchemaSuite):
        return True
    kinds: set[str] = CASES.keys() & set(item.fixturenames)
    return all(cases(owner=item.cls.model, kind=kind) for kind in kinds)
