# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``NameUsageType`` code set."""

from pysifau._runtime.code import Code


class NameUsageType(Code):
    """SIF ``NameUsageType``.

    This code set references AS4590 - Interchange of client information, 2017 - Name Usage Type
    Code This Australian Standard can be purchased here:
    https://www.standards.org.au/standards-catalogue/sa-snz/communication/it-004/as--4590-dot-1-colon-2017
    """

    AKA = "AKA", "Also known as or alias"
    BTH = "BTH", "Name at Birth"
    LGL = (
        "LGL",
        "Legal Name of the client as defined by the organisation which collects it (legal not defined in this standard)",
    )
    MDN = "MDN", "Maiden Name"
    NEW = "NEW", "New born identification name"
    OTH = "OTH", "Non specific name usage type"
    PRF = "PRF", "Preferred name"
    PRV = "PRV", "Previous name"
    STG = "STG", "Stage name"
    TRB = "TRB", "Tribal Name"
    PBN = "PBN", "Professional or buisness name"
