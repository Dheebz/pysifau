# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``CalendarEvent`` code set."""

from pysifau._runtime.code import Code


class CalendarEvent(Code):
    """SIF ``CalendarEvent``.

    A code indicating the type of school day
    """

    C_0845 = "0845", "Teacher only day"
    C_0846 = "0846", "Holiday"
    C_0848 = "0848", "Student late arrival/early dismissal"
    C_0849 = "0849", "Emergency day"
    C_3421 = "3421", "Strike"
    C_9999 = "9999", "Other"
    INST = "INST", "Instructional School Day"
    MKUP = (
        "MKUP",
        "Instructional day that is scheduled solely to make up for emergency days or early dismissal days.",
    )
    WEAT = "WEAT", "Weather Event"
    POUT = "POUT", "Power Outage"
    FDAM = "FDAM", "Facility Damage"
    RELI = "RELI", "Religious Observance"
    INAW = "INAW", "Industrial Award"
