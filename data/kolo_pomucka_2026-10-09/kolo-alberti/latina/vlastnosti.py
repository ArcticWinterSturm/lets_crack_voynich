"""
What falls out of each variant by itself: the paragraph of the herbal written by variants 1 to 4, and the output
looked at for the properties of the text of the manuscript named in the task (build of the word, the four
cores, the count of e, the seam, the edges of the line). Counts are "k of n words of the output", nothing is
tested against chance.

Run from data/ with PYTHONPATH=../scripts:<this folder>
"""

from __future__ import annotations

import latlib
import word_parts
import v1_slabikar
import v2_alberti
import v3_ram
import v4_telo_konec
from pathlib import Path
from lines import GLYPHS
from q_marker import read_lines
from collections import Counter

GALLOWS = {"k", "t", "p", "f", "ckh", "cth", "cph", "cfh"}
BENCH = {"ch", "sh"}
LINE_SIGNS = ("y", "d", "s")
SEAM = ("y", "n", "r", "s", "o", "l")


def main() -> None:
    known = {word.replace(",", "") for line in read_lines(Path("ZL3b-n.txt")) for word in line.words}
    home = latlib.new_wheel()
    words = latlib.herbal_paragraph()
    chunks = [words[at : at + 10] for at in range(0, len(words), 10)]

    outputs: dict[str, list[list[str]]] = {}
    cells = latlib.table(home)
    for index, name in enumerate(v1_slabikar.RINGS):
        outputs[f"1, {v1_slabikar.SAID[name]} alone"] = [
            [(cells[v1_slabikar.QUARTER[vowel], latlib.CONSONANTS.index(consonant) + 1][name] or latlib.Under("·", False)).text for word in chunk for consonant, vowel, _ in latlib.syllables(word)] for chunk in chunks
        ]
    outputs["2, rule first"] = [v2_alberti.told(home, chunk, LINE_SIGNS[number % 3], "first", quiet=True)[0] for number, chunk in enumerate(chunks)]
    outputs["2, rule round"] = [v2_alberti.told(home, chunk, LINE_SIGNS[number % 3], "round", quiet=True)[0] for number, chunk in enumerate(chunks)]
    outputs["3, fill one"] = [v3_ram.told(home, chunk, LINE_SIGNS[number % 3], quiet=True)[0] for number, chunk in enumerate(chunks)]
    outputs["3, fill both"] = [v3_ram.told(home, chunk, LINE_SIGNS[number % 3], quiet=True)[1] for number, chunk in enumerate(chunks)]
    static = latlib.table(home)
    outputs["4, body and end"] = [v4_telo_konec.told(home, static, chunk, LINE_SIGNS[number % 3], quiet=True)[0] for number, chunk in enumerate(chunks)]

    for title, lines in outputs.items():
        flat = [word for line in lines for word in line]
        kinds = Counter(flat)
        print(f"## variant {title}: {len(flat)} words, {len(kinds)} different")
        print("  first ten: " + " ".join(flat[:10]))
        print("  most written: " + ", ".join(f"{word} {count}" for word, count in kinds.most_common(8)))
        print(f"  the book knows {sum(1 for word in kinds if word in known)} of the {len(kinds)} different words ({sum(count for word, count in kinds.items() if word in known)} of {len(flat)} written)")
        longer = [word for word in kinds if len(GLYPHS.findall(word)) >= 3]
        print(f"  of the different words of three signs and more the book knows {sum(1 for word in longer if word in known)} of {len(longer)}; not known: " + " ".join(word for word in longer if word not in known)[:260])

        faults = Counter()
        sound = 0
        for word in flat:
            found = wrong(word)
            faults.update(found)
            sound += not found
        print(f"  build of the word: {sound} of {len(flat)} break none of the rules; broken: " + (", ".join(f"{fault} {count}" for fault, count in faults.most_common()) or "nothing"))

        cores = Counter(core_kind(word) for word in flat)
        print("  cores: " + ", ".join(f"{kind} {count}" for kind, count in cores.most_common()))
        endings = Counter("".join(word_parts.split(tuple(GLYPHS.findall(word)))[2]) or "-" for word in flat)
        print("  endings: " + ", ".join(f"{ending} {count}" for ending, count in endings.most_common(10)))
        starts = Counter("".join(word_parts.split(tuple(GLYPHS.findall(word)))[0]) or "-" for word in flat)
        print("  starts: " + ", ".join(f"{start} {count}" for start, count in starts.most_common(8)))
        runs = Counter(min(sum(1 for glyph in GLYPHS.findall(word) if glyph == "e"), 4) for word in flat)
        print("  e in a word: " + ", ".join(f"{count if count < 4 else '4 and more'}: {runs[count]}" for count in sorted(runs)))

        seam: dict[str, Counter] = {last: Counter() for last in SEAM}
        for line in lines:
            for one, other in zip(line, line[1:]):
                last, first = GLYPHS.findall(one)[-1:], GLYPHS.findall(other)[:1]
                if last and first and last[0] in seam:
                    seam[last[0]][first[0]] += 1
        print("  seam, after the last sign the next word begins with: " + "; ".join(f"{last} -> " + (", ".join(f"{first} {count}" for first, count in found.most_common(4)) or "none") for last, found in seam.items()))
        print("  the last words of the lines: " + " ".join(line[-1] for line in lines if line))
        print()


def wrong(word: str) -> list[str]:
    """
    The rules of the build of a word of the manuscript that a word breaks.
    """
    glyphs = GLYPHS.findall(word)
    found = []
    if any(glyph.isdigit() or glyph in ("v", "x", "c", "g", "·", "?") for glyph in glyphs):
        found.append("a sign the book does not write")
    if any(glyph == "q" and (place != 0 or glyphs[1:2] != ["o"]) for place, glyph in enumerate(glyphs)):
        found.append("q not at the start before o")
    if any(glyph == "n" and (place != len(glyphs) - 1 or place == 0 or not (glyphs[place - 1].startswith("i") or glyphs[place - 1] == "a")) for place, glyph in enumerate(glyphs)):
        found.append("n not at the end after i or a")
    if glyphs and (glyphs[0] == "e" or glyphs[0].startswith("i") or glyphs[-1] == "e" or glyphs[-1].startswith("i")):
        found.append("e or i on the edge")
    if sum(1 for glyph in glyphs if glyph in GALLOWS) > 1:
        found.append("two gallows")
    if any(one in ("p", "f") and other == "e" for one, other in zip(glyphs, glyphs[1:])):
        found.append("p or f before e")
    if "eeee" in word:
        found.append("four e")
    if len(glyphs) > 9:
        found.append("longer than nine signs")
    return found


def core_kind(word: str) -> str:
    """
    The core of a word as one of the four that make half of the book (k, none, ch, kch; t as k, sh as ch), or other.
    """
    core = word_parts.split(tuple(GLYPHS.findall(word)))[1]
    merged = tuple({"t": "k", "sh": "ch"}.get(glyph, glyph) for glyph in core)
    return {(): "none", ("k",): "k", ("ch",): "ch", ("k", "ch"): "kch"}.get(merged, "other")


if __name__ == "__main__":
    main()
