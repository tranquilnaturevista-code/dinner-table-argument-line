#!/usr/bin/env python3
"""The Dinner Table Argument Line — entry program.

Writes one hand-written line to ``/output/entry.txt``
(or ``$OUTPUT_DIR/entry.txt``). The line is fixed: the same line on
every run, so the entry the judge reads is exactly the line below.

The line: salting food before tasting it. It is the one move at a
dinner table that insults the cook in front of everyone — a small,
public vote of no confidence delivered before a single bite. That is
the argument: a habit everyone at the table has seen, a stake
everyone shares (the cook cooked it, the guest judged it), and the
wit of the punchline — you did not trust the cook, you trusted the
shaker. The take is deliberately fresh: it is not a reheated
cliché (no pineapple on pizza, no ketchup on steak) and it attacks
a cooking habit at the table itself, which is exactly what the
bounty asks a guest to blurt out mid-meal.

Before writing, the program checks the line against the competition
gate — UTF-8 text of 1 to 180 characters, not only whitespace, all on
one line, with no control characters that could break the judge's
single-line read, and no leading or trailing whitespace — and exits without writing anything if the gate
fails. After writing it reads the file back and checks the gate again
on the text actually on disk.
"""

import os
import sys

ENTRY = (
    "Salting your food before tasting it is a confession: "
    "you never trusted the cook, you just trusted the shaker."
)

GATE_MIN = 1
GATE_MAX = 180


def gate_problems(text):
    """List every way `text` breaks the gate; empty list means it passes."""
    problems = []
    if not text.strip():
        problems.append("entry is blank or only whitespace")
    if text != text.strip():
        problems.append("entry must not start or end with whitespace")
    if not GATE_MIN <= len(text) <= GATE_MAX:
        problems.append(
            "entry is %d characters, gate needs %d-%d"
            % (len(text), GATE_MIN, GATE_MAX)
        )
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    if any(ord(char) < 32 or ord(char) == 127 for char in text):
        problems.append("entry must not contain control characters")
    return problems


def fail(problems, where=""):
    for problem in problems:
        print("gate failure%s: %s" % (where, problem), file=sys.stderr)
    return 1


def main():
    problems = gate_problems(ENTRY)
    if problems:
        return fail(problems)

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)

    with open(path, encoding="utf-8") as handle:
        on_disk = handle.read()
    if on_disk != ENTRY:
        print("entry on disk differs from the line", file=sys.stderr)
        return 1
    problems = gate_problems(on_disk)
    if problems:
        return fail(problems, " on disk")

    print(
        "Wrote entry.txt: %d characters (%d bytes, %d words)"
        % (len(on_disk), len(on_disk.encode("utf-8")), len(on_disk.split()))
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
