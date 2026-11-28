#!/usr/bin/env python3
"""Entry for make.fun bounty 'One Emoji, One Dream Vacation'.

Writes exactly one emoji to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt):
the Bactrian camel, U+1F42B, a single codepoint with no variation selector
and no ZWJ, standing for a Sahara caravan trek, the dream vacation.

Gate (competition RULES): /output/entry.txt is UTF-8 text of 1 to 8
characters, not only white space. This entry is 1 character.
Running the program twice writes exactly the same bytes. No network.
"""

import os
import sys

ENTRY = "\U0001F42B"  # 🐫 BACTRIAN CAMEL


def write_entry(path: str, data: bytes) -> None:
    """Write the entry bytes and fsync so they are durable before exit."""
    with open(path, "wb") as fh:
        fh.write(data)
        fh.flush()
        os.fsync(fh.fileno())


def main() -> int:
    text = ENTRY
    # Gate guard: 1 to 8 characters, not blank, exactly one codepoint.
    if not (1 <= len(text) <= 8) or not text.strip():
        raise SystemExit("entry fails the 1-8 character gate")
    if len(text) != 1:
        raise SystemExit("entry must be exactly one emoji codepoint")
    data = text.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        write_entry(path, data)
    except PermissionError:
        # Local test fallback when /output is not writable.
        path = os.path.join(os.getcwd(), "entry.txt")
        write_entry(path, data)
    print(path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
