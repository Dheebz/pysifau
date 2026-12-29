# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``LearningStandardItemRelationshipTypes`` code set."""

from pysifau._runtime.code import Code


class LearningStandardItemRelationshipTypes(Code):
    """SIF ``LearningStandardItemRelationshipTypes``."""

    Content = "Content", "A link to another state or school content standard."
    Other = (
        "Other",
        "Any other type of relationship between the current standard and the target standard item.",
    )
    PD = "PD", "Personal Development"
    State = (
        "State",
        "A link to a standard from another state. The purpose of this is to express relationships between state standards.",
    )
