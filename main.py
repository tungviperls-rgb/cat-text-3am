#!/usr/bin/env python3
"""Write the funniest one-line text a cat would send at 3 A.M."""

import os
import stat
import sys

ENTRY = (
    "Maya, 3:06 a.m.: I licked your eyelid twice. "
    "Password accepted. The kitchen is now open."
)

# Competition gate: one line, at most 120 characters. Keep a safety
# margin so the entry stays valid in both characters and UTF-8 bytes.
MAX_CHARS = 115
MAX_BYTES = 115


def check_gate(text):
    """Return an error message if text breaks the gate, else None."""
    if not text:
        return "entry is empty"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    if len(text) > MAX_CHARS:
        return f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
    if len(text.encode("utf-8")) > MAX_BYTES:
        return f"entry is {len(text.encode('utf-8'))} bytes, over the {MAX_BYTES} limit"
    return None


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
    # Read the file back so a truncated or corrupted write is caught
    # here and the caller can fall through to the next candidate path.
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY + "\n":
        raise OSError(f"verification failed for {path}: content mismatch")


def main():
    """Validate the entry, then write it to the first writable path."""
    gate_error = check_gate(ENTRY)
    if gate_error:
        print(gate_error, file=sys.stderr)
        return 1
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
