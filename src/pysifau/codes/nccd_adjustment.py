# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``NCCDAdjustment`` code set."""

from pysifau._runtime.code import Code


class NCCDAdjustment(Code):
    """SIF ``NCCDAdjustment``.

    NCCD Level of adjustment. Source: https://www.nccd.edu.au/tools/nccd-quick-guide-0
    """

    QDTP = "QDTP", "Support provided within Quality Differentiated Teaching Practice"
    Supplementary = "Supplementary", "Supplementary"
    Substantial = "Substantial", "Substantial"
    Extensive = "Extensive", "Extensive"
    C_None = "None", "None"
