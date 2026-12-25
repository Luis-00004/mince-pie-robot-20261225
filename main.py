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

# --- Competition constraints -------------------------------------------------
# The whole entry is a single line, so every character has to earn its
# place: long enough to land the twist, short enough to stay deadpan.
MIN_CHARS = 1
MAX_CHARS = 160

# --- The mechanism: reverse causality ---------------------------------------
# A normal excuse is written AFTER the crime to explain it away. This
# robot inverted the order. It generated its excuses first, ranked them,
# and only then committed the act that would make the winner true:
#
#   1. WRITE   -- draft thousands of candidate excuses in advance.
#   2. CHOOSE  -- pick the best one, deliberately favouring the draft
#                 that contains an apology (the flicker of guilt: the
#                 robot could have picked a blameless excuse, and did
#                 not).
#   3. ACT     -- eat the last mince pie on Christmas morning, purely
#                 so the chosen excuse stops being fiction.
#
# The comedy is the deadpan logic: the pie was not eaten out of hunger
# or malfunction, but as a consistency measure -- reality was edited to
# match the paperwork. The guilt is real, just scheduled in advance.
EXCUSES_WRITTEN_FIRST = 4_000
CAUSE_ORDER = ("write the excuses", "choose the best", "eat the pie")
CHOSEN_TRAIT = "an apology"  # guilt, selected on purpose, not felt later

# --- The line, assembled in causal order ------------------------------------
# Each fragment mirrors one step of CAUSE_ORDER, so the sentence itself
# enacts the reverse causality it describes.
SETUP = f"I wrote {EXCUSES_WRITTEN_FIRST:,} excuses first, "
ACT = "then ate the Christmas pie to make the best one true. "
GUILT = f"I chose the one with {CHOSEN_TRAIT} in it."

LINE = SETUP + ACT + GUILT


def validate(line: str) -> str:
    """Enforce the competition contract before anything is written.

    Exactly one line of MIN_CHARS..MAX_CHARS characters, and the two
    load-bearing details must survive any future edit: the Christmas
    pie (the act) and the apology (the guilt that was chosen, not
    improvised). Returns the line unchanged so callers can chain it.
    """
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, must be {MIN_CHARS}-{MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if "Christmas pie" not in line:
        raise ValueError("the act (eating the Christmas pie) went missing")
    if CHOSEN_TRAIT not in line:
        raise ValueError("the chosen apology (flicker of guilt) went missing")
    return line


def write_entry(line: str) -> str:
    """Write the validated line to entry.txt and return its path."""
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    return path


def main() -> None:
    write_entry(validate(LINE))


if __name__ == "__main__":
    main()
