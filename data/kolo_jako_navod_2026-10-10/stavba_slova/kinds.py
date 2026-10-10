"""
The two kinds of word (with a run of e, with a) in the text, next to the wheel of f57v.

1  Words with e, with a, with both, with neither: the wheel (rings 1, 3, 4) and the text by hand; with the share
   of 'both' that would come if e and a did not know of each other.
2  In words with both: what stands between the last e of the first run and the next a (the joint).
3  The frames of the four words led by o, l, d, r: first sign (o l d r) against tail (od, ol, dar, dam) with a
   tall sign and a run of e between them; how often the book writes every frame.
4  Lines of f66r and of the book: share of words with e and with a by place counted from the end of the line.

Text as written, pages f57v and f66r left out (f66r alone in look 4); t counted with k and f with p in look 3.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this folder>/kinds.py
"""

from __future__ import annotations

import re
from collections import Counter

import corpus
from wheel import glyphs, pack, run_of_e

JOINT = re.compile(r"e+([^ea]*)a")
FRAME = re.compile(r"^(o|l|d|r)[kt]e{1,3}(od|ol|dar|dam|dal|or|ar|am|al|y|dy|ody|s|aiin|daiin)$")


def words_of(kind: str, hands: str, pages: set[str] | None = None, leave: set[str] = frozenset({"f57v", "f66r"})) -> list[list[str]]:
    found: dict[tuple[str, str], list[str]] = {}
    for token in corpus.tokens():
        if token.kind not in kind or token.hand not in hands:
            continue
        if pages is not None and token.page not in pages:
            continue
        if pages is None and token.page in leave:
            continue
        for word in corpus.words_of(token, ()):
            text = "".join(word)
            if text and "?" not in text:
                found.setdefault((token.page, token.locus), []).append(text)
    return list(found.values())


def kind_of(word: str) -> str:
    e, a = run_of_e(word) > 0, "a" in glyphs(word)
    return "both" if e and a else "e" if e else "a" if a else "neither"


def main() -> None:
    wheel = pack()
    wheel_words = [item["text"] for ring in ("ring1", "ring3", "ring4") for item in wheel[ring] if item["kind"] == "word"]
    groups = [("the wheel, rings 1, 3, 4", [wheel_words])] + [(name, words_of(kind, hands)) for name, kind, hands in (("hand 1, paragraphs", "P", "1"), ("hand 4, circles and rays", "CR", "4"), ("hands 2 and 3, paragraphs", "P", "23"), ("hand 5, paragraphs", "P", "5"))]
    print("== 1. words with e, with a, with both, with neither")
    for name, lines in groups:
        seen = Counter(kind_of(word) for line in lines for word in line)
        total = sum(seen.values())
        with_e, with_a = (seen["e"] + seen["both"]) / total, (seen["a"] + seen["both"]) / total
        print(f"  {name:28s} {total:6d} words: only e {100 * seen['e'] / total:4.1f} %, only a {100 * seen['a'] / total:4.1f} %, both {100 * seen['both'] / total:4.1f} % (if e and a were dealt apart {100 * with_e * with_a:4.1f} %), neither {100 * seen['neither'] / total:4.1f} %")
    print("\n== 2. the joint: between the run of e and the next a")
    for name, lines in groups:
        joints = Counter()
        for line in lines:
            for word in line:
                found = JOINT.search(word)
                if found:
                    joints[found.group(1) or "-"] += 1
        total = sum(joints.values())
        print(f"  {name:28s} {total:5d} words: " + ", ".join(f"{joint} {count} ({100 * count / total:.0f} %)" for joint, count in joints.most_common(7)))
    print("     the wheel's words with both: " + ", ".join(f"{word} [{JOINT.search(word).group(1) or '-'}]" for word in wheel_words if JOINT.search(word)))
    print("\n== 3. frames: first sign against tail, a tall sign and a run of e between (k with t)")
    book = Counter(word for kind, hands in (("PCRL", "12345"),) for line in words_of(kind, hands) for word in line)
    tails = ("od", "ol", "dar", "dam", "dal", "ar", "al", "or", "y", "dy", "ody", "aiin")
    print("     tail:    " + " ".join(f"{tail:>5s}" for tail in tails))
    for first in ("o", "l", "d", "r", "qo", "y", "-"):
        row = []
        for tail in tails:
            pattern = re.compile(rf"^{'' if first == '-' else first}[kt]e{{1,3}}{tail}$")
            row.append(sum(count for word, count in book.items() if pattern.match(word)))
        print(f"     {first:>2s} + k/t + e.. + " + " ".join(f"{count:5d}" for count in row))
    for word in ("okeeod", "oteeod", "lkeeol", "dkedar", "rkedam", "kedar", "kedam", "okedar", "okedam", "lkedar", "lkedam"):
        print(f"     {word}: {book[word]}", end=";")
    print()
    print("\n== 4. share of words with e and with a by place from the end of the line (lines of six and more words)")
    for name, lines in (("f66r", words_of("P", "12345", pages={"f66r"})), ("hand 1", words_of("P", "1")), ("hands 2 and 3", words_of("P", "23")), ("hand 4 circles and rays", words_of("CR", "4"))):
        long = [line for line in lines if len(line) >= 6]
        cells = {"e": [], "a": []}
        for back in range(6, 0, -1):
            words = [line[-back] for line in long]
            for glyph in ("e", "a"):
                cells[glyph].append(100 * sum(kind_of(word) in (glyph, "both") for word in words) / len(words))
        first = [line[0] for line in long]
        print(f"  {name:24s} {len(long):5d} lines; with e: first word {100 * sum(kind_of(w) in ('e', 'both') for w in first) / len(first):.0f} %, sixth from the end to the last: " + " ".join(f"{share:.0f}" for share in cells["e"]) + "   with a: first word " + f"{100 * sum(kind_of(w) in ('a', 'both') for w in first) / len(first):.0f} %, " + " ".join(f"{share:.0f}" for share in cells["a"]))


if __name__ == "__main__":
    main()
