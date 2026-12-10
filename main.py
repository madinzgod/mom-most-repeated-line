#!/usr/bin/env python3
"""Your Mom's Most Repeated Line.

Entry for make.fun bounty u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7:
one line, at most 200 characters — the sentence your mom repeats most
often, word for word the way she says it.

The program writes exactly one line to /output/entry.txt. The gate allows
1 to 200 characters, so the line is checked before it is written.
"""

import os

ENTRY = (
    "Eat something before you leave this house, young lady, and don't tell "
    "me a granola bar in the car counts as breakfast, because it does not."
)

MAX_CHARS = 200


def main() -> None:
    if not (1 <= len(ENTRY) <= MAX_CHARS):
        raise SystemExit(f"entry is {len(ENTRY)} chars, must be 1-{MAX_CHARS}")
    if "\n" in ENTRY:
        raise SystemExit("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
