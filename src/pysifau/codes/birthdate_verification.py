# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``BirthdateVerification`` code set."""

from pysifau._runtime.code import Code


class BirthdateVerification(Code):
    """SIF ``BirthdateVerification``."""

    C_1004 = "1004", "Birth certificate"
    C_1006 = "1006", "Hospital certificate"
    C_1008 = "1008", "Passport"
    C_1009 = "1009", "Physician's certificate"
    C_1010 = "1010", "Previously verified school records"
    C_1011 = "1011", "State-issued ID"
    C_1012 = "1012", "Driver's license"
    C_1013 = "1013", "Immigration document/visa"
    C_3423 = "3423", "Other official document"
    C_3424 = "3424", "Other non-official document"
    C_9999 = "9999", "Other"
    N = "N", "Birthdate NOT Verified"
    Y = "Y", "Documentation Sighted, type not recorded"
