"""Typed data objects for the SIF Implementation Specification (Australia).

Example:
    >>> import pysifau
    >>> from pysifau.models import StudentPersonal
    >>> student = StudentPersonal(local_id="S1")
    >>> [str(issue) for issue in pysifau.validate(student, mode="update")]
    []
"""

from pysifau._runtime.code import Code
from pysifau._runtime.fields import Privacy
from pysifau._runtime.model import SifModel, SifObject
from pysifau._runtime.validate import Mode
from pysifau._runtime.version import SPEC_VERSION
from pysifau.api import (
    declared_version,
    from_json,
    from_json_collection,
    from_xml,
    from_xml_collection,
    iter_record_spans,
    iter_xml_collection,
    to_json,
    to_json_collection,
    to_xml,
    to_xml_collection,
    validate,
)
from pysifau.description import FieldInfo, describe
from pysifau.errors import DecodeError, EncodeError, SifError
from pysifau.issues import Issue, Rule
from pysifau.schema import to_schema

__all__: list[str] = [
    "SPEC_VERSION",
    "Code",
    "DecodeError",
    "EncodeError",
    "FieldInfo",
    "Issue",
    "Mode",
    "Privacy",
    "Rule",
    "SifError",
    "SifModel",
    "SifObject",
    "declared_version",
    "describe",
    "from_json",
    "from_json_collection",
    "from_xml",
    "from_xml_collection",
    "iter_record_spans",
    "iter_xml_collection",
    "to_json",
    "to_json_collection",
    "to_schema",
    "to_xml",
    "to_xml_collection",
    "validate",
]
