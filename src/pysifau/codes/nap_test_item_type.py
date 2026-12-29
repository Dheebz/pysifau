# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``NAPTestItemType`` code set."""

from pysifau._runtime.code import Code


class NAPTestItemType(Code):
    """SIF ``NAPTestItemType``."""

    ET = "ET", "Extended text"
    COMP = "COMP", "Composite"
    HS = "HS", "Hot spot"
    TS = "TS", "Hot text"
    IA = "IA", "Interactive associate"
    IC = "IC", "Inline choice"
    IGA = "IGA", "Interactive graphic associate"
    IGGM = "IGGM", "Interactive graphic gap match"
    IGM = "IGM", "Interactive gap match"
    IGO = "IGO", "Interactive graphic order"
    IM = "IM", "Interactive match"
    IO = "IO", "Interactive order NOTE: Will not be used in NAPLAN 2019"
    MC = "MC", "Multiple choice"
    MCS = "MCS", "Multiple choices"
    PO = "PO", "Position object"
    SL = "SL", "Slider"
    SP = "SP", "Select point"
    TE = "TE", "Text entry"
    Unknown = "Unknown", "Unknown"
