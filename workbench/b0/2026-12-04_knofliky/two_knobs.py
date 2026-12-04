"""
Two knobs on f57r: is the first paragraph of f57r written as language A, or as language B with one knob turned?
A look with no verdict: a listing on the words and a table of two shares side by side.

Sign      paragraph_common.sign_of (workbench/b0/2026-12-04_odstavec_o): a run of `e`, then `d` (no `o`) or exactly
          one `o` and `d` (with `o`), anywhere in the word; the last place of a word counts.
Knobs     density = words with the sign / words; o share = words with the sign that have the `o` / words with the
          sign.
show      every word of both paragraphs of f57r line by line, how many times the whole word (its canonical units)
          stands in language A and in language B outside f57r, and the same for the twin of a word with the sign
          (the word with the `o` of its sign taken out, or put in). Rates are per thousand words of the language.
table     density and o share by language, by hand, by quire and hand, by page of hand 5, by paragraph of f57r,
          f66r, f41r, f41v, f48r, f48v; then every quire and page with at least 100 words and every paragraph with
          at least 8 signs where both shares are high (density over 0.25 and o share over 0.6) or close under
          (density over 0.15 and o share over 0.5).
Null      none. Control: none, nothing is registered and nothing is concluded from a number.
Merged    nothing beyond the canonical reading of box.sources.

Run from data/:
  PYTHONPATH=../scripts:../workbench/b0/2026-12-04_odstavec_o ~/voynich_venv/bin/python3 \
    ../workbench/b0/2026-12-04_knofliky/two_knobs.py show
"""

from __future__ import annotations

import argparse
import collections
from dataclasses import dataclass

import paragraph_common as common
from box import sources

PAGE = "f57r"
LANGUAGES = ("A", "B")
WHEEL_HAND = "5"
PARAGRAPH_PAGES = ("f57r", "f66r", "f41r", "f41v", "f48r", "f48v")
WORDS_LEAST = 100
SIGNS_LEAST = 8
HIGH = (0.25, 0.6)
NEAR = (0.15, 0.5)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("part", choices=("show", "table"))
    args = parser.parse_args()

    book = sources.pages()
    print(sources.banner(book))
    paragraphs = common.paragraphs_of(book)
    languages = {page.name: page.language for page in book}
    {"show": show, "table": table}[args.part](paragraphs, languages)


def show(paragraphs: list[common.Paragraph], languages: dict[str, str]) -> None:
    counts = {language: collections.Counter() for language in LANGUAGES}
    for paragraph in paragraphs:
        if paragraph.page == PAGE or languages[paragraph.page] not in counts:
            continue
        counts[languages[paragraph.page]].update(word.readings()[0] for word, _ in paragraph.words)
    sizes = {language: sum(counts[language].values()) for language in LANGUAGES}
    print(
        f"\n== whole words outside {PAGE}: language A {sizes['A']} words, language B {sizes['B']} words;"
        " a count of 1 is 1 / size * 1000 per thousand"
    )
    print(f"   one count in A = {1000 / sizes['A']:.3f} per thousand, one count in B = {1000 / sizes['B']:.3f}")

    for paragraph in paragraphs:
        if paragraph.page != PAGE:
            continue
        print(f"\n== {paragraph.where()}: words {len(paragraph.words)}, with the sign {len(paragraph.marks)},")
        print(f"   with o {paragraph.with_o}, without {paragraph.without}")
        print(f"   {'line':9} {'word':13} {'A':>5} {'B':>5}  {'twin':13} {'A':>5} {'B':>5}  more frequent in")
        sides: collections.Counter = collections.Counter()
        twin_sides: collections.Counter = collections.Counter()
        by_word = dict((id(word), mark) for word, mark in paragraph.words)
        for line in paragraph.lines:
            for word in line:
                units = word.readings()[0]
                in_a, in_b = counts["A"][units], counts["B"][units]
                side = more_frequent(in_a, in_b, sizes)
                sides[side] += 1
                mark = by_word[id(word)]
                twin_text = ""
                if mark is not None:
                    twin = twin_of(units)
                    twin_a, twin_b = counts["A"][twin], counts["B"][twin]
                    twin_sides[more_frequent(twin_a, twin_b, sizes)] += 1
                    sides["sign: " + side] += 1
                    twin_text = f"{''.join(twin):13} {twin_a:5} {twin_b:5}"
                print(
                    f"   {word.locus:9} {common.shown(word, mark):13} {in_a:5} {in_b:5}  {twin_text:25}  {side}"
                    + (f" (twin: {more_frequent(twin_a, twin_b, sizes)})" if mark is not None else "")
                )
            print()
        print(f"   words by where they are more frequent per thousand: {tallied(sides, 'sign: ', False)}")
        print(f"   words with the sign: {tallied(sides, 'sign: ', True)}")
        print(f"   their twins: {tallied(twin_sides, '', True)}")


def more_frequent(in_a: int, in_b: int, sizes: dict[str, int]) -> str:
    if in_a == 0 and in_b == 0:
        return "neither"
    rate_a, rate_b = in_a / sizes["A"], in_b / sizes["B"]
    return "A" if rate_a > rate_b else "B"


def tallied(sides: collections.Counter, prefix: str, with_prefix: bool) -> str:
    if with_prefix:
        return ", ".join(f"{name} {sides[prefix + name]}" for name in ("A", "B", "neither"))
    return ", ".join(f"{name} {sides[name]}" for name in ("A", "B", "neither"))


