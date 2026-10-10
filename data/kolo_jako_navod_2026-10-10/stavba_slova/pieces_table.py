"""
The regularity as a table: front piece, count of e, back piece of the words the text really writes, laid next
to the row of seventeen and next to ring 4 of the wheel of f57v.

For hand 1 (wrote the wheel), hand 4 (circles and rays), hand 5 (wrote f66r) and hands 2 and 3:
- the twenty commonest front pieces and back pieces, each marked by what it takes to spell it: only plain signs
  of the row (o l d r k m f/p t y), also the extra items of ring 4 (s, aiin, ar), or signs the wheel has nowhere
  as an item of its own (ch sh q e a i n);
- the count of e;
- how the words of the wheel themselves use those pieces;
- which single sign stands before a word that would be a word of the text without it (the sign glued in front).

Forms of the text: as written and cut into standing words. Nothing is merged.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this folder>/pieces_table.py
"""

from __future__ import annotations

from collections import Counter

import corpus
from wheel import pack, pieces, three

ROW_PLAIN = set("oldrkmfpty")
RING4_MORE = {"s", "aiin", "ar"}
FORMS = (("as written", ()), ("standing words", ("noise", "letters", "standing")))
GROUPS = (("1", "P"), ("4", "CR"), ("5", "P"), ("23", "P"))
SHOWN = 20


def main() -> None:
    wheel = pack()
    wheel_words = [item["text"] for ring in ("ring1", "ring3", "ring4") for item in wheel[ring] if item["kind"] == "word"]
    for form, layers in FORMS:
        for hands, kind in GROUPS:
            words = ["".join(word) for line in corpus.lines(layers, kind=kind, hands=hands) for word in line if "?" not in word]
            print(f"\n== {form}, hand {hands} ({'circles and rays' if kind == 'CR' else 'paragraphs'}): {len(words)} words")
            table(words, wheel_words)
            glued(words)
    print("\n== the words of the wheel, piece by piece")
    front, back, runs = Counter(), Counter(), Counter()
    for word in wheel_words:
        cut = pieces(word)
        front[cut[0][0] or "-"] += 1
        back[cut[-1][2] or "-"] += 1
        runs[max(len(piece[1]) for piece in cut)] += 1
    print(f"  {len(wheel_words)} words; one setting: {sum(1 for word in wheel_words if three(word))}")
    print("  front piece of the first setting: " + ", ".join(f"{piece} {count}" for piece, count in front.most_common()))
    print("  back piece of the last setting:   " + ", ".join(f"{piece} {count}" for piece, count in back.most_common()))
    print("  longest run of e: " + ", ".join(f"{run}: {count}" for run, count in sorted(runs.items())))


def spelled(piece: str) -> str:
    if piece in ("", "-"):
        return "nothing"
    if piece in RING4_MORE:
        return "ring 4"
    if set(piece) <= ROW_PLAIN:
        return "row"
    for extra in ("aiin", "ar"):
        if piece.endswith(extra) and set(piece[: -len(extra)]) <= ROW_PLAIN:
            return "ring 4"
    if set(piece) <= ROW_PLAIN | {"s"}:
        return "ring 4"
    return "no"


def table(words: list[str], wheel_words: list[str]) -> None:
    cut = [three(word) for word in words]
    fits = [c for c in cut if c]
    print(f"  one setting of the ten places: {100 * len(fits) / len(words):.1f} % of words")
    wheel_front = Counter(pieces(word)[0][0] for word in wheel_words)
    wheel_back = Counter(pieces(word)[-1][2] for word in wheel_words)
    for name, column, on_wheel in (("front", 0, wheel_front), ("back", 2, wheel_back)):
        seen = Counter(c[column] for c in fits)
        total = sum(seen.values())
        share = Counter()
        for piece, count in seen.items():
            share[spelled(piece)] += count
        print(f"  {name} pieces: {len(seen)} different; spelled by the row alone {100 * share['row'] / total:.1f} %, nothing {100 * share['nothing'] / total:.1f} %, with s, aiin, ar of ring 4 {100 * share['ring 4'] / total:.1f} %, needing other signs {100 * share['no'] / total:.1f} %")
        print("     " + "  ".join(f"{piece or '-'} {100 * count / total:.1f}{'' if spelled(piece) in ('row', 'nothing') else '+' if spelled(piece) == 'ring 4' else '*'}{'[' + str(on_wheel[piece]) + ']' if on_wheel[piece] else ''}" for piece, count in seen.most_common(SHOWN)))
    runs = Counter(len(c[1]) for c in fits)
    print("  count of e: " + ", ".join(f"{run}: {100 * count / len(fits):.1f} %" for run, count in sorted(runs.items())))


def glued(words: list[str]) -> None:
    """
    A sign before a word: the word begins with the sign and a tall sign, and the rest is a word seen five times.
    """
    seen = Counter(words)
    before_tall, before_any = Counter(), Counter()
    for word, count in seen.items():
        for sign in ("qo", "ch", "sh", "o", "y", "d", "s", "l", "r", "q", "a", "e", "k", "t", "p", "f", "m", "n"):
            rest = word[len(sign) :]
            if word.startswith(sign) and len(rest) > 1 and seen[rest] >= 5:
                before_any[sign] += count
                if rest[0] in "ktpf":
                    before_tall[sign] += count
                break
    total = sum(before_tall.values())
    print("  sign glued before a word that begins with a tall sign: " + ", ".join(f"{sign} {100 * count / total:.1f} %" for sign, count in before_tall.most_common(9)))
    total = sum(before_any.values())
    print("  sign glued before any word: " + ", ".join(f"{sign} {100 * count / total:.1f} %" for sign, count in before_any.most_common(10)))


if __name__ == "__main__":
    main()
