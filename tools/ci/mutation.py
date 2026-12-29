"""Decide whether the result of mutation testing is good enough.

Run ``mutmut export-cicd-stats`` first, and then
``python -m tools.ci.mutation [--allowed 0]``. The report is Markdown.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence
from pathlib import Path

_STATS: Path = Path("mutants") / "mutmut-cicd-stats.json"

_MISSED: tuple[str, ...] = ("survived", "no_tests", "timeout", "segfault")
"""Results that mean that no test noticed the change."""

_NOTICED: tuple[str, ...] = ("killed", "suspicious")
"""Results that mean that a test did. Suspicious ones took longer than expected."""


def judge(stats: dict[str, int], allowed: int) -> tuple[bool, str]:
    """Apply the policy.

    Args:
        stats: What mutmut exported.
        allowed: How many mutants may be missed.

    Returns:
        Whether the result is good enough, and a report. It never is if some mutants
        were not tested, because mutmut does not count those as survivors.
    """
    missed: int = sum(stats[name] for name in _MISSED)
    untested: int = stats["total"] - missed - sum(stats[name] for name in _NOTICED)
    is_good: bool = missed <= allowed and untested == 0 and stats["total"] > 0
    rows: list[str] = [f"| {name} | {stats[name]} |" for name in (*_NOTICED, *_MISSED)]
    report: list[str] = [
        f"## Mutation testing: {'passed' if is_good else 'failed'}",
        "",
        f"{missed} of {stats['total']} mutants were missed. The policy allows {allowed}.",
        "",
        "| Result | Mutants |",
        "|---|---|",
        *rows,
        f"| not tested | {untested} |",
    ]
    return is_good, "\n".join(report)


def main(arguments: Sequence[str] | None = None) -> int:
    """Print the report.

    Args:
        arguments: Command line arguments. Defaults to the real ones.

    Returns:
        The exit status: 1 if the result is not good enough, otherwise 0.
    """
    parser: argparse.ArgumentParser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--allowed", type=int, default=0, help="mutants that may be missed")
    parser.add_argument("--stats", type=Path, default=_STATS, help="file that mutmut exported")
    options: argparse.Namespace = parser.parse_args(args=arguments)

    stats: dict[str, int] = json.loads(s=options.stats.read_text(encoding="utf-8"))
    is_good, report = judge(stats=stats, allowed=options.allowed)
    print(report)
    return 0 if is_good else 1


if __name__ == "__main__":
    sys.exit(main())
