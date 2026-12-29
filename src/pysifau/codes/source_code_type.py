# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``SourceCodeType`` code set."""

from pysifau._runtime.code import Code


class SourceCodeType(Code):
    """SIF ``SourceCodeType``."""

    C = "C", "Provided by the child (ie pupil)"
    O = "O", "Other"
    P = "P", "Provided by the parent"
    S = "S", "Ascribed by the current school"
    T = "T", "Ascribed by a previous school"
