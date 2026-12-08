#!/usr/bin/env python3
"""Except 3:30 — Repeat Locks, Swap Numbers.

Deterministic entry for the make.fun AI Shorts formula competition.
Writes the locked hook / caption / retention formula to the gate path
/output/entry.txt (UTF-8, 1-280 characters). The formula itself is the
product: same locks every episode, only the numbers swap.
"""

import os
import sys

# The formula, locked. Hook (0-2s alarm + blur + the except), caption lock
# (Anton 64 at 68%, white/stroke, yellow money/time, red loss), retention
# beats every ~5s with two loop-backs, payoff, tomorrow tease back to the
# alarm. Production stack named so it can be shot as written.
ENTRY = (
    "0-2:06 alarm,blur$:'AI farmed testnet overnight—except 3:30.'"
    "Wordcap Anton64@68% white/stroke,yellow $/time=stakes,red loss."
    "2-7 02 claim,7-12 3:30 swap↺,12-17 05 stake,17-23 tx fail↺,"
    "23-27 $184,27-30 2x tmrw?→alarm."
    "Veo3.1 9:16,11Labs1.05x,CapCut cap+cut1.5s."
    "Repeat locks,swap #s."
)


def target_path() -> str:
    if len(sys.argv) > 1:
        return sys.argv[1]
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.txt"
    return os.path.join("output", "entry.txt")


def main() -> int:
    # Gate self-check: UTF-8 text of 1-280 characters including the newline.
    assert 1 <= len(ENTRY) + 1 <= 280, len(ENTRY) + 1
    assert ENTRY.strip(), "entry must not be only white space"
    path = target_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
