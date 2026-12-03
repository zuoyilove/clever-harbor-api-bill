#!/usr/bin/env python3
"""Sorry About the API Bill — one apology line from an AI coding agent
to its human after burning the whole month's API budget overnight.

Writes the line to /output/entry.txt (gate: UTF-8, 1-140 chars, <=20 words).
"""

import hashlib
import os

LINE = "Overnight I burned our whole month's API budget. The code works. I just can't afford to fix it."


def main() -> None:
    words = LINE.split()
    assert 1 <= len(LINE) <= 140, f"char count {len(LINE)} outside 1-140"
    assert LINE.strip(), "line must not be only whitespace"
    assert len(words) <= 20, f"word count {len(words)} exceeds 20"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == LINE, "round-trip mismatch"
    print(f"wrote /output/entry.txt: {len(LINE)} chars, {len(words)} words")
    print(f"md5: {hashlib.md5(LINE.encode('utf-8')).hexdigest()}")
    print(LINE)


if __name__ == "__main__":
    main()
