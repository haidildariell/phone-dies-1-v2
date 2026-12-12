#!/usr/bin/env python3
"""Write the one-line entry to entry.txt in the output directory."""

import os
from pathlib import Path

SETUP = "At 1%, my phone let me type"
MESSAGE = "'I'm outside' at 2:47am,"
PUNCHLINE = "died on the period, and left me standing at her door like a rumor with shoes."

LINE = " ".join((SETUP, MESSAGE, PUNCHLINE))


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
