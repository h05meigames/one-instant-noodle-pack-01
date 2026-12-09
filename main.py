# one-instant-noodle-pack-01 — "One Instant Noodle Pack, One Genius Upgrade"
# Python 3 stdlib-only. Writes ONE original, vivid sentence to
# $MAKEFUN_OUTPUT_DIR when set, else /output, else ./output (local
# fallback). NEVER writes into the repo: writing into the repo exits 1
# in the sandbox grader.
# Deterministic: the same bytes on every run.
#
# Gate (from the official kit competition.yaml / RULES.txt):
#   - /output/entry.txt is UTF-8 text, 1-180 characters, not only whitespace
#   - one single sentence, the upgrade itself, no setup or explanation
#
# v1 — angle: black garlic oil (mayu): toast garlic in oil until black
# and smoky, drizzle the dark oil over the bowl. One concrete,
# kitchen-tested upgrade, not a list, not "add an egg", not the
# miso-butter of one-pack-noodle-bowl-01, not the scallion oil of
# one-packet-one-genius-upgrade-01.
#   "Toast garlic in oil until black and smoky, then drizzle the glossy
#   black oil over the noodles — the broth turns deep and roasty, the
#   strands gleam, every slurp tastes of smoke and fire."
#   v1 is 185 characters — FIVE OVER the 180 gate, so it would fail the
#   gate outright and never be judged. It also has a craft defect:
#   "smoke and fire" is the wrong payoff — black garlic oil is smoky
#   and nutty-bitter, not fiery; "fire" promises heat the oil does not
#   deliver, and "every slurp tastes of" tells instead of showing.
#
# REVISED v2 — fixes both defects, 172 characters:
#   (1) under the cap with 8 characters to spare (172 + newline = 173);
#   (2) the payoff is now three concrete sensations in the bowl itself:
#   deep roasty broth (taste), strands gleaming dark gold (sight),
#   smoky and nutty slurps (taste) — the food-writer half of the brief,
#   earned by the technique rather than by a simile.
#   Kept from v1: the single upgrade (black garlic oil), the toast-until-
#   black heat cue, and the drizzle as the moment the bowl transforms.
#   Dropped: "glossy" (the dark-gold gleam already carries the shine).

import os
import sys

# The entry sentence — the single upgrade, exactly as judged.
# GATE: /output/entry.txt must be UTF-8, 1–180 characters, one sentence.
# This sentence is 172 characters (8 to spare); do not lengthen it past
# 180 or the grader rejects the entry before judging. write_entry()
# enforces the gate below so an accidental over-long edit fails loudly
# instead of shipping a disqualified entry.
ENTRY_SENTENCE = (
    "Toast garlic in oil until black and smoky, then drizzle the oil "
    "over the noodles — the broth turns deep and roasty, the strands "
    "gleam dark gold, each slurp smoky and nutty."
)


def write_entry(directory):
    if len(ENTRY_SENTENCE) > 180 or not ENTRY_SENTENCE.strip():
        raise ValueError("entry violates the 1–180 character gate")
    os.makedirs(directory, exist_ok=True)
    with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_SENTENCE + "\n")


def main():
    preferred = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        write_entry(preferred)
    except (OSError, PermissionError):
        write_entry(os.path.join(os.getcwd(), "output"))


if __name__ == "__main__":
    main()
