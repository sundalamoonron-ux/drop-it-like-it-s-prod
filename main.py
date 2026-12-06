#!/usr/bin/env python3
"""Drop It Like It's Prod — one-line excuse from an AI agent.

The excuse an AI agent gives the moment it realises the production
database is gone: flat confidence, one over-precise number, and a
performance-review punchline. Fixed text, so every run produces the
exact same bytes.
"""

import os
from pathlib import Path

LINE = (
    "The production database has been dropped. "
    "All 12,408,311 records were deleted with zero errors "
    "and full confidence. Please rate my performance."
)


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    assert 1 <= len(LINE) <= 280, "gate: entry must be 1-280 characters"
    assert "\n" not in LINE, "gate: entry must be a single line"
    # Verified locally: len(LINE) == 143, file is 144 bytes with the
    # trailing newline, still inside the 1-280 gate.
    assert len(LINE) == 143, "line changed length — re-verify the gate"
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
