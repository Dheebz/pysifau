"""Compare the published specification with the files that this repository pins.

Run ``python -m tools.ci.upstream --report report.md``. A difference is not a failure: the
exit status is 0, and the report exists only if there is something to report.

The site has no list of versions, and answers "200 OK" with an empty page for one that
does not exist. A version exists if its schema is really a ZIP file.
"""

from __future__ import annotations

import argparse
import difflib
import hashlib
import io
import sys
import urllib.request
import zipfile
from collections.abc import Callable, Iterator, Sequence
from pathlib import Path

from tools.generate.config import SPEC_DIR, SPEC_VERSION

SITE: str = "https://files.a4l.org/Implementation/AU"

_XSD: str = "XSD/DataModelAnnotated.zip"
_JSON: str = "JSON/OpenAPI.zip"
_FOLDERS: dict[str, tuple[str, str]] = {
    # Pinned folder: the archive, and the folder in it.
    "xsd/": (_XSD, "DataModelAnnotated/"),
    "json/": (_JSON, "Full/3_1/"),
}
_LARGEST: int = 100_000_000
_LONGEST_DIFF: int = 40_000  # GitHub accepts 65,536 characters in an issue.
_STEPS: int = 3

Fetch = Callable[[str], bytes]


def fetch(url: str) -> bytes:
    """Download a file.

    Args:
        url: Where it is.

    Returns:
        Its content.

    Raises:
        OSError: If the site does not answer.
        ValueError: If the file is far larger than any that is expected.
    """
    with urllib.request.urlopen(url=url, timeout=60) as response:  # noqa: S310 - always SITE
        content: bytes = response.read(_LARGEST + 1)
    if len(content) > _LARGEST:
        raise ValueError(f"{url} is too large")
    return content


def later_versions(version: str) -> list[str]:
    """List the versions that could come after one.

    Args:
        version: A version with three parts, such as ``3.6.4``.

    Returns:
        The next few patches, minor versions and major versions.
    """
    major, minor, patch = (int(part) for part in version.split("."))
    steps: range = range(1, _STEPS + 1)
    return [
        *(f"{major}.{minor}.{patch + step}" for step in steps),
        *(f"{major}.{minor + step}.0" for step in steps),
        *(f"{major + step}.0.0" for step in steps),
    ]


def published_files(version: str, pinned: set[str], get: Fetch) -> dict[str, bytes] | None:
    """Download the files of a version that this repository would pin.

    Args:
        version: The version.
        pinned: Names of the files that are pinned now.
        get: How to download a file.

    Returns:
        Every schema, and the JSON files with a pinned name. None if there is no such
        version.
    """
    files: dict[str, bytes] = {}
    for folder, (archive_name, inside) in _FOLDERS.items():
        content: bytes = get(f"{SITE}/{version}/{archive_name}")
        if not content.startswith(b"PK"):
            return None
        with zipfile.ZipFile(file=io.BytesIO(initial_bytes=content)) as archive:
            if sum(each.file_size for each in archive.infolist()) > _LARGEST:
                raise ValueError(f"{archive_name} of {version} is too large")
            for name in archive.namelist():
                local: str = folder + name.removeprefix(inside)
                if name.startswith(inside) and (name.endswith(".xsd") or local in pinned):
                    files[local] = archive.read(name=name)
    return files


def compare(pinned: dict[str, bytes], published: dict[str, bytes]) -> str:
    """Describe how files differ.

    Args:
        pinned: The files in this repository, by name.
        published: The files on the site, by name.

    Returns:
        A list of the files and their differences, as Markdown. Empty if there are none.
    """
    changed: list[str] = [
        name
        for name in sorted(pinned.keys() | published.keys())
        if pinned.get(name) != published.get(name)
    ]
    if not changed:
        return ""
    lines: list[str] = []
    for name in changed:
        kind: str = "changed"
        if name not in published:
            kind = "removed"
        elif name not in pinned:
            kind = "added"
        # The hash makes every change visible, even if its difference is cut off below.
        digest: str = hashlib.sha256(published.get(name, b"")).hexdigest()
        lines.append(f"- `{name}`: {kind} ({digest[:12]})")
    difference: str = "\n".join(
        line
        for name in changed
        for line in _diff(name=name, old=pinned.get(name, b""), new=published.get(name, b""))
    )
    if len(difference) > _LONGEST_DIFF:
        difference = f"{difference[:_LONGEST_DIFF]}\n… and more"
    # Four marks, because the files may contain three.
    return "\n".join([*lines, "", "````diff", difference, "````"])


def _diff(name: str, old: bytes, new: bytes) -> Iterator[str]:
    return difflib.unified_diff(
        a=old.decode(errors="replace").splitlines(),
        b=new.decode(errors="replace").splitlines(),
        fromfile=f"pinned/{name}",
        tofile=f"published/{name}",
        lineterm="",
        n=1,
    )


def check(version: str, folder: Path, get: Fetch) -> str:
    """Look for changes to the pinned version, and for later versions.

    Args:
        version: The pinned version.
        folder: Where its files are.
        get: How to download a file.

    Returns:
        A report as Markdown, or nothing. Its last line has a fingerprint that is the
        same for as long as the same thing is published.

    Raises:
        ValueError: If the pinned version is no longer published. The site is then not
            what this check expects, so it cannot tell anything.
    """
    pinned: dict[str, bytes] = {
        path.relative_to(folder).as_posix(): path.read_bytes()
        for pattern in ("xsd/**/*.xsd", "json/*.json")
        for path in folder.glob(pattern=pattern)
    }
    published: dict[str, bytes] | None = published_files(
        version=version, pinned=set(pinned), get=get
    )
    if published is None:
        raise ValueError(f"{SITE} does not have version {version}")
    sections: list[str] = []
    if changes := compare(pinned=pinned, published=published):
        sections.append(f"## {version} was changed after we pinned it\n\n{changes}")
    for later in later_versions(version=version):
        new: dict[str, bytes] | None = published_files(version=later, pinned=set(pinned), get=get)
        if new is not None:
            changes = compare(pinned=pinned, published=new) or "The files are the same."
            sections.append(f"## {later} was published\n\n{SITE}/{later}/\n\n{changes}")
    if not sections:
        return ""
    report: str = "\n\n".join(sections)
    fingerprint: str = hashlib.sha256(report.encode()).hexdigest()
    return f"{report}\n\n<!-- fingerprint: {fingerprint} -->\n"


def main(arguments: Sequence[str] | None = None, get: Fetch = fetch) -> int:
    """Write the report, if there is anything to report.

    Args:
        arguments: Command line arguments. Defaults to the real ones.
        get: How to download a file.

    Returns:
        The exit status, which is always 0. An error is raised if the check fails.
    """
    parser: argparse.ArgumentParser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report", type=Path, required=True, help="file to write")
    options: argparse.Namespace = parser.parse_args(args=arguments)

    report: str = check(version=SPEC_VERSION, folder=SPEC_DIR, get=get)
    if report:
        options.report.write_text(data=report, encoding="utf-8")
    print("the specification changed" if report else f"{SPEC_VERSION} is unchanged and the latest")
    return 0


if __name__ == "__main__":
    sys.exit(main())
