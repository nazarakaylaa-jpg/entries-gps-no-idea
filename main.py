#!/usr/bin/env python3
"""Entry for make.fun: The GPS Has No Idea Where You Are.

Writes a single joke line, spoken by a GPS unit to a lost driver,
to /output/entry.txt (1-200 UTF-8 characters, one line).
"""

import os
from pathlib import Path

JOKE = "You have arrived at your destination. It is a field. I have never sounded more certain."


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(JOKE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
