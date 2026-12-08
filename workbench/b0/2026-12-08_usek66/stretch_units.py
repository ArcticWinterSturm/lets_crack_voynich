"""
The stretch f57r + f66r + f88v as units of the finished readers of 5 to 8 Dec 2026, in the split that passed the gate
on 8 Dec (learn f57r + f88v, read f66r) and in the one beside it (learn f66r, read f57r + f88v), each also laid
several times one after another. Shared by every script of the probe 2026-12-08_usek66.

Split     every reader learns on the pages numbered 0, 2, ... and reads the pages numbered 1, 3, ...:
            f57r+f88v>f66r   f57r (0), f66r (1), f88v (2): 218 learning words, 289 held out
            f66r>f57r+f88v   f66r (0), f57r and f88v (both 1): 289 learning words, 218 held out as ONE page (the
                             readers number the pages themselves, so the two held-out pages are given one number
                             after the reader has built its text)
Laid      "<split> xK": the pages K times; in the first split f57r, f66r, f88v, f66r per lay (the learning text K
          times, the held-out text 2 K times), in the second f66r, f57r + f88v per lay (both K times). The same
          words as the stock, a longer plain text over them: a check of the tool, never a text of the manuscript.
Entered   importing this module enters the units into the tables of the readers (spoj_text.UNITS, pair_common.UNITS,
          section_common.UNITS, grouped_run.HANDS) and puts a function of this module under four names for the
          units of this module only (every other unit goes to the reader's own function):
            spoj_text.manuscript, pair_common.manuscript, grouped_run.manuscript   the pages renumbered
            section_common.manuscript   f66r cut into its fifteen blocks (as the reader's unit `special`), the
                                        split by pages instead of by alternating sections
            section_common.given_state  `o_regime` with the rule `third` (below)
            spoj_common.hand_views      the second split: the views of the edits from every page (below)
          The files of the readers are not touched.
Anchor    on this stretch the inserted `o` moves the anchor of the stem: `cheody` has the stem `ch e o y` and falls on
          `e` (place 16 of the row counted from 1), `chedy` has the stem `ch y` and falls on `y` (place 15); `e` is
          the anchor of 18.1 % of the words of f57r + f66r under the rule `first` and of 11.2 % under `tall`. So
          beside the units as the readers take them there are units with a TEXT variant, "<split> <variant>", the
          variant any of these joined by `+`:
            merge  a word that ends on `e o d y` is read without that `o` (homofon_common.without_inserted_o), in
                   stem and edit; the share of `-eody` of a section (Share) is still counted on the words as written
            noe    `e` is not a sign of an anchor   (the section reader only; the readers of spoj_more.py have this
            own    `ch` and `sh` are signs of an     and `own` as their own axis `variant`)
                   anchor, each with one searched place of its own per shift of a section
          For the section reader `noe` and `own` are carried by the stems (Varied) and read by a function put under
          anchor_common.anchor_place and one under section_common.Words.parts; the rule of the anchor over the
          signs that count is spoj_more.varied_anchor.
Views     the views of the edits (box.battery.edit_digits) are built by the readers from the learning pages. In the
          second split the one learning page, f66r, does not have every value of the ending the held-out pages
          have, so there the views are built from every page of the unit (as spoj_common does for its stretch of
          two pages), for spoj_common and for grouped_run.
Share     the axis "the regime of a section is given by its share of `-eody`": the kind `o_regime` of the section
          reader (two tables of delta; of the words of a section that end on `e d y` or `e o d y`, the share with
          the `o`) with the rules it had, `any` (at least one) and `half` (at least a half), and `third` added here
          (at least a third).
Merged    what each reader merges; nothing here.
"""

from __future__ import annotations

import dataclasses
from typing import Self

import numpy as np

import spoj_text
import grouped_run
import pair_common as pair
import anchor_common as anchor
import spoj_more as more
import spoj_common as spoj
import homofon_common as homofon
import section_common as section
from box import sources
from box.battery import edit_digits

