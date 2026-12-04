"""
The ending of words of the same stem on the words themselves: two pages line by line, the longest stretches where a
stem keeps its ending, and the places where it switches. A description after the measurement of ending_held.py; no
null, no verdict.

Pages     f66r from his reading from paper (box.sources.f66r.lines("paper") through stem_common.paper_f66r) and f75r
          as box.sources gives it. Every word of a family with its ending; `*` marks a word whose ending differs from
          the last word of the same stem N4 before it on the page (a switch). Per line the count long : short of each
          family, and on f66r the words on `-eody` : `-edy` (I371).
Stretches all pages of language B: per page and stem N4 that B writes with both endings, the words in reading order
          cut where the ending changes (ending_common.runs_of_ending). The ten longest; and the ten longest among
          stems whose rarer ending has BALANCED of the words of the stem in B or more (a stem that is nearly always
          `dy` keeps `dy` by itself).
Jumps     the places between two stretches of one stem on a page, ranked by the shorter of the two stretches: the
          line before, the line of the switch, the line after, whether a paragraph's break lies between, whether the
          word after the switch opens its line, whether the line of the switch opens with a tall sign.
Where     over all neighbours in such chains (two consecutive words of one stem on a page): how often the ending
          switches when both stand in one line, across a line's break, across a paragraph's break.
Merged    what N4 merges (stem_common); the first reading of a word.

Run from data/:
  PYTHONPATH=../scripts:../workbench/b0/2026-11-24_meze:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-04_uprava:../workbench/b0/2026-12-04_fraze:../workbench/b0/2026-12-04_konec \
    ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_konec/ending_show.py > results/2026-12-04_ending_held_by_stretch/show_run.txt
"""

from __future__ import annotations

import itertools
import collections

import edit_common as edit
import stem_common as stems
import ending_common as endings
from box import sources

LEVEL = "N4"
TOP = 10
BALANCED = 0.25
SHOWN_PAGES = ("f66r", "f75r")


def main() -> None:
    book = sources.pages(language="B")
    print(sources.banner(book))
    print(f"ending_show: stem {LEVEL}; families {', '.join(' / '.join(found) for found in endings.FAMILIES.values())}")

    paper = corpus_of_text(stems.paper_f66r())
    print("\n== f66r, his reading from paper (box.sources.f66r.lines('paper'))")
    print(page_lines(paper, eody=True))
    print("\n== f75r (box.sources)")
    print(page_lines(edit.manuscript_corpus("f75r", sources.page("f75r"))))

    corpus = edit.manuscript_corpus("B", book)
    field = endings.field_of(corpus, LEVEL)
    for family in endings.FAMILIES:
        runs = sorted(endings.runs_of_ending(field, family), key=lambda run: (-len(run), run[0]))
        share = long_shares(field, family)
        print(f"\n== family {family}: the {TOP} longest stretches of one stem with one ending, language B")
        print(stretch_lines(field, runs[:TOP], share))
        even = [run for run in runs if BALANCED <= share[int(field.stem[run[0]])] <= 1 - BALANCED]
        print(
            f"\n== family {family}: the same among stems whose rarer ending has {BALANCED:.0%} of their words or more"
        )
        print(stretch_lines(field, even[:TOP], share))
        print(f"\n== family {family}: where the ending switches between two consecutive words of one stem on a page")
        print(where_lines(field, family))
        print(f"\n== family {family}: the {TOP} switches between the longest stretches")
        print(jump_lines(corpus, field, runs))


def corpus_of_text(text: stems.Text) -> edit.Corpus:
    """A text of stem_common as tokens of edit_common (the first reading of every word)."""
    tokens = []
    paragraph = -1
    for number, line in enumerate(text.lines):
        paragraph += line.first
        for place, word in enumerate(line.words):
            tokens.append(
                edit.token_of(
                    word[0],
                    line.written[place],
                    text.name,
                    paragraph,
                    number,
                    place,
                    len(line.words),
                    line.first,
                    line.locus,
                )
            )
    return edit.Corpus(text.name, edit.COMPONENTS, tuple(tokens))


def page_lines(corpus: edit.Corpus, eody: bool = False) -> str:
    last: dict[edit.Units, str] = {}
    out = []
    for line in corpus.lines():
        cells, tally = [], collections.Counter()
        for token in line:
            ending = token.parts[2]
            if endings.family_of(token) < 0:
                cells.append(token.written)
                continue

            switched = token.stem in last and last[token.stem] != ending
            last[token.stem] = ending
            tally[ending] += 1
            cells.append(f"{'*' if switched else ''}{token.written}[{ending}]")
        counts = [f"{long}:{short} {tally[long]}:{tally[short]}" for short, long in endings.FAMILIES.values()]
        if eody:
            written = [token.written for token in line]
            counts.append(
                f"-eody:-edy {sum(w.endswith('eody') for w in written)}:{sum(w.endswith('edy') for w in written)}"
            )
        mark = "P " if line[0].first_line else "  "
        out.append(f"  {mark}{line[0].locus:10} {' '.join(cells)}   | {', '.join(counts)}")
    return "\n".join(out)


