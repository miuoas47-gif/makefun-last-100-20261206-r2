"""Entry for make.fun's "What You'd Do With Your Last $100" bounty.

Writes exactly one line of text to $MAKEFUN_OUTPUT_DIR/entry.txt:
a plan for the last $100 that turns it into a small business instead
of spending it away.
"""

import os

ANSWER = (
    "I'd spend my last $100 on a secondhand espresso machine, a bag of "
    "beans, and a hand-painted sign, then sell four-dollar coffees to "
    "everyone who told me to save it until the hundred becomes a thousand."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ANSWER + "\n")


if __name__ == "__main__":
    main()
