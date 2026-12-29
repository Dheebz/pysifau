# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``ProgramStatusCode`` code set."""

from pysifau._runtime.code import Code


class ProgramStatusCode(Code):
    """SIF ``ProgramStatusCode``."""

    S001 = "S001", "Referred"
    S002 = "S002", "Eligible"
    S003 = "S003", "Not Eligible"
    S004 = "S004", "Active"
    S005 = "S005", "Exited"
    S006 = "S006", "Withdrew/refused"
    C_9999 = "9999", "Other"
