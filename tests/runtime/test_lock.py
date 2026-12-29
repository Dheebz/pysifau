"""The public names and types."""

from __future__ import annotations

from pathlib import Path

import pytest

from tools import lock
from tools.lock import LOCK_FILE, describe_api


class Test_PublicApi:
    """Everything that code outside the library can use."""

    def test_nothing_public_changes_unnoticed(self) -> None:
        accepted: set[str] = set(LOCK_FILE.read_text(encoding="utf-8").splitlines())
        found: set[str] = set(describe_api().splitlines())

        help_text: str = "run `python -m tools.lock` if this is meant to change"
        assert sorted(accepted - found) == [], f"removed or changed: {help_text}"
        assert sorted(found - accepted) == [], f"added: {help_text}"

    def test_a_change_is_accepted_by_writing_the_file_again(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        file: Path = tmp_path / "api.lock"
        monkeypatch.setattr(target=lock, name="LOCK_FILE", value=file)

        lock.main()

        assert file.read_text(encoding="utf-8") == describe_api()
