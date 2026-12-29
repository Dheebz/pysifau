"""Command line entry point: ``python -m tools.generate [--check]``."""

from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence

from tools.generate.build import generate
from tools.generate.config import OBJECTS, PACKAGE_DIR, SPEC_DIR
from tools.generate.output import differences, write


def main(arguments: Sequence[str] | None = None) -> int:
    """Generate the models, or check that they are up to date.

    Args:
        arguments: Command line arguments. Defaults to the real ones.

    Returns:
        The exit status: 1 if ``--check`` finds a difference, otherwise 0.
    """
    parser: argparse.ArgumentParser = argparse.ArgumentParser(
        prog="tools.generate", description=__doc__
    )
    parser.add_argument("--check", action="store_true", help="fail if any file would change")
    options: argparse.Namespace = parser.parse_args(args=arguments)

    files: dict[str, str] = generate(spec_dir=SPEC_DIR, objects=OBJECTS)
    changed: list[str] = (
        differences(files=files, package_dir=PACKAGE_DIR)
        if options.check
        else write(files, PACKAGE_DIR)
    )
    for name in changed:
        sys.stdout.write(f"{'out of date' if options.check else 'updated'}: {name}\n")
    return 1 if options.check and changed else 0


if __name__ == "__main__":
    sys.exit(main())
