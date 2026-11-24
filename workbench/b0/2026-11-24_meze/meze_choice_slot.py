"""
Is the first place of a word before a gallows one place with a choice (`o`, `y`, `qo` or nothing), and what decides
the choice?

Question  (the coordinator's brief of 24 Nov 2026, after joint_spaces part 6: an initial `y` is a word beginning in
          the place of `o`, `ykeey` = `okeey` with `y`; a line's first word begins with `y` four times as often.)
          The words P + G + rest with P one of `o`, `y`, `qo`, nothing and G one of `k`, `t`, `ch`, `sh`: how much of
          the choice P is left once the gallows, the place in the line and the end of the word before are known?
          Little left: the first place is spelling or place, a reader does not read it; much left: information
          enters there. And is the choice at the start of a line distributed as the signs of the f66r column?
Measure   H(P | G) in bits, and the gain of a context X beyond a base B: I = H_null(P | B, X) - H(P | B, X), the null
          the choices dealt anew among the words of the same B (DRAWS draws; it takes away the bias of the plug-in
          estimate, which falls with every split). Contexts: place (first / middle / last word of its part of a
          line), before (the last unit of the word before in the part, `^` for none), first line of a paragraph,
          rest (G and the units after it), page, hand. Gains beyond B = G alone, then beyond B = (G, place,
          before); left = H(P | G, place, before) corrected = H(P | G) - I(place, before | G).
Controls  the same words with P drawn anew: (i) P given by the place (first word `y`, middle `o`, last `qo`): what is
          left after place and before must be about 0; (ii) P a free bit (`o` or `y` at random): left about 1 bit,
          no gain of any context.
Column    the choices at the first word of a line against the single signs of the f66r column; and the first unit
          of every first word of a line against the column, beside the first unit of inner words drawn as many.
Texts     ZL (every page, paragraph text) and his four pages (his reading), canon units, the canonical reading.
Assumed   by the agent: the four choices and four gallows as the brief names them (benches `cth` `ckh` left out),
          a word whose start is none of these left out; the contexts as cut here; DRAWS.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_meze/meze_choice_slot.py > results/2026-11-24_line_plan/choice_slot_run.txt
"""

from __future__ import annotations

import sys
import math
import random
import collections
from dataclasses import dataclass
from dataclasses import replace

import numpy as np

from box import sources

import meze_line_plan as line_plan

SEED = 20261124
DRAWS = 50
CHOICES = {(): "-", ("o",): "o", ("y",): "y", ("q", "o"): "qo"}
GALLOWS = ("k", "t", "ch", "sh")
CONTEXTS = ("place", "before", "paragraph", "rest", "page", "hand")
BASE = ("gallows",)
LEFT_BASE = ("gallows", "place", "before")


@dataclass(frozen=True)
class Slot:
    """One word P + G + rest where it stands."""

    choice: str
    gallows: str
    rest: tuple[str, ...]
    place: str
    before: str
    paragraph: bool
    page: str
    hand: str

    def key(self, names: tuple[str, ...]) -> tuple:
        return tuple(getattr(self, name) for name in names)


def main() -> None:
    rng = random.Random(SEED)
    print(sources.banner(sources.pages("zl"), sources.pages("remotefox", only=frozenset(sources.read_pages()))))
    print(
        f"choice_slot: choices {' '.join(CHOICES.values())} before {' '.join(GALLOWS)}; null draws {DRAWS}; seed {SEED}"
    )
    for name, slots in (("ZL", slots_of("zl", None)), ("his four pages", slots_of("remotefox", sources.read_pages()))):
        print(f"\n== {name}: {len(slots)} words")
        print(describe_counts(slots))
        print(describe_information(slots, rng))
        for label, planted in (
            ("control (i): P given by the place", by_place(slots)),
            ("control (ii): P a free bit", free_bit(slots, rng)),
        ):
            print(f"  {label}")
            print(describe_information(planted, rng, indent="    "))
        print(describe_column(name, slots, rng))


def slots_of(reading: str, pages: tuple[str, ...] | None) -> list[Slot]:
    out = []
    for page in sources.pages(reading, only=frozenset(pages) if pages else None):
        for paragraph in page.paragraphs:
            for k, line in enumerate(paragraph):
                by_part: dict[int, list] = collections.defaultdict(list)
                for word in line:
                    by_part[word.part].append(word)
                for words in by_part.values():
                    units = [tuple(word.readings(1)[0]) for word in words]
                    for index, word in enumerate(units):
                        found = split(word)
                        if found is None:
                            continue
                        choice, gallows, rest = found
                        place = "first" if index == 0 else "last" if index == len(units) - 1 else "middle"
                        before = units[index - 1][-1] if index and units[index - 1] else "^"
                        out.append(Slot(choice, gallows, rest, place, before, k == 0, page.name, page.hand))
    return out


def split(word: tuple[str, ...]) -> tuple[str, str, tuple[str, ...]] | None:
    for prefix, choice in sorted(CHOICES.items(), key=lambda item: -len(item[0])):
        n = len(prefix)
        if word[:n] == prefix and len(word) > n and word[n] in GALLOWS:
            return choice, word[n], word[n:]
    return None


