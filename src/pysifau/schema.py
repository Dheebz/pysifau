"""The schema of an object as plain data, for use outside Python."""

from __future__ import annotations

import datetime as dt
import inspect
from decimal import Decimal

from pysifau._runtime.code import Code
from pysifau._runtime.fields import Privacy
from pysifau._runtime.model import SifModel, SifObject
from pysifau._runtime.version import SPEC_VERSION
from pysifau.description import FieldInfo, describe

_TYPE_NAMES: dict[type, str] = {
    str: "string",
    int: "integer",
    bool: "boolean",
    Decimal: "decimal",
    dt.date: "date",
    dt.time: "time",
    dt.datetime: "datetime",
    bytes: "binary",
}


def to_schema(model: type[SifObject]) -> dict[str, object]:
    """Describe an object, and everything inside it, as plain data.

    It holds only dictionaries, lists, text, numbers and booleans, so it can be written
    as JSON.

    Args:
        model: The class of the object, such as ``StudentPersonal``.

    Returns:
        The ``name``, ``collection``, ``spec_version``, ``privacy``, ``description`` and
        ``fields`` of the object. Each field has what :class:`FieldInfo` has, with these
        differences: ``type`` is a name, and is ``object`` for a field that holds
        another model; ``codes`` lists every ``code`` with its ``label``; ``path`` says
        where the field is in the document; and ``fields`` has the fields inside it.
    """
    return {
        "name": model.sif_name,
        "collection": model.sif_collection,
        "spec_version": SPEC_VERSION,
        "privacy": _rating(privacy=model.sif_privacy),
        "description": _description(model=model),
        "fields": _fields(model=model, path=model.sif_name),
    }


def _path(parent: str, field: FieldInfo) -> str:
    """Return the place of a field in the document. Text is in the element itself."""
    if not field.sif_name:
        return parent
    return f"{parent}/{'@' if field.is_attribute else ''}{field.sif_name}"


def _inner_path(path: str, field: FieldInfo) -> str:
    """Return the place that the fields inside a field start from."""
    return path if field.item_name is None else f"{path}/{field.item_name}"


def _rating(privacy: Privacy) -> str:
    return "unrated" if privacy is Privacy.UNRATED else privacy.value.lower()


def _description(model: type[SifModel]) -> str:
    """Return what the generated docstring says about an object.

    That is what is between its first paragraph, the name, and its last, the fields.
    """
    # Without docstrings (-OO) there is one paragraph, whatever it says.
    doc: str = model.__doc__ or ""  # pragma: no mutate
    paragraphs: list[str] = inspect.cleandoc(doc=doc).split("\n\n")
    return " ".join(" ".join(paragraphs[1:-1]).split())


def _codes(field: FieldInfo) -> list[dict[str, str]] | None:
    codes: type[Code] | None = field.codes
    if codes is None:
        return None
    return [{"code": code.value, "label": code.label} for code in codes]


def _fields(model: type[SifModel], path: str) -> list[dict[str, object]]:
    """Describe the fields of a model as plain data."""
    result: list[dict[str, object]] = []
    for field in describe(model=model):
        here: str = _path(parent=path, field=field)
        inner: list[dict[str, object]] = []
        if issubclass(field.type, SifModel):
            inner = _fields(model=field.type, path=_inner_path(path=here, field=field))
        result.append(
            {
                "name": field.name,
                "sif_name": field.sif_name,
                "path": here,
                "type": _TYPE_NAMES.get(field.type, "object"),
                "is_list": field.is_list,
                "item_name": field.item_name,
                "is_attribute": field.is_attribute,
                "required": field.required,
                "nillable": field.nillable,
                "one_of": field.one_of,
                "items_required": field.items_required,
                "codes": _codes(field=field),
                "open_codes": field.open_codes,
                "pattern": field.pattern,
                "max_length": field.max_length,
                "minimum": field.minimum,
                "maximum": field.maximum,
                "privacy": _rating(privacy=field.privacy),
                "description": field.description,
                "fields": inner,
            }
        )
    return result
