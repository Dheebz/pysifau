"""Rendering of models and code sets as Python source."""

from __future__ import annotations

import functools
import re
import textwrap
from collections.abc import Callable, Iterable

from tools.generate.errors import GenerationError
from tools.generate.ir import CodeSet, Field, Model, Simple
from tools.generate.naming import member_name, snake_case

_DOCSTRING_TEXT: Callable[..., str] = functools.partial(
    textwrap.fill, width=96, break_long_words=False, break_on_hyphens=False
)
_PYTHON_TYPES: dict[str, str] = {
    "STRING": "str",
    "NORMALIZED_STRING": "str",
    "TOKEN": "str",
    "PARTIAL_DATE": "str",
    "DURATION": "str",
    "BOOLEAN": "bool",
    "DECIMAL": "Decimal",
    "INTEGER": "int",
    "INT": "int",
    "UNSIGNED_INT": "int",
    "G_YEAR": "int",
    "DATE": "dt.date",
    "TIME": "dt.time",
    "DATE_TIME": "dt.datetime",
    "BASE64": "bytes",
}


def _escape(text: str) -> str:
    """Make text safe inside a docstring that ends on a line of its own."""
    return text.replace("\\", "\\\\").replace('"""', "'''")


def _wrap(text: str, indent: str, first: str = "") -> str:
    """Wrap text for a docstring, with a hanging indent after a first label."""
    return _DOCSTRING_TEXT(
        first + _escape(text=text),
        initial_indent=indent,
        subsequent_indent=indent + ("    " if first else ""),
    )


def _summary(name: str, doc: str) -> str:
    """Return a one-line summary, followed by the full description if there is one."""
    lines: list[str] = [f'    """SIF ``{name}``.']
    if doc:
        lines += ["", _wrap(text=doc, indent="    ")]
    return "\n".join(lines)


def code_module(code_set: CodeSet, header: str) -> str:
    """Render the module of one code set.

    Args:
        code_set: The code set.
        header: Comment for the top of the file.

    Returns:
        Python source.

    Raises:
        GenerationError: If two codes would get the same member name.
    """
    names: list[str] = [member_name(code=code) for code, _ in code_set.codes]
    if len(set(names)) != len(names):
        raise GenerationError(f"{code_set.name} has codes that clash as Python names")
    members: list[str] = [
        f"    {member_name(code=code)} = {code!r}, {label!r}" for code, label in code_set.codes
    ]
    return "\n".join(
        [
            header,
            f'"""The ``{code_set.name}`` code set."""',
            "from pysifau._runtime.code import Code",
            f"class {code_set.name}(Code):",
            _summary(name=code_set.name, doc=code_set.doc),
            '    """',
            *members,
            "",
        ]
    )


def _annotation(field: Field) -> str:
    """Return the type annotation of a field."""
    if isinstance(field.type, Model):
        name: str = field.type.name
    else:
        name = _PYTHON_TYPES[field.type.scalar]
        if field.type.code is not None:
            name = f"codes.{field.type.code.name} | {name}"
    return f"list[{name}] | None" if field.item is not None else f"{name} | None"


def _type_arguments(kind: Simple | Model) -> list[str]:
    """Return the ``FieldSpec`` arguments that describe a type."""
    if isinstance(kind, Model):
        return [f"model={kind.name}"]
    arguments: list[str] = [f"scalar=Scalar.{kind.scalar}"]
    if kind.code is not None:
        arguments.append(f"code=codes.{kind.code.name}")
    if kind.open_code:
        arguments.append("open_code=True")
    if kind.pattern is not None:
        arguments.append(f"pattern={kind.pattern!r}")
    for name in ("minimum", "maximum", "max_length"):
        value: object = getattr(kind, name)
        if value is not None:
            arguments.append(f"{name}={value}")
    return arguments


def _spec(field: Field) -> str:
    """Return the ``FieldSpec`` call for a field."""
    arguments: list[str] = [f"wire={field.wire!r}", *_type_arguments(kind=field.type)]
    if field.kind != "ELEMENT":
        arguments.append(f"kind=Kind.{field.kind}")
    if field.item is not None:
        arguments.append(f"item={field.item!r}")
    arguments += [
        f"{name}=True"
        for name in ("items_required", "required", "nillable", "one_of", "single_element")
        if getattr(field, name)
    ]
    if field.privacy:
        arguments.append(f"privacy=Privacy.{field.privacy.upper()}")
    return f"FieldSpec({', '.join(arguments)})"


