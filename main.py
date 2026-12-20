#!/usr/bin/env python3
"""Print the router's one-line confession and save it as entry.txt."""

import os
from pathlib import Path


LINE = (
    "I die at 10:31 every night because that's when you check "
    "your ex's story, and I have morals."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or ".")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
