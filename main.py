"""make.fun entry: Sell a Comb to a Bald Man in One Line.

Writes the entry line to entry.txt.
"""

import os
from pathlib import Path

# The one-line sales pitch: 135 characters, within the 1-199 character limit.
# Verified run: entry.txt is exactly 137 bytes, no trailing newline.
LINE = 'Premium sunscreen, just $9.99 — SPF 50, reef-safe, vampire-tested. One bottle lasts a lifetime, provided you never actually go outside.'


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
