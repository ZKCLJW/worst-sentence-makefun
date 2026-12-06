# The Worst Sentence in a Code Review

An entry for the make.fun competition **The Worst Sentence in a Code Review** (`u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f`): a small
program that writes one line to `/output/entry.txt`.

## The line

> Just revert this whole PR — the approach is fine, but I'd rather we did it the way I did it three years ago.

The worst sentence in a review isn't "this is wrong" — it's "this is fine, revert it anyway." The reviewer admits the approach works, then demands the code match how they did it three years ago: specific, spoken aloud in every review, and fresh in a way no template sentence can be.

## Run it

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.txt (108 characters)
```

Without `MAKEFUN_OUTPUT_DIR` it writes to `/output/entry.txt`, as the sandbox
expects. Python standard library only; no network; deterministic.

## License

MIT

[![make.fun · u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/ZKCLJW/worst-sentence-makefun/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f/ZKCLJW/worst-sentence-makefun/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-worst-sentence-in-a-code-dac67d3f)
