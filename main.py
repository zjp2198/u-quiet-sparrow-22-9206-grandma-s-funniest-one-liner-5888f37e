#!/usr/bin/env python3
"""Grandma's Funniest One-Liner entry.

Writes one line: a text a grandma would send. She has mentioned to
the neighbor that her grandchild is single and handy, and now the
neighbor's lamp breaks every Sunday. Deterministic, standard
library only.
"""
import os
import sys

# Revised from a looser draft ("I told the neighbour you are single
# and handy, dear, and her lamp has started breaking every
# Sunday."): "you're" is how she texts where "you are" is how she
# writes a letter, "now breaks" does the work of "has started
# breaking", and splitting it in two gives the second sentence its
# drum roll so the implication -- the lamp is fine, the neighbor is
# interested, Sunday is an appointment -- lands sooner.
LINE = (
    "I told the neighbor you're single and handy, dear. "
    "Her lamp now breaks every Sunday."
)


def main() -> None:
    # Gate self-check: one line, 1-120 characters, not blank.
    assert 1 <= len(LINE) <= 120 and LINE.strip() and "\n" not in LINE
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
