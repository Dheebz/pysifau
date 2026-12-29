# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``IndigenousStatus`` code set."""

from pysifau._runtime.code import Code


class IndigenousStatus(Code):
    """SIF ``IndigenousStatus``.

    Reference: ACARA Data Standards Manual - Indigenous status
    https://www.acara.edu.au/reporting/data-standards-manual-student-background-characteristics
    """

    C_1 = "1", "Aboriginal but not Torres Strait Islander origin"
    C_2 = "2", "Torres Strait Islander but not Aboriginal origin"
    C_3 = "3", "Both Aboriginal and Torres Strait Islander origin"
    C_4 = "4", "Neither Aboriginal nor Torres Strait Islander origin"
    C_9 = "9", "Not stated/unknown"
