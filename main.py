"""Session expired, form gone, one line about it. Gate: max 199 chars."""

import os
from pathlib import Path

TEXT = "session expired 4 seconds before you hit submit. no, we didn't save the form. why would we"
GATE = 199


def main() -> None:
    if len(TEXT) > GATE:
        raise SystemExit(f"{len(TEXT)} chars breaks the {GATE} gate")
    dest = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)
    print(f"length {len(TEXT)}")


if __name__ == "__main__":
    main()
