"""The comparison with the published specification. Nothing here uses the network."""

from __future__ import annotations

import io
import re
import zipfile
from pathlib import Path

import pytest

from tools.ci import upstream
from tools.generate.config import SPEC_DIR

Site = dict[str, dict[str, bytes]]


def _zip(files: dict[str, bytes]) -> bytes:
    buffer: io.BytesIO = io.BytesIO()
    with zipfile.ZipFile(file=buffer, mode="w") as archive:
        for name, content in files.items():
            archive.writestr(name, content)
    return buffer.getvalue()


def _get(site: Site) -> upstream.Fetch:
    """Answer as the real site does: with an empty page if there is no such file."""

    def get(url: str) -> bytes:
        version, folder, _ = url.removeprefix(f"{upstream.SITE}/").split("/")
        if version not in site:
            return b""
        inside: str = {"XSD": "DataModelAnnotated/", "JSON": "Full/3_1/"}[folder]
        extra: dict[str, bytes] = {f"{inside}notes.txt": b"x", "Other/a.xsd": b"x"}
        files: dict[str, bytes] = {
            name.replace(f"{folder.lower()}/", inside, 1): content
            for name, content in site[version].items()
            if name.startswith(folder.lower())
        }
        return _zip(files=files | extra)

    return get


FILES: dict[str, bytes] = {"xsd/a.xsd": b"one\ntwo\n", "xsd/B/b.xsd": b"b", "json/c.json": b"{}"}


@pytest.fixture
def pinned(tmp_path: Path) -> Path:
    """Write the files that are pinned."""
    for name, content in FILES.items():
        file: Path = tmp_path / name
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_bytes(data=content)
    return tmp_path


def _fingerprint(report: str) -> str:
    (found,) = re.findall(pattern=r"<!-- fingerprint: ([0-9a-f]{64}) -->", string=report)
    return found


class Test_Check:
    """What is reported."""

    def test_nothing_is_reported_if_nothing_changed(self, pinned: Path) -> None:
        assert upstream.check(version="3.6.4", folder=pinned, get=_get(site={"3.6.4": FILES})) == ""

    def test_changes_to_the_pinned_version_are_shown(self, pinned: Path) -> None:
        now: dict[str, bytes] = {
            "xsd/a.xsd": b"one\n2\n",
            "xsd/new.xsd": b"n",
            "json/c.json": b"{}",
        }

        report: str = upstream.check(version="3.6.4", folder=pinned, get=_get(site={"3.6.4": now}))

        assert "3.6.4 was changed after we pinned it" in report
        assert "- `xsd/a.xsd`: changed" in report
        assert "- `xsd/B/b.xsd`: removed" in report
        assert "- `xsd/new.xsd`: added" in report
        assert "\n-two\n+2\n" in report
        assert "c.json" not in report
        assert "Other" not in report

    @pytest.mark.parametrize(argnames="later", argvalues=["3.6.5", "3.7.0", "4.0.0"])
    def test_a_later_version_is_reported(self, pinned: Path, later: str) -> None:
        site: Site = {"3.6.4": FILES, later: FILES | {"xsd/a.xsd": b"new"}}

        report: str = upstream.check(version="3.6.4", folder=pinned, get=_get(site=site))

        assert f"## {later} was published" in report
        assert "- `xsd/a.xsd`: changed" in report
        assert "3.6.4 was changed" not in report

    def test_the_fingerprint_changes_with_what_is_published(self, pinned: Path) -> None:
        # The difference is too long to show in full, and only its end changes.
        long: bytes = b"line\n" * 20_000
        same, again, other = (
            upstream.check(
                version="3.6.4",
                folder=pinned,
                get=_get(site={"3.6.4": FILES | {"xsd/a.xsd": long + end}}),
            )
            for end in (b"x", b"x", b"y")
        )

        assert _fingerprint(report=same) == _fingerprint(report=again)
        assert _fingerprint(report=same) != _fingerprint(report=other)
        assert len(same) < 65_536

    def test_a_site_without_the_pinned_version_is_an_error(self, pinned: Path) -> None:
        with pytest.raises(expected_exception=ValueError, match=r"does not have version 3\.6\.4"):
            upstream.check(version="3.6.4", folder=pinned, get=_get(site={}))


class Test_Main:
    """The command."""

    def test_a_change_is_written_and_is_not_a_failure(self, tmp_path: Path) -> None:
        report: Path = tmp_path / "report.md"
        site: Site = {"3.6.4": {"xsd/a.xsd": b"new", "json/c.json": b"{}"}}

        status: int = upstream.main(arguments=["--report", str(object=report)], get=_get(site=site))

        assert status == 0
        assert "was changed" in report.read_text(encoding="utf-8")

    def test_no_report_is_written_if_nothing_changed(self, tmp_path: Path) -> None:
        report: Path = tmp_path / "report.md"
        files: dict[str, bytes] = {
            path.relative_to(SPEC_DIR).as_posix(): path.read_bytes()
            for path in SPEC_DIR.rglob(pattern="*.*")
        }

        upstream.main(arguments=["--report", str(object=report)], get=_get(site={"3.6.4": files}))

        assert not report.exists()
