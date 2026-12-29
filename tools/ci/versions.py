"""Check that every place that states the version of the package agrees.

Run ``python -m tools.ci.versions [--tag v1.2.3] [--dist dist]``.
"""

from __future__ import annotations

import argparse
import email.parser
import json
import sys
import tarfile
import tomllib
import zipfile
from collections.abc import Sequence
from pathlib import Path
from typing import Any

from tools.generate.config import ROOT

_PACKAGE: str = "pysifau"


def project_versions(root: Path) -> dict[str, str]:
    """Read the versions that are kept in the repository.

    Args:
        root: Folder of the repository.

    Returns:
        The version by the name of the file.
    """
    project: dict[str, Any] = tomllib.loads((root / "pyproject.toml").read_text(encoding="utf-8"))
    lock: dict[str, Any] = tomllib.loads((root / "uv.lock").read_text(encoding="utf-8"))
    manifest: str = (root / ".release-please-manifest.json").read_text(encoding="utf-8")
    return {
        "pyproject.toml": project["project"]["version"],
        "uv.lock": next(
            package["version"] for package in lock["package"] if package["name"] == _PACKAGE
        ),
        ".release-please-manifest.json": json.loads(s=manifest)["."],
    }


def dist_versions(folder: Path) -> dict[str, str]:
    """Read the versions inside the built packages.

    Args:
        folder: Folder with one wheel and one source distribution.

    Returns:
        The version by the name of the file.

    Raises:
        ValueError: If there is not exactly one of each.
    """
    (wheel,) = folder.glob(pattern="*.whl")
    (source,) = folder.glob(pattern="*.tar.gz")
    with zipfile.ZipFile(file=wheel) as archive:
        (name,) = (each for each in archive.namelist() if each.endswith(".dist-info/METADATA"))
        in_wheel: bytes = archive.read(name=name)
    with tarfile.open(name=source) as archive:
        top: str = source.name.removesuffix(".tar.gz")
        member = archive.extractfile(member=f"{top}/PKG-INFO")
        in_source: bytes = b"" if member is None else member.read()
    return {
        wheel.name: _version_in(metadata=in_wheel),
        source.name: _version_in(metadata=in_source),
    }


def _version_in(metadata: bytes) -> str:
    return email.parser.BytesParser().parsebytes(text=metadata)["Version"]


def main(arguments: Sequence[str] | None = None, root: Path = ROOT) -> int:
    """Compare the versions.

    Args:
        arguments: Command line arguments. Defaults to the real ones.
        root: Folder of the repository.

    Returns:
        The exit status: 1 if any version differs, otherwise 0.
    """
    parser: argparse.ArgumentParser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tag", default="", help="release tag, such as v1.2.3")
    parser.add_argument("--dist", type=Path, help="folder with the built packages")
    options: argparse.Namespace = parser.parse_args(args=arguments)

    found: dict[str, str] = project_versions(root=root)
    if options.tag:
        found["tag"] = options.tag.removeprefix("v")
    if options.dist is not None:
        found |= dist_versions(folder=options.dist)
    for name, version in found.items():
        print(f"{version:12} {name}")
    if len(set(found.values())) > 1:
        print("the versions differ", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