def _class(model: Model) -> str:
    """Render one model class."""
    base: str = "SifObject" if model.sif_name else "SifModel"
    lines: list[str] = [
        "@dataclass(slots=True, kw_only=True, repr=False)",
        f"class {model.name}({base}):",
        _summary(name=model.name, doc=model.doc),
    ]
    if model.fields:
        lines += ["", "    Attributes:"]
    lines += [
        _wrap(text=field.doc or f"SIF ``{field.wire}``.", indent=" " * 8, first=f"{field.name}: ")
        for field in model.fields
    ]
    lines.append('    """')
    if model.sif_name:
        lines += [
            f"    sif_name: ClassVar[str] = {model.sif_name!r}",
            f"    sif_collection: ClassVar[str] = {model.sif_collection!r}",
            f"    sif_privacy: ClassVar[Privacy] = Privacy.{model.privacy.upper() or 'UNRATED'}",
        ]
    lines += [
        f"    {field.name}: {_annotation(field=field)} = sif_field(spec={_spec(field=field)})"
        for field in model.fields
    ]
    return "\n".join(lines)


def _imports(models: list[Model], body: str) -> list[str]:
    """Return the import lines that a module needs."""
    module: str = models[0].module
    lines: list[str] = ["from __future__ import annotations"]
    if "dt." in body:
        lines.append("import datetime as dt")
    lines.append("from dataclasses import dataclass")
    if ": Decimal |" in body or "[Decimal]" in body:
        lines.append("from decimal import Decimal")
    if "ClassVar[" in body:
        lines.append("from typing import ClassVar")
    if re.search(pattern=r"\bcodes\.[A-Z]", string=body):
        lines.append("from pysifau import codes")
    names: list[str] = ["FieldSpec", "sif_field"]
    names += [name for name in ("Kind", "Privacy") if f"{name}." in body]
    lines.append(f"from pysifau._runtime.fields import {', '.join(names)}")
    bases: list[str] = [name for name in ("SifModel", "SifObject") if f"({name}):" in body]
    lines.append(f"from pysifau._runtime.model import {', '.join(bases)}")
    if "Scalar." in body:
        lines.append("from pysifau._runtime.scalars import Scalar")
    others: set[tuple[str, str]] = {
        (field.type.module, field.type.name)
        for model in models
        for field in model.fields
        if isinstance(field.type, Model) and field.type.module != module
    }
    for other in sorted({name for name, _ in others}):
        used: list[str] = sorted(name for owner, name in others if owner == other)
        lines.append(f"from pysifau.models.{other} import {', '.join(used)}")
    return lines


def model_module(models: list[Model], header: str) -> str:
    """Render a module of models.

    Args:
        models: Models of one module, each after the models it refers to.
        header: Comment for the top of the file.

    Returns:
        Python source.
    """
    body: str = "\n\n\n".join(_class(model=model) for model in models)
    doc: str = f'"""SIF AU types: {models[0].module.replace("_", " ")}."""'
    return "\n".join([header, doc, *_imports(models=models, body=body), "", "", body, ""])


def index_module(doc: str, package: str, exports: Iterable[tuple[str, str]], header: str) -> str:
    """Render a package's ``__init__`` module.

    Args:
        doc: Module docstring.
        package: Full package name.
        exports: Module and class name of everything to export.
        header: Comment for the top of the file.

    Returns:
        Python source.
    """
    ordered: list[tuple[str, str]] = sorted(exports)
    modules: list[str] = sorted({module for module, _ in ordered})
    lines: list[str] = [header, f'"""{doc}"""']
    for module in modules:
        names: str = ", ".join(name for owner, name in ordered if owner == module)
        lines.append(f"from {package}.{module} import {names}")
    exported: list[str] = sorted(name for _, name in ordered)
    return "\n".join([*lines, f"__all__: list[str] = {exported!r}", ""])


def code_module_name(code_set: CodeSet) -> str:
    """Return the module name of a code set."""
    return snake_case(name=code_set.name)
