# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``TimeTableChangeType`` code set."""

from pysifau._runtime.code import Code


class TimeTableChangeType(Code):
    """SIF ``TimeTableChangeType``.

    Rationale for updating a timetable (e.g. via ScheduledActivity)
    """

    Mapping = (
        "Mapping",
        "Update defines a mapping between a timetable cyclical day and a calendar date",
    )
    TeacherAbsence = (
        "TeacherAbsence",
        "Teacher is absent, update may also specify replacement teacher(s)",
    )
    RoomRemoval = (
        "RoomRemoval",
        "Remove room from timetabled activity, update may also specify replacement room(s)",
    )
    StudentChange = "StudentChange", "Change the list of students included in the activity"
    Cancellation = "Cancellation", "Activity is cancelled, and not merely updated"
    Event = (
        "Event",
        "Cyclical activity is overridden with a one-off event, such as an excursion, incursion, exam, assembly, sport day or camp",
    )
