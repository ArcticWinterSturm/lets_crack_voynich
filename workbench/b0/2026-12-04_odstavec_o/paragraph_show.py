"""
The `o` between a run of `e` and `d`, paragraph by paragraph and page by page: is the first paragraph of f57r (15
words with the sign, all 15 with the `o`; the next paragraph 2 of 17) the only such paragraph of language B, and
where do the others lie? A look with no verdict: listings on the words.

Measure   the sign of paragraph_common.py per word (a run of `e`, then `d` or `o` + `d`, whatever follows).
          counts      with `o` : without by hand, by what follows the `d`, by page (with the source of its reading);
          paragraphs  every paragraph with at least 8 words with the sign of which at most one is an exception: with
                      the `o` listed whole with the paragraphs before and after it, without the `o` counted and
                      listed only next to a paragraph of the other kind or one with 4 or more `o`;
          pages       with `o` : without per page, the sides of a leaf beside each other with its bifolium, for the
                      hand of the page of the wheel (5) and the leaves of hands 2 and 3 with the most such words;
                      f57r, f41r and f41v line by line;
          beyond      for the new hypothesis: the runs of `e` outside the sign, followed by an `o` or not, per hand,
                      per page of hand 5 and per paragraph of those pages, beside the sign of the same unit.
Null      beside the listing only: the values dealt among the words with the sign inside a hand and inside a page
          (paragraph_common.dealt_o_paragraphs, 200 draws), the number of paragraphs of kind `o` they give.
Control   none: nothing is registered and nothing is concluded from a number.
Merged    nothing beyond the canonical reading of box.sources.

Run from data/:
  PYTHONPATH=../scripts:../workbench/b0/2026-12-04_odstavec_o ~/voynich_venv/bin/python3 \
    ../workbench/b0/2026-12-04_odstavec_o/paragraph_show.py --part counts
"""

from __future__ import annotations

import argparse
import statistics
import collections

import paragraph_common as common
from box import sources

WHEEL_HAND = "5"
OTHER_HANDS = ("2", "3")
LEAVES = 12
SIDE_LEAST = 5
NEAR_LEAST = 5
NEAR_SHARE = 0.6
LISTED_PAGES = ("f57r", "f41r", "f41v")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--part", choices=("counts", "paragraphs", "pages", "beyond"), required=True)
    args = parser.parse_args()

    for language in ("B", "A"):
        book = sources.pages(language=language)
        print(sources.banner(book) if language == "B" else "")
        print(f"==== language {language}{'' if language == 'B' else ' (beside)'}: {len(list(book))} pages")
        paragraphs = common.paragraphs_of(book)
        {"counts": counts, "paragraphs": listing, "pages": pages, "beyond": beyond}[args.part](paragraphs, language)


def counts(paragraphs: list[common.Paragraph], language: str) -> None:
    marked = [(paragraph, word, mark) for paragraph in paragraphs for word, mark in paragraph.words if mark is not None]
    words = sum(len(paragraph.words) for paragraph in paragraphs)
    print(f"\n== words {words}, with the sign {len(marked)}: with o : without = {tally(mark for _, _, mark in marked)}")

    print("\n== by hand (with o : without, share with o)")
    by_hand = collections.defaultdict(list)
    for paragraph, _, mark in marked:
        by_hand[paragraph.hand].append(mark)
    for hand in sorted(by_hand):
        print(f"  hand {hand:2} {tally(by_hand[hand])}")

    print("\n== by what follows the d (with o : without, share with o), then the same by hand")
    by_rest = collections.defaultdict(list)
    for paragraph, _, mark in marked:
        by_rest[mark.rest].append(mark)
        by_rest[(paragraph.hand, mark.rest)].append(mark)
    for rest in common.REST_ORDER:
        print(f"  {rest:6} {tally(by_rest[rest])}")
    for hand in sorted(by_hand):
        print(
            f"  hand {hand:2} "
            + "; ".join(f"{rest} {tally(by_rest[(hand, rest)], False)}" for rest in common.REST_ORDER)
        )

    disagree = [(paragraph, word, mark) for paragraph, word, mark in marked if mark.disagree]
    print(f"\n== words with two places of the sign that disagree (the last one counts): {len(disagree)}")
    for paragraph, word, mark in disagree:
        print(f"  {word.locus:10} hand {paragraph.hand} {common.shown(word, mark)}")

    print("\n== by page (hand, reading, binding, with o : without, share with o), in the order of the book")
    for page, found in by_page(paragraphs).items():
        first = found[0]
        marks = [mark for paragraph in found for mark in paragraph.marks]
        print(f"  {page:8} hand {first.hand:2} {first.reading:10} {common.binding_of(page):24} {tally(marks)}")


