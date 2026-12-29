# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``NAPJurisdiction`` code set."""

from pysifau._runtime.code import Code


class NAPJurisdiction(Code):
    """SIF ``NAPJurisdiction``.

    The code that identifies the State and Territory level of Australian Government which
    exercises control over a particular institutional unit. This code set references AS4590 -
    Interchange of client information, 2017 - Australian Government Jurisdiction Code This
    Australian Standard can be purchased here:
    https://www.standards.org.au/standards-catalogue/sa-snz/communication/it-004/as--4590-dot-1-colon-2017
    Source Standard ABS 1218.0
    """

    C_1 = "1", "New South Wales"
    C_2 = "2", "Victoria"
    C_3 = "3", "Queensland"
    C_4 = "4", "South Australia"
    C_5 = "5", "Western Australia"
    C_6 = "6", "Tasmania"
    C_7 = "7", "Northern Territory"
    C_8 = "8", "Australian Capital Territory"
    C_9 = "9", "Other Territories"
