# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``ElectronicIdType`` code set."""

from pysifau._runtime.code import Code


class ElectronicIdType(Code):
    """SIF ``ElectronicIdType``."""

    C_01 = "01", "Barcode"
    C_02 = "02", "Magstripe"
    C_03 = "03", "PIN"
    C_04 = "04", "RFID"
