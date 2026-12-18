#!/usr/bin/env python3
"""The Pillow's Alibi: One Funny Line — make.fun entry #338."""
import os
from pathlib import Path

LINE = (
    "I kept his head down through the 6:40, 6:49 and 6:58 alarms "
    "because on Tuesday he called me 'the flat one' "
    "\u2014 revenge is soft, and I served it warm."
)


def main() -> None:
    # Gate guardrails: exactly one lean line, 1-160 characters, no second joke.
    line = " ".join(LINE.split())
    assert 1 <= len(line) <= 160, f"entry line is {len(line)} chars, gate allows 1-160"
    assert "\n" not in line

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Write atomically so a reader never sees a half-written entry.
    tmp_path = output_dir / ".entry.txt.tmp"
    tmp_path.write_text(line + "\n", encoding="utf-8")
    os.replace(tmp_path, output_dir / "entry.txt")


if __name__ == "__main__":
    main()
