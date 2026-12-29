"""Use an installed package as its users would. Run it without the source folder."""

from __future__ import annotations

import importlib.metadata
import sys
from pathlib import Path

import pysifau
from pysifau.models import StudentPersonal


def main() -> None:
    """Write, read, check and describe an object."""
    assert "site-packages" in Path(pysifau.__file__).parts, "this is not the installed package"
    student: StudentPersonal = StudentPersonal(local_id="S1")
    assert pysifau.from_xml(data=pysifau.to_xml(value=student), model=StudentPersonal) == student
    assert pysifau.from_json(data=pysifau.to_json(value=student), model=StudentPersonal) == student
    assert pysifau.validate(value=student)
    assert pysifau.to_schema(model=StudentPersonal)["name"] == "StudentPersonal"
    version: str = importlib.metadata.version(distribution_name="pysifau")
    if sys.argv[1:] and sys.argv[1] != version:
        sys.exit(f"installed {version}, expected {sys.argv[1]}")
    print(f"pysifau {version} works on Python {sys.version.split()[0]}")


if __name__ == "__main__":
    main()
