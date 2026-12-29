"""Agreement between the places that state the version."""

from __future__ import annotations

import io
import json
import tarfile
import zipfile
from pathlib import Path

import pytest

from tools.ci import versions
from tools.generate.config import ROOT


def _repository(root: Path, lock: str = "1.2.3") -> None:
    (root / "pyproject.toml").write_text('[project]\nname = "pysifau"\nversion = "1.2.3"\n')
    (root / "uv.lock").write_text(
        '[[package]]\nname = "other"\nversion = "9"\n'
        f'[[package]]\nname = "pysifau"\nversion = "{lock}"\n'
    )
    (root / ".release-please-manifest.json").write_text(json.dumps(obj={".": "1.2.3"}))


def _packages(folder: Path, wheel: str, source: str) -> None:
    folder.mkdir()
    with zipfile.ZipFile(file=folder / "pysifau-1.2.3-py3-none-any.whl", mode="w") as archive:
        archive.writestr(
            "pysifau-1.2.3.dist-info/METADATA", f"Name: pysifau\nVersion: {wheel}\n\ntext"
        )
    content: bytes = f"Name: pysifau\nVersion: {source}\n".encode()
    with tarfile.open(name=folder / "pysifau-1.2.3.tar.gz", mode="w:gz") as archive:
        member: tarfile.TarInfo = tarfile.TarInfo(name="pysifau-1.2.3/PKG-INFO")
        member.size = len(content)
        archive.addfile(tarinfo=member, fileobj=io.BytesIO(content))


class Test_Versions:
    """The version check."""

    def test_this_repository_agrees_with_itself(self) -> None:
        assert versions.main(arguments=[], root=ROOT) == 0

    @pytest.mark.parametrize(
        argnames=("lock", "tag", "wheel", "source", "status"),
        argvalues=[
            ("1.2.3", "v1.2.3", "1.2.3", "1.2.3", 0),
            ("1.2.2", "v1.2.3", "1.2.3", "1.2.3", 1),
            ("1.2.3", "v1.2.4", "1.2.3", "1.2.3", 1),
            ("1.2.3", "v1.2.3", "1.2.4", "1.2.3", 1),
            ("1.2.3", "v1.2.3", "1.2.3", "1.2.4", 1),
        ],
    )
    def test_one_that_differs_is_an_error(
        self, tmp_path: Path, lock: str, tag: str, wheel: str, source: str, status: int
    ) -> None:
        _repository(root=tmp_path, lock=lock)
        _packages(folder=tmp_path / "dist", wheel=wheel, source=source)
        arguments: list[str] = ["--tag", tag, "--dist", str(object=tmp_path / "dist")]

        assert versions.main(arguments=arguments, root=tmp_path) == status
