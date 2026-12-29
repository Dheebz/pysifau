# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``FFPOSStatusCode`` code set."""

from pysifau._runtime.code import Code


class FFPOSStatusCode(Code):
    """SIF ``FFPOSStatusCode``.

    Acceptable Values for Enrolled Full-fee Paying Overseas Student (FFPOS) Status. Source Data:
    NSSC Data Collection Manual 2012
    """

    C_1 = "1", "FFPOS"
    C_2 = "2", "Non-FFPOS"
    C_9 = "9", "Not stated/Unknown"
