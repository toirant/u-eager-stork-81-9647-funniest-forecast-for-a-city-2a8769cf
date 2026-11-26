#!/usr/bin/env python3
"""Funniest Forecast for a City That Isn't.

Writes a single-line weather forecast for the invented city of
Gloopville to /output/entry.txt. The forecast borrows the flat
phrasing of an official weather bulletin, then breaks it: the clouds
change their minds and the rain falls upwards.

The entry gate is checked here before writing: the line must be
UTF-8 text of 1 to 120 characters, a single line, and not only
white space. If it ever fails that check, the program exits
without writing, rather than producing an invalid entry.
"""

import os
import sys

ENTRY = (
    "Today in Gloopville: 30% chance of rain, "
    "70% chance the clouds change their minds and rain upwards."
)

MAX_LENGTH = 120


def gate_ok(line: str) -> bool:
    """Return True when the line passes the competition gate."""
    if not line or not line.strip():
        return False
    if "\n" in line or "\r" in line:
        return False
    return 1 <= len(line) <= MAX_LENGTH


def main() -> None:
    if not gate_ok(ENTRY):
        print("entry fails the gate: not 1-120 non-whitespace chars",
              file=sys.stderr)
        sys.exit(1)
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
