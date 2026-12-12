#!/usr/bin/env python3
"""Session expired, the version that hurts. Gate 1-199 chars.

Rewritten 12 Dec: dropped the robot-check angle, went for the form
you lose right at submit instead. That one stings more. Added the
"why would we" tail on revision, the site shrugging is the joke.
"""
import os
from pathlib import Path

TEXT = "session expired 4 seconds before you hit submit. no, we didn't save the form. why would we"
MAX_CHARS = 199


def main() -> None:
    if not 1 <= len(TEXT) <= MAX_CHARS:
        raise SystemExit(f"entry must be 1-{MAX_CHARS} chars, got {len(TEXT)}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(target.read_text(encoding="utf-8"))
    print(f"chars: {len(TEXT)}")


if __name__ == "__main__":
    main()
