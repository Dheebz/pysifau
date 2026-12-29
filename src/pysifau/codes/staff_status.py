# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``StaffStatus`` code set."""

from pysifau._runtime.code import Code


class StaffStatus(Code):
    """SIF ``StaffStatus``.

    Set of possible values of Staff Status with employing organisation.
    """

    A = "A", "Active"
    I = "I", "Inactive"
    S = "S", "Suspended"
    O = "O", "On Leave"
    N = "N", "No Longer Employed"
    X = "X", "Other - Details Not Available"
