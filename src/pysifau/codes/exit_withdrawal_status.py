# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``ExitWithdrawalStatus`` code set."""

from pysifau._runtime.code import Code


class ExitWithdrawalStatus(Code):
    """SIF ``ExitWithdrawalStatus``."""

    C_1905 = "1905", "Permanent exit/withdrawal"
    C_1906 = "1906", "Temporary exit/withdrawal"
    C_9999 = "9999", "Unknown"
