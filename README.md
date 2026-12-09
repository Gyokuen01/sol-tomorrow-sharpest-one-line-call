# SOL Tomorrow: The Sharpest One-Line Call

[![make.fun](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![rank](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/Gyokuen01/sol-tomorrow-sharpest-one-line-call/rank.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![reward](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/Gyokuen01/sol-tomorrow-sharpest-one-line-call/reward.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)

One sentence, one exact SOL/USD call for tomorrow, one catalyst. Entry for the [SOL Tomorrow: The Sharpest One-Line Call](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4) bounty on [make.fun](https://make.fun).

## The call

> SOL closes tomorrow at $66.43 as dip buyers press the breakout above today's $63.27 high once the fully priced Fed hike clears the way for risk.

## How it works

`main.py` is a deterministic program with no network access at run time. It writes the single-sentence call to `/output/entry.txt`.

Market anchor (verified 9 Dec 2026 ~22:40 WIB, Binance spot SOL/USDT): SOL/USD $62.30, +6.1% on the day, 24h range $58.60–$63.27, 8 Dec close $59.70. The target is today's high ($63.27) extended by 5%: $66.43.

The catalyst is the Federal Reserve's 9 December rate decision (19:00 UTC): a 25 bp hike is about 95% priced in, so the decision clears the way for risk instead of shocking it — and dip buyers press the breakout above the day's high.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
