"""Entry generator for The One-Sentence Office Joke-Off.

Competition slug: u-pucuys-the-one-sentence-office-joke-off-58c79c87.
Writes the one-sentence office joke as UTF-8 plain text with a single trailing
newline to entry.txt inside MAKEFUN_OUTPUT_DIR (or /output by default), then
validates the written file against all competition rules before exiting.
"""

from __future__ import annotations

import os
import re
import sys
from pathlib import Path

JOKE = "Our sprint planning is just astrology for people who own standing desks."
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"


def get_output_path() -> Path:
    """Resolve the destination path for entry.txt."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR
    return Path(output_dir) / OUTPUT_FILENAME


def validate_entry(path: Path) -> None:
    """Validate that the written entry meets all competition requirements."""
    raw = path.read_bytes()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError(f"Output is not valid UTF-8: {exc}") from exc

    stripped = text.strip()
    if not stripped:
        raise ValueError("Output must not be empty or whitespace only.")

    if not (1 <= len(text) <= 199):
        raise ValueError(f"Output length must be 1..199 characters, got {len(text)}.")

    if not (1 <= len(stripped) <= 199):
        raise ValueError(
            f"Stripped output length must be 1..199 characters, got {len(stripped)}."
        )

    if "\n" in stripped or "\r" in stripped:
        raise ValueError("Output must be a single line.")

    if not stripped.endswith((".", "!", "?")):
        raise ValueError("Output must end with sentence-ending punctuation.")

    sentences = [part.strip() for part in re.split(r"[.!?]+", stripped) if part.strip()]
    if len(sentences) != 1:
        raise ValueError(f"Output must be exactly one sentence, found {len(sentences)}.")

    if text != f"{JOKE}\n":
        raise ValueError("Output content does not match the expected joke line.")


def main() -> int:
    """Write the joke to entry.txt and verify the output."""
    output_path = get_output_path()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(f"{JOKE}\n", encoding="utf-8", newline="\n")

    try:
        validate_entry(output_path)
    except ValueError as exc:
        print(f"Validation failed: {exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
