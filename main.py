#!/usr/bin/env python3
"""Write the wallet's one-line Yelp review of its owner's spending."""
import os
from pathlib import Path

LINE = "★★☆☆☆ Great vibes, terrible budget: buys oat lattes like a landlord, then checks my balance hoping rent was a group project."
MAX_CHARS = 199


def main() -> None:
    if not LINE.strip():
        raise ValueError("entry line is empty")
    if len(LINE) > MAX_CHARS:
        raise ValueError(f"entry is {len(LINE)} chars, limit is {MAX_CHARS}")
    if "\n" in LINE:
        raise ValueError("entry must be a single line")
    if LINE != LINE.strip() or LINE[-1] not in ".!?":
        raise ValueError("entry must be trimmed and end with punctuation")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
