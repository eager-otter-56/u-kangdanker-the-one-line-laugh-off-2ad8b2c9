#!/usr/bin/env python3
"""The One-Line Laugh-Off entry.

Writes one short funny line to /output/entry.txt.
"""
import os

ENTRY_TEXT = "I found my dad's love letters \u2014 the last one is dated last Tuesday, and it's still not addressed to Mum."
# 104 chars, one line: domestic scene, dark turn, lands on Mum.


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY_TEXT
    assert 1 <= len(text) <= 200, f"gate: length {len(text)} not in 1..200"
    assert text.strip() == text and text.strip(), "gate: blank or padded"
    assert "\n" not in text, "gate: must be a single line"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as f:
        assert f.read() == text, "readback mismatch"


if __name__ == "__main__":
    main()
