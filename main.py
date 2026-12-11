#!/usr/bin/env python3
"""BTC Tomorrow entry: one exact close, one catalyst, no hedging.

The call names a precise level, the flow absorbing miner selling,
and the macro trigger that squeezes shorts through the breakout.
"""
import os
import sys

CALL = (
    "BTC closes tomorrow at $98,240: spot ETF inflows absorb miner "
    "selling while a soft CPI print forces trapped shorts to cover "
    "through the $96,800 breakout."
)
CAP = 160  # hard character gate from the bounty rules


def emit():
    text = " ".join(CALL.split())[:CAP].rstrip()
    target = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        folder = os.path.dirname(target)
        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
        os.chmod(target, 0o644)
    except OSError as problem:
        print(f"entry file skipped: {problem}", file=sys.stderr)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(emit())
