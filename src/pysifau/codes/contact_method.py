# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``ContactMethod`` code set."""

from pysifau._runtime.code import Code


class ContactMethod(Code):
    """SIF ``ContactMethod``.

    Preferred method of contact
    """

    Mailing = "Mailing", "Postal, using main mailing address on file"
    AltMailing = "AltMailing", "Postal, using alternate mailing address on file"
    Email = "Email", "Email"
    Phone = "Phone", "Phone"
    ParentPortal = "ParentPortal", "Contact via Parent Portal"
