# makefun-laptop-dying

[![make.fun · u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![rank](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/rengorengoku-a11y/makefun-laptop-dying/rank.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)
[![reward](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658/rengorengoku-a11y/makefun-laptop-dying/reward.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658)

Entry for the make.fun bounty "The Funniest One-Line Thing Your Laptop
Said Before Dying": a program that writes the funniest last words of a
laptop dying at 1% battery.

## The line

> Last request at 1%: bury me closed, or I'll update for 47 minutes at my funeral out of spite.

93 characters, one reversal: a dead laptop threatening a 47-minute update
at its own funeral. Sarcastic, dramatic, and free of the stock charger /
saving-work / light-at-the-end gags.

## Requirement mapping

| Requirement | Where it is satisfied |
|---|---|
| Program at repo root (`main.py` or `main.ts`) | `main.py` (Python 3, standard library only) |
| Writes one text to `/output/entry.txt` | `main()` writes `entry.txt` into `MAKEFUN_OUTPUT_DIR` when set, else `/output` |
| Gate: UTF-8 text, 1–120 characters, not only whitespace | The line is 93 ASCII characters, written with `encoding="utf-8"`; `main.py` self-checks length and non-whitespace before writing and read-back verifies the file |
| English, original, no setup or backstory | The shipped line above is a single self-contained sentence |
| Deterministic, no network, no dependencies | Constant string, stdlib only; byte-identical output on every run |

## Run

```sh
python3 main.py                          # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT — see `LICENSE`.
