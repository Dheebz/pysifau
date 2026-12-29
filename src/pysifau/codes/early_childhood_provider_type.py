# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``EarlyChildhoodProviderType`` code set."""

from pysifau._runtime.code import Code


class EarlyChildhoodProviderType(Code):
    """SIF ``EarlyChildhoodProviderType``.

    Type of provider management responsible for a childcare service, taken from ACECQA
    """

    CatholicSchool = "CatholicSchool", "Catholic school acting as childcare service"
    IndependentSchool = "IndependentSchool", "Independent school acting as childcare service"
    GovernmentSchool = (
        "GovernmentSchool",
        "State or territory government school acting as childcare service",
    )
    GovernmentChildcare = (
        "GovernmentChildcare",
        "State or territory and Local government managed childcare service",
    )
    PrivateForProfit = "PrivateForProfit", "Private for-profit childcare service"
    CommunityManaged = (
        "CommunityManaged",
        "Private not-for-profit community managed childcare service",
    )
    PrivateNotForProfit = (
        "PrivateNotForProfit",
        "Private not-for-profit childcare service, other than community managed",
    )
    Other = "Other", "Other type of childcare management"
