"""
Variant 1, the syllabary: the wheel of f57v as drawn is a table of 17 places by 4 quarters. The 17 consonants of
the Latin alphabet stand in their order on the 17 places of the row (b c d f g h k l m n p q r s t x z), the vowel
picks the quarter (a first, e second, i third, o and u fourth: five vowels on four quarters, u goes with o). The
output of a syllable is what stands under its cell on rings 1, 3 and 4.

Nothing is measured against the manuscript; the tables are read from the drawn wheel and not tuned.

Run from data/ with PYTHONPATH=../scripts:<this folder>
"""

from __future__ import annotations

import latlib

QUARTER = {"a": 1, "e": 2, "i": 3, "o": 4, "u": 4}
RINGS = (latlib.OUTER, latlib.THIRD, latlib.INNER)
SAID = {latlib.OUTER: "ring 1", latlib.THIRD: "ring 3", latlib.INNER: "ring 4"}


def main() -> None:
    wheel = latlib.new_wheel()
    cells = latlib.table(wheel)

    print("## the entry: place of the row, its sign, the consonant put on it")
    print("  " + "  ".join(f"{place}:{cells[1, place][latlib.ROW].shown}={letter}" for place, letter in enumerate(latlib.CONSONANTS, 1)))
    print("  vowel -> quarter: a 1, e 2, i 3, o 4, u 4; a bare vowel is spelled with h (place 6), a consonant with no vowel borrows one")
    print()

    print("## aqua, step by step")
    for consonant, vowel, how in latlib.syllables(latlib.AQUA):
        quarter, place = QUARTER[vowel], latlib.CONSONANTS.index(consonant) + 1
        cell = cells[quarter, place]
        print(f"  {consonant}{vowel} ({how}): {consonant} is place {place} of the row (sign {cell[latlib.ROW].shown}), {vowel} is quarter {quarter}")
        for name in RINGS:
            print(f"      under it on {SAID[name]}: {cell[name].shown if cell[name] else 'nothing'}")
    print()

    for title, words in (("a few words", latlib.WORDS.split()), ("a paragraph of the herbal (Circa instans, Egerton 747)", latlib.herbal_paragraph())):
        print(f"## {title}")
        streams = {name: [] for name in RINGS}
        for word in words:
            found = latlib.syllables(word)
            read = []
            for consonant, vowel, how in found:
                cell = cells[QUARTER[vowel], latlib.CONSONANTS.index(consonant) + 1]
                read.append(tuple(cell[name].text if cell[name] else "·" for name in RINGS))
            spelled = " ".join(consonant + vowel if how != "echo" else consonant + "(" + vowel + ")" for consonant, vowel, how in found)
            print(f"  {word:<13} {spelled:<26} " + " | ".join(" ".join(item[index] for item in read) for index in range(3)))
            for index, name in enumerate(RINGS):
                streams[name] += [item[index] for item in read]
        print()
        for name in RINGS:
            print(f"  {SAID[name]} alone: " + " ".join(streams[name]))
        print()

    print("## can it be read back? cells that give the same output")
    for names in ((latlib.OUTER,), (latlib.THIRD,), (latlib.INNER,), (latlib.OUTER, latlib.THIRD), (latlib.THIRD, latlib.INNER), RINGS):
        seen: dict[tuple[str, ...], list[str]] = {}
        for (quarter, place), cell in cells.items():
            key = tuple(cell[name].text if cell[name] else "·" for name in names)
            seen.setdefault(key, []).append(f"{latlib.CONSONANTS[place - 1]}{'aeio'[quarter - 1]}")
        alone = sum(1 for found in seen.values() if len(found) == 1)
        empty = sum(len(found) for key, found in seen.items() if all(part == "·" for part in key))
        print(f"  {' + '.join(SAID[name] for name in names):<28} {len(seen):>2} different outputs for 68 cells; {alone} cells read back alone; {empty} cells with nothing under them")
    print()
    print("  ring 3 alone, the cells behind each output:")
    seen = {}
    for (quarter, place), cell in cells.items():
        seen.setdefault(cell[latlib.THIRD].text if cell[latlib.THIRD] else "·", []).append(f"{latlib.CONSONANTS[place - 1]}{'aeio'[quarter - 1]}")
    for text, found in seen.items():
        print(f"    {text:<9} {' '.join(found)}")


if __name__ == "__main__":
    main()
