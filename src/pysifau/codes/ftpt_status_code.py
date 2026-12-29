# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``FTPTStatusCode`` code set."""

from pysifau._runtime.code import Code


class FTPTStatusCode(Code):
    """SIF ``FTPTStatusCode``.

    Based on ABS: 1288.0 - Standards for Labour Force Statistics, 2018
    https://www.abs.gov.au/ausstats/abs@.nsf/mf/1288.0 For more context for coding refer to:
    https://meteor.aihw.gov.au/content/index.phtml/itemId/691891
    """

    C_01 = "01", "Full Time"
    C_02 = "02", "Part Time"
    C_9 = "9", "Not stated/inadequately described"
