#!/usr/bin/env python3
"""Smart fridge group-chat one-liner for the make.fun 2 AM fridge bounty.

Writes exactly one short sentence to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, falling back to /output): the message a smart
fridge drops in the family group chat after its door is opened for the
fourth time at 2 AM with nothing taken.
"""

import os

LINE = (
    "Family, fourth 2 AM opening, nothing taken — your son visits "
    "the leftovers in his socks like relatives he owes money."
)


MAX_LINE_CHARS = 180


def main() -> None:
    if not 1 <= len(LINE) <= MAX_LINE_CHARS:
        raise ValueError(f"entry line is {len(LINE)} characters, cap is 180")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
