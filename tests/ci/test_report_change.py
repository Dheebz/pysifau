"""The script that puts a changed specification in an issue."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
from pathlib import Path

import pytest

from tools.generate.config import ROOT

SCRIPT: Path = ROOT / ".github" / "scripts" / "report-change.sh"
OLD: str = f"<!-- fingerprint: {'a' * 64} -->"
NEW: str = f"<!-- fingerprint: {'b' * 64} -->"

pytestmark: pytest.MarkDecorator = pytest.mark.skipif(
    condition=os.name == "nt" or shutil.which(cmd="jq") is None or not SCRIPT.exists(),
    reason="runs on Linux and macOS, with jq",
)


def _commands(folder: Path, issues: list[dict[str, object]]) -> list[str]:
    """Run the script with a stand-in for GitHub, and return what it was told to do."""
    log: Path = folder / "log"
    (folder / "issues.json").write_text(data=json.dumps(obj=issues))
    (folder / "report.md").write_text(data=f"report\n{NEW}\n")
    gh: Path = folder / "gh"
    gh.write_text(
        data=f'#!/bin/sh\necho "$1 $2 $3" >> "{log}"\n'
        f'[ "$1 $2" = "issue list" ] && cat "{folder}/issues.json"\nexit 0\n'
    )
    gh.chmod(mode=0o755)
    subprocess.run(  # noqa: S603 - our own script
        args=["/bin/bash", str(object=SCRIPT), str(object=folder / "report.md")],
        env={"PATH": f"{folder}:{os.environ['PATH']}"},
        check=True,
        capture_output=True,
    )
    done: list[str] = log.read_text().splitlines()
    return [line for line in done if line.startswith(("issue create", "issue edit", "issue comm"))]


class Test_ReportChange:
    """When an issue is opened or updated."""

    @pytest.mark.parametrize(
        argnames=("issues", "expected"),
        argvalues=[
            ([], ["issue create --title"]),
            ([{"number": 4, "state": "OPEN", "body": NEW}], []),
            ([{"number": 4, "state": "CLOSED", "body": NEW}], []),
            ([{"number": 4, "state": "OPEN", "body": OLD}], ["issue edit 4", "issue comment 4"]),
            ([{"number": 4, "state": "CLOSED", "body": OLD}], ["issue create --title"]),
        ],
        ids=["first", "known", "known-and-closed", "changed-again", "changed-after-closing"],
    )
    def test_each_change_is_reported_once(
        self, tmp_path: Path, issues: list[dict[str, object]], expected: list[str]
    ) -> None:
        assert _commands(folder=tmp_path, issues=issues) == expected
