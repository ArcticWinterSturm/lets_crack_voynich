"""
Sanskrit as a candidate: the same measures on Sanskrit, Pali and Tibetan texts by words and by syllables (RemoteFox, 4 Oct 2026)

Of the languages measured, Sanskrit written with sandhi is the nearest to the manuscript in two hard things: the
end of a word goes with the beginning of the next, and the order of words is weak. A script of its own would
change everything counted on glyphs, so here only what no script changes: the size and growth of the vocabulary,
units written once, repeated pairs of neighbours, and what a unit says about the next one (the measures of
scripts/syllable_units.py, on the first 20 000 units). The texts are transliterated in letters; a syllable is
cut at vowel nuclei, which is rough for a transliteration that writes long vowels and aspirates with two letters.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/sanskrit_check.py > sanskrit_check_run.txt
"""

from __future__ import annotations

import corpus
from metrics import STACKS
from lm_gain import read_text
from syllable_units import HEAD
from syllable_units import told
from syllable_id import syllabify
from syllable_units import measured

TEXTS = ("sanskrit_caraka_ayurvedadipika", "sanskrit_pancatantra", "sanskrit_vagbhata_astangahrdaya", "pali_milindapanha", "pali_visuddhimagga", "tibetan_tengyur_medicine_vol198")
SHOWN = ("written", "careful", "loose")
VOWELS = "aeiou"


def main() -> None:
    print(HEAD)
    for stack in SHOWN:
        units = [w for paragraph in corpus.paragraphs(STACKS[stack] + ("merged",), language="B") for line in paragraph for w in line]
        print(told(f"manuscript B, {stack}", measured(units)))
    for name in TEXTS:
        words = read_text(name)
        print(told(name[:30] + ", words", measured(words)))
        print(told(name[:30] + ", syllables", measured([s for word in words for s in syllabify(word, VOWELS)])))


if __name__ == "__main__":
    main()
