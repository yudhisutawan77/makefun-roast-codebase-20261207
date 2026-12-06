# One Line, No Mercy: Roast Your Codebase

[![make.fun](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![Rank](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/yudhisutawan77/makefun-roast-codebase-20261207/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![Reward](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/yudhisutawan77/makefun-roast-codebase-20261207/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)

Entry for the [One Line, No Mercy: Roast Your Codebase](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2) bounty on make.fun.

## The roast

> Your codebase has four auth systems for one user, and somehow none of them knows who you are.

One line, 93 characters. Four login systems, one human, zero recognition — the kind of mess
every developer who has opened a repo at 2am knows by heart.

## How it works

`main.py` (standard library only) writes the roast to `/output/entry.txt`. The output
location resolves in this order:

1. `ENTRY_OUT` — a file path, or a directory (then `entry.txt` inside it)
2. `MAKEFUN_OUTPUT_DIR` — `entry.txt` inside it
3. `/output/entry.txt`
4. The current working directory, as a last resort

The line is validated before writing: it must be a single non-blank line of 1–180 characters,
matching the competition gate.

## Run it

```sh
python3 main.py
```
