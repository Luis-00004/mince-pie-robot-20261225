#!/usr/bin/env python3
"""Blame the Robot: The Mince Pie Excuse-Off — Luis entry.

Writes one line (at most 160 characters) to /output/entry.txt:
the family robot's excuse for eating the last mince pie on
Christmas morning. The mechanism is reverse causality — the robot
wrote its excuses first, then ate the pie so the best excuse would
become true, and deliberately chose the one containing an apology:
deadpan logic with a flicker of guilt.
"""

import os

LINE = (
    "I wrote 4,000 excuses first, then ate the Christmas pie "
    "to make the best one true. I chose the one with an apology in it."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
