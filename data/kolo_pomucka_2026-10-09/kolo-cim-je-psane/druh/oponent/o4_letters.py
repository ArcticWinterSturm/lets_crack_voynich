"""
Does the rule of the glyph in front of a line fire on the words of the wheel of f57v more seldom than on first
words of lines that are as rare and begin as often with such a glyph?

Question   The finder: 26 words of the wheel of 65 begin with a glyph of the start of a line (d p s t y) and the
           rule of the corpus fires on 4 (6.2 %); on the first words of lines it fires on 24.1 % (13.8 to
           40.8 % in pieces of 65). So the words of the wheel on d-, s-, y- are no common words with a glyph in
           front. The rule asks that the rest stands inside lines REST_FLOOR times and RATIO times as often as
           the whole word, so it depends on how rare the whole word is; and first words of lines begin with
           such a glyph in 56 %, the wheel in 40 %. Does the difference hold when both are held?
Measure    The share of words the rule fires on (corpus.letter_of, learned as corpus.build and her h_check.py
           learn it), in sets of a group of the book that hold, for every pair (bin of rarity of the written
           word; begins with a glyph of the start of a line or not), as many words as the part of the wheel:
           the next rows of every pair from a random start in the group, the walk going round its end.
           Groups: first words of lines (not of paragraphs), second words, words inside lines, last words,
           labels, words of circles, words of rays.
Known      The first words of lines against the words inside lines, both matched to the wheel: the rule must
answer     still tell them apart.
Null       The matched words inside lines, the labels and the circles: what the rule fires on where no glyph
           was put in front.
Merged     Nothing.
Prediction In the notes (oponent/poznamky.txt, O8), written before the first run.

Run from data/:
PYTHONPATH=../scripts:<this folder>:<folder above> uv run --project .. --with quickjs --with cairosvg python <this folder>/o4_letters.py > <this folder>/o4_letters_run.txt
"""

from __future__ import annotations

import opp
import corpus
import numpy as np
import wheel_kind as wk
from collections import Counter

SEED = 9102104
SETS = 300
LOW = 0.025
PARTS = ("wheel", "ring 1", "rings")


def main() -> None:
    rng = np.random.default_rng(SEED)
    written = wk.book("written")
    rows = written.rows
    rarity = opp.rarity_of_rows(written)
    text = [at for at, row in enumerate(rows) if row.kind == "P" and row.noise == "-" and row.length > 1]
    inside = Counter(rows[at].written for at in text if rows[at].place > 1)
    firsts = Counter(corpus.first_glyph(rows[at].written) for at in text if rows[at].place > 1)
    glyphs = corpus.enriched([rows[at].written for at in text if rows[at].place == 1 and not rows[at].opens], firsts)
    groups = {
        "first words of lines (not of paragraphs)": [at for at in text if rows[at].place == 1 and not rows[at].opens],
        "second words of lines": [at for at in text if rows[at].place == 2],
        "words inside lines": [at for at in text if 1 < rows[at].place < rows[at].length],
        "last words of lines": [at for at in text if rows[at].place == rows[at].length],
        "labels": [at for at, row in enumerate(rows) if row.kind == "L" and row.noise == "-"],
        "words of circles": [at for at, row in enumerate(rows) if row.kind == "C" and row.noise == "-"],
        "words of rays": [at for at, row in enumerate(rows) if row.kind == "R" and row.noise == "-"],
    }
    fired = {at: corpus.letter_of(rows[at].written, glyphs, inside) is not None for found in groups.values() for at in found}
    begins = {at: corpus.first_glyph(rows[at].written) in glyphs for found in groups.values() for at in found}
    print(f"glyphs of the start of a line: {' '.join(sorted(glyphs))}; the rule takes one off when the rest stands inside lines {corpus.REST_FLOOR} times and more and {corpus.RATIO} times as often as the whole word")
    print("the rule by rarity of the written word (stands elsewhere " + " / ".join(wk.ELSEWHERE) + "), on the words that begin with such a glyph: share the rule fires on (words)")
    for label, found in groups.items():
        cells = []
        for rare in range(opp.BINS):
            mine = [fired[at] for at in found if rarity[at] == rare and begins[at]]
            cells.append(f"{np.mean(mine):.1%} ({len(mine)})" if mine else "- (0)")
        print(f"  {label:<42}" + "   ".join(cells) + f"   all words of the group: begin {np.mean([begins[at] for at in found]):.1%}, fires {np.mean([fired[at] for at in found]):.1%}")

    parts = opp.parts_of_wheel()
    for part in PARTS:
        words = [word for run in parts[part] for word in run]
        keys = [(int(opp.profile_of([word], written).argmax()), corpus.first_glyph("".join(word)) in glyphs) for word in words]
        taken = [word for word in words if corpus.letter_of("".join(word), glyphs, inside)]
        wanted = Counter(keys)
        print(f"\n--- the {part}: {len(words)} written words; begin with such a glyph {sum(begin for _, begin in keys)}; the rule fires on {len(taken)} ({len(taken) / len(words):.1%}): {' '.join(''.join(word) for word in taken)} ---")
        print("  words of the part by (rarity, begins with such a glyph): " + ", ".join(f"{wk.ELSEWHERE[rare]} {'begins' if begin else 'other'} {count}" for (rare, begin), count in sorted(wanted.items())))
        for label, found in groups.items():
            plain = [np.mean([fired[at] for at in found[start : start + len(words)]]) for start in rng.integers(0, len(found) - len(words), SETS)]
            shelves = {key: np.array([place for place, at in enumerate(found) if (rarity[at], begins[at]) == key]) for key in wanted}
            if any(len(shelves[key]) < count for key, count in wanted.items()):
                print(f"  {label:<42}consecutive {ranged(plain)}, at or under the {part} {np.mean(np.array(plain) <= len(taken) / len(words)):.1%}; matched: too few rows of a pair")
                continue

            matched, spans = [], []
            for start in rng.integers(0, len(found), SETS):
                chosen, walked = [], 0
                for key, count in wanted.items():
                    mine = shelves[key]
                    first = int(np.searchsorted(mine, start))
                    places = mine[(first + np.arange(count)) % len(mine)]
                    chosen += [found[place] for place in places]
                    walked = max(walked, int((places[-1] - start) % len(found)) + 1)
                spans.append(walked)
                matched.append(np.mean([fired[at] for at in chosen]))
            print(f"  {label:<42}consecutive {ranged(plain)}, at or under the {part} {np.mean(np.array(plain) <= len(taken) / len(words)):.1%}; matched {ranged(matched)}, at or under the {part} {np.mean(np.array(matched) <= len(taken) / len(words) + 1e-9):.1%} (the longest walk of a pair, median {np.median(spans):.0f} of {len(found)} rows)")


def ranged(values: list[float]) -> str:
    return f"{np.median(values):.3f} ({np.percentile(values, 100 * LOW):.3f} - {np.percentile(values, 100 * (1 - LOW)):.3f})"


if __name__ == "__main__":
    main()
