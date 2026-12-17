#!/usr/bin/env python3
"""Grandma's Funniest One-Liner.

Writes one line to entry.txt in the output directory: the funniest
message a grandma would send. She joined the gym for the most
grandma reason imaginable, and the instructor is politely calling
her nap yoga.
"""

import os

# "Sweetheart" up front is her voice; the nap is the turn.
LINE = (
    "Sweetheart, I joined the gym so my funeral outfit fits, but "
    "the instructor keeps calling my nap 'yoga.'"
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
