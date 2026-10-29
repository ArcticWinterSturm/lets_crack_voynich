"""
The main find checked: a word of the wheel with no written mark before it begins with a sign of the line start
(d y s t p f) as often as a first word of a line, a word after a written mark as often as a word inside a line.

Our reading of the rings (pack.json) and the division of the transliteration ZL (sal y, dy das, s aiin; vs, ar,
yf, vo as words; g for m). For each: the two counts, the chance of a split that uneven when the same words are
dealt anew over the word places of their ring (20000 dealings), and Fisher's exact test.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

import json
import math
import random
from pathlib import Path
from lines import GLYPHS

PACK = json.loads((Path(__file__).parent.parent.parent / "isolog" / "pack.json").read_text())
SIGNS = {"d", "y", "s", "t", "p", "f"}
UNWRITTEN = {"v", "x", "172", "170", "171", "vo", "|"}
ZL = {
    "ring1": "| [v] sal [y] soeos vs ar okees [o] [d] soefchees [l] [g] sos okey defo [f] [o] rkedam [sh] ofol sar ddal yty [s] [y] daiir otey dshdy dkals oty pchchy [a] [r] opaiin dal karody [v] [r] okeey daram qokar okal okal [d] [o] [l] shkeal dy das [o] [k] sher [s] aiin",
    "ring3": "| daiin otey ofchey shes [o] [d] okeeod [l] [o] lkeeol dkedar yf aros [s] [y] chedaiin [k] eeety [x] deeodal vo tchor [ch] kedar dal [172] daiin aiin otal daro [v]",
    "ring4": "[o] [v] [l] [r] [m] aiin [d] [170] [c] [f] [s] [y] [l] [k] [x] [l] [r] [171] ar [o] [r] [y] [t] [l] [s] [d] [y] dar teodar otodal sheky oteeody [x] [s] [l]",
}


def ours() -> dict[str, list[tuple[str, bool]]]:
    out = {}
    for ring in ("ring1", "ring3", "ring4"):
        items = [(item["text"], item["kind"] == "mark") for item in PACK[ring]]
        out[ring] = ([("|", True)] if ring != "ring4" else []) + items
    return out


def theirs() -> dict[str, list[tuple[str, bool]]]:
    return {ring: [(token.strip("[]"), token.startswith("[") or token == "|") for token in written.split()] for ring, written in ZL.items()}


def places(rings: dict[str, list[tuple[str, bool]]]) -> list[tuple[str, bool, str]]:
    """
    Every word with whether a written mark stands before it; the ring is a loop except across the start bar.
    """
    out = []
    for ring, items in rings.items():
        for i, (text, mark) in enumerate(items):
            if mark or len(GLYPHS.findall(text)) < 2:
                continue
            before, before_mark = items[i - 1]
            written = before_mark and before not in UNWRITTEN
            out.append((ring, written, text))
    return out


def line_sign(word: str) -> bool:
    return GLYPHS.findall(word)[0] in SIGNS


def fisher(a: int, b: int, c: int, d: int) -> float:
    def p(x: int) -> float:
        return math.comb(a + b, x) * math.comb(c + d, a + c - x) / math.comb(a + b + c + d, a + c)
    return sum(p(x) for x in range(a, min(a + b, a + c) + 1))


def report(name: str, rings: dict[str, list[tuple[str, bool]]], extra_free: list[str]) -> None:
    found = places(rings)
    free = [w for _, written, w in found if not written] + extra_free
    marked = [w for _, written, w in found if written]
    a, b = sum(map(line_sign, free)), sum(map(line_sign, marked))
    print(f"\n{name}")
    print(f"  no written mark before: {a} of {len(free)} ({a / len(free):.0%}): " + " ".join(w.upper() if line_sign(w) else w for w in free))
    print(f"  after a written mark:   {b} of {len(marked)} ({b / len(marked):.0%}): " + " ".join(w.upper() if line_sign(w) else w for w in marked))
    print(f"  Fisher, one-sided: {fisher(a, len(free) - a, b, len(marked) - b):.4f}")
    rng = random.Random(17)
    as_uneven = 0
    for _ in range(20000):
        dealt_free = sum(map(line_sign, extra_free))
        for ring in rings:
            own = [(written, w) for r, written, w in found if r == ring]
            words = [w for _, w in own]
            rng.shuffle(words)
            dealt_free += sum(line_sign(w) for (written, _), w in zip(own, words) if not written)
        as_uneven += dealt_free >= a
    print(f"  words dealt anew over the word places of their ring: as many or more in the places without a written mark in {as_uneven} of 20000")
    for ring in rings:
        own = [(written, w) for r, written, w in found if r == ring]
        print(f"    {ring}: no written mark {sum(line_sign(w) for written, w in own if not written)} of {sum(not written for written, _ in own)}; after a written mark {sum(line_sign(w) for written, w in own if written)} of {sum(written for written, _ in own)}")


report("our reading of the rings", ours(), ["dairal"])
report("division of the transliteration", theirs(), ["dairal"])
