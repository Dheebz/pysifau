"""Rules that turn schema names into Python names."""

from __future__ import annotations

import keyword
import re

from tools.generate.errors import GenerationError

_RESERVED_FIELDS: frozenset[str] = frozenset(
    {"codes", "dt", "nil_fields", "sif_collection", "sif_name", "sif_privacy"}
)
_RESERVED_MEMBERS: frozenset[str] = frozenset({"label", "lookup", "mro"}) | frozenset(dir(str))
_WORD_BREAK: re.Pattern[str] = re.compile(
    pattern=r"(?<=[a-z0-9])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])"
)


def snake_case(name: str) -> str:
    """Convert a schema name to snake_case.

    Args:
        name: A name such as ``ESLDateAssessed``.

    Returns:
        The converted name, such as ``esl_date_assessed``.
    """
    return _WORD_BREAK.sub(repl="_", string=name).lower()


def field_name(wire: str) -> str:
    """Name the Python field for an element or attribute.

    Args:
        wire: The schema name.

    Returns:
        A valid field name. Keywords get a trailing underscore.

    Raises:
        GenerationError: If the name would hide something the models need.
    """
    name: str = snake_case(name=wire)
    if name in _RESERVED_FIELDS:
        raise GenerationError(f"field name {name!r} is reserved")
    return f"{name}_" if keyword.iskeyword(name) else name


def class_name(type_name: str) -> str:
    """Name the Python class for a schema type.

    Args:
        type_name: A name such as ``PersonInfoType``.

    Returns:
        The name without its ``Type`` suffix, and with ``SIF_`` as ``Sif``.
    """
    return type_name.removesuffix("Type").replace("SIF_", "Sif")


def code_class_name(type_name: str) -> str:
    """Name the Python class for a code set.

    Args:
        type_name: A name such as ``AUCodeSetsSexCodeType``.

    Returns:
        The name without its ``AUCodeSets`` prefix and ``Type`` suffix. The
        prefix stays if the rest starts with a digit, as Python names cannot.
    """
    short: str = type_name.removeprefix("AUCodeSets")
    return class_name(type_name=type_name if short[0].isdigit() else short)


def member_name(code: str) -> str:
    """Name the enum member for a code.

    Args:
        code: The code as it appears on the wire.

    Returns:
        The code itself if it is usable as a name, otherwise the code with
        unusable characters replaced and a ``C_`` prefix.
    """
    usable: bool = re.fullmatch(pattern=r"[A-Za-z][A-Za-z0-9_]*", string=code) is not None
    if usable and not keyword.iskeyword(code) and code not in _RESERVED_MEMBERS:
        return code
    return "C_" + re.sub(pattern=r"[^A-Za-z0-9]", repl="_", string=code)


def module_name(file_stem: str) -> str:
    """Name the Python module for a schema file.

    Args:
        file_stem: A name such as ``StudentPersonal`` or ``CommonTypes``.

    Returns:
        The module name.
    """
    return "common" if file_stem == "CommonTypes" else snake_case(name=file_stem)
