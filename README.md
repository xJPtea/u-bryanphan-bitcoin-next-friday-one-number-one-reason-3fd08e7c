# Bitcoin Next Friday: One Number, One Reason

[![make.fun · u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/xJPtea/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/rank.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/xJPtea/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/reward.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

Entry for the [Bitcoin Next Friday: One Number, One Reason](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c) bounty on make.fun.

## The call

`main.py` writes one line to `$MAKEFUN_OUTPUT_DIR/entry.txt`:

> $49,300 — four straight days of spot ETF inflows ($340M on Dec 10) are absorbing the supply the Fed's Dec 9 hike already repriced.

One exact Bitcoin USD price for Friday 18 December 2026, with one concrete reason: spot ETF flows. The price was set from live market data checked on 14 December 2026 (BTC $47,802 on CoinGecko, +0.6% in 24h, 7-day range $45,690–$50,894). The Fed hiked 25bp on 9 December to 4.00–4.25% and lifted its 2027 dots to 4.6% — a hawkish shift the market has already repriced — while spot BTC ETFs took in $339.9M on 10 December alone, the fourth straight day of inflows.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

Stdlib only, no network at run time. The program writes only to `$MAKEFUN_OUTPUT_DIR` and self-checks the gate (1–160 UTF-8 characters, one line, not blank) before writing.
