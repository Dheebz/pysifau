# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``WellbeingEventLocation`` code set."""

from pysifau._runtime.code import Code


class WellbeingEventLocation(Code):
    """SIF ``WellbeingEventLocation``.

    Initially provided from WA DET. This code set is in draft and changes are expected. Future
    changes may re-specify code values.
    """

    Off = "Off", "Off-site"
    On = "On", "On school site - not further defined"
    Ex = "Ex", "School Excursion"
    In = "In", "School Incursion"
    Ov = "Ov", "Oval"
    P = "P", "Playground"
    L = "L", "Library"
    C = "C", "Classroom"
    O = "O", "Other"
