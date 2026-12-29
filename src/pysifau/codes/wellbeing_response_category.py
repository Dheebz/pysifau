# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``WellbeingResponseCategory`` code set."""

from pysifau._runtime.code import Code


class WellbeingResponseCategory(Code):
    """SIF ``WellbeingResponseCategory``.

    Initially provided from WA DET. This code set is in draft and changes are expected. Future
    changes may re-specify code values.
    """

    S = "S", "Suspension"
    D = "D", "Detention"
    A = "A", "Award"
    P = "P", "PlanRequired"
    M = "M", "MultipleResponse"
    O = "O", "Other"
