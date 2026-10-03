"""
A running key that restarts (test proposed by the "historian" agent, 2 Oct 2026).

If every word is one plain letter added to the next letter of a text known by heart (a prayer), and the
key starts again at every paragraph or page, then the same place counted from that start always has the same
key letter, and what stands there depends on the place. Mutual information between the core of a word (and
the whole word class by first glyph and ending) and its ordinal number from the start of the paragraph and
from the start of the page (places 1 to LIMIT; the first line of a paragraph left out when counting from the
paragraph, since it is special anyway), minus the same with the words shuffled inside the unit.
Control: Latin letters under a running key of 60 letters restarted every 60 letters.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/running_key.py
"""

from __future__ import annotations

import math
import random
import statistics
from collections import Counter
from extra_letter import read
from word_parts import split
from lm_gain import read_text

LIMIT = 60
SHUFFLES = 40


def main() -> None:
    rng = random.Random(139)
    paragraphs = read()
    views = {"core": lambda w: "".join(split(w)[1]), "first glyph and ending": lambda w: w[0] + "|" + "".join(split(w)[2])}
    print(f"  mbit that the place (1 to {LIMIT}) tells about the word, above the unit shuffled (sd of the shuffles)")
    for language in ("A", "B"):
        by_page: dict[int, list] = {}
        units = []
        page = -1
        previous = None
        for lang, paragraph in paragraphs:
            if lang != language:
                continue
            units.append([w for line in paragraph[1:] for w in line])
        pages = page_units(language)
        for name, view in views.items():
            for label, stretch in (("from the paragraph start (first line left out)", units), ("from the page start", pages)):
                coded = [[view(w) for w in u[:LIMIT]] for u in stretch if len(u) >= 12]
                nulls = [information([rng.sample(u, len(u)) for u in coded]) for _ in range(SHUFFLES)]
                print(f"     Voynich {language}, {name:<24} {label:<48} {1000 * (information(coded) - statistics.fmean(nulls)):>7.1f} ({1000 * statistics.pstdev(nulls):.1f})   {sum(map(len, coded))} words")
    letters = [c for w in read_text("latin_herbarium_egerton747") for c in w][:24_000]
    alphabet = sorted(set(letters))
    key = [rng.randrange(len(alphabet)) for _ in range(LIMIT)]
    coded = [[alphabet[(alphabet.index(c) + key[i]) % len(alphabet)] for i, c in enumerate(letters[start : start + LIMIT])] for start in range(0, len(letters), LIMIT)]
    nulls = [information([rng.sample(u, len(u)) for u in coded]) for _ in range(SHUFFLES)]
    print(f"     control, Latin letters under a running key restarted every {LIMIT}: {1000 * (information(coded) - statistics.fmean(nulls)):.1f} ({1000 * statistics.pstdev(nulls):.1f})")


def page_units(language: str) -> list[list[tuple[str, ...]]]:
    from agent_tests import page_streams

    return page_streams(language)


def information(units: list[list[str]]) -> float:
    joint = Counter((i, w) for u in units for i, w in enumerate(u))
    places = Counter()
    words = Counter()
    for (i, w), n in joint.items():
        places[i] += n
        words[w] += n
    total = sum(joint.values())
    return sum(n / total * math.log2(n * total / (places[i] * words[w])) for (i, w), n in joint.items())


if __name__ == "__main__":
    main()
