#!/usr/bin/env python3
"""The Funniest Three-Word Production Outage Alert.

Writes one hilarious three-word production outage alert with a brief
parenthetical reason to entry.txt in $MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
import re
import sys
from pathlib import Path

ENTRY = "Database Deleted Itself (migration called it cleanup)"


def check(entry: str) -> None:
    """Self-check the gate and the judge's form before writing."""
    # Gate: UTF-8 text of 1 to 140 characters, not only white space.
    if not (1 <= len(entry) <= 140):
        raise ValueError(f"entry must be 1-140 characters, got {len(entry)}")
    if not entry.strip():
        raise ValueError("entry must not be only white space")
    entry.encode("utf-8")  # raises if not encodable as UTF-8
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")

    # Judge form: exactly three words before the parenthesis, then a
    # brief parenthetical reason and nothing after it.
    match = re.fullmatch(r"(\S+(?: \S+){2}) \(([^()]+)\)", entry)
    if not match:
        raise ValueError(
            "entry must be exactly three words followed by a parenthetical reason"
        )
    alert, reason = match.groups()
    if len(alert.split()) != 3:
        raise ValueError("alert must be exactly three words")
    if not reason.strip():
        raise ValueError("parenthetical reason must not be empty")


def main() -> int:
    check(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
