# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``SchoolLocation`` code set."""

from pysifau._runtime.code import Code


class SchoolLocation(Code):
    """SIF ``SchoolLocation``.

    This Code Set is union between the Australian Statistical Geography Standard (ASGS):
    https://www.abs.gov.au/statistics/statistical-geography/australian-statistical-geography-standard-asgs
    and ARIA Remoteness In previous versions the ARIA definition of Remoteness has been used for
    this validation. For the publication of ACARA's Australian Schools List (ASL) the ASGS
    validation is also supported.
    """

    C_10 = "10", "Major Cities of Australia - New South Wales"
    C_11 = "11", "Inner Regional Australia - New South Wales"
    C_12 = "12", "Outer Regional Australia - New South Wales"
    C_13 = "13", "Remote Australia - New South Wales"
    C_14 = "14", "Very Remote Australia - New South Wales"
    C_15 = "15", "Migratory - Offshore - Shipping (NSW)"
    C_19 = "19", "No usual address (NSW)"
    C_20 = "20", "Major Cities of Australia - Victoria"
    C_21 = "21", "Inner Regional Australia - Victoria"
    C_22 = "22", "Outer Regional Australia - Victoria"
    C_23 = "23", "Remote Australia - Victoria"
    C_25 = "25", "Migratory - Offshore - Shipping (Vic.)"
    C_29 = "29", "No usual address (Vic.)"
    C_30 = "30", "Major Cities of Australia - Queensland"
    C_31 = "31", "Inner Regional Australia - Queensland"
    C_32 = "32", "Outer Regional Australia - Queensland"
    C_33 = "33", "Remote Australia - Queensland"
    C_34 = "34", "Very Remote Australia - Queensland"
    C_35 = "35", "Migratory - Offshore - Shipping (Qld)"
    C_39 = "39", "No usual address (Qld)"
    C_40 = "40", "Major Cities of Australia - South Australia"
    C_41 = "41", "Inner Regional Australia - South Australia"
    C_42 = "42", "Outer Regional Australia - South Australia"
    C_43 = "43", "Remote Australia - South Australia"
    C_44 = "44", "Very Remote Australia - South Australia"
    C_45 = "45", "Migratory - Offshore - Shipping (SA)"
    C_49 = "49", "No usual address (SA)"
    C_50 = "50", "Major Cities of Australia - Western Australia"
    C_51 = "51", "Inner Regional Australia - Western Australia"
    C_52 = "52", "Outer Regional Australia - Western Australia"
    C_53 = "53", "Remote Australia - Western Australia"
    C_54 = "54", "Very Remote Australia - Western Australia"
    C_55 = "55", "Migratory - Offshore - Shipping (WA)"
    C_59 = "59", "No usual address (WA)"
    C_61 = "61", "Inner Regional Australia - Tasmania"
    C_62 = "62", "Outer Regional Australia - Tasmania"
    C_63 = "63", "Remote Australia - Tasmania"
    C_64 = "64", "Very Remote Australia - Tasmania"
    C_65 = "65", "Migratory - Offshore - Shipping (Tas.)"
    C_69 = "69", "No usual address (Tas.)"
    C_72 = "72", "Outer Regional Australia - Northern Territory"
    C_73 = "73", "Remote Australia - Northern Territory"
    C_74 = "74", "Very Remote Australia - Northern Territory"
    C_75 = "75", "Migratory - Offshore - Shipping (NT)"
    C_79 = "79", "No usual address (NT)"
    C_80 = "80", "Major Cities of Australia - Australian Capital Territory"
    C_81 = "81", "Inner Regional Australia - Australian Capital Territory"
    C_85 = "85", "Migratory - Offshore - Shipping (ACT)"
    C_89 = "89", "No usual address (ACT)"
    C_91 = "91", "Inner Regional Australia"
    C_94 = "94", "Very Remote Australia"
    C_95 = "95", "Migratory - Offshore - Shipping (OT) Other Territories"
    C_99 = "99", "No usual address (OT) Other Territories"
    C_1 = "1", "Metropolitan Zone"
    C_1_1 = "1.1", "State Capital regions - State Capitals (except Hobart, Darwin)"
    C_1_2 = "1.2", "Major urban Statistical Districts (Pop >=100 000)"
    C_2 = "2", "Provincial Zone"
    C_2_1_1 = "2.1.1", "Provincial City Statistical Districts (Pop 50 000 - 99 999)"
    C_2_1_2 = "2.1.2", "Provincial City Statistical Districts (Pop 25 000 - 49 999)"
    C_2_2_1 = "2.2.1", "Inner Provincial areas (CD ARIA Plus score <= 2.4)"
    C_2_2_2 = "2.2.2", "Outer Provincial areas (CD ARIA Plus score > 2.4 and <= 5.92)"
    C_3 = "3", "Remote Zone"
    C_3_1 = "3.1", "Remote areas (CD ARIA Plus score > 5.92 and <= 10.53)"
    C_3_2 = "3.2", "Very Remote areas (CD ARIA Plus score > 10.53)"
