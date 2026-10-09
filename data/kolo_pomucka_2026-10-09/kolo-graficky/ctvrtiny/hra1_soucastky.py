"""
Play 1: are the words of quarters 3 and 4 put together from the single signs, pairs and bare endings that
stand at the same place of the row in quarters 1 and 2?  For every word of the second half of the wheel the
components of the first half at the same place are listed and the glyphs of the word they cover are marked.
Nothing is measured against chance; a shifted place is printed beside it to show how cheap a match is.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import kvlib

GLYPHS = re.compile(r"\d+v?|c[ktpf]h|ch|sh|i+|[a-z]")
TEXT_RINGS = ("prstenec1", "prstenec3", "prstenec4")
UNITS = {"aiin", "ar", "dar", "vs", "yf", "vo"}
REACH = 0.6


def glyphs(text: str) -> list[str]:
    return GLYPHS.findall(text.rstrip("?"))


def is_component(name: str, text: str) -> bool:
    plain = text.rstrip("?")
    return len(glyphs(plain)) == 1 or plain in UNITS


def place_of(angle: float, cells: list) -> tuple[int, float]:
    """
    Quarter and the place inside it as a number from 1.0 to 17.99 (the place of the row whose span holds the angle).
    """
    for place, low, high in cells:
        span = (high - low) % 360
        inside = (angle - low) % 360
        if inside <= span:
            return place.quarter, place.place + inside / span
    raise ValueError(angle)


def items(made, cells) -> list[dict]:
    out = []
    for name in TEXT_RINGS:
        for item in made.standing(name):
            quarter, start = place_of(item.start, cells)
            end_quarter, end = place_of(item.end, cells)
            middle_quarter, middle = place_of(item.middle, cells)
            if end_quarter != quarter:
                end += kvlib.PLACES * ((end_quarter - quarter) % 4)
            if middle_quarter != quarter:
                quarter_of = middle_quarter
                start -= kvlib.PLACES * ((middle_quarter - quarter) % 4)
                end -= kvlib.PLACES * ((middle_quarter - quarter) % 4)
            else:
                quarter_of = quarter
            out.append({"ring": name[-1], "text": item.text, "quarter": quarter_of, "start": start, "end": end, "component": is_component(name, item.text)})
    return out


def covered(word: list[str], parts: list[list[str]]) -> tuple[list[bool], list[str]]:
    """
    Which glyphs of the word are covered by the given parts: a part of several glyphs must stand in the word
    as a block, a single glyph anywhere. Longest blocks first. Returns the marks and the blocks found.
    """
    marks = [False] * len(word)
    found = []
    for part in sorted(parts, key=len, reverse=True):
        size = len(part)
        if size < 2:
            continue
        for at in range(len(word) - size + 1):
            if word[at : at + size] == part and not any(marks[at : at + size]):
                marks[at : at + size] = [True] * size
                found.append("".join(part))
                break
    for part in parts:
        if len(part) == 1:
            for at, glyph in enumerate(word):
                if glyph == part[0] and not marks[at]:
                    marks[at] = True
                    break
    return marks, found


def blocks_at(components: list[dict], low: float, high: float) -> list[list[str]]:
    """
    Components whose span meets the span of places (within REACH), each alone, and neighbours in one ring and
    one quarter joined in the order they stand (a pair of marks read as one block).
    """
    near = [c for c in components if c["end"] >= low - REACH and c["start"] <= high + REACH]
    parts = [glyphs(c["text"]) for c in near]
    by_ring: dict[tuple[str, int], list[dict]] = {}
    for c in near:
        by_ring.setdefault((c["ring"], c["quarter"]), []).append(c)
    for group in by_ring.values():
        group.sort(key=lambda c: c["start"])
        for first in range(len(group)):
            for last in range(first + 1, len(group)):
                joined = [g for c in group[first : last + 1] for g in glyphs(c["text"])]
                parts.append(joined)
    return parts


def main() -> None:
    made = kvlib.wheel()
    cells = kvlib.cells(made)
    everything = items(made, cells)
    components = [i for i in everything if i["quarter"] in (1, 2) and i["component"]]
    words = [i for i in everything if i["quarter"] in (3, 4) and not i["component"]]
    print("components of quarters 1 and 2 (ring, quarter, place): ")
    for c in sorted(components, key=lambda c: (c["start"], c["quarter"], c["ring"])):
        print(f"  {c['text']:5s} r{c['ring']} Q{c['quarter']} {c['start']:5.1f}-{c['end']:5.1f}")
    print()
    print("words of quarters 3 and 4: components at the same place of quarters 1 and 2")
    hits = 0
    for w in sorted(words, key=lambda w: (w["quarter"], w["start"])):
        parts = blocks_at(components, w["start"], w["end"])
        word = glyphs(w["text"])
        marks, found = covered(word, parts)
        shown = "".join(g.upper() if m else g for g, m in zip(word, marks))
        singles = sorted({"".join(p) for p in parts if len(p) == 1})
        hits += bool(found)
        print(f"  Q{w['quarter']} r{w['ring']} {w['start']:5.1f}-{w['end']:5.1f} {w['text']:9s} -> {shown:12s} blocks {found or '-'}  single {' '.join(singles)}")
    print(f"words with a block of two or more glyphs from the same place: {hits} of {len(words)}")
    print()
    print("the same with the place shifted (how cheap is a block match)")
    for shift in range(1, kvlib.PLACES):
        count = 0
        for w in words:
            parts = blocks_at(components, (w["start"] - 1 + shift) % kvlib.PLACES + 1, (w["start"] - 1 + shift) % kvlib.PLACES + 1 + w["end"] - w["start"])
            count += bool(covered(glyphs(w["text"]), parts)[1])
        print(f"  shift {shift:2d}: {count} of {len(words)}")


if __name__ == "__main__":
    main()
