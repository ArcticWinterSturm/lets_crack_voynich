"""
The inserted `o` before `dy` on the words: which words of f66r and of the pages of language B with the most `-eody`
have it, of which body, line by line; and the places where words of three or more different bodies have it close to
each other. A listing, no verdict.

Measure   none: the sign and the body of inserted_common.py per word. A window = words with the `o` on one page whose
          first and last are at most DISTANCES words apart; windows are taken greedily, the most different bodies
          first, never overlapping.
Nulls     none.
Control   none (the test is inserted_held.py).
Merged    what the level N4 merges (stem_common); the first reading of a word. f66r is read from the paper
          transcript (box.sources.f66r.lines("paper")), every other page as box.sources gives it.

Run from data/:
  PYTHONPATH=../scripts:../workbench/b0/2026-11-24_meze:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-04_uprava:../workbench/b0/2026-12-04_fraze:../workbench/b0/2026-12-04_konec:../workbench/b0/2026-12-04_vlozene_o \
    ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_vlozene_o/inserted_show.py
"""

from __future__ import annotations

import argparse
import collections
from dataclasses import dataclass

import edit_common as edit
import stem_common as stems
import ending_show as shown_endings
import inserted_common as inserted
from box import sources

PAGES = 5
WINDOWS = 10
PAPER_PAGE = "f66r"
BODIES = 3
WHEEL_ENDINGS = ("eody", "ody")


@dataclass(frozen=True)
class Window:
    """Words with the `o` close to each other on one page: their places in the corpus and their bodies."""

    words: tuple[int, ...]
    bodies: frozenset


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--wheel", action="store_true", help="list the items of the wheel that end on …eody / …ody")
    args = parser.parse_args()

    book = sources.pages(language="B")
    print(sources.banner(book))
    print(
        "inserted_show: word[body|o] = a word ending on a run of e + o + dy, word[body|-] = on a run of e + dy; body ="
        " the stem N4 of the word without that o. P = the first line of a paragraph."
    )

    paper = shown_endings.corpus_of_text(stems.paper_f66r())
    print("\n== f66r, his reading from paper (box.sources.f66r.lines('paper')), line .50 to the end")
    print(page_lines(paper))

    corpus = edit.manuscript_corpus("B", book)
    hand_of = {page.name: page.hand for page in book}
    with_o = collections.Counter(
        token.page for token in corpus.tokens if inserted.sign_of(token.units) == 1 and token.page != PAPER_PAGE
    )
    print(f"\n== the {PAGES} pages of language B with the most words on -eody ({PAPER_PAGE} is above, from paper)")
    for page, count in sorted(with_o.items(), key=lambda item: (-item[1], item[0]))[:PAGES]:
        print(f"\n== {page} (hand {hand_of[page]}, box.sources), {count} words on -eody")
        print(page_lines(edit.Corpus(page, corpus.components, tuple(t for t in corpus.tokens if t.page == page))))

    windows = windows_of(corpus)
    print(
        f"\n== language B: places where words of {BODIES} or more different bodies have the o within"
        f" {inserted.DISTANCES} words of each other: {len(windows)} windows that do not overlap; the first"
        f" {min(WINDOWS, len(windows))}, with the line before and the line after"
    )
    print(window_lines(corpus, windows[:WINDOWS], hand_of))
    sizes = collections.Counter(len(window.bodies) for window in all_windows(corpus))
    print(
        "\n== language B: windows that do not overlap by the number of different bodies with the o: "
        + ", ".join(f"{bodies} bodies {count}" for bodies, count in sorted(sizes.items()))
    )

    if args.wheel:
        print(
            "\n== the wheel of f57v (box.sources.wheel.rings() and centre()): items that end on "
            + " / ".join(WHEEL_ENDINGS)
        )
        print(wheel_lines())


def page_lines(corpus: edit.Corpus) -> str:
    out = []
    for line in corpus.lines():
        cells, tally, bodies = [], collections.Counter(), set()
        for token in line:
            sign = inserted.sign_of(token.units)
            if sign < 0:
                cells.append(token.written)
                continue

            body = " ".join(inserted.body_of(token.units))
            tally[sign] += 1
            if sign:
                bodies.add(body)
            cells.append(f"{token.written}[{body}|{'o' if sign else '-'}]")
        mark = "P " if line[0].first_line else "  "
        out.append(
            f"  {mark}{line[0].locus:10} {' '.join(cells)}   | -eody:-edy {tally[1]}:{tally[0]}, bodies with the o"
            f" {len(bodies)}"
        )
    return "\n".join(out)


def all_windows(corpus: edit.Corpus) -> list[Window]:
    """Windows that do not overlap, the most different bodies first, then the most words, then the earliest."""
    marked = [at for at, token in enumerate(corpus.tokens) if inserted.sign_of(token.units) == 1]
    found = []
    for k, start in enumerate(marked):
        words = [
            at
            for at in marked[k:]
            if at - start <= inserted.DISTANCES and corpus.tokens[at].page == corpus.tokens[start].page
        ]
        found.append(Window(tuple(words), frozenset(inserted.body_of(corpus.tokens[at].units) for at in words)))
    found.sort(key=lambda window: (-len(window.bodies), -len(window.words), window.words[0]))
    taken: set[int] = set()
    out = []
    for window in found:
        if taken.isdisjoint(window.words):
            taken.update(window.words)
            out.append(window)
    return out


def windows_of(corpus: edit.Corpus) -> list[Window]:
    return [window for window in all_windows(corpus) if len(window.bodies) >= BODIES]


def window_lines(corpus: edit.Corpus, windows: list[Window], hand_of: dict[str, str]) -> str:
    lines = {found[0].line: found for found in corpus.lines()}
    out = []
    for window in windows:
        first, last = corpus.tokens[window.words[0]], corpus.tokens[window.words[-1]]
        out.append(
            f"  {first.locus} to {last.locus} (hand {hand_of[first.page]}): {len(window.words)} words with the o of"
            f" {len(window.bodies)} bodies ({', '.join(sorted(' '.join(body) for body in window.bodies))}):"
            f" {' '.join(corpus.tokens[at].written for at in window.words)}"
        )
        for number in range(first.line - 1, last.line + 2):
            if number not in lines or lines[number][0].page != first.page:
                continue
            tag = "before" if number < first.line else "after " if number > last.line else "      "
            cells = []
            for token in lines[number]:
                sign = inserted.sign_of(token.units)
                inside = first.line <= number <= last.line
                cells.append(f">>{token.written}<<" if sign == 1 and inside else token.written)
            out.append(f"      {tag} {lines[number][0].locus:10} {' '.join(cells)}")
    return "\n".join(out) or "  none"


def wheel_lines() -> str:
    out = []
    rings = {**sources.wheel.rings(), 0: sources.wheel.centre()}
    for ring, items in sorted(rings.items()):
        for item in items:
            if item.text.endswith(WHEEL_ENDINGS):
                out.append(
                    f"  ring {ring or 'centre'}, place {item.place} of {len(items)}: {item.text}, arc {item.start:.1f}"
                    f" to {item.end:.1f} degrees, middle {item.middle:.1f}"
                )
    return "\n".join(out) or "  none"


if __name__ == "__main__":
    main()
