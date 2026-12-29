# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``NAPParticipationCode`` code set."""

from pysifau._runtime.code import Code


class NAPParticipationCode(Code):
    """SIF ``NAPParticipationCode``.

    This codeset has been introduced to enumerate the status of a student participating in a
    NAPLAN event. Derived from valid values in the AD Assessment Delivery Platform.
    """

    P = "P", "Present"
    A = "A", "Absent"
    C = "C", "Cancelled"
    E = "E", "Exempt"
    W = "W", "Withdrawn"
    S = "S", "Sanctioned Abandonment"
    R = "R", "Refused"
    X = "X", "No Longer Enrolled"
    F = "F", "Alternate Format"
