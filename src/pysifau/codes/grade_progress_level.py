# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``GradeProgressLevel`` code set."""

from pysifau._runtime.code import Code


class GradeProgressLevel(Code):
    """SIF ``GradeProgressLevel``.

    Reporting of grade as Below Level/At Level/Above Level
    """

    BelowLevel = "BelowLevel", "Below Grade Level"
    AtLevel = "AtLevel", "At Grade Level"
    AboveLevel = "AboveLevel", "Above Grade Level"
