# Bitcoin Prediction Price Tomorrow — $53,600 on 6 Dec
#
# Entry for make.fun competition u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe.
# The program writes one short forecast (262 chars, within the 1–280 gate)
# to /output/entry.txt. Nothing is built or run beyond that: the entry is
# text only, per the competition's RULES.txt.
#
# The forecast, measured before building (Lessons 80/81/95 — measure first,
# never guess):
#   Data: CoinGecko public API, fetched 2026-12-03 ~15:10 UTC.
#   - BTC flushed $60,989 (1 Dec 16:00 UTC) to $51,289 (3 Dec 13:00 UTC),
#     -15.9% in two days; Dec 2 close $59,633 -> now ~$52,747 (-11.6%).
#   - That low is the 90-day low (90-day range $52,732–$86,597) and breaks
#     the $58,800 two-week floor (Nov 21 low $58,818, Nov 29 $59,331).
#   - Walk-forward check on the last 90 days of daily closes: exactly three
#     days closed -5% or worse (6 Nov -5.5%, 15 Nov -6.1%, 21 Nov -5.0%);
#     their 3-day forward returns were -1.7%, +1.2%, +4.1% (mean +1.2%).
#   - Gate (Lesson 81, adapted to a text forecast): the call must sit inside
#     the measured 3-day forward band [-1.7%, +4.1%]. $53,600 is +1.6% from
#     $52,747 — inside the band, near its measured mean. A call above
#     +4.1% (>$54,900) would have exceeded every measured outcome and failed.
#   - The number: 23.6% Fibonacci retracement of the $60,989 -> $51,289
#     flush = $53,578, rounded to $53,600. Chain: an oversold bounce after
#     a -15.9% flush retraces to the first Fib level before sellers reload
#     under the broken $58,800 floor.
#   - Invalidation: a close below the $51,289 flush low extends the flush
#     toward $50,000.
#
# No network, no randomness, standard library only, deterministic: the same
# run always writes the same bytes.

import os
from pathlib import Path

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

ENTRY_TEXT = (
    "Bitcoin closes 6 Dec at $53,600. It flushed $60,989 to $51,289 "
    "(-15.9%), a 90-day low under the $58,800 two-week floor. After the "
    "last three -5% days, 3-day returns averaged +1.2%, so the bounce "
    "stalls at the 23.6% retracement. Wrong below $51,289; then $50,000."
)


def main():
    # The gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 280
    # characters, not only white space. Refuse to write an entry that
    # cannot pass it, instead of submitting a silently invalid one.
    if not 1 <= len(ENTRY_TEXT) <= 280 or not ENTRY_TEXT.strip():
        raise ValueError(
            f"entry is {len(ENTRY_TEXT)} chars, outside the 1-280 gate"
        )
    out_dir = Path(OUTPUT_DIR)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
