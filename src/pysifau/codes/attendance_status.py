# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``AttendanceStatus`` code set."""

from pysifau._runtime.code import Code


class AttendanceStatus(Code):
    """SIF ``AttendanceStatus``."""

    C_01 = "01", "Excused"
    C_02 = "02", "Unexcused"
    C_99 = "99", "Unknown"
    NA = "NA", "Not Applicable"
