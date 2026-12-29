# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``SchoolEducationLevelType`` code set."""

from pysifau._runtime.code import Code


class SchoolEducationLevelType(Code):
    """SIF ``SchoolEducationLevelType``.

    Reference: ACARA Data Standards Manual - Parental school education
    https://www.acara.edu.au/reporting/data-standards-manual-student-background-characteristics
    """

    C_0 = "0", "Not stated/Unknown"
    C_1 = "1", "Year 9 or equivalent or below"
    C_2 = "2", "Year 10 or equivalent"
    C_3 = "3", "Year 11 or equivalent"
    C_4 = "4", "Year 12 or equivalent"
