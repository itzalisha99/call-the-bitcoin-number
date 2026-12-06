#!/usr/bin/env python3
"""Call the Bitcoin number — make.fun entry.

Writes one Bitcoin price call to /output/entry.txt: a definite price
number for 00:00 UTC on 8 December 2026 followed by one sentence of
reasoning. The number and the reasoning were researched from live
Binance BTC/USDT daily klines on 6 December 2026 (all figures below
are the verified closes): Dec 2 close $58,934.83, Dec 3 $52,853.16
(-10.3%), Dec 4 $45,500.00 (-13.9%, low exactly $42,000), Dec 5
$43,078.71 (-5.3%, low $40,832.87, bought back the same day), live
$43,767.34 at the time of writing. The crash driver is the Dec 2
NSA/CISA post-quantum warning; no quantum computer able to attack
Bitcoin exists yet (earliest plausible ~2030). Record spot-ETF
outflows of $715.6M were printed on Dec 3.

The call: $44,800 — a modest +4.0% grind off the Dec 5 close as the
panic stalls, capped below the $45,500 Dec 4 close by the ETF
outflow drag. The program is fully deterministic: the same fixed
text is written on every run, with no clock, no randomness and no
network access.
"""

import os

ENTRY = (
    "$44,800 at 00:00 UTC 8 Dec 2026. The crash is losing steam \u2014 "
    "Dec 5 fell only 5.3% after 10.3% and 13.9% down days and the "
    "$40,833 wick was bought back \u2014 so the Dec 2 post-quantum "
    "panic is spent, while record $715.6M ETF outflows cap the bounce "
    "below the $45,500 Dec 4 close."
)


def verify_written(path):
    """Read the entry back and prove it is exactly what we intended.

    The gate refuses anything outside 1-280 characters, so the
    read-back asserts the byte count as well as the exact text.
    """
    with open(path, "r", encoding="utf-8") as f:
        on_disk = f.read()
    assert on_disk == ENTRY, "entry on disk differs from ENTRY"
    assert 1 <= len(on_disk) <= 280, "entry outside the 1-280 gate"
    assert on_disk == on_disk.strip(), "entry has stray whitespace"
    print("verified %s: %d chars, exact match" % (path, len(on_disk)))


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("wrote %s (%d chars)" % (path, len(ENTRY)))
    verify_written(path)


if __name__ == "__main__":
    main()
