"""XML namespaces and helpers for qualified names."""

from __future__ import annotations

SIF_NAMESPACES: str = "http://www.sifassociation.org/datamodel/au/"
"""What the namespace of every version starts with."""

SIF_NAMESPACE: str = f"{SIF_NAMESPACES}3.6"
XSI_NAMESPACE: str = "http://www.w3.org/2001/XMLSchema-instance"

XSI_NIL: str = f"{{{XSI_NAMESPACE}}}nil"
SCHEMA_HINTS: frozenset[str] = frozenset(
    {f"{{{XSI_NAMESPACE}}}schemaLocation", f"{{{XSI_NAMESPACE}}}noNamespaceSchemaLocation"}
)
"""Attributes that only help validators find a schema. They carry no data."""


def split_name(name: str) -> tuple[str, str]:
    """Split an ElementTree name.

    Args:
        name: A name such as ``{namespace}Local`` or ``Local``.

    Returns:
        The namespace, which may be empty, and the local name.
    """
    namespace, _, local = name.rpartition("}")
    return namespace.removeprefix("{"), local


def display_name(name: str) -> str:
    """Return a name for use in error paths.

    Args:
        name: An ElementTree name.

    Returns:
        The local name for SIF elements, otherwise the full name.
    """
    namespace, local = split_name(name=name)
    return local if namespace == SIF_NAMESPACE else name
