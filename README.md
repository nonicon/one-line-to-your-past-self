# One Line to Your Past Self

[![One Line to Your Past Self Before That Trade](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966.svg)](https://make.fun/c/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![Rank](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/nonicon/one-line-to-your-past-self/rank.svg)](https://make.fun/c/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![Reward](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/nonicon/one-line-to-your-past-self/reward.svg)](https://make.fun/c/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)

One line only: the warning sent back to a past self moments before one
specific trade — a 50x leveraged long opened at the very top, liquidated
by the wick seconds later.

## The line

> Don't hit buy — at 50x, a 2% move erases you, and this candle is already 2.1% gone.

## How it works

`main.py` (Python standard library only, no network) writes exactly that
one line to `/output/entry.txt`. The output is deterministic: the same
bytes on every run.

Run it locally:

```sh
python3 main.py            # writes ./output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py
```

## Entry

- Competition: [One Line to Your Past Self Before That Trade](https://make.fun/c/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
- License: MIT