LEARN_SIDES = "f57r+f88v>f66r"
LEARN_F66R = "f66r>f57r+f88v"
LAYS = {
    LEARN_SIDES: (("f57r", 0), ("f66r", 1), ("f88v", 2), ("f66r", 3)),
    LEARN_F66R: (("f66r", 0), ("f57r", 1), ("f88v", 1)),
}
ONCE = {LEARN_SIDES: 3, LEARN_F66R: 3}
STEP = {LEARN_SIDES: 4, LEARN_F66R: 2}
SPLITS = tuple(LAYS)
O_SHARES = {"third": 1 / 3}
NAMES: dict[str, tuple[str, ...]] = {}
NUMBERS: dict[str, tuple[int, ...]] = {}
WHOLE_VIEWS: set[str] = set()
FLAGS: dict[str, frozenset[str]] = {}
TEXT_VARIANTS = ("merge", "noe", "own")
OLD = {
    "spoj": spoj_text.manuscript,
    "pair": pair.manuscript,
    "grouped": grouped_run.manuscript,
    "section": section.manuscript,
    "given": section.given_state,
    "views": spoj.hand_views,
    "place": anchor.anchor_place,
    "parts": section.Words.parts,
}


class Varied(tuple):
    """A stem whose anchor is taken over other signs than the reader's own rule takes (module, Anchor)."""

    own: bool
    noe: bool

    def __new__(cls, stem: tuple[str, ...], own: bool, noe: bool) -> Self:
        made = super().__new__(cls, stem)
        made.own, made.noe = own, noe
        return made


def unit_of(split: str, times: int = 1, variant: str = "") -> str:
    """
    The name of a split laid `times` times under a text variant, entered into the tables of the readers.

    Raises:
        KeyError: An unknown split.
        ValueError: An unknown text variant.
    """
    lay = LAYS[split]
    flags = frozenset(variant.split("+")) if variant else frozenset()
    if flags - set(TEXT_VARIANTS):
        raise ValueError(f"unknown text variant {variant!r}: any of {', '.join(TEXT_VARIANTS)} joined by +")

    name = split + (f" x{times}" if times > 1 else "") + (f" {variant}" if variant else "")
    if name not in NAMES:
        laid = [(page, number + STEP[split] * turn) for turn in range(times) for page, number in lay]
        laid = laid[: ONCE[split]] if times == 1 else laid
        NAMES[name] = tuple(page for page, _ in laid)
        NUMBERS[name] = tuple(number for _, number in laid)
        FLAGS[name] = flags
        spoj_text.UNITS[name] = pair.UNITS[name] = section.UNITS[name] = grouped_run.HANDS[name] = NAMES[name]
        if split == LEARN_F66R:
            WHOLE_VIEWS.add(name)
            grouped_run.VIEW_CACHE[name] = hand_views(name)
    return name


def parsed(unit: str) -> tuple[str, int, str]:
    """The split, the number of lays and the text variant of a unit's name."""
    split, *rest = unit.split(" ")
    times = [int(word[1:]) for word in rest if word[0] == "x" and word[1:].isdigit()]
    variant = [word for word in rest if not (word[0] == "x" and word[1:].isdigit())]
    return split, times[0] if times else 1, variant[0] if variant else ""


def hand_views(unit: str) -> dict[str, edit_digits.View]:
    """spoj_common.hand_views; for a unit of the second split from the edits of every page (module, Views)."""
    if unit not in WHOLE_VIEWS:
        return OLD["views"](unit)
    return edit_digits.views(list(OLD["spoj"](unit, spoj.VIEW_PAGES).edits))


def pages_of(unit: str) -> int:
    """The number of pages a cell of a unit is given (every page of the unit)."""
    return len(NAMES[unit])


def renumbered(text, unit: str):
    """A text of a reader (fields `pages` and `page`) with the pages numbered as the unit says (module, Split)."""
    numbers = np.array(NUMBERS[unit][: len(text.pages)])
    if (numbers == np.arange(len(numbers))).all():
        return text

    joined = tuple(
        "+".join(name for name, number in zip(text.pages, numbers) if number == wanted)
        for wanted in range(int(numbers.max()) + 1)
    )
    return dataclasses.replace(text, pages=joined, page=numbers[text.page])


def spoj_manuscript(unit: str, pages: int | None = None) -> spoj_text.Text:
    text = OLD["spoj"](unit, pages)
    if unit not in NAMES:
        return text
    if "merge" in FLAGS[unit]:
        written = more.units_by_written()
        merged = [homofon.without_inserted_o(written[word]) for word in text.written]
        text = dataclasses.replace(
            text,
            stems=tuple(edit_digits.stem(found) for found in merged),
            edits=tuple(edit_digits.edit(found) for found in merged),
        )
    return renumbered(text, unit)


