"""Generate the bounty entry for The One-Sentence Office Joke-Off.

Writes the one-sentence office joke to entry.txt in the selected output
directory and validates the generated file before exiting.
"""

from __future__ import annotations

import os
import re
import sys
from pathlib import Path

JOKE = "Our sprint planning is just astrology for people who own standing desks."
OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"
MIN_CHARS = 1
MAX_CHARS = 199


def get_output_path() -> Path:
    """Resolve the destination path for entry.txt."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR
    return Path(output_dir) / OUTPUT_FILENAME


def count_sentences(text: str) -> int:
    """Count sentences terminated by '.', '!', or '?' in non-empty text."""
    stripped = text.strip()
    if not stripped:
        return 0
    terminators = re.findall(r"[.!?]+", stripped)
    if not terminators:
        return 0
    if not re.search(r"[.!?]$", stripped):
        return len(terminators) + 1
    return len(terminators)


def validate_output(path: Path) -> None:
    """Verify the written file is valid UTF-8, 1-199 chars, and one sentence."""
    raw_bytes = path.read_bytes()
    try:
        content = raw_bytes.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError(f"Output is not valid UTF-8: {exc}") from exc

    stripped = content.strip()
    if not stripped:
        raise ValueError("Output must not be empty or whitespace-only.")

    if not (MIN_CHARS <= len(content) <= MAX_CHARS):
        raise ValueError(
            f"Output length {len(content)} is outside {MIN_CHARS}..{MAX_CHARS} characters."
        )

    if not (MIN_CHARS <= len(stripped) <= MAX_CHARS):
        raise ValueError(
            f"Joke length {len(stripped)} is outside {MIN_CHARS}..{MAX_CHARS} characters."
        )

    if "\n" in stripped or "\r" in stripped:
        raise ValueError("Output must be a single line.")

    sentences = count_sentences(stripped)
    if sentences != 1:
        raise ValueError(f"Expected exactly 1 sentence, found {sentences}.")


def main() -> int:
    """Write the joke entry and verify the output file."""
    output_path = get_output_path()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(f"{JOKE}\n", encoding="utf-8")

    try:
        validate_output(output_path)
    except ValueError as exc:
        print(f"Validation failed: {exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
