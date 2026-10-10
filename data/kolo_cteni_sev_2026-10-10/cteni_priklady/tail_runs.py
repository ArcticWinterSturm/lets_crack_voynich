"""
The end of ring 3 and the word outside the wheel in the book, counted against chance.

1 Runs of three neighbouring words of ring 3 and of ring 1 found in the book when a word is brought to: its
  start taken off, t as k, f as p, sh as ch, a run of e as one e, edy as ey, and the signs of the aiin family
  (aiin ain aiir air ar) as one sign N (RemoteFox's hypothesis). Where they stand; and the same number for
  the ring with its words dealt anew (500 times).
2 On f86v6: 'dairal' followed by 'daiin', and a line that begins 'd+N, N, (q)o+t/k+al'. How often the words of
  the page dealt anew over its lines give each, and both (20 000 deals); the same for f86v5 and f86v6 as one
  pool. And how many pages of the book have a line beginning 'd+N, N, (q)o+t/k+al' at all.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > tail_runs_run.txt
"""

from __future__ import annotations

import re
import common
import random
import label_pages

SEED = 20261010
FAMILY = ("aiin", "ain", "aiir", "air", "ar")


def main() -> None:
    rng = random.Random(SEED)
    pages = label_pages.read()
    lines = [(page.name, line.locus, line.kind, ["".join(word) for word in line.words]) for page in pages.values() for line in page.lines if page.name != "f57v"]
    index: dict[tuple[str, str, str], list[str]] = {}
    for _, locus, _, words in lines:
        rests = [bare(word) for word in letter_off(words)]
        for at in range(len(rests) - 2):
            index.setdefault(tuple(rests[at : at + 3]), []).append(locus)
    print("1 runs of three neighbouring ring words in the book (aiin family as one sign)")
    for name, written in (("ring 3", common.RING3), ("ring 1", common.RING1), ("ring 3, then ring 1, then ring 3 again (the loop)", common.RING3 + " " + common.RING1 + " daiin otey")):
        words = [word for word, is_mark in common.items(written) if not is_mark]
        rests = [bare(word) for word in words]
        hits = [(words[at : at + 3], index[tuple(rests[at : at + 3])]) for at in range(len(rests) - 2) if tuple(rests[at : at + 3]) in index]
        places = sum(len(found) for _, found in hits)
        print(f"   {name}: {len(hits)} runs at {places} places: " + "; ".join(f"{' '.join(run)} at {', '.join(found)}" for run, found in hits))
        dealt, dealt_places = [], []
        for _ in range(500):
            mixed = rng.sample(rests, len(rests))
            found = [index[tuple(mixed[at : at + 3])] for at in range(len(mixed) - 2) if tuple(mixed[at : at + 3]) in index]
            dealt.append(len(found))
            dealt_places.append(sum(len(f) for f in found))
        print(f"      words dealt anew: {sum(dealt) / 500:.2f} runs on average, as many in {sum(value >= len(hits) for value in dealt) / 500:.1%}; places {sum(dealt_places) / 500:.2f}, as many in {sum(value >= places for value in dealt_places) / 500:.1%}")

    print("\n2 f86v6")
    text = {name: [["".join(word) for word in line.words] for line in pages[name].lines if line.kind.startswith("P")] for name in ("f86v5", "f86v6")}
    for label, names in (("f86v6 alone", ("f86v6",)), ("f86v5 and f86v6 as one pool", ("f86v5", "f86v6"))):
        rows = [words for name in names for words in text[name]]
        pool = [word for words in rows for word in words]
        real = (pair(rows), head(rows))
        both = one = two = 0
        deals = 20000
        for _ in range(deals):
            rng.shuffle(pool)
            mixed, at = [], 0
            for words in rows:
                mixed.append(pool[at : at + len(words)])
                at += len(words)
            a, b = pair(mixed) > 0, head(mixed) > 0
            one += a
            two += b
            both += a and b
        print(f"   {label} ({len(rows)} lines, {len(pool)} words): real dairal+daiin {real[0]}, line heads 'd+N N (q)otal' {real[1]}; dealt: dairal+daiin in {one / deals:.2%}, such a line head in {two / deals:.2%}, both in {both / deals:.3%}")
    heads = [(name, locus) for name, locus, kind, words in lines if kind.startswith("P") and head([words])]
    print(f"   lines of the whole book that begin 'd+N, N, (q)o+t/k+al': {heads}")
    anywhere = [(locus, " ".join(words[at : at + 3])) for _, locus, kind, words in lines if kind.startswith("P") for at in range(len(words) - 2) if is_d(words[at]) and words[at + 1] in FAMILY and is_t(words[at + 2])]
    print(f"   the same run anywhere in a line: {anywhere}")
    loose = [(locus, " ".join(words[at : at + 3])) for _, locus, kind, words in lines for at in range(len(words) - 2) if bare(words[at]) == "N" and words[at].startswith(("d", "s")) and bare(words[at + 1]) == "N" and words[at + 1][0] == "a" and re.fullmatch(r"q?o[tk]al", words[at + 2])]
    print(f"   with any start d or s on the first word, every locus: {loose}")


def is_d(word: str) -> bool:
    return word.startswith("d") and word[1:] in FAMILY


def is_t(word: str) -> bool:
    return re.fullmatch(r"q?o[tk]al", word) is not None


def pair(rows: list[list[str]]) -> int:
    return sum(one == "dairal" and other == "daiin" for words in rows for one, other in zip(words, words[1:]))


def head(rows: list[list[str]]) -> int:
    return sum(len(words) > 2 and is_d(words[0]) and words[1] in FAMILY and is_t(words[2]) for words in rows)


def letter_off(words: list[str]) -> list[str]:
    if words and re.match(r"^[ptkf](d|ch|sh)", words[0]):
        return [words[0][1:]] + words[1:]
    return words


def bare(word: str) -> str:
    _, rest = common.cut(word, True)
    rest = re.sub(r"e+", "e", rest)
    rest = re.sub(r"edy$", "ey", rest)
    return re.sub(r"(ain|air|ar)$", "N", rest)


if __name__ == "__main__":
    main()
