# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``FinancialAccountClassType`` code set."""

from pysifau._runtime.code import Code


class FinancialAccountClassType(Code):
    """SIF ``FinancialAccountClassType``."""

    Asset = "Asset", ""
    Liability = "Liability", ""
    Revenue = "Revenue", ""
    Expense = "Expense", ""
    Other = "Other", ""