def long_shares(field: endings.Field, family: str) -> dict[int, float]:
    """Per free stem of the family the share of its words with the long ending in the unit."""
    usable = endings.usable_words(field, family)
    words, longs = collections.Counter(), collections.Counter()
    for stem, long in zip(field.stem[usable].tolist(), field.long[usable].tolist()):
        words[stem] += 1
        longs[stem] += long
    return {stem: longs[stem] / words[stem] for stem in words}


def stretch_lines(field: endings.Field, runs: list[list[int]], share: dict[int, float]) -> str:
    out = []
    for run in runs:
        first, last = field.tokens[run[0]], field.tokens[run[-1]]
        lines = len({field.tokens[at].line for at in run})
        paragraphs = len({field.tokens[at].paragraph for at in run})
        out.append(
            f"  {len(run):3} words, stem `{' '.join(first.stem)}`, ending {first.parts[2]} (long in B"
            f" {share[int(field.stem[run[0]])]:.2f}), {first.locus} to {last.locus}: {lines} lines, {paragraphs}"
            f" paragraphs: {' '.join(field.tokens[at].written for at in run)}"
        )
    return "\n".join(out) or "  none"


def chains_of(runs: list[list[int]], field: endings.Field) -> dict[tuple[int, int], list[list[int]]]:
    """The stretches of every (page, stem) in reading order."""
    out = collections.defaultdict(list)
    for run in sorted(runs, key=lambda found: found[0]):
        out[int(field.page[run[0]]), int(field.stem[run[0]])].append(run)
    return out


def where_lines(field: endings.Field, family: str) -> str:
    runs = endings.runs_of_ending(field, family)
    seen = {kind: [0, 0] for kind in endings.KINDS}
    for chain in chains_of(runs, field).values():
        words = [at for run in chain for at in run]
        for before, after in itertools.pairwise(words):
            a, b = field.tokens[before], field.tokens[after]
            kind = "line" if a.line == b.line else "paragraph" if a.paragraph != b.paragraph else "break"
            seen[kind][0] += a.parts[2] != b.parts[2]
            seen[kind][1] += 1
    names = {"line": "both in one line", "break": "a line's break between", "paragraph": "a paragraph's break between"}
    return "\n".join(
        f"  {names[kind]:28} {switched:5} switches of {pairs:5} neighbours ({switched / max(pairs, 1):.3f})"
        for kind, (switched, pairs) in seen.items()
    )


def jump_lines(corpus: edit.Corpus, field: endings.Field, runs: list[list[int]]) -> str:
    lines = {found[0].line: found for found in corpus.lines()}
    jumps = []
    for chain in chains_of(runs, field).values():
        for before, after in itertools.pairwise(chain):
            jumps.append((min(len(before), len(after)), len(before) + len(after), before, after))
    jumps.sort(key=lambda found: (-found[0], -found[1], found[2][0]))
    out = []
    for _, _, before, after in jumps[:TOP]:
        last, first = field.tokens[before[-1]], field.tokens[after[0]]
        opener = lines[first.line][0]
        out.append(
            f"  stem `{' '.join(first.stem)}`: {len(before)} x {last.parts[2]} ({field.tokens[before[0]].locus} to"
            f" {last.locus}), then {len(after)} x {first.parts[2]} ({first.locus} to {field.tokens[after[-1]].locus});"
            f" last word before `{last.written}`, first word after `{first.written}`"
        )
        out.append(
            f"      between them: {first.line - last.line} line breaks, a paragraph's break"
            f" {'yes' if first.paragraph != last.paragraph else 'no'}; the word after opens its line"
            f" {'yes' if first.place == 0 else 'no'}; its line is the first of a paragraph"
            f" {'yes' if first.first_line else 'no'}; its line opens with a tall sign"
            f" {'yes (' + opener.written + ')' if opener.units[0] in stems.TALL else 'no (' + opener.written + ')'}"
        )
        for number in range(first.line - 1, first.line + 2):
            if number in lines and lines[number][0].page == first.page:
                tag = "switch" if number == first.line else "before" if number < first.line else "after "
                out.append(
                    f"      {tag} {lines[number][0].locus:10} {' '.join(shown(token, last, first) for token in lines[number])}"
                )
    return "\n".join(out) or "  none"


def shown(token: edit.Token, last: edit.Token, first: edit.Token) -> str:
    if token is first:
        return f">>{token.written}<<"
    return f"[{token.written}]" if token is last or token.stem == first.stem else token.written


if __name__ == "__main__":
    main()
