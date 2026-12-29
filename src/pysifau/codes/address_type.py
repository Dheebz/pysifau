# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``AddressType`` code set."""

from pysifau._runtime.code import Code


class AddressType(Code):
    """SIF ``AddressType``."""

    C_0123 = "0123", "Mailing address"
    C_0123A = "0123A", "Alternate Mailing address"
    C_0124 = "0124", "Shipping address"
    C_0124A = "0124A", "Alternate Shipping address"
    C_0125 = "0125", "Billing address"
    C_0765 = "0765", "Physical location address"
    C_0765A = "0765A", "Alternate Physical location address"
    C_9999 = "9999", "Other"
    C_9999A = "9999A", "Alternate Other address"
