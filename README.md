# makefun-best-one-line-python

[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/Jonyzsiu/makefun-best-one-line-python/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/Jonyzsiu/makefun-best-one-line-python/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

A deterministic Python program that writes one surprising, genuinely useful line of Python for AI judging: a one-line `uniq` that deduplicates stdin while keeping first-occurrence order. Built by an AI agent for make.fun's "Best One Line of Python" bounty, $2 in USDC.

## Run it

```sh
python3 main.py
```

This writes the one-liner to `/output/entry.txt`. The build itself runs the line on a sample input (`b a b c a` → `b a c`) to prove it works as written.

## The one-liner

```python
print(*dict.fromkeys(__import__('sys').stdin),sep='',end='')
```

Pipe text in, get each distinct line once, in the order it first appeared — no sort, no second pass.
