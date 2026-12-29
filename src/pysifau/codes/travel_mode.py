# GENERATED FILE. DO NOT EDIT. Run: uv run python -m tools.generate
# Source: SIF AU 3.6.4, SHA256SUMS hash:
# f791666f84a672c7e295aebfa069c3c2f72a4c7666a8ad0861f8e0fb91446685
"""The ``TravelMode`` code set."""

from pysifau._runtime.code import Code


class TravelMode(Code):
    """SIF ``TravelMode``.

    Travel Mode - Introduced by CEM to indicate mode of travel of the student to/from school.
    Initial release in 3.4.8
    """

    A = "A", "Walks between home or a carers' residence and school"
    B = "B", "Rides a bicycle or scooter between home or carer's place and school"
    C = "C", "Driven by car/motor vehicle between home or a carers' residence and school"
    D = "D", "Bus to/from school gates (mostly by bus, remainder on foot)"
    E = "E", "Tram to/from near school (mostly by tram, remainder on foot)"
    F = "F", "Train to/from near the school (mostly by train, remainder on foot)"
    G = "G", "Combination of car and public transport"
    H = "H", "Combinations of public transport such as train and bus, or train and tram"
    I = "I", "Taxi or other modes"
