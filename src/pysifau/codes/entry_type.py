# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``EntryType`` code set."""

from pysifau._runtime.code import Code


class EntryType(Code):
    """SIF ``EntryType``."""

    C_1821 = "1821", "Transfer from a public school in the same district"
    C_1822 = (
        "1822",
        "Transfer from a public school in a different district in the same jurisdiction",
    )
    C_1823 = "1823", "Transfer from a public school in a different jurisdiction"
    C_1824 = (
        "1824",
        "Transfer from a private, non-religiously-affiliated school in the same district",
    )
    C_1825 = (
        "1825",
        "Transfer from a private, non-religiously-affiliated school in a different district",
    )
    C_1826 = (
        "1826",
        "Transfer from a private, non-religiously-affiliated school in a different jurisdiction",
    )
    C_1827 = "1827", "Transfer from a private, religiously-affiliated school in the same district"
    C_1828 = (
        "1828",
        "Transfer from a private, religiously-affiliated school in a different district in the same jurisdiction",
    )
    C_1829 = (
        "1829",
        "Transfer from a private, religiously-affiliated school in a different jurisdiction",
    )
    C_1830 = "1830", "Transfer from a school outside of the country"
    C_1831 = "1831", "Transfer from an institution"
    C_1833 = "1833", "Transfer from home schooling"
    C_0997 = "0997", "Transfer from a different campus of the same school"
    C_1835 = "1835", "Re-entry from the same school with no interruption of schooling"
    C_1836 = "1836", "Re-entry after a voluntary withdrawal"
    C_1837 = "1837", "Re-entry after an involuntary withdrawal"
    C_1838 = "1838", "Original entry into an Australian school"
    C_1839 = (
        "1839",
        "Original entry into an Australian school from a foreign country with no interruption in schooling",
    )
    C_1840 = (
        "1840",
        "Original entry into an Australian school from a foreign country with an interruption in schooling",
    )
    C_1841 = "1841", "Entry into Intensive English Centre"
    C_0998 = "0998", "Temporary enrolment"
    C_9999 = "9999", "Other"
