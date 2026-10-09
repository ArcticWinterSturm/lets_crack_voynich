"""
Play with one control: is the word under the middle of an inscription of the centre the nearest of all words of the
wheel, once the twins are merged?

Candidates are every word of rings 1, 3 and 4 (three glyphs and more) and every two neighbouring items of one
ring written together. The twins merged on both sides: t, p, f -> k; r -> l; a run of e -> one e -> o; the
last y -> o; the q in front taken off. The distance is the number of glyphs to change, add or drop (edit
distance) between the inscription and the candidate. Printed: the nearest candidates of every inscription with
their angle, and where the candidates standing under the inscription come in that order.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import re
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual
from lines import GLYPHS

INSCRIPTIONS = (
    ("otodaram", "arc", 43.0, 70.6), ("oparairdly", "arc", 126.0, 155.0), ("olkeedal", "arc", 197.5, 225.5), ("otardaly", "arc", 252.0, 307.0),
    ("aralarar", "ray", 57.2, 59.6), ("okeely", "ray", 134.6, 142.7), ("ocfhor", "ray", 225.5, 236.2), ("okear", "ray", 225.5, 236.2), ("arkaldy", "ray", 316.6, 327.2),
)
SHOWN = 6


def twin(word: str) -> tuple[str, ...]:
    word = word.removeprefix("q")
    word = re.sub(r"c[tpf]h", "ckh", word)
    word = re.sub(r"[tpf]", "k", word).replace("r", "l")
    word = re.sub(r"e+", "o", word)
    word = re.sub(r"y$", "o", word)
    return tuple(GLYPHS.findall(word))


def distance(one: tuple[str, ...], other: tuple[str, ...]) -> int:
    row = list(range(len(other) + 1))
    for i, a in enumerate(one, 1):
        new = [i]
        for j, b in enumerate(other, 1):
            new.append(min(row[j] + 1, new[j - 1] + 1, row[j - 1] + (a != b)))
        row = new
    return row[-1]


def overlaps(start: float, end: float, low: float, high: float) -> bool:
    return (start - low) % 360 <= (high - low) % 360 or (low - start) % 360 <= (end - start) % 360


def main() -> None:
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    candidates = []
    for name in ("prstenec1", "prstenec3", "prstenec4"):
        items = wheel.standing(name)
        for place, item in enumerate(items):
            if len(GLYPHS.findall(item.text)) >= 3 and not item.text.isdigit():
                candidates.append((item.text, name[-1], item.start, item.end))
            after = items[(place + 1) % len(items)]
            if not item.text.isdigit() and not after.text.isdigit() and len(GLYPHS.findall(item.text + after.text)) >= 4:
                candidates.append((f"{item.text} {after.text}", name[-1], item.start, after.end))
    print(f"candidates: {len(candidates)} (words and pairs of neighbours of rings 1, 3, 4)\n")
    for text, kind, low, high in INSCRIPTIONS:
        if kind == "arc":
            middle = (low + (high - low) % 360 / 2) % 360
            span = (middle - 3, middle + 3)
        else:
            span = (min(low, high) - 1, max(low, high) + 1)
        scored = sorted(((distance(twin(text), twin(shown.replace(" ", ""))), shown, ring, start, end) for shown, ring, start, end in candidates), key=lambda given: (given[0], given[1]))
        under = [(place, given) for place, given in enumerate(scored, 1) if overlaps(given[3], given[4], *span)]
        best_under = under[0] if under else None
        ties = sum(1 for given in scored if given[0] < best_under[1][0]) if best_under else None
        print(f"{text}  ({kind}, under {span[0]:.0f}-{span[1]:.0f} degrees), {len(twin(text))} glyphs")
        print("   nearest on the wheel: " + ";  ".join(f"{shown} [{ring}: {start:.0f}-{end:.0f}] {score}" for score, shown, ring, start, end in scored[:SHOWN]))
        if best_under:
            score, shown, ring, start, end = best_under[1]
            print(f"   nearest of those under it: {shown} [{ring}: {start:.0f}-{end:.0f}] distance {score}; candidates nearer than that anywhere on the wheel: {ties}")
        print()


if __name__ == "__main__":
    main()
