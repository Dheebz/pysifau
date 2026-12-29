"""Conversion of single field values, shared by both codecs."""

from __future__ import annotations

from pysifau._runtime.fields import FieldSpec
from pysifau._runtime.scalars import Scalar, ScalarValue
from pysifau.errors import DecodeError, EncodeError


def scalar_of(spec: FieldSpec) -> Scalar:
    """Return the scalar type of a field that is known to hold one.

    Args:
        spec: The field.

    Returns:
        Its scalar type.

    Raises:
        TypeError: If the field is not a scalar, which means a model is broken.
    """
    if spec.scalar is None:
        raise TypeError(f"{spec.name} is not a scalar field")
    return spec.scalar


def decode_text(spec: FieldSpec, text: str, path: str) -> ScalarValue:
    """Convert wire text to a field value.

    Args:
        spec: The field being read.
        text: The text from the document.
        path: Location, for errors.

    Returns:
        The value. Codes become members of their code set. Unknown codes stay
        plain strings so that validation can report them.

    Raises:
        DecodeError: If the text is not valid for the field's type.
    """
    scalar: Scalar = scalar_of(spec=spec)
    value: ScalarValue | None = scalar.parse(text=text)
    if value is None:
        raise DecodeError(path, f"not a valid {scalar.name}")
    if spec.code is not None and isinstance(value, str):
        return spec.code.lookup(value=value) or value
    return value


def encode_text(spec: FieldSpec, value: object, path: str) -> str:
    """Convert a field value to wire text.

    Args:
        spec: The field being written.
        value: The value to write.
        path: Location, for errors.

    Returns:
        The text.

    Raises:
        EncodeError: If the value cannot be written as the field's type.
    """
    scalar: Scalar = scalar_of(spec=spec)
    text: str | None = scalar.format(value=value)
    if text is None:
        raise EncodeError(path, f"cannot be written as {scalar.name}")
    return str(object=text)