def describe_counts(slots: list[Slot]) -> str:
    rows = []
    for gallows in GALLOWS:
        mine = [s for s in slots if s.gallows == gallows]
        for place in ("first", "middle", "last"):
            here = collections.Counter(s.choice for s in mine if s.place == place)
            total = sum(here.values()) or 1
            rows.append(
                f"  {gallows:2s} {place:6s} ({sum(here.values()):5d}): "
                + " ".join(f"{c} {here[c] / total:.2f}" for c in CHOICES.values())
            )
    return "\n".join(rows)


def describe_information(slots: list[Slot], rng: random.Random, indent: str = "  ") -> str:
    """H(P | G), each context's gain beyond G and beyond (G, place, before), and what is left (module, Measure)."""
    whole = entropy(slots, BASE)
    out = [f"{indent}H(P) {entropy(slots, ()):.3f}, H(P | gallows) {whole:.3f} bits"]
    gains = {name: gain(slots, BASE, (name,), rng) for name in CONTEXTS}
    out.append(f"{indent}gain beyond gallows: " + ", ".join(f"{name} {value:+.3f}" for name, value in gains.items()))
    joint = gain(slots, BASE, ("place", "before"), rng)
    left = whole - joint
    out.append(
        f"{indent}place + before together {joint:+.3f}; left {left:.3f} bits ({left / whole:.0%} of H(P | gallows))"
        if whole
        else f"{indent}H(P | gallows) is 0"
    )
    beyond = {name: gain(slots, LEFT_BASE, (name,), rng) for name in ("paragraph", "rest", "page", "hand")}
    out.append(
        f"{indent}gain beyond gallows + place + before: "
        + ", ".join(f"{name} {value:+.3f}" for name, value in beyond.items())
    )
    return "\n".join(out)


def entropy(slots: list[Slot], names: tuple[str, ...]) -> float:
    """H(P | names) by plug-in, in bits."""
    groups: dict[tuple, collections.Counter] = collections.defaultdict(collections.Counter)
    for s in slots:
        groups[s.key(names)][s.choice] += 1
    total = len(slots)
    out = 0.0
    for counts in groups.values():
        n = sum(counts.values())
        out -= sum(c * math.log2(c / n) for c in counts.values())
    return out / total


def gain(slots: list[Slot], base: tuple[str, ...], extra: tuple[str, ...], rng: random.Random) -> float:
    """I(P; extra | base), the plug-in bias taken away by the choices dealt among the words of the same base."""
    observed = entropy(slots, base + extra)
    nulls = [entropy(dealt(slots, base, rng), base + extra) for _ in range(DRAWS)]
    return float(np.mean(nulls)) - observed


def dealt(slots: list[Slot], base: tuple[str, ...], rng: random.Random) -> list[Slot]:
    groups: dict[tuple, list[int]] = collections.defaultdict(list)
    for at, s in enumerate(slots):
        groups[s.key(base)].append(at)
    out = list(slots)
    for members in groups.values():
        choices = [slots[at].choice for at in members]
        rng.shuffle(choices)
        for at, choice in zip(members, choices):
            out[at] = replace(slots[at], choice=choice)
    return out


def by_place(slots: list[Slot]) -> list[Slot]:
    return [replace(s, choice={"first": "y", "middle": "o", "last": "qo"}[s.place]) for s in slots]


def free_bit(slots: list[Slot], rng: random.Random) -> list[Slot]:
    return [replace(s, choice=rng.choice(("o", "y"))) for s in slots]


def describe_column(name: str, slots: list[Slot], rng: random.Random) -> str:
    """The choice at the first word of a line and the first unit of every first word against the f66r column."""
    column = line_plan.column_signs()
    first = collections.Counter(s.choice for s in slots if s.place == "first")
    inner = collections.Counter(s.choice for s in slots if s.place == "middle")
    shared = {"o", "y"}
    ratio = lambda c: c["y"] / max(1, c["o"] + c["y"])
    parts = line_plan.text_of("zl", None) if name == "ZL" else line_plan.text_of("remotefox", sources.read_pages())
    firsts = collections.Counter(p.words[0][0] for p in parts if p.words)
    inners = collections.Counter(w[0] for p in parts for w in p.words[1:-1])
    distance = line_plan.tvd(firsts, column)
    drawn = np.array([line_plan.tvd(line_plan.drawn(inners, sum(firsts.values()), rng), column) for _ in range(DRAWS)])
    return "\n".join(
        [
            "  column: the choice at the first word "
            + " ".join(f"{c} {first[c]}" for c in CHOICES.values())
            + "; in the middle "
            + " ".join(f"{c} {inner[c]}" for c in CHOICES.values()),
            (
                f"    y / (o + y): first word {ratio(first):.2f}, middle {ratio(inner):.2f}, the column {column['y'] / max(1, column['y'] + column['o']):.2f} ({column['y']} y, {column['o']} o of {sum(column.values())} signs; "
                f"{sum(column[c] for c in shared)} of them o or y)"
            ),
            f"    the first unit of every first word ({sum(firsts.values())}): "
            + " ".join(f"{u} {n}" for u, n in firsts.most_common(10)),
            f"    its total variation to the column {distance:.3f}; first units of inner words drawn as many {drawn.mean():.3f} +- {drawn.std():.3f} (z {(distance - drawn.mean()) / (drawn.std() or 1e-9):+.1f})",
        ]
    )


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
