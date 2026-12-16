#!/usr/bin/env python3
"""Write the funniest one-line text a cat would send at 3 A.M."""

import os
import stat
import sys

ENTRY = (
    "Dana, 3:17 a.m.: I knocked your glasses off the nightstand "
    "so you can't see what else I knocked off."
)


def candidate_paths():
    """Yield output paths in priority order."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        yield os.path.join(output_dir, "entry.txt")
    yield "/output/entry.txt"
    script_dir = os.path.dirname(os.path.abspath(__file__))
    yield os.path.join(script_dir, "entry.txt")


def write_entry(path):
    """Write ENTRY plus a newline to path, creating parent dirs."""
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


def main():
    """Write the entry to the first writable candidate path."""
    errors = []
    for path in candidate_paths():
        try:
            write_entry(path)
        except OSError as exc:
            errors.append(f"{path}: {exc}")
            continue
        print(ENTRY)
        return 0
    for error in errors:
        print(error, file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
