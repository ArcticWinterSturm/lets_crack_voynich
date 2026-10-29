"""
The rest itself, piece by piece: what do the front piece, the e and the back piece of the loose rest go with?

The same measure as dvoji_parts.py, for the three pieces of what is left when start and dress are taken off:
   front   bench, tall sign, bench (in the classes of the loose level: ch, k or p, ckh or cph)
   e       an e between the pieces or none
   back    everything after it (o or a, N, d, the closing glyph, y)
Two writings are 'the same word except the piece' when the other two pieces and the start agree. Only rests that
fit the pattern of dvoji_rests.PIECES are counted (77 % of the words).

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > dvoji_pieces_context_run.txt
"""

from __future__ import annotations

import random
from collections import Counter

import dvoji_base as base
from dvoji_parts import SEED
from dvoji_parts import told
from dvoji_parts import CONTEXTS
from dvoji_parts import agreement
from dvoji_parts import writings_of
from dvoji_parts import conditional_entropy
from dvoji_rests import in_pieces


def main() -> None:
    rng = random.Random(SEED)
    for form in ("clean", "bucket"):
        writings = writings_of(base.read(form))
        print(f"\n########## form {form}: {len(writings)} writings")
        for at, part in enumerate(("front", "e", "back")):
            rows = []
            for writing in writings:
                start, _ = base.cut(writing.unit.text)
                found = in_pieces(base.key(writing.unit.text, "loose"))
                if found is not None:
                    others = "+".join(piece or "-" for where, piece in enumerate(found) if where != at)
                    rows.append((writing, start + "|" + others, found[at] or "-"))
            groups = Counter(word for _, word, _ in rows)
            kept = [row for row in rows if groups[row[1]] > 1]
            values = Counter(value for _, _, value in kept)
            print(f"\n  piece {part}: {len(rows)} writings fit the pattern, {len(kept)} stand in a word written at least twice")
            print(f"     values: " + ", ".join(f"{value} {times}" for value, times in values.most_common(10)))
            print(f"     the piece is uncertain by {conditional_entropy([(word, value) for _, word, value in kept]):.3f} bit once the rest of the word is known; any two writings of the same word agree in it in {agreement(kept):.1%}")
            for name, group_of, context_of in CONTEXTS:
                told(name, kept, group_of, context_of, rng)


if __name__ == "__main__":
    main()
