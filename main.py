#!/usr/bin/env python3
"""Two Drops Left: The Passive-Aggressive Coffee Machine Note.

Competition: u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98
Contract: one line, 1-180 characters, written to /output/entry.txt (UTF-8).
This entry is a mock shift-log handover: two drops received, no grounds,
no courage -- the empty pot is formally passed to whoever treats
'empty' as a serving size. Stdlib only; no third-party imports.
"""
import os

LINE = (
    "Shift log, 9:04 a.m.: received two drops, no grounds, no courage "
    "\u2014 formally handing this pot to whoever believes 'empty' is a serving size."
)
OUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 180


def validate(line: str) -> None:
    """Enforce the live competition limits before writing anything."""
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(f"line length {len(line)} outside {MIN_CHARS}-{MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("note must be a single line")


def write_note(line: str = LINE, out_path: str = OUT_PATH) -> None:
    validate(line)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    # Deterministic permissions for the grader regardless of umask.
    os.chmod(out_path, 0o644)


def main() -> None:
    write_note()


if __name__ == "__main__":
    main()
