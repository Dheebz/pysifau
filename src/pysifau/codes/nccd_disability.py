# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``NCCDDisability`` code set."""

from pysifau._runtime.code import Code


class NCCDDisability(Code):
    """SIF ``NCCDDisability``.

    NCCD Category of disability. Source: https://www.nccd.edu.au/tools/nccd-quick-guide-0
    """

    Physical = "Physical", "Physical"
    Cognitive = "Cognitive", "Cognitive"
    Sensory = "Sensory", "Sensory"
    C_Social_Emotional = "Social-Emotional", "Social-Emotional"
    C_None = "None", "None"
