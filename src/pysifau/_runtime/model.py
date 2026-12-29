"""Base classes for generated models."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import ClassVar

from pysifau._runtime.fields import Privacy


@dataclass(slots=True, kw_only=True, repr=False)
class SifModel:
    """Base class for every SIF type.

    Attributes:
        nil_fields: Names of fields that are explicitly empty in the document.
            Such fields read as None, as absent fields do. The exception is an
            empty element with attributes, which reads as a model that has only
            those attributes. Giving a field content overrides its entry here.
    """

    nil_fields: set[str] = field(default_factory=set)

    def __repr__(self) -> str:
        """Return the class name and RefId only, so logs cannot leak data."""
        ref_id: object = getattr(self, "ref_id", None)
        return f"{type(self).__name__}({'' if ref_id is None else f'ref_id={ref_id!r}'})"


@dataclass(slots=True, kw_only=True, repr=False)
class SifObject(SifModel):
    """Base class for top-level SIF data objects.

    Attributes:
        sif_name: Element name of one object.
        sif_collection: Element name of a list of these objects.
        sif_privacy: Published privacy rating of the object as a whole.
    """

    sif_name: ClassVar[str]
    sif_collection: ClassVar[str]
    sif_privacy: ClassVar[Privacy]
