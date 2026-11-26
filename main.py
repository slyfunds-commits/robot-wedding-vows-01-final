#!/usr/bin/env python3
"""Final entry: Never Optimise — one-line robot wedding vows.

Writes the keeper line to /output/entry.txt. Pure stdlib; the grader is
python:3.13-slim with no site-packages.
"""
import os

LINE = "This ring is the only loop I will never optimise. I vow to run it forever, inefficiently, with you."

# Reversal test: "inefficiently, with you" redefines the loop — the inefficiency
# IS the love. The machine gives up optimisation, its core drive, at a cost.
# Punch lands in the last three words; no trailing newline in the entry.

def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 160, f"gate: {len(text)} chars"
    assert text.strip(), "gate: blank"
    assert text.endswith("with you."), "gate: punch must land in the last words"
    assert "I vow" in text, "gate: vow frame"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Self-check: read back exactly what was written.
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    assert raw == text.encode("utf-8"), "round-trip mismatch"
    print(f"wrote {len(raw)} bytes, {len(text)} chars")

if __name__ == "__main__":
    main()
