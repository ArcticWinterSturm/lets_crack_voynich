"""
The wheel of two discs shown on words: which words of f57r.1-6 and f66r.50-55 the cipher writes at the turn found
for their stretch and which not; where the cipher breaks, whatever the geometry; and which words carry the
difference between the drawn wheel and the wheels with dealt items.

Question  none of its own: it shows what disc_describe.py counts.
Measure   lines   per word of the lines: the place of the row, the items of ring 1 and of ring 3 or 4 it is
                  copied from at the best turn of its stretch, or `-`
          breaks  a word needs a HEAD (the beginning of an item of ring 1) and a TAIL (the end of an item of ring
                  3 or 4): the words of a text sorted by what they lack, with no geometry at all (any head with
                  any tail). The ceiling of the shape "head + tail"; what the standing wheel writes is less.
          excess  per word the number of stretches whose best turn writes it, on the drawn wheel and on the mean
                  of the matched wheels
Null      as disc_describe.py (matched), for `excess` only.
Control   none of its own.
Merged    nothing (disc_common, Word).

Run from data/:
    PYTHONPATH=../scripts:../workbench/b0/2026-12-07_disky ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_disky/disc_show.py lines
    PYTHONPATH=../scripts:../workbench/b0/2026-12-07_disky ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_disky/disc_show.py breaks
    PYTHONPATH=../scripts:../workbench/b0/2026-12-07_disky ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_disky/disc_show.py excess
"""

from __future__ import annotations

import argparse
import collections

import numpy as np

import disc_reader
import disc_common as common
from box.wheel import two_discs

SHOWN = (
    "f57r.1",
    "f57r.2",
    "f57r.3",
    "f57r.4",
    "f57r.5",
    "f57r.6",
    "f66r.50",
    "f66r.51",
    "f66r.52",
    "f66r.53",
    "f66r.54",
    "f66r.55",
)
SHOW_VIEWS = (("b row cut", "drawn", 0), ("b row cut", "drawn", 1), ("b line cut (I290)", "v3", 0))
BREAK_TEXTS = (("tutorial", 3), ("hand 2", 12), ("hand 3", 12))
TOP = 40
ORDER = (
    "head + tail exist",
    "one item of ring 1, 3 or 4 whole",
    "head only on rings 3 and 4",
    "no tail for any head",
    "no head on any ring",
)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("what", choices=("lines", "breaks", "excess"))
    args = parser.parse_args()
    {"lines": lines, "breaks": breaks, "excess": excess}[args.what]()


def lines() -> None:
    text = common.tutorial()
    discs = two_discs.Discs.drawn()
    for name, dial, reach in SHOW_VIEWS:
        shape = common.NAMED[name]
        written = common.written_map(discs, text, [shape], reach, (dial,))
        per = common.counts(written, text.stretch_of, len(text.stretches))[0, :, 0, :]
        print(f"\n== {name}: {shape}, dial {dial}, reach {reach} ==")
        for k, stretch in enumerate(text.stretches):
            loci = [locus for locus in dict.fromkeys(token.locus for token in stretch.tokens) if locus in SHOWN]
            if not loci:
                continue
            turn = int(per[:, k].argmax())
            standing = discs.standing(turn, dial, reach)
            ways = ways_of(standing, shape)
            print(
                f"stretch {stretch.name}: turn {turn} = the dial on `{standing.row[turn]}` of quarter {turn // 17 + 1} ({standing.degrees:.1f} deg), writes {int(per[turn, k])} of {len(stretch.tokens)} words"
            )
            for locus in loci:
                shown = []
                for token in stretch.tokens:
                    if token.locus != locus:
                        continue
                    found = next((ways[reading] for reading in token.readings if reading in ways), None)
                    shown.append(f"{token.written}[{found}]" if found else f"{token.written}[-]")
                print(f"  {locus}: " + " ".join(shown))


def ways_of(standing: two_discs.Standing, shape: two_discs.Shape) -> dict[str, str]:
    """Per word a standing writes, where: the sign of the row and its quarter, the item above and the item below."""
    out: dict[str, str] = {}
    for place in range(two_discs.PLACES):
        for word, above, below in standing.ways_at(place, shape):
            out.setdefault(word, f"{standing.row[place]} q{place // 17 + 1}: {item_name(above)} + {item_name(below)}")
    return out


def item_name(lying: two_discs.Lying | None) -> str:
    return "-" if lying is None else f"r{lying.ring} {''.join(lying.signs)}"


def breaks() -> None:
    discs = two_discs.Discs.drawn()
    heads = {"".join(item[:cut]) for item in discs.items(two_discs.OUTER_RING) for cut in range(1, len(item) + 1)}
    tails = {
        "".join(item[cut:]) for ring in two_discs.INNER_RINGS for item in discs.items(ring) for cut in range(len(item))
    }
    inner_heads = {
        "".join(item[:cut])
        for ring in two_discs.INNER_RINGS
        for item in discs.items(ring)
        for cut in range(1, len(item) + 1)
    }
    print(f"heads (beginnings of items of ring 1): {len(heads)}; tails (ends of items of rings 3 and 4): {len(tails)}")
    print(
        "first signs of the items of ring 1: "
        + " ".join(
            f"{sign} {count}" for sign, count in collections.Counter(item[0] for item in discs.items(1)).most_common()
        )
    )
    print("tails that end on dy: " + " ".join(sorted(tail for tail in tails if tail.endswith("dy"))))
    print("tails that end on in: " + " ".join(sorted(tail for tail in tails if tail.endswith("in"))))
    for unit, pages in BREAK_TEXTS:
        text = disc_reader.unit_text(unit, pages)
        kinds: collections.Counter = collections.Counter()
        by_kind: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
        for token in text.tokens:
            kind = min((lacking(reading, heads, tails, inner_heads) for reading in token.readings), key=ORDER.index)
            kinds[kind] += 1
            by_kind[kind][token.written] += 1
        print(
            f"\n== {unit}, {pages} pages: {len(text.tokens)} words by what the shape head + tail lacks, no geometry asked =="
        )
        for kind in ORDER:
            listed = ", ".join(f"{word} {count}" for word, count in by_kind[kind].most_common(TOP))
            print(f"{kind:34} {kinds[kind]:5d} {kinds[kind] / len(text.tokens):6.3f}  {listed}")
        print_mends(text, heads, tails, discs)