def pair_manuscript(unit: str, pages: int | None, cut: bool, merge: bool) -> pair.Text:
    text = OLD["pair"](unit, pages, cut, merge)
    return renumbered(text, unit) if unit in NAMES else text


def grouped_manuscript(hand: str, pages: int = grouped_run.PAGES) -> grouped_run.Text:
    text = OLD["grouped"](hand, pages)
    return renumbered(text, hand) if hand in NAMES else text


def section_manuscript(unit: str, pages: int | None, grain: str) -> section.Cut:
    """section_common.manuscript for the units of this module: the blocks of f66r, the split by pages."""
    if unit not in NAMES:
        return OLD["section"](unit, pages, grain)

    flags = FLAGS[unit]

    def label(word: tuple[str, ...]) -> anchor.Label:
        stem, adjustment = anchor.label_of(word, "merge" in flags)
        if flags & {"own", "noe"}:
            return Varied(stem, "own" in flags, "noe" in flags), adjustment
        return stem, adjustment

    marked, sections = [], []
    for name, number in zip(NAMES[unit][:pages], NUMBERS[unit][:pages]):
        pieces = section.page_pieces(name, grain, blocks=True)
        lines = tuple(tuple(label(word) for word in line) for _, lines in pieces for line in lines)
        if marked and number < len(marked):
            marked[number] = marked[number] + lines
        else:
            marked.append(lines)
        for sign, lines in pieces:
            words = [word for line in lines for word in line]
            signs = [section.sign_of(word) for word in words]
            sections.append(
                section.Section(number, len(words), sign or words[0], signs.count(1), len(signs) - signs.count(-1))
            )
    return section.Cut(anchor.Marked(f"{unit} {len(marked)} pages", tuple(marked)), tuple(sections), "pages")


def section_loci(unit: str, pages: int | None = None) -> list[str]:
    """The locus of every line of section_manuscript, in its order."""
    out = []
    for name in NAMES[unit][:pages]:
        page = sources.page(name)[0]
        read = {line[0].locus for line in page.lines() if any(word.readings()[0] for word in line)}
        if name == sources.f66r.PAGE:
            out += [locus for block in sources.f66r.blocks() for locus in block.lines if locus in read]
        else:
            out += [line[0].locus for lines in page.paragraphs for line in lines if line[0].locus in read]
    return out


def given_state(
    cut: section.Cut, setting: section.Setting, axis: anchor.Axis, order: np.ndarray | None
) -> section.State:
    """section_common.given_state with the rules of O_SHARES for `o_regime` (module, Share)."""
    if setting.kind != "o_regime" or setting.sign not in O_SHARES:
        return OLD["given"](cut, setting, axis, order)

    count = len(cut.sections)
    state = section.State(np.zeros(count, dtype=np.int64), np.zeros(count, dtype=np.int64))
    for number, found in enumerate(cut.sections):
        state.mode[number] = int(found.with_o > 0 and found.with_o / max(1, found.signed) >= O_SHARES[setting.sign])
    return state


def anchor_place(stem: tuple[str, ...], rule: str) -> int | None:
    """anchor_common.anchor_place; for a Varied stem the anchor over the signs its variant counts."""
    if not isinstance(stem, Varied):
        return OLD["place"](stem, rule)

    found = more.varied_anchor(tuple(stem), rule, stem.own, stem.noe)
    return None if found >= spoj.BARE_PARAM else int(found)


def own_sign(stem: tuple[str, ...], rule: str) -> str | None:
    """`ch` or `sh` when that is the anchor of a Varied stem under the variant `own`."""
    if not isinstance(stem, Varied) or not stem.own:
        return None

    found = more.varied_anchor(tuple(stem), rule, True, stem.noe)
    return {place: sign for sign, place in more.OWN_PARAMS.items()}.get(found)


def word_parts(self: section.Words, word: int, shift: int, mode: int) -> tuple:
    """section_common.Words.parts; a stem anchored on `ch` / `sh` has a searched place of that sign per shift."""
    first, *rest = OLD["parts"](self, word, shift, mode)
    sign = own_sign(self.labels[word][0], self.axis.anchor) if first[0] == "bare" else None
    return (first if sign is None else ("bare", (sign, shift)), *rest)


spoj_text.manuscript = spoj_manuscript
anchor.anchor_place = anchor_place
section.Words.parts = word_parts
pair.manuscript = pair_manuscript
grouped_run.manuscript = grouped_manuscript
section.manuscript = section_manuscript
section.given_state = given_state
spoj.hand_views = hand_views