def twin_of(units: tuple[str, ...]) -> tuple[str, ...]:
    """The word with the `o` of its last place of the sign taken out, or put in when the place has none."""
    found = None
    at = 0
    while at < len(units):
        if units[at] != common.E:
            at += 1
            continue

        end = at
        while end < len(units) and units[end] == common.E:
            end += 1
        if units[end : end + 1] == (common.D,):
            found = units[:end] + (common.O,) + units[end:]
        elif units[end : end + 2] == (common.O, common.D):
            found = units[:end] + units[end + 1 :]
        at = end

    if found is None:
        raise ValueError(f"no sign in {units}")
    return found


def table(paragraphs: list[common.Paragraph], languages: dict[str, str]) -> None:
    def tally(key) -> dict:
        out: dict = collections.defaultdict(Knobs)
        for paragraph in paragraphs:
            name = key(paragraph)
            if name is not None:
                out[name] = out[name] + Knobs.of(paragraph)
        return out

    def quire(paragraph: common.Paragraph) -> str:
        place = common.binding().get(paragraph.page)
        return "?" if place is None else place.quire

    print(f"\n== columns: words, with the sign, density (sign / words), with o, o share (with o / sign)")
    print("\n== by language")
    listed(tally(lambda paragraph: languages[paragraph.page]))
    print("\n== by hand and language")
    listed(tally(lambda paragraph: f"hand {paragraph.hand} {languages[paragraph.page]}"))
    print("\n== by quire, hand and language (quire ? = no binding: foldouts)")
    by_quire = tally(lambda paragraph: f"quire {quire(paragraph):2} hand {paragraph.hand} {languages[paragraph.page]}")
    listed(by_quire)
    print(f"\n== by page of hand {WHEEL_HAND}")
    listed(tally(lambda paragraph: paragraph.page if paragraph.hand == WHEEL_HAND else None))
    print(f"\n== by paragraph of {', '.join(PARAGRAPH_PAGES)}")
    by_paragraph = tally(lambda paragraph: label(paragraph))
    listed({name: knobs for name, knobs in by_paragraph.items() if name.split(".")[0] in PARAGRAPH_PAGES}, 24)

    by_page = tally(lambda paragraph: f"{paragraph.page} hand {paragraph.hand} {languages[paragraph.page]}")
    by_whole_quire = tally(lambda paragraph: f"quire {quire(paragraph):2} (all hands)")
    units = (
        [("quire", name, knobs) for name, knobs in {**by_quire, **by_whole_quire}.items() if knobs.words >= WORDS_LEAST]
        + [("page", name, knobs) for name, knobs in by_page.items() if knobs.words >= WORDS_LEAST]
        + [
            ("paragraph", f"{label(paragraph)} hand {paragraph.hand} {languages[paragraph.page]}", Knobs.of(paragraph))
            for paragraph in paragraphs
            if len(paragraph.marks) >= SIGNS_LEAST
        ]
    )
    print(
        f"\n== units looked at: quires and pages with at least {WORDS_LEAST} words, paragraphs with at least"
        f" {SIGNS_LEAST} signs: "
        + ", ".join(f"{kind} {sum(u[0] == kind for u in units)}" for kind in ("quire", "page", "paragraph"))
    )
    for title, (density, share), under in (("both high", HIGH, None), ("close under", NEAR, HIGH)):
        print(f"\n== {title}: density over {density} and o share over {share}" + (" (not both high)" if under else ""))
        for kind, name, knobs in units:
            if not knobs.over(density, share) or (under is not None and knobs.over(*under)):
                continue
            print(f"   {kind:10} {name:34} {knobs.row()}")

    print("\n== the paragraphs above, line by line")
    for paragraph in paragraphs:
        if len(paragraph.marks) < SIGNS_LEAST or not Knobs.of(paragraph).over(*NEAR):
            continue
        print(f"\n-- {label(paragraph)} hand {paragraph.hand} {languages[paragraph.page]}")
        print("\n".join(paragraph.listed()))


def label(paragraph: common.Paragraph) -> str:
    first, last = paragraph.lines[0][0].locus, paragraph.lines[-1][0].locus
    return f"{first} to {last.split('.')[-1]}"


def listed(rows: dict, width: int = 22) -> None:
    for name in sorted(rows):
        print(f"   {name:{width}} {rows[name].row()}")


@dataclass(frozen=True)
class Knobs:
    """The two shares of a piece of text: the density of the sign and the share of the `o` in it."""

    words: int = 0
    signs: int = 0
    with_o: int = 0

    @classmethod
    def of(cls, paragraph: common.Paragraph) -> Knobs:
        return cls(len(paragraph.words), len(paragraph.marks), paragraph.with_o)

    def __add__(self, other: Knobs) -> Knobs:
        return Knobs(self.words + other.words, self.signs + other.signs, self.with_o + other.with_o)

    @property
    def density(self) -> float:
        return self.signs / self.words if self.words else 0.0

    @property
    def o_share(self) -> float:
        return self.with_o / self.signs if self.signs else 0.0

    def over(self, density: float, share: float) -> bool:
        return self.density > density and self.o_share > share

    def row(self) -> str:
        return f"{self.words:6} {self.signs:5} {self.density:5.3f} {self.with_o:5} {self.o_share:5.3f}"


if __name__ == "__main__":
    main()
