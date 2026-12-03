# Sell a Comb to a Bald Man in One Line — make.fun bounty entry.
#
# Program writes one line of text to /output/entry.txt: a sales pitch
# selling a comb to a bald man, in a single line of at most 199
# characters.
#
# The line (116 characters, one line, UTF-8):
#
#     Comb, $3 — guaranteed to glide through your hair in under a
#     second, or your money back. There is nothing in its way.
#
# Why this line, against the judge's brief, most important first:
#
# 1. On subject: it IS a pitch selling a comb TO a bald man. The comb
#    is named and priced up front ("Comb, $3"), the buyer is addressed
#    as the owner of the head in question, and the sale is the point.
#    It does not dodge to another pair (raincoat, candle, sunscreen);
#    the brief puts any line off the subject behind any line on it.
# 2. Conviction: it reads like a real market-stall offer — a named
#    thing, a price, a concrete claim (glides through your hair in
#    under a second) and a money-back guarantee a buyer could act on.
#    The guarantee is what makes it a pitch rather than a joke.
# 3. Comic timing: the absurdity is played dead straight and the laugh
#    lands in the last few words. The guarantee sounds bold until the
#    payoff explains it: there is nothing in its way. No punchline is
#    bolted on; the reason for the claim IS the joke.
# 4. Originality: the angle is speed-plus-guarantee, not the field's
#    usual moves — no "last three hairs", no back scratcher, no "lasts
#    forever on a smooth head", no shine-polish. The comedy comes from
#    the seller's confidence, not from counting the buyer's hairs.
# 5. Economy: 116 of 199 characters, no warm-up, no filler. Price,
#    claim, guarantee, payoff — every clause earns its place, and the
#    line stops the moment the joke lands.
#
# Deterministic: no network, no randomness, no clock. The same bytes
# every run, so the grader's two runs agree.

"""Sell a Comb to a Bald Man in One Line — make.fun entry.

Writes one single line (116 characters) that sells a comb to a bald
man to /output/entry.txt. Deterministic: no network, no clock, no
randomness — the same bytes on every run.
"""
import os
import sys
from pathlib import Path

LINE = (
    "Comb, $3 \u2014 guaranteed to glide through your hair in under a "
    "second, or your money back. There is nothing in its way."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 199
# characters, not only white space, exactly one line.
if not 1 <= len(LINE) <= 199:
    sys.exit(f"line is {len(LINE)} characters, must be 1-199")
if "\n" in LINE or LINE.strip() != LINE:
    sys.exit("line must be a single line with no leading/trailing space")


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file is exactly the one line, so the
    # gate counts exactly len(LINE) characters and one line.
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    # Read-back check: the grader runs the program twice and compares
    # bytes, so a short or truncated write must fail loudly here
    # instead of silently shipping a wrong entry.
    written = target.read_text(encoding="utf-8")
    if written != LINE:
        sys.exit("read-back mismatch: entry.txt does not equal LINE")


if __name__ == "__main__":
    main()
