"""Shorter progress in the logs of the pipelines."""

from __future__ import annotations

import subprocess
import sys

from tools.ci.progress import shorten
from tools.generate.config import ROOT


class Test_Shorten:
    """What is left of the output."""

    def test_progress_is_shown_once_for_every_tenth(self) -> None:
        lines: list[str] = [f"⠸ {done}/2000  🎉 {done} 🙁 0\n" for done in range(2001)]

        shown: list[str] = list(shorten(lines=lines))

        assert len(shown) == 11
        assert shown[0] == "0/2000  🎉 0 🙁 0"
        assert shown[-1] == "2000/2000  🎉 2000 🙁 0"

    def test_a_message_that_is_redrawn_is_shown_once(self) -> None:
        lines: list[str] = ["⠋ Running stats\n", "⠙ Running stats\n", "\n", "    done\n"]

        assert list(shorten(lines=lines)) == ["Running stats", "    done"]

    def test_errors_between_progress_are_kept(self) -> None:
        lines: list[str] = ["⠋ 1/100\n", "Traceback:\n", "  a\n", "  b\n", "⠙ 2/100\n"]

        assert list(shorten(lines=lines)) == ["1/100", "Traceback:", "  a", "  b"]


class Test_Command:
    """The command, with output piped in."""

    def test_progress_that_is_redrawn_in_place_is_shortened(self) -> None:
        redrawn: str = "".join(f"\r⠸ {done}/50 🎉" for done in range(51))

        result: subprocess.CompletedProcess[bytes] = subprocess.run(
            args=[sys.executable, "-X", "utf8", "-m", "tools.ci.progress"],
            input=f"{redrawn}\ndone\n".encode(),
            cwd=ROOT,
            check=True,
            capture_output=True,
        )

        shown: list[str] = result.stdout.decode().splitlines()
        assert len(shown) == 12
        assert shown[-2:] == ["50/50 🎉", "done"]
