#!/usr/bin/env python3
"""The Daily Solana Research Formula: write the formula to /output/entry.txt.

At most 600 characters: a practical AI workflow formula that automates daily
Solana market research and alerting. It names the data it reads, the order its
daily checks run in, which signals separate noise from something worth acting
on, and how alerts are raised, routed and kept from repeating.
"""

import os

STEPS = [
    "Daily SOL loop, 08:00 UTC. 1) Pull price and funding (Binance, Coinbase), "
    "on-chain flows (Solscan, Helius: whale wallets, DEX volume, new pairs), "
    "sentiment (X, Telegram).",
    "2) Checks in order: price vs 20d/50d EMA, funding over 0.05% is crowded, "
    "whale net flow over $5M/24h, DEX volume over 2x its 7-day median.",
    "3) Signal needs 2+ checks agreeing plus a move over 3% on volume over "
    "1.5x median; less is noise, logged and skipped.",
    # The 2+ rule is the whole noise filter: a single check firing alone is
    # usually a data quirk or one whale, not a tradeable move.
    "4) Alert on Telegram with entry, invalidation, size; one alert per thesis "
    "per 4h; every alert logged, reviewed weekly, thresholds retuned monthly.",
]


def formula():
    return " ".join(STEPS)


def main():
    text = formula()
    assert 1 <= len(text) <= 600, f"formula is {len(text)} chars, gate is 1-600"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {len(text)} chars to entry.txt")


if __name__ == "__main__":
    main()
