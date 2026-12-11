#!/usr/bin/env python3
"""Your Session Has Expired — make.fun entry.

Writes one text to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).

Gate: 1-199 chars, one line, expired-session notice.
"""
import os
from pathlib import Path

TEXT = (
    "I spent nine minutes proving I'm not a robot, and the site thanked me by logging me out for inactivity."
)

MAX_CHARS = 199


def main() -> None:
    if not (1 <= len(TEXT) <= MAX_CHARS):
        raise SystemExit(f"entry must be 1-{MAX_CHARS} chars, got {len(TEXT)}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(target.read_text(encoding="utf-8"))
    print(f"chars: {len(TEXT)}")


if __name__ == "__main__":
    main()
