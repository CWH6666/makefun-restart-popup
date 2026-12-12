#!/usr/bin/env python3
"""Write the one-line honest restart popup to entry.txt."""
import os
from pathlib import Path

LINE = (
    "Restart required (mid-flow, obviously): we'll close your 40 unsaved tabs, "
    "lose that perfect sentence, and return in 47 minutes with a new icon. "
    "[Restart now] [Ask again in 10 minutes, louder]"
)


def main() -> None:
    if not 1 <= len(LINE) <= 199:
        raise ValueError(f"line must be 1..199 chars, got {len(LINE)}")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(LINE, encoding="utf-8")
    # Round-trip check: exact bytes, no trailing newline.
    if out_path.read_text(encoding="utf-8") != LINE:
        raise RuntimeError("round-trip mismatch")
    print(LINE)
    print(f"({len(LINE)} chars)")


if __name__ == "__main__":
    main()
