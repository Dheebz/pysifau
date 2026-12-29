# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``NonSchoolEducation`` code set."""

from pysifau._runtime.code import Code


class NonSchoolEducation(Code):
    """SIF ``NonSchoolEducation``.

    Reference: ACARA Data Standards Manual - Parental non-school education
    https://www.acara.edu.au/reporting/data-standards-manual-student-background-characteristics
    """

    C_0 = "0", "Not stated/Unknown"
    C_5 = "5", "Certificate I to IV (including trade certificate)"
    C_6 = "6", "Advanced diploma/Diploma"
    C_7 = "7", "Bachelor degree or above"
    C_8 = "8", "No non-school qualification"
