# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``AddressRole`` code set."""

from pysifau._runtime.code import Code


class AddressRole(Code):
    """SIF ``AddressRole``."""

    C_012A = "012A", "Term Address"
    C_012B = "012B", "Home Address"
    C_012C = "012C", "Home Stay Address"
    C_013A = "013A", "Overseas Address"
    C_1073 = "1073", "Other home address"
    C_1074 = "1074", "Employer's address"
    C_1075 = "1075", "Employment address"
    C_2382 = "2382", "Other organisation address"
    C_9999 = "9999", "Other Address"
