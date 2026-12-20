"""Calling in sick, as witnessed by the only one who noticed: the watch."""

import os
from pathlib import Path

# Fall detection did the noticing nobody at work managed.
EXCUSE = (
    "Sick today, sorry \u2014 my smartwatch just asked if I'd fallen, "
    "and honestly the watch is the only one who noticed."
)


def output_path() -> Path:
    """Grader writes to /output; local checks may redirect the folder."""
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def check_caps(line: str) -> str:
    """Hold the excuse to the gate: one line, 1..160 characters.

    Revised after the first kit check: a stray carriage return would
    also split the line for some readers, so reject it alongside \\n,
    and refuse leading/trailing padding the judge never asked for.
    """
    if not 1 <= len(line) <= 160:
        raise ValueError(f"excuse is {len(line)} characters, cap is 160")
    if "\n" in line or "\r" in line or not line.strip():
        raise ValueError("excuse must be a single non-empty line")
    if line != line.strip():
        raise ValueError("excuse must not carry leading/trailing padding")
    return line


def main() -> None:
    output_path().write_text(check_caps(EXCUSE), encoding="utf-8")


if __name__ == "__main__":
    main()
