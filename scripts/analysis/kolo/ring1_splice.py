"""
Is a word the left part of a ring-1 item cut by a line plus what the same line cuts from the turning discs?

Question  RemoteFox 6 Nov 2026: "možná u prvního kroku se nějak bere první znak nebo dva z prstence 1, napovídal by
          tomu qokar. možná nějak jezdíš po kole pravítkem, nebo nití, nebo zobáčkama a podle toho kam ti padnou
          odřízneš levou část slova". Without filler (6 Nov: every sign of the text is the wheel's) a form of this
          procedure stands only if it spells (nearly) every word of the page, and more of them than a wheel that only
          has the same pieces in other places.
Measure   per form, the share of f58r words (his reading) one line spells, ruler or thread, discs 1|2|34 (ring 1 on the
          stump, ring 2 and rings 3+4 turning), the line's angle and the turns free per word:
            F1  ring-1 item cut before the line + one piece of ring 3 or 4 on the same line
            F2  ring-1 item cut before the line + one or two pieces of rings 2 to 4 on the same line
            F3  any one to three pieces of one line (no ring-1 condition), for comparison
Null      the dealt wheel: the items of every ring dealt among its places (the places' arcs stay, an item's units are
          laid evenly over the arc of the place it lands on), the same code, --draws draws; z and the share of draws
          at or above the true wheel.
Control   a plant without filler: words written as F1 from the true wheel's pieces (a ring-1 left part and a ring-3/4
          piece) must be spelled as F1 on the true wheel and less on the dealt ones.
Merges    the wheel's units and their readings as box.wheel.compose (canon readings of the word, `ch`/`sh` signs).

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/ring1_splice.py cover > results/<dir>/ring1_splice_cover_run.txt
"""

from __future__ import annotations

import random
import argparse
import dataclasses
from dataclasses import dataclass

import numpy as np

from box import sources
from box.wheel import disc
from box.wheel import compose
from box.wheel.__main__ import word_readings

LAYOUT = "1|2|34"
MOST = 3
RINGS = (1, 2, 3, 4)
PLANT_WORDS = 200
SEED = 5802
PREDICTION = """\
Plant (F1 from the true wheel): F1 spells ~1.00 of it on the true wheel and clearly less on the dealt wheels.
f58r: if the first piece comes from ring 1 cut by the line, F1/F2 spell most words and more than on the dealt
wheels; F3 (no ring-1 condition) is the reference of how much any line spells."""


def main() -> None:
    args = parse_args()
    page = sources.page(args.page)
    print(sources.banner(page), flush=True)
    print(PREDICTION, flush=True)
    text = [word_readings(w.written) for paragraph in page[0].paragraphs for line in paragraph for w in line]
    true_wheel = disc.Wheel(discs=LAYOUT)
    plant = plant_words(compose.pieces(true_wheel), PLANT_WORDS, SEED)
    print(
        f"\n{args.page}: {len(text)} words; plant: {len(plant)} words written as F1; layout {LAYOUT}; {args.draws} draws\n"
    )

    true_cover = cover(true_wheel, text, plant)
    dealt_cover = []
    for draw in range(args.draws):
        dealt_cover.append(cover(dealt_wheel(random.Random(SEED + draw)), text, plant))
        print(f"  draw {draw + 1}/{args.draws}", flush=True)

    print()
    for name in ("plant", "text"):
        for form in FORMS:
            truth = true_cover[name][form]
            null = np.array([c[name][form] for c in dealt_cover])
            z = (truth - null.mean()) / null.std() if null.std() > 0 else float("nan")
            above = int((null >= truth).sum())
            print(
                f"{name:5} {form}  {FORM_TEXT[form]:42} true {truth:.3f}   dealt mean {null.mean():.3f} "
                f"(min {null.min():.3f}, max {null.max():.3f})   z {z:+.1f}   dealt >= true {above}/{len(null)}"
            )
        print()


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("command", choices=("cover",))
    p.add_argument("--page", default="f58r")
    p.add_argument("--draws", type=int, default=20)
    return p.parse_args()


def cover(wheel: disc.Wheel, text: list, plant: list) -> dict[str, dict[str, float]]:
    """The share of the text's and the plant's words each form spells on this wheel."""
    available = compose.pieces(wheel)
    out = {}
    for name, words in (("text", text), ("plant", plant)):
        counts = dict.fromkeys(FORMS, 0)
        for readings in words:
            found = compose.placements(readings, available, MOST)
            for form, test in FORMS.items():
                counts[form] += any(test(p) for p in found)
        out[name] = {form: n / len(words) for form, n in counts.items()}
    return out


def plant_words(available: list[compose.Piece], count: int, seed: int) -> list[tuple]:
    """Words written as F1: a ring-1 left part and a ring-3/4 piece (the turn of rings 3+4 lines them up)."""
    rng = random.Random(seed)
    firsts = [p for p in available if p.ring == 1 and p.part == "before"]
    seconds = [p for p in available if p.ring in (3, 4)]
    return [(rng.choice(firsts).readings[0] + rng.choice(seconds).readings[0],) for _ in range(count)]


def dealt_wheel(rng: random.Random, layout: str = LAYOUT) -> disc.Wheel:
    """The wheel with the items of every ring dealt among its places, each laid over the arc of its new place."""
    dealt = {}
    for ring in RINGS:
        items = disc.Wheel(discs=layout).items(ring)
        order = list(range(len(items)))
        rng.shuffle(order)
        dealt[ring] = tuple(moved(items[source], items[place]) for place, source in enumerate(order))
    return DealtWheel(discs=layout, dealt=tuple(sorted(dealt.items())))


def moved(item, place):
    """`item`'s text and units laid evenly over the arc of the item at `place`."""
    lo, span = arc_of(place)
    item_lo, item_span = arc_of(item)

    def to_place(angle: float) -> float:
        return (lo + ((angle - item_lo) % 360) / item_span * span) % 360

    units = tuple(dataclasses.replace(u, start=to_place(u.start), end=to_place(u.end)) for u in item.units)
    glyphs = tuple(dataclasses.replace(g, start=to_place(g.start), end=to_place(g.end)) for g in item.glyphs)
    return dataclasses.replace(item, place=place.place, units=units, glyphs=glyphs)


def arc_of(item) -> tuple[float, float]:
    """Start and length (degrees, clockwise) of an item's units."""
    lo = item.units[0].start
    return lo, ((item.units[-1].end - lo) % 360) or 360.0


def is_f1(p: compose.Placement) -> bool:
    first, rest = p.pieces[0], p.pieces[1:]
    return first.ring == 1 and first.part == "before" and len(rest) == 1 and rest[0].ring in (3, 4)


def is_f2(p: compose.Placement) -> bool:
    first, rest = p.pieces[0], p.pieces[1:]
    return first.ring == 1 and first.part == "before" and 1 <= len(rest) <= 2 and all(r.ring in (2, 3, 4) for r in rest)


def is_f3(p: compose.Placement) -> bool:
    return True


FORMS = {"F1": is_f1, "F2": is_f2, "F3": is_f3}
FORM_TEXT = {
    "F1": "ring-1 before + one piece of ring 3/4",
    "F2": "ring-1 before + 1-2 pieces of rings 2-4",
    "F3": "any 1-3 pieces of one line",
}


@dataclass(frozen=True)
class DealtWheel(disc.Wheel):
    dealt: tuple = ()

    def items(self, ring: int) -> list:
        found = dict(self.dealt)
        return list(found[ring]) if ring in found else super().items(ring)


if __name__ == "__main__":
    main()
