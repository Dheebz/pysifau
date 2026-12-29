"""Comparison and writing of generated files."""

from __future__ import annotations

from pathlib import Path

from tools.generate.build import MARKER

_DIRECTORIES: tuple[str, ...] = ("codes", "models")


def differences(files: dict[str, str], package_dir: Path) -> list[str]:
    """List generated files that are missing, changed or no longer needed.

    Args:
        files: Expected source text by relative path.
        package_dir: The ``pysifau`` package.

    Returns:
        Relative paths, sorted.
    """
    current: dict[str, str] = {
        path.relative_to(package_dir).as_posix(): path.read_bytes().decode()
        for directory in _DIRECTORIES
        for path in (package_dir / directory).glob(pattern="*.py")
    }
    return sorted(
        path for path in files.keys() | current.keys() if files.get(path) != current.get(path)
    )


def write(files: dict[str, str], package_dir: Path) -> list[str]:
    """Bring the package up to date.

    Args:
        files: Source text by relative path.
        package_dir: The ``pysifau`` package.

    Returns:
        The paths that were written or removed.

    Raises:
        FileExistsError: If a file that is not generated is in the way.
    """
    changed: list[str] = differences(files=files, package_dir=package_dir)
    for name in changed:
        path: Path = package_dir / name
        if path.exists() and not path.read_bytes().startswith(MARKER.encode()):
            raise FileExistsError(f"{name} was not generated, so it will not be replaced")
    for name in changed:
        path = package_dir / name
        if name in files:
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(data=files[name].encode())
        else:
            path.unlink()
    return changed
