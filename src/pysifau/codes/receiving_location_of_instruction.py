# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``ReceivingLocationOfInstruction`` code set."""

from pysifau._runtime.code import Code


class ReceivingLocationOfInstruction(Code):
    """SIF ``ReceivingLocationOfInstruction``.

    Source: US 2.6 0171 Receiving Location Of Instruction/Service
    """

    C_0340 = "0340", "In school"
    C_0341 = "0341", "Other K-12 educational institution"
    C_0342 = "0342", "Postsecondary facility"
    C_0752 = "0752", "Community facility"
    C_0754 = "0754", "Hospital"
    C_0997 = "0997", "Business"
    C_2192 = "2192", "Home"
    C_3018 = "3018", "Library/media centre"
    C_3506 = "3506", "Mobile"
    C_9999 = "9999", "Other"
