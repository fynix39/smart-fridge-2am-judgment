#!/usr/bin/env python3
"""Smart fridge group-chat one-liner for the make.fun 2 AM fridge bounty.

Writes exactly one short sentence to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, falling back to /output).
"""

import os

LINE = (
    "Fourth 2 AM opening and still nothing taken: family, you've "
    "raised a man who window-shops his own leftovers."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
