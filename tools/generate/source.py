"""Loading of the pinned schema files."""

from __future__ import annotations

import hashlib
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from pathlib import Path

from tools.generate.config import MANIFEST_FILE
from tools.generate.errors import GenerationError

XS: str = "{http://www.w3.org/2001/XMLSchema}"
_DEFINITIONS: set[str] = {f"{XS}complexType", f"{XS}simpleType", f"{XS}element"}
_IGNORED: set[str] = {f"{XS}annotation", f"{XS}include"}


def verify_checksums(spec_dir: Path) -> str:
    """Check every pinned file against the manifest.

    Args:
        spec_dir: The directory that holds ``SHA256SUMS``.

    Returns:
        The hash of the manifest, which identifies the whole set of files.

    Raises:
        GenerationError: If a file has been changed.
    """
    manifest: bytes = (spec_dir / MANIFEST_FILE).read_bytes()
    for line in manifest.decode().splitlines():
        expected, name = line.split(maxsplit=1)
        actual: str = hashlib.sha256((spec_dir / name).read_bytes()).hexdigest()
        if actual != expected:
            raise GenerationError(f"{name} does not match SHA256SUMS")
    return hashlib.sha256(manifest).hexdigest()


@dataclass(frozen=True, slots=True)
class Definition:
    """A top-level schema definition.

    Attributes:
        node: The XSD element.
        file: Stem of the file it came from.
    """

    node: ET.Element
    file: str


@dataclass(slots=True)
class Schema:
    """All top-level definitions.

    Attributes:
        types: Complex and simple types by name.
        elements: Elements by name.
    """

    types: dict[str, Definition] = field(default_factory=dict)
    elements: dict[str, Definition] = field(default_factory=dict)


def load_schema(root_file: Path) -> Schema:
    """Load a schema and every file it includes.

    Args:
        root_file: The entry point.

    Returns:
        The combined definitions.

    Raises:
        GenerationError: If a definition is repeated or not recognised.
    """
    schema: Schema = Schema()
    pending: list[Path] = [root_file.resolve()]
    done: set[Path] = set()
    while pending:
        path: Path = pending.pop()
        if path in done:
            continue
        done.add(path)
        for node in ET.parse(source=path).getroot():  # noqa: S314 - checksummed local file
            if node.tag == f"{XS}include":
                pending.append((path.parent / node.attrib["schemaLocation"]).resolve())
            elif node.tag in _DEFINITIONS:
                target: dict[str, Definition] = (
                    schema.elements if node.tag == f"{XS}element" else schema.types
                )
                name: str = node.attrib["name"]
                if name in target:
                    raise GenerationError(f"{name} is defined twice")
                target[name] = Definition(node=node, file=path.stem)
            elif node.tag not in _IGNORED:
                raise GenerationError(f"unknown top-level construct {node.tag}")
    return schema
