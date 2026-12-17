#!/usr/bin/env python3
"""Write the smart fridge's 2 AM family group-chat message."""

import os
from pathlib import Path

SENTENCE = (
    "Family, 2 AM update: fourth opening, same cold glow, same long stare "
    "at the leftover pasta — the pasta hasn't changed, but his optimism is fully stocked."
)


def output_path() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    text = SENTENCE + "\n"
    try:
        target = output_path()
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "entry.txt"
        fallback.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
