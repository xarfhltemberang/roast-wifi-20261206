#!/usr/bin/env python3
"""Write the one-line Wi-Fi roast entry."""

import os
from pathlib import Path

LINE = (
    "My Wi-Fi flashes full bars, ghosts me mid-call, and only loves one corner"
    "—it's not internet, it's a lying roommate charging rent to ignore me "
    "from five feet away."
)


def main() -> None:
    if not 1 <= len(LINE) <= 180 or "\n" in LINE:
        raise ValueError("entry must be one line of 1-180 characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
