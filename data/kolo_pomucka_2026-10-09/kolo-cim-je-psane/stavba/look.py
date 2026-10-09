"""
A first look at the material, nothing measured: the items of the rings of f57v as we read them, the words of
the wheel by place, and the rows the corpus table holds for f57v and for the kinds of text of the book.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/look.py > <this folder>/look_run.txt
"""

from __future__ import annotations

import corpus
import f57v_words
import f57v_reading
import f57v_turntable
from collections import Counter


def main() -> None:
    items = f57v_reading.joined(f57v_turntable.ring_items())
    for name, ring in items.items():
        print(f"{name}: {len(ring)} items")
        print("  " + " | ".join(f"{text}@{start:.1f}-{end:.1f}" for text, start, end in ring))
    print()

    places = f57v_words.words_of_wheel()
    print(f"words of the wheel: {len(places)} different")
    for word, where in places.items():
        print(f"  {word:<12} {', '.join(where)}")
    print()

    tokens = corpus.tokens()
    print(f"tokens: {len(tokens)}")
    wheel = [token for token in tokens if token.page == "f57v"]
    print(f"rows of f57v: {len(wheel)}")
    for token in wheel:
        print(f"  {token.locus:>4} {token.kind} hand {token.hand} lang {token.language} pic {token.picture} noise {token.noise:<10} {token.written:<12} careful [{token.careful}] loose [{token.loose}] standing [{token.standing}] bucket [{token.bucket}] pieces [{token.pieces}]")
    print()

    kinds = Counter((token.kind, token.hand) for token in tokens if token.page != "f57v")
    print("rows by kind and hand outside f57v:")
    for (kind, hand), count in sorted(kinds.items()):
        print(f"  {kind} hand {hand}: {count}")
    pictures = Counter((token.kind, token.picture) for token in tokens if token.page != "f57v")
    print("rows by kind and section outside f57v:")
    for (kind, picture), count in sorted(pictures.items()):
        print(f"  {kind} section {picture}: {count}")


if __name__ == "__main__":
    main()