def print_mends(text: common.Text, heads: set[str], tails: set[str], discs: two_discs.Discs) -> None:
    """
    Two ways the shape could be widened, counted with no geometry (ceilings, nothing is fitted): the tail from the
    end of an item of ring 1 too, and three pieces of one spoke (a head of ring 1, an end of an item of ring 3 and
    an end of an item of ring 4, the two inner ones in either order).
    """
    outer_tails = {"".join(item[cut:]) for item in discs.items(two_discs.OUTER_RING) for cut in range(len(item))}
    by_ring = {
        ring: {"".join(item[cut:]) for item in discs.items(ring) for cut in range(len(item))}
        for ring in two_discs.INNER_RINGS
    }

    def two(word: str) -> bool:
        return in_two(word, heads, tails)

    def outer(word: str) -> bool:
        return in_two(word, heads, outer_tails)

    def three(word: str) -> bool:
        return in_three(word, heads, by_ring[3], by_ring[4]) or in_three(word, heads, by_ring[4], by_ring[3])

    base = sum(any(two(reading) for reading in token.readings) for token in text.tokens)
    for name, mend in (
        ("tail also from the end of an item of ring 1", outer),
        ("three pieces: head r1 + end r3 + end r4, either order", three),
    ):
        gained = collections.Counter(
            token.written
            for token in text.tokens
            if not any(two(reading) for reading in token.readings) and any(mend(reading) for reading in token.readings)
        )
        count = sum(gained.values())
        print(
            f"  mend, {name}: {base} -> {base + count} words ({(base + count) / len(text.tokens):.3f}); gained: "
            + ", ".join(f"{word} {times}" for word, times in gained.most_common(15))
        )


def in_two(word: str, heads: set[str], tails: set[str]) -> bool:
    return any(word[:cut] in heads and word[cut:] in tails for cut in range(1, len(word)))


def in_three(word: str, heads: set[str], middles: set[str], tails: set[str]) -> bool:
    return any(
        word[:a] in heads and word[a:b] in middles and word[b:] in tails
        for a in range(1, len(word))
        for b in range(a + 1, len(word))
    )


def lacking(word: str, heads: set[str], tails: set[str], inner_heads: set[str]) -> str:
    """What a word lacks to be a head of ring 1 followed by a tail of ring 3 or 4 (module, breaks)."""
    cuts = range(1, len(word))
    if any(word[:cut] in heads and word[cut:] in tails for cut in cuts):
        return ORDER[0]
    if word in heads or word in tails:
        return ORDER[1]
    if any(word[:cut] in inner_heads and word[cut:] in tails for cut in cuts):
        return ORDER[2]
    if any(word[:cut] in heads or word[:cut] in inner_heads for cut in cuts):
        return ORDER[3]
    return ORDER[4]


def excess() -> None:
    text = common.tutorial()
    for name, dial, reach in SHOW_VIEWS[:2]:
        shape = common.NAMED[name]
        drawn = best_written(two_discs.Discs.drawn(), text, shape, dial, reach)
        dealt = np.mean(
            [
                best_written(two_discs.Discs.dealt(common.SEED + draw), text, shape, dial, reach)
                for draw in range(common.DRAWS)
            ],
            axis=0,
        )
        by_word: dict[str, list[float]] = collections.defaultdict(lambda: [0.0, 0.0])
        for token, here, there in zip(text.tokens, drawn, dealt):
            by_word[token.written][0] += here
            by_word[token.written][1] += there
        print(
            f"\n== {name}: {shape}, dial {dial}, reach {reach}: words written at the best turn of their stretch, drawn {drawn.sum():.0f}, matched mean {dealt.sum():.1f} =="
        )
        ranked = sorted(by_word.items(), key=lambda found: found[1][1] - found[1][0])
        print(
            "more on the drawn wheel: "
            + ", ".join(f"{word} {here:.0f} / {there:.1f}" for word, (here, there) in ranked[:20])
        )
        print(
            "more on the matched wheels: "
            + ", ".join(f"{word} {here:.0f} / {there:.1f}" for word, (here, there) in ranked[::-1][:12])
        )


def best_written(
    discs: two_discs.Discs, text: common.Text, shape: two_discs.Shape, dial: str, reach: int
) -> np.ndarray:
    """Per word of the text whether the best turn of its stretch writes it."""
    written = common.written_map(discs, text, [shape], reach, (dial,))[0, :, 0, :]
    per = common.counts(written[None, :, None, :], text.stretch_of, len(text.stretches))[0, :, 0, :]
    turns = per.argmax(axis=0)
    return written[turns[text.stretch_of], np.arange(len(text.tokens))].astype(float)


if __name__ == "__main__":
    main()
