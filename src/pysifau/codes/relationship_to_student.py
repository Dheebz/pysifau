# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``RelationshipToStudent`` code set."""

from pysifau._runtime.code import Code


class RelationshipToStudent(Code):
    """SIF ``RelationshipToStudent``."""

    C_01 = "01", "Parent"
    C_02 = "02", "Step-Parent"
    C_03 = "03", "Adoptive Parent (DEPRECATED: 01 Parent is preferred)"
    C_04 = "04", "Foster Parent"
    C_05 = "05", "Host Family"
    C_06 = "06", "Relative"
    C_07 = "07", "Friend"
    C_08 = "08", "Self"
    C_09 = "09", "Other"
    C_10 = "10", "Sibling"
    C_11 = "11", "Grandparent"
    C_12 = "12", "Aunt/Uncle"
    C_13 = "13", "Nephew/Niece"
    C_14 = "14", "Step-Sibling"
    C_00 = "00", "Spouse/Partner (expected to be rare)"
    C_32 = "32", "Duty Manager"
    C_31 = "31", "Supervisor"
    C_30 = "30", "Case Worker"
    C_20 = "20", "Guardian"
    C_40 = "40", "Medical Contact"
    C_99 = "99", "Not provided"
