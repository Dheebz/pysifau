# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``PersonalisedPlan`` code set."""

from pysifau._runtime.code import Code


class PersonalisedPlan(Code):
    """SIF ``PersonalisedPlan``.

    Personalised Plan categories - initially provided from WA DET. This code set is in draft and
    changes are expected. Future changes may re-specify code values.
    """

    M = "M", "Medical"
    At = "At", "Attendance"
    Ac = "Ac", "Academic"
    B = "B", "Behavioural"
    S = "S", "Special Needs"
    L = "L", "Legal"
    O = "O", "Other"
    W = "W", "Welfare"
    R = "R", "Risk"
