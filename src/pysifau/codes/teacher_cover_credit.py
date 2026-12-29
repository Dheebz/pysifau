# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``TeacherCoverCredit`` code set."""

from pysifau._runtime.code import Code


class TeacherCoverCredit(Code):
    """SIF ``TeacherCoverCredit``.

    Source: SIF-AU (Scheduled Activity)
    """

    C_In_Lieu = "In-Lieu", "The cover is taken as replacement for a cancelled class"
    Extra = "Extra", "The cover counts towards the teacher's extras quota"
    Underload = (
        "Underload",
        "The cover is not counted as an extra because the teacher is underloaded on the cyclical timetable",
    )
    Casual = "Casual", "The event is supervised by a casual teacher"
