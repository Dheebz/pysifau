# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``ScheduledActivityType`` code set."""

from pysifau._runtime.code import Code


class ScheduledActivityType(Code):
    """SIF ``ScheduledActivityType``.

    Source: SIF-AU (Scheduled Activity)
    """

    Duty = "Duty", "Yard duty (cyclical)"
    TeachingClass = "TeachingClass", "Classroom teaching (cyclical)"
    Study = "Study", "Supervised study for students with gaps in their timetables (cyclical)"
    RollClass = "RollClass", "Morning roll-call (cyclical)"
    RosteredTimeOff = "RosteredTimeOff", "Rostered Time Off (cyclical)"
    StaffMeeting = "StaffMeeting", "Staff Meeting (cyclical)"
    ExtraCurricular = "ExtraCurricular", "Music, sport, chess club etc (cyclical)"
    Excursion = "Excursion", "Excursion (one-off)"
    Incursion = "Incursion", "Excursion held on campus (one-off)"
    Exam = "Exam", "Exam (one-off)"
    Event = "Event", "Anything else (one-off)"
