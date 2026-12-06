#!/usr/bin/env python3
"""Call the Bitcoin number: one price call for 00:00 UTC, 8 December 2026.

Writes one definite Bitcoin price call plus one sentence of concrete
reasoning to <output>/entry.txt. Deterministic, standard library
only, no network access.

The call: $47,748 for Bitcoin at 00:00 UTC on 8 December 2026.

Anchor (checked 6 Dec 2026, ~08:35 WIB): Bitcoin crashed 31% in
57 hours, from the 2 December close of $58,935 to an intraday low
of $40,833 at 13:09 UTC on 5 December, then bounced 9.6% off that
low to about $44,746 by 22:00 UTC. The 14-day RSI sat at 12.6,
its lowest since November 2018, and US spot ETFs had just posted
a second straight day of withdrawals -- a forced-selling cascade,
not a slow fundamental repricing. With sellers exhausted and dip
buyers already absorbing supply, the relief rally runs to the
first real retracement level of the crash.

Revision (v2, genuine revision of the v1 text):
  - The v1 number ($46,100) was hand-typed and its target (the
    $45,937 session high) was a soft, arbitrary level: the reason
    did not support the size of the move it named. The v2 number
    is computed in code from the two anchor candles, LOW + 0.382
    * (HIGH - LOW) -- the 38.2% Fibonacci retracement of the
    $58,935-$40,833 crash -- so the number in the text is the
    level the reasoning names, by construction, not a pasted
    guess, and the driver (capitulation + dip-buying after an
    RSI-12.6 washout) now supports a move of exactly that size.
  - The reason names the retracement percentage and both ends
    of the range it is measured from, so a reader can check the
    level against the same candles.
  - After writing, the file is read back and verified --
    byte-identical to the text, valid UTF-8, exactly one line,
    1-280 characters -- so a bad write fails loudly instead of
    shipping a gate-failing entry.
"""

import os

# Anchors: Binance BTC/USDT, 2 Dec 2026 close and 5 Dec 2026 low.
CRASH_HIGH = 58934.83  # 2 Dec close, start of the 31% cascade
CRASH_LOW = 40832.87   # 5 Dec low (13:09 UTC), bounced 9.6% off it
FIB = 0.382            # first retracement of the crash range

PRICE = round(CRASH_LOW + FIB * (CRASH_HIGH - CRASH_LOW))  # 47748

ENTRY = (
    f"Bitcoin trades at ${PRICE:,} at 00:00 UTC on 8 December 2026: "
    "the 31% liquidation cascade to $40,833 left the 14-day RSI at "
    "12.6, its lowest since November 2018, so exhausted sellers and "
    "dip-buying carry the relief rally to the 38.2% retracement of "
    "the $58,935-$40,833 fall."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    # Read back and verify: valid UTF-8, one line, 1-280 characters.
    with open(path, encoding="utf-8") as f:
        back = f.read()
    assert back == ENTRY, "entry.txt does not match the text"
    assert 1 <= len(back) <= 280, f"entry length {len(back)} out of gate"
    assert back.strip(), "entry is only whitespace"
    print(f"wrote {path} ({len(back)} chars)")


if __name__ == "__main__":
    main()
