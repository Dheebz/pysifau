# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``EmploymentType`` code set."""

from pysifau._runtime.code import Code


class EmploymentType(Code):
    """SIF ``EmploymentType``.

    Reference: ACARA Data Standards Manual - Parental occupation group
    https://www.acara.edu.au/reporting/data-standards-manual-student-background-characteristics
    """

    C_1 = (
        "1",
        "Senior management in large business organisation, government administration and defence and qualified professionals",
    )
    C_2 = "2", "Other business managers, arts/media/sportspersons and associate professionals"
    C_3 = "3", "Tradesmen/women, clerks and skilled office, sales and service staff"
    C_4 = "4", "Machine operators, hospitality staff, assistants, labourers and related workers"
    C_8 = (
        "8",
        "Out of employed work for 12 months or more (If less use previous occupational group)",
    )
    C_9 = "9", "Unknown"
