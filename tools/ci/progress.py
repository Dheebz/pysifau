"""Shortens the output of a command that keeps redrawing its progress.

A terminal draws over the old progress, but the log of a pipeline keeps every line.

    uv run mutmut run 2>&1 | uv run python -m tools.ci.progress
"""

from __future__ import annotations

import re
import sys
from collections.abc import Iterable, Iterator

_SPINNER: re.Pattern[str] = re.compile(pattern=r"^[\u2800-\u28ff]\s*")
_COUNT: re.Pattern[str] = re.compile(pattern=r"^(\d+)/(\d+)\b")
_STEPS: int = 10


def shorten(lines: Iterable[str]) -> Iterator[str]:
    """Leave out progress that says little new.

    Args:
        lines: The output, with every redraw as a line.

    Yields:
        Progress each time another tenth is done, and every other line once in a row.
    """
    previous: str = ""
    step: int = -1
    for line in lines:
        text: str = _SPINNER.sub(repl="", string=line.rstrip())
        count: re.Match[str] | None = _COUNT.match(string=text)
        if count is not None:
            done: int = int(count[1]) * _STEPS // max(int(count[2]), 1)
            if done == step:
                continue
            step = done
        elif not text or text == previous:
            continue
        previous = text
        yield text


def main() -> None:
    """Shorten what is piped in."""
    # Progress is redrawn after a carriage return, which must end a line here too.
    with open(file=sys.stdin.fileno(), encoding="utf-8", newline=None, closefd=False) as lines:
        for line in shorten(lines=lines):
            print(line, flush=True)


if __name__ == "__main__":
    main()
