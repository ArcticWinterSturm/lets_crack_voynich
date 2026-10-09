"""
What falls out of variant 5 by itself (the finger going round a wheel that does not turn), looked at with the
same counts as variants 1 to 4 in vlastnosti.py: the build of the word, the four cores, the count of e, the seam
(the five pairs of the task: y -> q, n -> o or ch, s -> a, r -> a, o -> l) and the last words of the lines.
Counts are "k of n words of the output"; nothing is tested against chance.

Run from data/ with PYTHONPATH=../scripts:<this folder>
"""

from __future__ import annotations

import latlib
import word_parts
import vlastnosti
import b2_v5_prst as walk
from pathlib import Path
from lines import GLYPHS
from q_marker import read_lines
from collections import Counter

TARGETS = (("y", "q"), ("n", "o"), ("n", "ch"), ("s", "a"), ("r", "a"), ("o", "l"))


def main() -> None:
    known = {word.replace(",", "") for line in read_lines(Path("ZL3b-n.txt")) for word in line.words}
    home = latlib.new_wheel()
    laid = {flavour: latlib.served(home, name) for flavour, name in walk.RING.items()}
    for flavour in walk.RING:
        lines = [out for _, out in walk.paragraph(laid, flavour)[0]]
        told(f"5, ring {flavour}", lines, known)


def told(title: str, lines: list[list[str]], known: set[str]) -> None:
    flat = [word for line in lines for word in line if word != "?"]
    kinds = Counter(flat)
    print(f"## variant {title}: {len(flat)} words, {len(kinds)} different")
    print("  first ten: " + " ".join(flat[:10]))
    print("  most written: " + ", ".join(f"{word} {count}" for word, count in kinds.most_common(8)))
    print(f"  the book knows {sum(1 for word in kinds if word in known)} of the {len(kinds)} different words ({sum(count for word, count in kinds.items() if word in known)} of {len(flat)} written)")
    sound = sum(1 for word in flat if not vlastnosti.wrong(word))
    faults = Counter(fault for word in flat for fault in vlastnosti.wrong(word))
    print(f"  build of the word: {sound} of {len(flat)} break none of the rules; broken: " + (", ".join(f"{fault} {count}" for fault, count in faults.most_common()) or "nothing"))
    cores = Counter(vlastnosti.core_kind(word) for word in flat)
    print("  cores: " + ", ".join(f"{kind} {count}" for kind, count in cores.most_common()))
    runs = Counter(min(sum(1 for glyph in GLYPHS.findall(word) if glyph == "e"), 4) for word in flat)
    print("  e in a word: " + ", ".join(f"{count if count < 4 else '4 and more'}: {runs[count]}" for count in sorted(runs)))
    endings = Counter("".join(word_parts.split(tuple(GLYPHS.findall(word)))[2]) or "-" for word in flat)
    print("  endings: " + ", ".join(f"{ending} {count}" for ending, count in endings.most_common(10)))

    seam: dict[str, Counter] = {}
    for line in lines:
        for one, other in zip(line, line[1:]):
            last, first = GLYPHS.findall(one)[-1:], GLYPHS.findall(other)[:1]
            if last and first:
                seam.setdefault(last[0], Counter())[first[0]] += 1
    print("  seam, after the last sign the next word begins with: " + "; ".join(f"{last} -> " + ", ".join(f"{first} {count}" for first, count in found.most_common(4)) for last, found in sorted(seam.items())))
    hits = [(last, first) for last, first in TARGETS if last in seam and seam[last].most_common(1)[0][0] == first]
    print(f"  the pairs of the task that are the most frequent start after their end: {len(hits)} of {len(TARGETS)}  {hits}")
    print("  the last words of the lines: " + " ".join(line[-1] for line in lines if line))
    print()


if __name__ == "__main__":
    main()
