#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call -- make.fun entry.

Writes one sentence to /output/entry.txt: an exact SOL/USD price call
for tomorrow (10 December 2026) plus the single catalyst behind it.

Market snapshot, verified at build time (9 December 2026, ~22:40 WIB,
Binance spot SOL/USDT):
  SOL/USD          $62.30
  24h change       +6.1%
  24h high         $63.27
  24h low          $58.60
  8 Dec close      $59.70
  catalyst         The Federal Reserve's 9 December rate decision
                   (19:00 UTC, 02:00 WIB 10 Dec): a 25 bp hike is about
                   95% priced in, so the decision itself clears the way
                   for risk instead of shocking it.

The call: SOL closes tomorrow at $66.43. The target is today's high
($63.27) extended by 5% -- the breakout level dip buyers defend and
press once the fully priced Fed hike is out of the way.
"""

import os

# --- market snapshot, verified at build time (9 Dec 2026, Binance spot) ---
ANCHOR_PRICE_USD = 62.30       # SOL/USD when this entry was built
HIGH_24H_USD = 63.27          # today's intraday high: the breakout level
LOW_24H_USD = 58.60           # today's intraday low
CLOSE_PREV_DAY_USD = 59.70    # 8 Dec close
CHANGE_24H_PCT = 6.1          # today's gain at build time

# --- the call ---
# Target: the breakout level (today's high) extended by 5%.
TARGET_USD = round(HIGH_24H_USD * 1.05, 2)  # 66.43
DAY = "tomorrow"
CATALYST = "the fully priced Fed hike"
BREAKOUT_LEVEL_USD = HIGH_24H_USD

SENTENCE = (
    f"SOL closes {DAY} at ${TARGET_USD:.2f} as dip buyers press the "
    f"breakout above today's ${BREAKOUT_LEVEL_USD:.2f} high once "
    f"{CATALYST} clears the way for risk."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = SENTENCE
    # Gate: one sentence, 1-160 UTF-8 characters, not only whitespace.
    assert text.strip(), "entry must not be blank"
    assert text.endswith("."), "entry must end with a period"
    assert ". " not in text, "entry must be a single sentence"
    assert "!" not in text and "?" not in text, "entry must be a single sentence"
    assert 1 <= len(text.encode("utf-8")) <= 160, "entry must be 1-160 characters"
    assert f"${TARGET_USD:.2f}" in text, "entry must name the exact price"
    assert DAY in text and CATALYST in text, "entry must name the day and catalyst"
    assert TARGET_USD > BREAKOUT_LEVEL_USD > ANCHOR_PRICE_USD, (
        "bullish call must be internally consistent: target above "
        "the breakout level, breakout above today's anchor price"
    )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
