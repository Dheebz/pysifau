# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``WellbeingAppealStatus`` code set."""

from pysifau._runtime.code import Code


class WellbeingAppealStatus(Code):
    """SIF ``WellbeingAppealStatus``.

    Initially provided from WA DET. This code set is in draft and changes are expected. Future
    changes may re-specify code values.
    """

    N = "N", "In Progress"
    C_N_S = "N/S", "Not Specified"
    RE = "RE", "Rejected"
    SU = "SU", "Successful"
