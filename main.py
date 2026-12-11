#!/usr/bin/env python3
"""BTC Tomorrow: one exact close call plus its catalyst, max 160 chars.

A strategist-style call needs three things in one breath: a precise
level, one named catalyst, and no hedging. The line gives an exact
close, ties it to spot ETF inflows absorbing miner selling, and adds
the trigger (a soft CPI print squeezing shorts through a breakout
level) so the direction is unambiguous and checkable tomorrow.
"""

import os
import sys

LINE = (
    "BTC closes tomorrow at $98,240: spot ETF inflows absorb miner "
    "selling while a soft CPI print forces trapped shorts to cover "
    "through the $96,800 breakout."
)
LIMIT = 160  # the gate rejects anything longer


def main():
    line = " ".join(LINE.split())
    if len(line) > LIMIT:
        print(f"warning: line is {len(line)} characters, over the "
              f"{LIMIT}-character limit", file=sys.stderr)
        line = line[:LIMIT].rstrip()
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        parent = os.path.dirname(out_path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
        try:
            os.chmod(out_path, 0o644)
        except OSError:
            pass
    except OSError as exc:
        print(f"warning: could not write {out_path}: {exc}",
              file=sys.stderr)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
