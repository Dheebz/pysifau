# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``ImmunisationCertificateStatus`` code set."""

from pysifau._runtime.code import Code


class ImmunisationCertificateStatus(Code):
    """SIF ``ImmunisationCertificateStatus``."""

    C = "C", "Complete"
    I = "I", "Incomplete no reason given"
    IU = "IU", "Incomplete but Up to date"
    IN = "IN", "Incomplete and Not up to date"
    IM = "IM", "Incomplete - Medical Reason"
    IO = "IO", "Incomplete - Objection"
    N = "N", "Not Sighted or Not Provided"
