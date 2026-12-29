"""Finance objects against the official schemas and examples."""

from __future__ import annotations

from typing import ClassVar

from pysifau import SifObject
from pysifau.models import (
    ChargedLocationInfo,
    Debtor,
    FinancialAccount,
    Invoice,
    Journal,
    PaymentReceipt,
    PurchaseOrder,
    VendorInfo,
)
from tests.conformance.suite import ConformanceSuite


class Test_ChargedLocationInfo(ConformanceSuite):
    """The ``ChargedLocationInfo`` object."""

    model: ClassVar[type[SifObject]] = ChargedLocationInfo


class Test_Debtor(ConformanceSuite):
    """The ``Debtor`` object."""

    model: ClassVar[type[SifObject]] = Debtor


class Test_FinancialAccount(ConformanceSuite):
    """The ``FinancialAccount`` object."""

    model: ClassVar[type[SifObject]] = FinancialAccount


class Test_Invoice(ConformanceSuite):
    """The ``Invoice`` object."""

    model: ClassVar[type[SifObject]] = Invoice


class Test_Journal(ConformanceSuite):
    """The ``Journal`` object."""

    model: ClassVar[type[SifObject]] = Journal


class Test_PaymentReceipt(ConformanceSuite):
    """The ``PaymentReceipt`` object."""

    model: ClassVar[type[SifObject]] = PaymentReceipt


class Test_PurchaseOrder(ConformanceSuite):
    """The ``PurchaseOrder`` object."""

    model: ClassVar[type[SifObject]] = PurchaseOrder


class Test_VendorInfo(ConformanceSuite):
    """The ``VendorInfo`` object."""

    model: ClassVar[type[SifObject]] = VendorInfo
