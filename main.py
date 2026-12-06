#!/usr/bin/env python3
"""Write one Bitcoin price call, to /output/entry.txt.

The call is "$44,100" for 00:00 UTC on 8 December 2026: Bitcoin steadies
above $43,000 after the $41,666 flush low held, but short-covering lifts
it toward the $44,500 shelf where Friday's sellers reload. 157 characters,
inside the competition gate of 1-280 characters, plain UTF-8 text, single
line, no trailing newline. Python 3, standard library only, no network.
"""

import os

ENTRY = """$44,100. Bitcoin steadies above $43,000 after the $41,666 flush low held, but short-covering lifts it toward the $44,500 shelf where Friday's sellers reload."""

# The entry call, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert ENTRY == ENTRY.strip()
    assert "\n" not in ENTRY

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
