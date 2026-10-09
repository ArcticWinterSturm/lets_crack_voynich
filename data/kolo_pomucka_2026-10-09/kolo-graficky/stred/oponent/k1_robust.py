"""
The opponent's second look at candidate K1: does the excess of near pairs under or facing an inscription hold
when the merging of twins is not the one chosen after the cases were seen, and do single words give the same
without any sewing?

Mergings tried, from none to the searcher's:
  raw       nothing merged (glyphs as written)
  standard  the free variants of the project only: t -> k, f -> p, cth -> ckh, cfh -> cph, a run of e -> one e,
            q in front taken off
  liquids   standard and r -> l
  searcher  t, p, f -> k; r -> l; a run of e -> o; the last y -> o; q taken off (twin_rank.py)

For each merging and each kind of candidate (pairs of neighbours of one ring; single words of three glyphs and
more) the real wheel and SHUFFLES shuffled wheels (the items of a ring dealt anew among its places): how many of
the nine inscriptions have a candidate within the limit that stands under the inscription or under its mirror
picture (an arc) or on the ray and the ray opposite (a ray). Printed as "real so many, shuffled usually so many".

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import re
import random
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from lines import GLYPHS
from k1_control import ARCS
from k1_control import RAYS
from k1_control import RINGS
from k1_control import meets
from k1_control import spans
from k1_control import distance

SHUFFLES = 200
LIMITS = (1, 2, 3)


def raw(word: str) -> tuple[str, ...]:
    return tuple(GLYPHS.findall(word))


def standard(word: str) -> tuple[str, ...]:
    word = word.removeprefix("q")
    word = word.replace("cth", "ckh").replace("cfh", "cph")
    word = re.sub(r"t(?!h)", "k", word)
    word = re.sub(r"f(?!h)", "p", word)
    return tuple(GLYPHS.findall(re.sub(r"e+", "e", word)))


def liquids(word: str) -> tuple[str, ...]:
    return tuple("l" if glyph == "r" else glyph for glyph in standard(word))


def searcher(word: str) -> tuple[str, ...]:
    word = word.removeprefix("q")
    word = re.sub(r"c[tpf]h", "ckh", word)
    word = re.sub(r"[tpf]", "k", word).replace("r", "l")
    word = re.sub(r"e+", "o", word)
    return tuple(GLYPHS.findall(re.sub(r"y$", "o", word)))


MERGINGS = {"raw": raw, "standard": standard, "liquids": liquids, "searcher": searcher}


def candidates(rings: dict[str, list[tuple[str, float, float]]], kind: str) -> list[tuple[str, float, float]]:
    found = []
    for name in RINGS:
        items = rings[name]
        for place, (text, start, end) in enumerate(items):
            if text.isdigit():
                continue
            if kind == "words":
                if len(GLYPHS.findall(text)) >= 3:
                    found.append((text, start, end))
                continue
            after, _, far = items[(place + 1) % len(items)]
            if not after.isdigit() and len(GLYPHS.findall(text + after)) >= 4:
                found.append((text + after, start, far))
    return found


def placed(rings: dict[str, list[tuple[str, float, float]]], kind: str, merging, limit: int) -> tuple[int, list[str]]:
    count = 0
    said = []
    given = [(merging(text), text, start, end) for text, start, end in candidates(rings, kind)]
    for text in list(ARCS) + list(RAYS):
        wanted = merging(text)
        near = [shown for form, shown, start, end in given if distance(wanted, form) <= limit and any(meets(start, end, low, high) for low, high in spans(text))]
        count += bool(near)
        if near:
            said.append(f"{text} < {' / '.join(near)}")
    return count, said


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    rings = {name: [(item.text, item.start, item.end) for item in wheel.standing(name)] for name in RINGS}
    rng = random.Random(66)
    dealt_wheels = []
    for _ in range(SHUFFLES):
        dealt = {}
        for name in RINGS:
            texts = [text for text, _, _ in rings[name]]
            rng.shuffle(texts)
            dealt[name] = [(text, start, end) for text, (_, start, end) in zip(texts, rings[name])]
        dealt_wheels.append(dealt)

    for kind in ("pairs", "words"):
        print(f"\n== {kind}: inscriptions (of 9) with a candidate within the limit standing under or facing")
        for name, merging in MERGINGS.items():
            for limit in LIMITS:
                real, said = placed(rings, kind, merging, limit)
                counts = sorted(placed(dealt, kind, merging, limit)[0] for dealt in dealt_wheels)
                print(f"   {name:<9} within {limit}: real {real}; shuffled median {counts[len(counts) // 2]}, from {counts[0]} to {counts[-1]}; as many as real or more in {sum(1 for count in counts if count >= real)} of {SHUFFLES}")
                if real:
                    print(f"             {'; '.join(said)}")


if __name__ == "__main__":
    main()
