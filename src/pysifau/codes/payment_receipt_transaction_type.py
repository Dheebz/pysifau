# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``PaymentReceiptTransactionType`` code set."""

from pysifau._runtime.code import Code


class PaymentReceiptTransactionType(Code):
    """SIF ``PaymentReceiptTransactionType``."""

    C_GL_receipt = "GL receipt", ""
    C_GL_payment = "GL payment", ""
    C_Creditor_receipt = "Creditor receipt", ""
    C_Creditor_payment = "Creditor payment", ""
    C_Debtor_receipt = "Debtor receipt", ""
    C_Debtor_payment = "Debtor payment", ""
    C_Creditor_Reverse_Payment = "Creditor Reverse Payment", ""
    C_Creditor_Reverse_Receipt = "Creditor Reverse Receipt", ""
    C_GL_Reverse_Payment = "GL Reverse Payment", ""
    C_GL_Reverse_Receipt = "GL Reverse Receipt", ""
    C_Debtor_Reverse_Payment = "Debtor Reverse Payment", ""
    C_Debtor_Reverse_Receipt = "Debtor Reverse Receipt", ""
    C_Employee_Payroll = "Employee Payroll", ""
