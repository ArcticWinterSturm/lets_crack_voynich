"""
The transliteration without the signs RemoteFox read off the scans as other signs (12. 10. 2026, page
remotefox_abeceda.md): a copy of ZL3b-n.txt in the same format, with those signs written as what they are.

Swaps     g -> m; a bare h -> e; a bare c -> e; I -> e; b -> in; u -> an; j -> d; z -> ?.
          Bare means not part of ch, sh, cth, ckh, cph, cfh. The reading of z is not settled, so it is
          written as an unreadable place (?), and the readers leave out the word that holds it.
          j is a d in most places and an l in a few; which are the l is not marked yet, so every j is d.
Where     Only the text of a locus, after its tag. Tags and comments (<...>), numbered signs (@123;) and
          the marks of the format ([ : ] { } ' . , ? and the rest) stay as they are; both readings of an
          uncertain place ([a:b]) are swapped. Lines of the header and of comments are copied.

Writes ZL3b-n_normalized.txt beside the source and prints how many times each swap was made and the words
it touched most often.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/normalized_transliteration.py > normalized_transliteration_run.txt
"""

from __future__ import annotations

import re
from pathlib import Path
from collections import Counter

SOURCE = Path("ZL3b-n.txt")
NORMALIZED = Path("ZL3b-n_normalized.txt")
LOCUS = re.compile(r"(<f\w+\.\d+,[^>]*>\s+)(.*)")
PIECE = re.compile(r"<[^>]*>|@\d+;|c[ktpf]h|ch|sh|.")
SWAPS = {"g": "m", "h": "e", "c": "e", "I": "e", "b": "in", "u": "an", "j": "d", "z": "?"}
WORD = re.compile(r"[a-zA-Z']+")
SHOWN = 8


def main() -> None:
    made: Counter[str] = Counter()
    touched: dict[str, Counter[str]] = {sign: Counter() for sign in SWAPS}
    written = []
    for raw in SOURCE.read_text(encoding="latin-1").splitlines():
        locus = LOCUS.match(raw)
        if raw.startswith("#") or not locus:
            written.append(raw)
            continue

        pieces = PIECE.findall(locus[2])
        made.update(piece for piece in pieces if piece in SWAPS)
        for word in WORD.findall(re.sub(r"<[^>]*>|@\d+;", " ", locus[2])):
            for sign in {piece for piece in PIECE.findall(word) if piece in SWAPS}:
                touched[sign][word] += 1

        written.append(locus[1] + "".join(SWAPS.get(piece, piece) for piece in pieces))

    NORMALIZED.write_text("\n".join(written) + "\n", encoding="latin-1")
    print(f"written: {NORMALIZED}, {len(written)} lines")
    print("swap      times  words it touched most often")
    for sign, into in SWAPS.items():
        print(f"{sign:2} -> {into:3} {made[sign]:5}  " + ", ".join(f"{word} {times}" for word, times in touched[sign].most_common(SHOWN)))

    left = Counter(piece for raw in written for piece in PIECE.findall(text_of(raw)) if piece in SWAPS)
    print(f"left of the swapped signs in the written file: {dict(left) or 'none'}")


def text_of(raw: str) -> str:
    locus = LOCUS.match(raw)
    return locus[2] if locus and not raw.startswith("#") else ""


if __name__ == "__main__":
    main()