def listing(paragraphs: list[common.Paragraph], language: str) -> None:
    kinds = collections.Counter(paragraph.kind for paragraph in paragraphs)
    print(
        f"\n== paragraphs {len(paragraphs)}: with at least {common.LEAST} words with the sign"
        f" {len(paragraphs) - kinds[common.KIND_FEW]}; of kind o (at most {common.EXCEPTIONS} without)"
        f" {kinds[common.KIND_O]}, plain (at most {common.EXCEPTIONS} with o) {kinds[common.KIND_PLAIN]}, mixed"
        f" {kinds[common.KIND_MIXED]}"
    )
    for inside in ("hand", "page"):
        draws = common.dealt_o_paragraphs(paragraphs, inside)
        print(
            f"   beside, no verdict: the o dealt among the words with the sign inside a {inside}, {len(draws)} draws:"
            f" paragraphs of kind o mean {statistics.mean(draws):.2f}, most {max(draws)}, draws with at least"
            f" {kinds[common.KIND_O]}: {sum(found >= kinds[common.KIND_O] for found in draws)}"
        )

    around = neighbours(paragraphs)
    print(
        f"\n== every paragraph of kind o, whole, with the paragraph before and the paragraph after ({kinds[common.KIND_O]})"
    )
    for paragraph in paragraphs:
        if paragraph.kind != common.KIND_O:
            continue
        print(f"\n-- {head(paragraph)}")
        print("\n".join(paragraph.listed()))
        for name, other in zip(("before", "after"), around[id(paragraph)]):
            if other is None:
                print(f"   {name}: none on the page")
                continue
            print(f"   {name}: {head(other)}")
            print("\n".join(other.listed()))

    beside = [
        (paragraph, other)
        for paragraph in paragraphs
        if paragraph.kind == common.KIND_PLAIN
        for other in around[id(paragraph)]
        if other is not None and (other.kind == common.KIND_O or other.with_o >= common.MIXED_O)
    ]
    print(
        f"\n== paragraphs of kind plain: {kinds[common.KIND_PLAIN]}; listed are those next to a paragraph of kind o or"
        f" one with at least {common.MIXED_O} words with the o: {len(beside)}"
    )
    listed: set[int] = set()
    for paragraph, other in beside:
        print(f"\n-- {head(paragraph)}")
        print("\n".join(paragraph.listed()))
        print(f"   next to: {head(other)}" + (" (listed above)" if id(other) in listed else ""))
        if id(other) not in listed:
            print("\n".join(other.listed()))
        listed.add(id(other))

    near = [
        paragraph
        for paragraph in paragraphs
        if paragraph.kind != common.KIND_O
        and len(paragraph.marks) >= NEAR_LEAST
        and paragraph.with_o >= NEAR_SHARE * len(paragraph.marks)
    ]
    print(
        f"\n== near: paragraphs not of kind o with at least {NEAR_LEAST} words with the sign and at least {NEAR_SHARE}"
        f" of them with the o: {len(near)}"
    )
    for paragraph in near:
        print(f"\n-- {head(paragraph)}")
        print("\n".join(paragraph.listed()))


def pages(paragraphs: list[common.Paragraph], language: str) -> None:
    found = by_page(paragraphs)
    marks_of = {page: [mark for paragraph in group for mark in paragraph.marks] for page, group in found.items()}
    hand_of = {page: group[0].hand for page, group in found.items()}
    leaves = leaves_of(list(found))

    for hand in sorted(set(hand_of.values())):
        own = {leaf: names for leaf, names in leaves.items() if any(hand_of[name] == hand for name in names)}
        ranked = sorted(own, key=lambda leaf: -sum(len(marks_of[name]) for name in own[leaf]))
        if hand in OTHER_HANDS:
            ranked = ranked[:LEAVES]
        print(
            f"\n== hand {hand}: {len(own)} leaves"
            + (f", the {len(ranked)} with the most words with the sign" if hand in OTHER_HANDS else "")
            + "; the pages of a leaf beside each other, with o : without (share with o)"
        )
        for leaf in sorted(
            ranked, key=lambda leaf: common.binding()[own[leaf][0]].index if own[leaf][0] in common.binding() else 0
        ):
            cells = " | ".join(f"{name} {tally(marks_of[name], False)}" for name in own[leaf])
            print(f"  {common.binding_of(own[leaf][0]):24} {cells}")
        print(f"  {jumps(own, marks_of)}")

    print("\n== the paragraphs of every page of hand " + WHEEL_HAND)
    for page, group in found.items():
        if hand_of[page] != WHEEL_HAND:
            continue
        print(
            f"  {page:6} "
            + "; ".join(f"paragraph {p.number + 1} ({p.lines[0][0].locus}) {p.with_o}:{p.without}" for p in group)
        )

    for page in LISTED_PAGES:
        if page not in found:
            continue
        print(
            f"\n== {page} line by line (hand {hand_of[page]}, reading {found[page][0].reading}, {common.binding_of(page)})"
        )
        for paragraph in found[page]:
            print(f"   paragraph {paragraph.number + 1}: with o {paragraph.with_o}, without {paragraph.without}")
            print("\n".join(paragraph.listed()))


