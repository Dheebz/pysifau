# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``EnglishProficiency`` code set."""

from pysifau._runtime.code import Code


class EnglishProficiency(Code):
    """SIF ``EnglishProficiency``.

    1289.0 - Standards for Statistics on Cultural and Language Diversity, 1999,
    https://www.abs.gov.au/Ausstats/abs@.nsf/mf/1289.0 Explanation of usage:
    https://www.ausstats.abs.gov.au/ausstats/subscriber.nsf/0/CA25687100069892CA256889000C9E88/$File/12890_1999.pdf
    Classification: The standard classification used to code, store and disseminate data
    collected by Proficiency in Spoken English is a flat classification, having only one level
    with four categories. These categories are the same as the question response categories
    (‘Very well’, ‘Well’, ‘Not well’, ‘Not at all’). Two supplementary codes are also provided
    in the classification for ‘Not stated’ and ‘Not applicable’ responses (see Coding
    Procedures), which makes the classification applicable to all persons. However, it should be
    noted that this is a coding convention and that, setting aside these special codes, the
    scope of the classification, along with the variable, is people who speak a language other
    than English. See Also: https://meteor.aihw.gov.au/content/index.phtml/itemId/695981
    """

    C_0 = "0", "Not Stated/Inadequately described"
    C_1 = "1", "Very well"
    C_2 = "2", "Well"
    C_3 = "3", "Not well"
    C_4 = "4", "Not at all"
    C_9 = (
        "9",
        "Not Applicable - English is 'first language spoken' and do not 'speak a language other than English at home'.",
    )
