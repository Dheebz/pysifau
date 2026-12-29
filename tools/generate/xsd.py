"""Small helpers for reading XSD nodes strictly."""

from __future__ import annotations

import xml.etree.ElementTree as ET
from collections.abc import Iterator

from tools.generate.errors import GenerationError
from tools.generate.source import XS


def tag(node: ET.Element) -> str:
    """Return a node's name without the XSD namespace."""
    return node.tag.removeprefix(XS)


def parts(node: ET.Element, children: set[str], attributes: set[str]) -> list[ET.Element]:
    """Return the children of a node, refusing anything unexpected.

    Args:
        node: The XSD node.
        children: Allowed child names. Annotations are always allowed.
        attributes: Allowed attribute names.

    Returns:
        The children, without annotations.

    Raises:
        GenerationError: If the node has any other child or attribute.
    """
    found: list[ET.Element] = [child for child in node if tag(node=child) != "annotation"]
    unknown: set[str] = {tag(node=child) for child in found} - children | set(
        node.attrib
    ) - attributes
    if unknown:
        raise GenerationError(f"{tag(node=node)} has unsupported parts: {sorted(unknown)}")
    return found


def only(nodes: list[ET.Element], what: str) -> ET.Element:
    """Return the single node of a list.

    Args:
        nodes: The nodes.
        what: Description, for errors.

    Returns:
        The node.

    Raises:
        GenerationError: If there is not exactly one.
    """
    if len(nodes) != 1:
        raise GenerationError(f"{what} must have exactly one child, found {len(nodes)}")
    return nodes[0]


def _annotated(node: ET.Element) -> Iterator[ET.Element]:
    """List the nodes whose annotations describe a node, nearest first.

    Most fields are annotated directly. A few with inline types are annotated on
    the type, or on the restriction inside it.
    """
    yield node
    for kind in ("simpleType", "complexType"):
        for inline in node.findall(path=f"{XS}{kind}"):
            yield inline
            yield from inline.findall(path=f"{XS}restriction")


def _first(values: Iterator[str]) -> str:
    """Return the first text that is not empty."""
    return next((value for value in values if value), "")


def _own_documentation(node: ET.Element) -> str:
    """Return the description attached directly to a node."""
    docs: list[ET.Element] = node.findall(path=f"{XS}annotation/{XS}documentation")
    return " ".join(" ".join(" ".join(doc.itertext()) for doc in docs).split())


def _own_privacy(node: ET.Element) -> str:
    """Return the privacy rating attached directly to a node."""
    return _first(
        values=(
            (child.text or "").strip()
            for info in node.findall(path=f"{XS}annotation/{XS}appinfo")
            for child in info
            if child.tag.endswith("}privacyRating")
        )
    )


def documentation(node: ET.Element) -> str:
    """Return the published description of a node as one line of plain text."""
    return _first(values=(_own_documentation(node=item) for item in _annotated(node=node)))


def privacy(node: ET.Element) -> str:
    """Return the published privacy rating of a node, or an empty string."""
    return _first(values=(_own_privacy(node=item) for item in _annotated(node=node)))
