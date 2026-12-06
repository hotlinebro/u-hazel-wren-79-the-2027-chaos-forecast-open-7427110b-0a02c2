#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — one-line forecast of how chaotic the
2027 economic crisis will be. Stdlib only; writes /output/entry.txt."""

import os

ENTRY = (
    "March 2027: the corner shop's bread shelf is empty by 9am, "
    "eggs up 340%, and the queue sighs, "
    "'We queued for this yesterday too.'"
)


def main() -> None:
    # Gate self-check: sealed scorer requires UTF-8 text of 1-140 chars,
    # not only whitespace, on one line; banned template words must stay out.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry length {len(text)} out of 1-140"
    assert "\n" not in text, "entry must be a single line"
    for banned in ("PXIO", "quoter", "swap", "claim", "$0", "claimed"):
        assert banned not in text, f"banned word in entry: {banned}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
