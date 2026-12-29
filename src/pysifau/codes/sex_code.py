# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``SexCode`` code set."""

from pysifau._runtime.code import Code


class SexCode(Code):
    """SIF ``SexCode``.

    Reference:ACARA Data Standards Manual - Technical Specs - Sex
    https://www.acara.edu.au/reporting/data-standards-manual-student-background-characteristics
    Vic DET -
    https://www.vic.gov.au/victorian-family-violence-data-collection-framework/data-collection-standards-lesbian-gay-bisexual
    """

    C_1 = "1", "Male"
    C_2 = "2", "Female"
    C_3 = "3", "Intersex or indeterminate"
    C_4 = "4", "Self-described"
    C_9 = "9", "Not Stated/Inadequately Described"
