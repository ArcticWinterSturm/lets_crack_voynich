"""
Does the first glyph of a line reach across the line, or only to the word next to it?

In parts_given_states.py (FAKTA I57) the first glyph of the line told nothing of the starts of the words of
the line in hands 2 and 3, and a little in hand 1: +0.5 to +1.1 points with the page held, in all five forms.
The first glyph of the line is also the first glyph of the first word, and the end of that word sets the
start of the second word (the seam). A setting of the line would tell of every word of the line alike; a
chain through the first word would tell of the second word and fade.

Measure   That of parts_given_states.py for the start of the word and the state "first glyph of the line":
          the share guessed right with the state minus the same with the starts dealt anew (DEALS times), in
          points; the spread of the dealt ones, and how many of them come as high. Three nulls:
          page          the starts dealt anew inside the page (as in I57), all words but the first;
          page, place   inside the page and the place of the word in the line, for the second word alone,
                        the third alone, and the fourth and further. The first run of this script dealt the
                        starts over all places and picked the place afterwards, which is no fair null: the
                        second word has starts of its own (review of 7 Oct 2026);
          page, seam    inside the page and the last glyph of the word before: the chain put to the test
                        directly. What the first glyph of the line still tells with the seam held is not
                        the seam.
Planted   In the starts dealt anew inside the page, a rule that gives every rest one start for every first
          glyph of the line, in a quarter of the words (of all places): what a setting of the line would
          show under each null.
Text      Five forms; hand 1, and hands 2 and 3 together for comparison. Lines that open a paragraph left
          out. In the cut forms the "second word" is at times a piece of the first written word.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/line_glyph_reach.py > line_glyph_reach_run.txt
"""

from __future__ import annotations

import random
import statistics
import state_kinds
import state_groups
import parts_given_states as parts

DEALS = 40
STATE = "first glyph of the line"
SHARE = 0.25
HANDS = ("1", "23")
ALL = ("1", "2", "3", "4")
PLACES = (("the second word", ("1",)), ("the third word", ("2",)), ("the fourth word and further", ("3", "4")))


def main() -> None:
    rng = random.Random(5)
    print(f"the start of a word guessed with the first glyph of the line: points above the starts dealt anew | spread of the {DEALS} dealt | in spreads | dealt as high")
    for form, layers in state_kinds.FORMS:
        for hands in HANDS:
            lines = state_groups.text(layers, hands)
            words = [keyed(parts.seen(line, "start")) for line in lines]
            print(f"\n##### {form}, hands {hands}")
            report("manuscript", words, rng)
            if form in ("as written", "standing words"):
                report(f"planted: a rule by the first glyph of the line in {SHARE:.0%} of the words", parts.ruled(words, STATE, SHARE, rng), rng)


def keyed(line: list[parts.Seen]) -> list[parts.Seen]:
    for word in line:
        word.states["page, place"] = word.states["page"] + "/" + ("3" if word.states["place in the line"] in ("3", "4") else word.states["place in the line"])
        word.states["page, seam"] = word.states["page"] + "/" + word.states["last glyph before"]
    return line


def report(name: str, words: list[list[parts.Seen]], rng: random.Random) -> None:
    print(f"  {name}")
    row("all words but the first, dealt inside the page", words, ALL, "page", rng)
    row("the same, dealt inside the page and the seam", words, ALL, "page, seam", rng)
    for label, places in PLACES:
        row(f"{label}, dealt inside the page and the place", words, places, "page, place", rng)
    for label, places in PLACES:
        row(f"{label}, dealt inside the page and the seam", words, places, "page, seam", rng)


def row(label: str, words: list[list[parts.Seen]], places: tuple[str, ...], inside: str, rng: random.Random) -> None:
    true = 100 * parts.guessed(chosen(words, places), STATE)[1]
    null = [100 * parts.guessed(chosen(parts.anew(words, rng, inside), places), STATE)[1] for _ in range(DEALS)]
    spread = statistics.pstdev(null)
    print(f"    {label:62} {sum(len(line) for line in chosen(words, places)):6} words  {true - statistics.mean(null):+5.2f} | {spread:4.2f} | {(true - statistics.mean(null)) / spread:+5.1f} | {sum(1 for value in null if value >= true)}", flush=True)


def chosen(words: list[list[parts.Seen]], places: tuple[str, ...]) -> list[list[parts.Seen]]:
    return [[word for word in line if word.states["place in the line"] in places] for line in words]


if __name__ == "__main__":
    main()
