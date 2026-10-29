"""
The count of curves, item by item, on the wheel and on leaf f66r.

A curve is the c stroke: e is one, a bench (ch, sh) is two joined by a bar, a bench round a tall sign (cth, ckh,
cph, cfh) is two. Three counts of a word are printed: e alone, curves (benches as two), strokes of i.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import label_pages

PACK = Path("/tmp/claude-1000/-home-bystrousak-media-syncthing-syncthing-public-tmp-voynich/376a1663-2818-44cb-9566-241658a5081e/scratchpad/isolog/pack.json")
GLYPHS = re.compile(r"c[ktpf]h|ch|sh|i+|.")
BENCHES = {"ch", "sh", "cth", "ckh", "cph", "cfh"}


def main() -> None:
    pack = json.loads(PACK.read_text())
    for ring in ("ring1", "ring3", "ring4"):
        print(f"\n== {ring}: item, kind, middle angle, e, curves, strokes")
        for item in pack[ring]:
            text = item["text"]
            if item["kind"] == "word":
                print(f"{item['index']:3d} {text:<10} word {item['middle']:6.1f}   e {longest_e(text)}   curves {curves(text)}   strokes {strokes(text)}")
            else:
                print(f"{item['index']:3d} [{text}]")
        words = [item["text"] for item in pack[ring] if item["kind"] == "word"]
        print("curves of the words in order:", " ".join(str(curves(word)) for word in words))
        print("e runs of the words in order:", " ".join(str(longest_e(word)) for word in words))

    pages = label_pages.read()
    print("\n== f66r, line by line: words, curves, e runs")
    for line in pages["f66r"].lines:
        if not line.kind.startswith("P"):
            continue
        words = ["".join(word) for word in line.words]
        print(f"\n{line.locus}  {' '.join(words)}")
        print("   curves  " + " ".join(f"{curves(word):>{len(word)}}" for word in words))
        print("   e       " + " ".join(f"{longest_e(word):>{len(word)}}" for word in words))
        print("   strokes " + " ".join(f"{strokes(word):>{len(word)}}" for word in words))


def curves(word: str) -> int:
    return sum(2 if glyph in BENCHES else 1 if glyph == "e" else 0 for glyph in GLYPHS.findall(word))


def longest_e(word: str) -> int:
    return max((len(run) for run in re.findall(r"e+", word)), default=0)


def strokes(word: str) -> int:
    return max((len(run) for run in re.findall(r"i+", word)), default=0)


if __name__ == "__main__":
    sys.exit(main())
