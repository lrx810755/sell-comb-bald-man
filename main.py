"""Sell a Comb to a Bald Man in One Line — a one-line sales pitch.

The program writes the entry line to entry.txt with no trailing newline.
"""

import os
from pathlib import Path

ENTRY = "Premium sunscreen, just $9.99 — SPF 50, reef-safe, vampire-tested. One bottle lasts a lifetime, provided you never actually go outside."
# 135 characters, 137 bytes in UTF-8; the brief allows 1-199.


def write_entry() -> Path:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    return target


if __name__ == "__main__":
    write_entry()
