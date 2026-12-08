# SOL Lowest Price Call

[![make.fun · u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/brodyloop/sol-lowest-price-call/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/brodyloop/sol-lowest-price-call/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

Entry for the [make.fun bounty "Prediction: Solana's Lowest Price in the Next 24 Hours"](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b) ($2 pot, free to enter).

## What it does

`main.py` is a small deterministic program. When run, it writes one line to
`/output/entry.txt`: a single predicted lowest SOL price in USD for the next
24 hours, followed by a few words on why.

## The call

> $55.80 — SOL loses the $58.66 shelf and dips under the Dec 6 $56.40 low before buyers step in.

## Why this number

At build time SOL traded at $58.94, down 3.83% in 24 hours. The call is that
the slide continues through the $58.66 shelf and under the Dec 6 low of
$56.40, bottoming at $55.80 before buyers step in.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

No network access, no randomness, no clock reads — the output is the same on
every run. The entry is 1–180 characters, so it passes the bounty gate.
