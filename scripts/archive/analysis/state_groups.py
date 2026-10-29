"""
Is there a wheel set by the page: a simple grouping of pages inside which the state changes what follows?

The test of the two wheels at once (state_kinds.py, FAKTA I42) had no power: nineteen sheets times five states
of the seam are too many cells. RemoteFox holds that the wheel of the page was set by something primitive
("an even sheet, move the wheel one place", "a herbal page, set it so"), and the drawn row repeats four
times. If the pages fall into a few groups by such a rule, the same test inside the groups has far fewer
cells. Here the groupings a scribe could keep without a note are tried directly.

Measure   That of state_kinds.py, with the group of the page in place of the sheet: what the last glyph of
          the word before (and the first glyph of the line) tells of the next word once the word is known,
          inside the strata made of the group and the word; and the group itself as the state (the kind
          "sheet" of the output: does the group of the page tell of the next word once the word is known).
          Against the same lines with their inner words in random order; the number is the difference in
          spreads of the scrambled.
Groups    page by two and by four (in the order of the manuscript), side of the leaf, sheet by two and by
          four, quire, kind of the page (the drawing it carries), hand, and the sheet itself for comparison.
Null      RANDOM groupings of the sheets into four groups: what a grouping with no meaning gives. A grouping
          tried counts only if it stands out of these.
Planted   A Latin text one letter per word, the table another for every pair of group and last glyph, with
          the group hidden as "page by four" and as a random grouping of the sheets into four; 0 and 25 % of
          null words. Measured with the true grouping (the power the test has when the grouping is known) and
          with the others (a wrong grouping must show nothing).
Text      Five forms; hands 2 and 3 together, and hand 1. The random groupings only in the text as written and
          in the standing words.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/state_groups.py > state_groups_run.txt
"""

from __future__ import annotations

import corpus
import label_pages
import numpy as np
import state_kinds
from dataclasses import dataclass
from table_cipher_bench import letters_of

KINDS = ("seam in sheet", "line start in sheet", "sheet")
RANDOM = 16
HANDS = ("23", "1")
WITH_RANDOM = ("as written", "standing words")
HIDDEN = ("page by four", "random")
GROUPINGS = ("page by two", "page by four", "side", "sheet by two", "sheet by four", "quire", "kind of page", "hand", "sheet")

Word = tuple[str, ...]


@dataclass
class Placed:
    """
    A line with what a grouping can be made of.
    """

    page: int
    side: str
    sheet: str
    quire: str
    picture: str
    hand: str
    start: str
    words: list[Word]


def main() -> None:
    rng = np.random.default_rng(17)
    latin = letters_of(state_kinds.PLAIN)
    state_kinds.KINDS = KINDS
    print("what the state tells of the next word once the word is known, inside the groups of pages: thousandths of a bit per pair above the null (z) | the same lines scrambled | z of the difference")
    for hands in HANDS:
        lines = text(state_kinds.FORMS[0][1], hands)
        print(f"\n##### planted in the lines of hands {hands}: {len(lines)} lines, {len({line.sheet for line in lines})} sheets, {len({line.page for line in lines})} pages")
        for hidden in HIDDEN:
            truth = random_groups(lines, rng) if hidden == "random" else groups(lines, hidden)
            for nulls in state_kinds.NULL_SHARES:
                planted = state_kinds.planted(labelled(lines, truth), latin, nulls, "sheet and seam", rng)
                print(f"\n  hidden wheel: {hidden}, nulls {nulls}")
                state_kinds.report("    the true grouping", relabelled(planted, truth), rng)
                for name in GROUPINGS:
                    if name != hidden:
                        state_kinds.report(f"    {name}", relabelled(planted, groups(lines, name)), rng)

    for form, layers in state_kinds.FORMS:
        for hands in HANDS:
            lines = text(layers, hands)
            print(f"\n##### {form}, hands {hands}: {len(lines)} lines")
            for name in GROUPINGS:
                labels = groups(lines, name)
                state_kinds.report(f"  {name} ({len(set(labels))})", labelled(lines, labels), rng)

            if form in WITH_RANDOM:
                for number in range(RANDOM):
                    state_kinds.report(f"  random four, {number + 1}", labelled(lines, random_groups(lines, rng)), rng)


def text(layers: tuple[str, ...], hands: str) -> list[Placed]:
    sheets = {name: page.sheet for name, page in label_pages.read().items()}
    order: dict[str, int] = {}
    lines: list[Placed] = []
    locus = None
    keep = False
    for token in corpus.tokens():
        order.setdefault(token.page, len(order))
        if token.kind != "P" or token.hand not in hands:
            continue

        if (token.page, token.locus) != locus:
            locus = (token.page, token.locus)
            keep = not token.opens
            if keep:
                side = "v" if "v" in token.page else "r"
                lines.append(Placed(order[token.page], side, sheets[token.page], token.quire, token.picture, token.hand, corpus.glyphs_of(token.written, True)[0], []))
        if keep:
            lines[-1].words.extend(tuple(word) for word in corpus.words_of(token, layers))

    return [line for line in lines if line.words]


def groups(lines: list[Placed], name: str) -> list[str]:
    sheets = {sheet: number for number, sheet in enumerate(dict.fromkeys(line.sheet for line in lines))}
    made = {
        "page by two": lambda line: line.page % 2,
        "page by four": lambda line: line.page % 4,
        "side": lambda line: line.side,
        "sheet by two": lambda line: sheets[line.sheet] % 2,
        "sheet by four": lambda line: sheets[line.sheet] % 4,
        "quire": lambda line: line.quire,
        "kind of page": lambda line: line.picture,
        "hand": lambda line: line.hand,
        "sheet": lambda line: line.sheet,
    }[name]
    return [str(made(line)) for line in lines]


def random_groups(lines: list[Placed], rng: np.random.Generator) -> list[str]:
    sheets = list(dict.fromkeys(line.sheet for line in lines))
    dealt = dict(zip(sheets, rng.permutation(len(sheets)) % 4))
    return [str(dealt[line.sheet]) for line in lines]


def labelled(lines: list[Placed], labels: list[str]) -> list[state_kinds.Line]:
    return [state_kinds.Line(label, line.start, line.words) for line, label in zip(lines, labels)]


def relabelled(lines: list[state_kinds.Line], labels: list[str]) -> list[state_kinds.Line]:
    return [state_kinds.Line(label, line.start, line.words) for line, label in zip(lines, labels)]


if __name__ == "__main__":
    main()
