"""Record of everything public, so that no name or type changes unnoticed.

Run ``python -m tools.lock`` to accept a change, and review the difference. A line that
goes away or changes breaks code that uses it, and needs a new major version.
"""

from __future__ import annotations

import inspect
from pathlib import Path

import pysifau
from pysifau import Code, FieldInfo, SifModel, SifObject, codes, models
from tools.generate.config import ROOT

LOCK_FILE: Path = ROOT / "api.lock"


def describe_api() -> str:
    """List every public function, model, field and code.

    Returns:
        One line for each.
    """
    lines: list[str] = [f"SIF AU {pysifau.SPEC_VERSION}"]
    for name in pysifau.__all__:
        value: object = getattr(pysifau, name)
        if inspect.isfunction(object=value):
            lines.append(f"pysifau.{name}{inspect.signature(obj=value)}")
        else:
            lines.append(f"pysifau.{name}")
    lines += [f"pysifau.FieldInfo.{name}" for name in FieldInfo.__annotations__]
    for name in models.__all__:
        model: type[SifModel] = getattr(models, name)
        is_object: bool = issubclass(model, SifObject) and model is not SifObject
        lines.append(f"pysifau.models.{name}{' (object)' if is_object else ''}")
        lines += [_field(owner=name, field=field) for field in pysifau.describe(model=model)]
    for name in codes.__all__:
        code_set: type[Code] = getattr(codes, name)
        lines += [f"pysifau.codes.{name}.{member.name} = {member.value!r}" for member in code_set]
    return "\n".join(lines) + "\n"


def _field(owner: str, field: FieldInfo) -> str:
    """Describe one field."""
    kind: str = field.type.__name__ if field.codes is None else f"codes.{field.codes.__name__}"
    marks: list[str] = [name for name in ("required", "nillable", "one_of") if getattr(field, name)]
    text: str = f"list[{kind}]" if field.is_list else kind
    return " ".join([f"pysifau.models.{owner}.{field.name}: {text} <{field.sif_name}>", *marks])


def main() -> None:
    """Write the record."""
    LOCK_FILE.write_bytes(data=describe_api().encode())


if __name__ == "__main__":
    main()
