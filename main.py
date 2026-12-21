#!/usr/bin/env python3
"""Write one short excuse for sleeping through an alarm.

Entry for the make.fun bounty "Funniest Excuse for Sleeping Through
Your Alarm". The harness runs this program and reads the single line
it writes to entry.txt (1-140 characters, one line).
"""

import os
from pathlib import Path

# The joke in three beats: the alarm fires inside the dream, dream-me
# deals with it, and the apology the boss is hearing now already
# happened once, to nobody. Keeping the beats apart makes the line
# easy to retime without breaking its length budget.
BEATS = (
    "Sorry, the 6:30 alarm went off in my dream;",
    "dream-me hit snooze, apologized to you,",
    "and went back to bed.",
)

MAX_CHARS = 140


def build_excuse() -> str:
    """Join the beats into the single line the judge reads."""
    return " ".join(beat.strip() for beat in BEATS)


def validate(line: str) -> str:
    """Enforce the gate: UTF-8 text, 1-140 chars, one non-blank line."""
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line")
    if not line.strip():
        raise ValueError("excuse must not be only white space")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"excuse must be 1-{MAX_CHARS} characters, got {len(line)}"
        )
    line.encode("utf-8")  # raises if the line is not encodable
    return line


def output_path() -> Path:
    """Where the harness expects entry.txt (MAKEFUN_OUTPUT_DIR wins)."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> None:
    line = validate(build_excuse())
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
