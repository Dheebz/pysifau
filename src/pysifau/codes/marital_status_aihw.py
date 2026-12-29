# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``MaritalStatusAIHW`` code set."""

from pysifau._runtime.code import Code


class MaritalStatusAIHW(Code):
    """SIF ``MaritalStatusAIHW``.

    MaritalStatus - AIHW http://meteor.aihw.gov.au/content/index.phtml/itemId/291045 From Meteor
    - Australian Institute of Health and Welfare Source Reference: 1286.0 - Family, Household
    and Income Unit Variables, 2014
    https://www.abs.gov.au/ausstats/abs@.nsf/Lookup/by%20Subject/1286.0~2014~Main%20Features~Classification%20and%20Coding~46
    """

    C_1 = "1", "Never Married"
    C_2 = "2", "Widowed"
    C_3 = "3", "Divorced"
    C_4 = "4", "Separated"
    C_5 = "5", "Married (registered and de facto)"
    C_6 = "6", "Not stated/inadequately described"
