#!/usr/bin/env python3
"""Write the one-line entry for the missed-meeting excuse bounty.

The entry line is 103 characters and 20 words, inside both limits.
"""

import os
from pathlib import Path

ENTRY = (
    "I waited in Room 4B at 10:15 with coffee still warm for Priya; "
    "the meeting had secretly chosen Room 4D."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
