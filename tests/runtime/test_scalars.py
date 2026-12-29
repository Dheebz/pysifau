"""Scalar conversion."""

from __future__ import annotations

import datetime as dt
from decimal import Decimal

import pytest

from pysifau._runtime.scalars import Scalar, ScalarValue


class Test_Scalar_Parse:
    """Reading of wire text."""

    @pytest.mark.parametrize(
        argnames=("scalar", "text", "value"),
        argvalues=[
            (Scalar.STRING, " a\tb\n", " a\tb\n"),
            (Scalar.NORMALIZED_STRING, " a\tb\n", " a b "),
            (Scalar.TOKEN, " a\t  b\n", "a b"),
            (Scalar.BOOLEAN, "true", True),
            (Scalar.BOOLEAN, "1", True),
            (Scalar.BOOLEAN, "false", False),
            (Scalar.BOOLEAN, "0", False),
            (Scalar.DECIMAL, "-1.50", Decimal(value="-1.50")),
            (Scalar.DECIMAL, ".5", Decimal(value="0.5")),
            (Scalar.INTEGER, "+007", 7),
            (Scalar.DATE, " 2024-02-29 ", dt.date(year=2024, month=2, day=29)),
            (Scalar.TIME, "09:30:00.5", dt.time(hour=9, minute=30, second=0, microsecond=500000)),
            (
                Scalar.DATE_TIME,
                "2024-02-29T09:30:00Z",
                dt.datetime(year=2024, month=2, day=29, hour=9, minute=30, tzinfo=dt.UTC),
            ),
            (Scalar.G_YEAR, "2024", 2024),
            (Scalar.PARTIAL_DATE, "2024", "2024"),
            (Scalar.DURATION, "PT50S", "PT50S"),
            (Scalar.DURATION, " -P1Y2M3DT4H5M6.7S ", "-P1Y2M3DT4H5M6.7S"),
            (Scalar.PARTIAL_DATE, "2024-02", "2024-02"),
            (Scalar.PARTIAL_DATE, "2024-02-29", "2024-02-29"),
            (Scalar.BASE64, "aGk=\n", b"hi"),
        ],
    )
    def test_parse_reads_valid_text(self, scalar: Scalar, text: str, value: object) -> None:
        parsed: ScalarValue | None = scalar.parse(text=text)

        assert parsed == value
        assert type(parsed) is type(value)

    @pytest.mark.parametrize(
        argnames=("scalar", "text"),
        argvalues=[
            (Scalar.BOOLEAN, "yes"),
            (Scalar.DECIMAL, "NaN"),
            (Scalar.DECIMAL, "1e5"),
            (Scalar.DECIMAL, ""),
            (Scalar.INTEGER, "1.0"),
            (Scalar.INTEGER, "1_000"),
            (Scalar.INTEGER, "\u0661"),  # an Arabic-Indic digit, which int() accepts
            (Scalar.DATE, "20240229"),
            (Scalar.DATE, "2023-02-29"),
            (Scalar.DATE, "2024-02-29Z"),
            (Scalar.DATE_TIME, "2024-02-29 09:30:00"),
            (Scalar.DATE_TIME, "2024-02-29T09:30:00.1234567"),  # would be cut short
            (Scalar.TIME, "25:00:00"),
            (Scalar.G_YEAR, "24"),
            (Scalar.PARTIAL_DATE, "2024-13"),
            (Scalar.DURATION, "P"),
            (Scalar.DURATION, "P1DT"),
            (Scalar.DURATION, "50"),
            (Scalar.PARTIAL_DATE, "2023-02-29"),
            (Scalar.BASE64, "a"),
        ],
    )
    def test_parse_refuses_text_it_cannot_hold_exactly(self, scalar: Scalar, text: str) -> None:
        assert scalar.parse(text=text) is None


class Test_Scalar_Format:
    """Writing of wire text."""

    @pytest.mark.parametrize(
        argnames=("scalar", "value", "text"),
        argvalues=[
            (Scalar.STRING, "a", "a"),
            (Scalar.BOOLEAN, True, "true"),
            (Scalar.BOOLEAN, False, "false"),
            (Scalar.DECIMAL, Decimal(value="1E+2"), "100"),
            (Scalar.INTEGER, -3, "-3"),
            (Scalar.DATE, dt.date(year=2024, month=2, day=29), "2024-02-29"),
            (Scalar.TIME, dt.time(hour=9, minute=30), "09:30:00"),
            (
                Scalar.DATE_TIME,
                dt.datetime(year=2024, month=1, day=2, tzinfo=dt.UTC),
                "2024-01-02T00:00:00+00:00",
            ),
            (Scalar.G_YEAR, 987, "0987"),
            (Scalar.G_YEAR, -44, "-0044"),
            (Scalar.BASE64, b"hi", "aGk="),
        ],
    )
    def test_format_writes_wire_text(self, scalar: Scalar, value: object, text: str) -> None:
        assert scalar.format(value=value) == text

    @pytest.mark.parametrize(
        argnames=("scalar", "value"),
        argvalues=[
            (Scalar.STRING, 1),
            (Scalar.INTEGER, True),
            (Scalar.INTEGER, "1"),
            (Scalar.BOOLEAN, 1),
            (Scalar.DECIMAL, 1.5),
            (Scalar.DECIMAL, Decimal(value="NaN")),
            (Scalar.DATE, dt.datetime(year=2024, month=1, day=2, tzinfo=dt.UTC)),
            (Scalar.DATE_TIME, dt.date(year=2024, month=1, day=2)),
            (Scalar.PARTIAL_DATE, "soon"),
            (Scalar.DURATION, "soon"),
        ],
    )
    def test_format_refuses_values_of_the_wrong_kind(self, scalar: Scalar, value: object) -> None:
        assert scalar.format(value=value) is None


class Test_Scalar_InRange:
    """Limits of the XSD types."""

    @pytest.mark.parametrize(
        argnames=("scalar", "value", "expected"),
        argvalues=[
            (Scalar.UNSIGNED_INT, 0, True),
            (Scalar.UNSIGNED_INT, -1, False),
            (Scalar.UNSIGNED_INT, 2**32 - 1, True),
            (Scalar.UNSIGNED_INT, 2**32, False),
            (Scalar.INT, -(2**31), True),
            (Scalar.INT, 2**31, False),
            (Scalar.INTEGER, 10**30, True),
            (Scalar.STRING, "a", True),
        ],
    )
    def test_in_range_applies_the_limits_of_the_type(
        self, scalar: Scalar, value: object, expected: bool
    ) -> None:
        assert scalar.in_range(value=value) is expected