def beyond(paragraphs: list[common.Paragraph], language: str) -> None:
    print(
        "\n== runs of e outside the sign: followed by o : not (share), beside the sign with o : without of the same unit"
    )
    by_hand = collections.defaultdict(list)
    for paragraph in paragraphs:
        by_hand[paragraph.hand].append(paragraph)
    for hand in sorted(by_hand):
        print(f"  hand {hand:2}  {outside(by_hand[hand])}")

    for page, group in by_page(paragraphs).items():
        if group[0].hand != WHEEL_HAND:
            continue
        print(f"  {page:8} {outside(group)}")
        if len(group) > 1:
            for paragraph in group:
                print(f"     paragraph {paragraph.number + 1} ({paragraph.lines[0][0].locus}) {outside([paragraph])}")


def outside(paragraphs: list[common.Paragraph]) -> str:
    with_o = without = 0
    for paragraph in paragraphs:
        for word, _ in paragraph.words:
            found = common.after_e_runs(word.readings()[0])
            with_o += found[0]
            without += found[1]
    share = f" ({with_o / (with_o + without):.2f})" if with_o + without else ""
    marks = [mark for paragraph in paragraphs for mark in paragraph.marks]
    return f"outside the sign {with_o}:{without}{share}; the sign {tally(marks)}"


def by_page(paragraphs: list[common.Paragraph]) -> dict[str, list[common.Paragraph]]:
    out: dict[str, list[common.Paragraph]] = {}
    for paragraph in paragraphs:
        out.setdefault(paragraph.page, []).append(paragraph)
    return out


def neighbours(
    paragraphs: list[common.Paragraph],
) -> dict[int, tuple[common.Paragraph | None, common.Paragraph | None]]:
    """The paragraph before and the paragraph after on the same page, None at the ends of the page."""
    out = {}
    for group in by_page(paragraphs).values():
        for at, paragraph in enumerate(group):
            out[id(paragraph)] = (group[at - 1] if at else None, group[at + 1] if at + 1 < len(group) else None)
    return out


def leaves_of(names: list[str]) -> dict[tuple, list[str]]:
    """The pages given grouped by their leaf in the binding, a page the binding does not know as a leaf of its own."""
    out: dict[tuple, list[str]] = {}
    for name in names:
        place = common.binding().get(name)
        out.setdefault(place.leaf if place else (name,), []).append(name)
    return out


def jumps(leaves: dict[tuple, list[str]], marks_of: dict[str, list[common.Mark]]) -> str:
    """How far the share with `o` of the recto and of the verso of a leaf lie apart, over the leaves with both sides."""
    gaps = []
    for names in leaves.values():
        sides = collections.defaultdict(list)
        for name in names:
            place = common.binding().get(name)
            if place is not None:
                sides[place.side].extend(marks_of[name])
        if len(sides) == 2 and all(len(marks) >= SIDE_LEAST for marks in sides.values()):
            shares = [sum(mark.with_o for mark in marks) / len(marks) for marks in sides.values()]
            gaps.append(abs(shares[0] - shares[1]))
    if not gaps:
        return f"no leaf with at least {SIDE_LEAST} words with the sign on both sides"
    return (
        f"recto against verso of a leaf (both sides with at least {SIDE_LEAST} words with the sign, {len(gaps)} leaves):"
        f" the shares with o lie apart by a median of {statistics.median(gaps):.2f}, at most {max(gaps):.2f}; leaves"
        f" apart by 0.3 or more: {sum(gap >= 0.3 for gap in gaps)}"
    )


def head(paragraph: common.Paragraph) -> str:
    return (
        f"{paragraph.where()}; hand {paragraph.hand}, {common.binding_of(paragraph.page)}, reading {paragraph.reading};"
        f" with o {paragraph.with_o}, without {paragraph.without} ({paragraph.kind})"
    )


def tally(marks, share: bool = True) -> str:
    marks = list(marks)
    with_o = sum(mark.with_o for mark in marks)
    text = f"{with_o}:{len(marks) - with_o}"
    if share and marks:
        text += f" ({with_o / len(marks):.2f})"
    return text


if __name__ == "__main__":
    main()
