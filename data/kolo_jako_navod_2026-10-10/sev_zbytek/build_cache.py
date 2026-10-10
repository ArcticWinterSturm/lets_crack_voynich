"""
Dump the paragraph text of the book once, so that the play with the seam needs no corpus machinery afterwards.

Every line of paragraph text (locus kind P), all hands: page, locus, hand, language, whether the line opens a
paragraph, and its words in three forms: as written (raw EVA strings), the bucket form with free variants merged
(the form the seam table of scripts/f57v_mark_readings.py is counted in; t as k, f as p, sh as ch) and the clean
form (noise and the extra letter of the line start taken off) merged. Words are lists of glyphs.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import json
import sys
import corpus
import metrics
from pathlib import Path

OUT = Path(sys.argv[1])


def main() -> None:
    found = corpus.paragraph_tokens()
    lines = []
    for number, paragraph in enumerate(found):
        for place, line in enumerate(paragraph):
            first = line[0]
            lines.append(
                {
                    "page": first.page,
                    "locus": first.locus,
                    "hand": first.hand,
                    "language": first.language,
                    "picture": first.picture,
                    "paragraph": number,
                    "line_in_paragraph": place,
                    "lines_in_paragraph": len(paragraph),
                    "written": [token.written for token in line],
                    "noise": [token.noise for token in line],
                    "letter": [token.letter for token in line],
                    "bucket": [list(word) for token in line for word in corpus.words_of(token, metrics.LAYERS["bucket"] + ("merged",))],
                    "clean": [list(word) for token in line for word in corpus.words_of(token, metrics.LAYERS["clean"] + ("merged",))],
                    "raw": [list(word) for token in line for word in corpus.words_of(token, metrics.LAYERS["written"])],
                }
            )
    OUT.write_text(json.dumps(lines, ensure_ascii=False))
    print(len(lines), "lines", sum(len(line["bucket"]) for line in lines), "bucket words", sum(len(line["raw"]) for line in lines), "raw words")
    by_hand = {}
    for line in lines:
        by_hand[line["hand"]] = by_hand.get(line["hand"], 0) + len(line["bucket"])
    print(by_hand)


if __name__ == "__main__":
    main()
