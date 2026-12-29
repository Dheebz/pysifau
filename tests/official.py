"""Access to the official schemas and examples, which act as the referee."""

from __future__ import annotations

import json
from functools import cache
from pathlib import Path
from typing import Any

import jsonschema
from lxml import etree  # ty: ignore[missing-module-member] - lxml ships no type stubs

from tools.generate.config import SPEC_DIR


@cache
def _xsd() -> etree.XMLSchema:
    return etree.XMLSchema(etree.parse(str(object=SPEC_DIR / "xsd" / "SIF_Message.xsd")))


@cache
def _definitions() -> dict[str, Any]:
    path: Path = SPEC_DIR / "json" / "jsonSchema_OpenAPI3.1_Create_AU.json"
    return json.loads(s=path.read_text(encoding="utf-8"))["definitions"]


@cache
def _examples() -> dict[str, Any]:
    path: Path = SPEC_DIR / "json" / "examples_AU.json"
    return json.loads(s=path.read_text(encoding="utf-8"))["objectExamples"]


def example_xml(name: str) -> str:
    """Return the official XML example of an object. It has no namespace."""
    return _examples()[name]["xml"]["value"]


def example_json(name: str) -> str:
    """Return the official PESC JSON example of an object."""
    return json.dumps(obj=_examples()[name]["pesc"]["value"])


def xsd_accepts(document: bytes) -> bool:
    """Report whether the official XSD accepts a document."""
    return _xsd().validate(etree.fromstring(document))


def json_schema_accepts(document: str, name: str) -> bool:
    """Report whether the official JSON Schema accepts one object."""
    schema: dict[str, str | dict[str, Any]] = {
        "$ref": f"#/definitions/{name}",
        "definitions": _definitions(),
    }
    return jsonschema.Draft202012Validator(schema).is_valid(instance=json.loads(s=document)[name])
