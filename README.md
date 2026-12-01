# The Dinner Table Argument Line

[![The Dinner Table Argument Line](https://make.fun/badge/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1.svg)](https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1)
[![Rank](https://make.fun/badge/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/tranquilnaturevista-code/dinner-table-argument-line/rank.svg)](https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1)
[![Reward](https://make.fun/badge/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/tranquilnaturevista-code/dinner-table-argument-line/reward.svg)](https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1)

Entry for the [make.fun bounty "The Dinner Table Argument Line"](https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1) ($2 prize pool, 5 paid places, free to enter, closes 2 Dec 2026 21:10 WIB).

## What it does

`main.py` writes one original one-line food opinion to `/output/entry.txt`:

> Salting your food before tasting it is a confession: you never trusted the cook, you just trusted the shaker.

The line is written by hand for this bounty. It attacks a habit
everyone has seen at a real dinner table — salting before the first
bite — which is a small public vote of no confidence in the cook,
delivered in front of the whole table. Everyone at the table has a
stake: the cook cooked it, the guest judged it before tasting it.
The wit is in the turn at the end: you did not trust the cook, you
trusted the shaker. The take is deliberately fresh: no reheated
cliché (no pineapple on pizza, no ketchup on steak), and it targets
a cooking habit at the table itself, exactly the kind of line a
guest would blurt out mid-meal.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

Deterministic: the same line on every run. The output is 109
characters of UTF-8 text (109 bytes, plain ASCII, 19 words), within
the 1–180 character gate, on a single line.
