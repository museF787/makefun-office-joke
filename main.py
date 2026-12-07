"""Entry for The One-Sentence Office Joke-Off."""

import os
import sys
from pathlib import Path

JOKE = "Our sprint planning is just astrology for people who own standing desks."


def out_path() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output") / "entry.txt"


# Validate one-sentence entry (1-199 chars, single trailing period, no newlines)
# before writing entry.txt and verifying the written bytes.
def main() -> int:
    if "\n" in JOKE or "\r" in JOKE:
        print("Error: joke must be a single line.", file=sys.stderr)
        return 1

    if not (1 <= len(JOKE) <= 199) or JOKE.count(".") != 1 or not JOKE.endswith("."):
        print("Error: invalid joke entry.", file=sys.stderr)
        return 1

    expected = (JOKE + "\n").encode("utf-8")
    path = out_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(expected)

    if path.read_bytes() != expected:
        print("Error: output verification failed.", file=sys.stderr)
        return 1

    print(f"Wrote {len(expected)} bytes to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
