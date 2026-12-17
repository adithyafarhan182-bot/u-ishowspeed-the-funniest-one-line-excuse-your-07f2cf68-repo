#!/usr/bin/env python3
"""Write one umbrella-voiced excuse to the make.fun output file."""

import os
from pathlib import Path

LINE = (
    "Sorry I vanished, but I resigned\u2014years of emergency-only dates, "
    "opened in a panic, shaken like a wet dog, then left dripping by "
    "the door until the next storm."
)


def output_path() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    return Path("/output/entry.txt")


def validate(text: str) -> None:
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    lowered = text.lower()
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        raise ValueError("entry must not contain a link")


def main() -> None:
    validate(LINE)
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
