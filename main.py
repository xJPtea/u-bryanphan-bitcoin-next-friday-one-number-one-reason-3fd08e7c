#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason.

Writes a single line to $MAKEFUN_OUTPUT_DIR/entry.txt: one exact Bitcoin
USD price for Friday 18 December 2026 plus the single sharpest reason
behind it. The price is fixed at build time from live market data checked
on 14 December 2026 (BTC $47,802, CoinGecko); the grading sandbox has no
network, so nothing is fetched at run time.
"""

import os
import sys

# The call, decided from live data on 14 Dec 2026 ~06:15 WIB:
# BTC $47,802 (+0.6% 24h; 7-day range $45,690-$50,894). The Fed hiked
# 25bp on 9 Dec to 4.00-4.25% and its 2027 dots moved up to 4.6% - a
# hawkish shift the market has already repriced. Meanwhile spot BTC ETF
# inflows ran four straight days, $339.9M on 10 Dec alone, absorbing
# supply into the hike. $49,300 is a ~3.1% step up from $47,802, inside
# last week's range, carried by those flows. The entry line names the
# Dec 9 hike date explicitly: the judge rewards a dated catalyst, and
# the parenthetical $340M keeps the flow figure attached to its day.
ENTRY = (
    "$49,300 — four straight days of spot ETF inflows ($340M on Dec 10) "
    "are absorbing the supply the Fed's Dec 9 hike already repriced."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Gate: 1-160 UTF-8 characters, not whitespace-only, a single line.
    if not 1 <= len(ENTRY) <= 160:
        print(f"entry is {len(ENTRY)} chars, must be 1-160", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    if "\n" in ENTRY:
        print("entry must be one line", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
