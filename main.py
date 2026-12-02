#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line - a one-line entry for the make.fun
bounty u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624.

Writes one line of sales pitch (at most 199 characters) to
/output/entry.txt, exactly the same bytes on every run.
"""

import os

LINE = (
    "This isn't ice for sale - it's your home, bought back before the sun "
    "finishes repossessing it: the same glacier, colder, in the only size "
    "that matters, 'still here.'"
)


def write_entry() -> str:
    """Write LINE to the entry file and return the path used."""
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    return path


def main() -> None:
    assert 1 <= len(LINE) <= 199, "entry must be 1 to 199 characters"
    write_entry()


if __name__ == "__main__":
    main()
