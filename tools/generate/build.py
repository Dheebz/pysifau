"""Assembly of the full set of generated files."""

from __future__ import annotations

import subprocess
import sys
import tempfile
from collections.abc import Iterable
from pathlib import Path

from tools.generate import render
from tools.generate.complex_types import ComplexTypeReader
from tools.generate.config import ROOT, SCHEMA_FILE, SPEC_VERSION
from tools.generate.errors import GenerationError
from tools.generate.ir import CodeSet, Model, Simple
from tools.generate.source import load_schema, verify_checksums

MARKER: str = "# GENERATED FILE. DO NOT EDIT."


def _header(checksum: str) -> str:
    return "\n".join(
        [
            f"{MARKER} Run: uv run python -m tools.generate",
            f"# Source: SIF AU {SPEC_VERSION}, SHA256SUMS hash:",
            f"# {checksum}",
        ]
    )


def _format(files: dict[str, str]) -> dict[str, str]:
    """Format every file with the project's own ruff and settings, in one run."""
    config: list[str] = ["--no-cache", "--config", str(object=ROOT / "pyproject.toml"), "."]
    with tempfile.TemporaryDirectory() as name:
        folder: Path = Path(name)
        for path, source in files.items():
            (folder / path).parent.mkdir(exist_ok=True)
            (folder / path).write_bytes(data=source.encode())
        _ruff(arguments=["check", "--fix", "--select", "I,RUF022", *config], folder=folder)
        _ruff(arguments=["format", *config], folder=folder)
        return {path: (folder / path).read_bytes().decode() for path in sorted(files)}


def _ruff(arguments: list[str], folder: Path) -> None:
    """Run ruff in a folder, and say what is wrong if it cannot process a file."""
    result: subprocess.CompletedProcess[bytes] = subprocess.run(  # noqa: S603 - no shell
        args=[sys.executable, "-m", "ruff", *arguments],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        cwd=folder,
    )
    if result.returncode:
        raise GenerationError(f"the generated source is not valid: {result.stdout.decode()}")


def _code_sets(models: list[Model]) -> list[CodeSet]:
    """List every code set the models use, once each."""
    found: dict[str, CodeSet] = {
        field.type.code.name: field.type.code
        for model in models
        for field in model.fields
        if isinstance(field.type, Simple) and field.type.code is not None
    }
    return [found[name] for name in sorted(found)]


def generate(spec_dir: Path, objects: Iterable[str]) -> dict[str, str]:
    """Generate source for a set of data objects.

    Args:
        spec_dir: The pinned specification.
        objects: Names of the data objects.

    Returns:
        Source text by path, relative to the ``pysifau`` package.

    Raises:
        GenerationError: If the schema has been changed or is not understood.
    """
    header: str = _header(checksum=verify_checksums(spec_dir=spec_dir))
    reader: ComplexTypeReader = ComplexTypeReader(
        schema=load_schema(root_file=spec_dir / SCHEMA_FILE)
    )
    for name in objects:
        reader.object(name=name)
    models: list[Model] = reader.models
    code_sets: list[CodeSet] = _code_sets(models=models)

    files: dict[str, str] = {
        f"codes/{render.code_module_name(code_set=item)}.py": render.code_module(
            code_set=item, header=header
        )
        for item in code_sets
    }
    files["codes/__init__.py"] = render.index_module(
        doc="SIF AU code sets.",
        package="pysifau.codes",
        exports=[(render.code_module_name(code_set=item), item.name) for item in code_sets],
        header=header,
    )
    for module in sorted({model.module for model in models}):
        members: list[Model] = [model for model in models if model.module == module]
        files[f"models/{module}.py"] = render.model_module(models=members, header=header)
    files["models/__init__.py"] = render.index_module(
        doc="SIF AU data objects and the types they use.",
        package="pysifau.models",
        exports=[(model.module, model.name) for model in models],
        header=header,
    )
    return _format(files=files)
