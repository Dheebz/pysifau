# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``AGCollection`` code set."""

from pysifau._runtime.code import Code


class AGCollection(Code):
    """SIF ``AGCollection``.

    Which AG Collection do these Rounds refer to?
    """

    SES = "SES", "Address Collection"
    FQ = "FQ", "Financial Questionnaire"
    COI = "COI", "Non-Government Schools Census"
    STATS = "STATS", "Student Attendance (STATS)"
