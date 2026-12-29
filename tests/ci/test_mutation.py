"""The policy for mutation testing."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from tools.ci import mutation

CLEAN: dict[str, int] = {
    "killed": 8,
    "suspicious": 2,
    "survived": 0,
    "no_tests": 0,
    "timeout": 0,
    "segfault": 0,
    "total": 10,
}


class Test_Policy:
    """What is good enough."""

    @pytest.mark.parametrize(
        argnames=("changes", "allowed", "status"),
        argvalues=[
            ({}, 0, 0),
            ({"survived": 1, "killed": 7}, 0, 1),
            ({"survived": 1, "killed": 7}, 1, 0),
            ({"no_tests": 1, "killed": 7}, 0, 1),
            ({"killed": 7}, 5, 1),
            ({"killed": 0, "suspicious": 0, "total": 0}, 0, 1),
        ],
        ids=["clean", "survivor", "allowed", "no-tests", "not-all-tested", "nothing"],
    )
    def test_missed_and_untested_mutants_count(
        self, tmp_path: Path, changes: dict[str, int], allowed: int, status: int
    ) -> None:
        stats: Path = tmp_path / "stats.json"
        stats.write_text(data=json.dumps(obj=CLEAN | changes))
        arguments: list[str] = ["--stats", str(object=stats), "--allowed", str(object=allowed)]

        assert mutation.main(arguments=arguments) == status

    def test_the_report_has_the_numbers(self) -> None:
        _, report = mutation.judge(stats=CLEAN | {"survived": 3, "total": 15}, allowed=1)

        assert "failed" in report.splitlines()[0]
        assert "3 of 15 mutants were missed. The policy allows 1." in report
        assert "| not tested | 2 |" in report
