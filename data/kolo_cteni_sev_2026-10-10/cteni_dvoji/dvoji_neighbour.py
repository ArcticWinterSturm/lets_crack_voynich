"""
One more thing a part of a word can go with: the same part of the word before it, of the word two before it, and
the line it stands in (a setting that stays for a stretch of text).

The same measure as dvoji_parts.py (bits the context tells about the part once the rest of the word is known,
minus the mean of deals of the context among the writings of the same word; pairs of writings that agree with the
same and with another context). Contexts:
   the same part of the word before   its value there, 'none' when that word has no such part, nothing at a line start
   the same part of the word two before
   the same part of the word after
   the whole word before, as written (to see whether the neighbour says more than its part)
Parts as in dvoji_parts.PARTS plus the three pieces of the loose rest (front, e between, back).

Text      form clean (bucket beside it for the first context).
Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > dvoji_neighbour_run.txt
"""

from __future__ import annotations

import random
from collections import Counter

import dvoji_base as base
from dvoji_parts import PARTS
from dvoji_parts import told
from dvoji_parts import conditional_entropy
from dvoji_rests import in_pieces

SEED = 20261021


def piece_part(at: int):
    def cut_out(word: str) -> tuple[str, str] | None:
        start, _ = base.cut(word)
        found = in_pieces(base.key(word, "loose"))
        if found is None:
            return None

        return start + "|" + "+".join(piece or "-" for where, piece in enumerate(found) if where != at), found[at] or "-"

    return cut_out


EVERY = {**PARTS, "front piece": piece_part(0), "e between": piece_part(1), "back piece": piece_part(2)}


def main() -> None:
    rng = random.Random(SEED)
    for form in ("clean", "bucket"):
        lines = base.read(form)
        print(f"\n########## form {form}")
        for part, cut_out in EVERY.items():
            rows = []
            for line in lines:
                for at, unit in enumerate(line):
                    if unit is None or unit.mark:
                        continue

                    found = cut_out(unit.text)
                    if found is not None:
                        rows.append((neighbours(line, at, cut_out), found[0], found[1]))
            groups = Counter(word for _, word, _ in rows)
            kept = [row for row in rows if groups[row[1]] > 1]
            print(f"\n  part {part}: {len(kept)} writings; uncertain by {conditional_entropy([(word, value) for _, word, value in kept]):.3f} bit once the rest of the word is known")
            contexts = ("the same part of the word before", "the same part of the word two before", "the same part of the word after", "the whole word before") if form == "clean" else ("the same part of the word before",)
            for name in contexts:
                told(name, kept, lambda found, word: word, lambda found, name=name: found[name], rng)


def neighbours(line: base.Line, at: int, cut_out) -> dict[str, str | None]:
    def value(where: int) -> str | None:
        if not 0 <= where < len(line) or line[where] is None or line[where].mark:
            return None

        found = cut_out(line[where].text)
        return found[1] if found is not None else "none"

    before = line[at - 1].text if at and line[at - 1] is not None and not line[at - 1].mark else None
    return {"the same part of the word before": value(at - 1), "the same part of the word two before": value(at - 2), "the same part of the word after": value(at + 1), "the whole word before": before}


if __name__ == "__main__":
    main()
