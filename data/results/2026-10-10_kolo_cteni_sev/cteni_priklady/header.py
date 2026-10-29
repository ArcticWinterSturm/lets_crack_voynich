"""
The words before the table (daiin otey ofchey shes) and the entry at its end ([172] daiin aiin otal daro [v],
dairal outside): what the book does with them.

1 CLASSES  The four words of the header have rests that begin with a, t, f and sh: the four kinds of sign a
           rest begins with (a; k or t; p or f; ch or sh), each once. How many runs of four words do that: at the
           head of paragraphs and anywhere in lines, and with the words of every line in shuffled order.
2 THREE    The three writings of the opening word by word, start and rest, and what differs.
3 TAIL     In the book: 'dairal' and the word after it; runs 'd+N, N, (q)o+t/k+al' where N is a sign of the
           aiin family (aiin ain air aiir ar), anywhere and at the head of a line; against the words of every
           line of the page in shuffled order and against the words of the page dealt over its lines (300 times).
4 RUNS     Every run of three neighbouring words of ring 3 and of ring 1 (marks left out, starts taken off, t
           as k, f as p, sh as ch, runs of e as one e, edy as ey): where in the book the same three rests stand
           in a row. The same count for the ring with its words in shuffled order (300 times).

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > header_run.txt
"""

from __future__ import annotations

import re
import common
import random
import label_pages
from collections import Counter

SEED = 20261010
DEALS = 300
FAMILY = {"aiin", "ain", "air", "aiir", "ar"}
KINDS = {"a": "a", "k": "k", "p": "p", "ch": "ch"}
WRITINGS = {
    "f57v ring 3": "daiin otey ofchey shes",
    "f66r.50": "pdaiin oteedy opchedy chap chefchy shddy ypches cholpchd okedals",
    "f86v5.7": "pdaiin qoteedy opchey qopor otol kshdy qopcheey shdar fchcfhy",
}


def main() -> None:
    rng = random.Random(SEED)
    pages = label_pages.read()
    lines = [(page.name, line.locus, line.kind, ["".join(word) for word in line.words]) for page in pages.values() for line in page.lines if page.name != "f57v"]
    text = [row for row in lines if row[2].startswith("P")]
    classes(text, rng)
    three()
    tail(text, rng)
    runs(lines, rng)


def kind_of(word: str) -> str | None:
    _, first = common.shape(common.glyphs(word))
    return KINDS.get(first)


def classes(text: list, rng: random.Random) -> None:
    print("1 CLASSES: runs of four words whose rests begin with a, k/t, p/f, ch/sh, each once")
    for label, runs in (("first four words of a paragraph line (kind P0 opening lines are not marked here: every line)", [row[3][:4] for row in text if len(row[3]) >= 4]), ("any four words in a row", [row[3][at : at + 4] for row in text for at in range(len(row[3]) - 3)])):
        hits = sum(sorted(filter(None, (kind_of(word) for word in run))) == ["a", "ch", "k", "p"] and all(kind_of(word) for word in run) for run in runs)
        print(f"   {label}: {hits} of {len(runs)} = {hits / len(runs):.2%}")
    real = sum(all_four(row[3][at : at + 4]) for row in text for at in range(len(row[3]) - 3))
    dealt = []
    for _ in range(40):
        dealt.append(sum(all_four(mixed[at : at + 4]) for row in text for mixed in [rng.sample(row[3], len(row[3]))] for at in range(len(mixed) - 3)))
    print(f"   anywhere: {real}; words of every line in shuffled order: {sum(dealt) / len(dealt):.1f} on average")
    stripped = [strip_letter(row[3]) for row in text]
    firsts = [row[:4] for row in stripped if len(row) >= 4]
    print(f"   first four words of a line, a tall sign before d or ch at the head taken off: {sum(all_four(run) for run in firsts)} of {len(firsts)}")


def strip_letter(words: list[str]) -> list[str]:
    if words and re.match(r"^[ptkf](d|ch|sh)", words[0]):
        return [words[0][1:]] + words[1:]
    return words


def all_four(run: list[str]) -> bool:
    return sorted(kind_of(word) or "-" for word in run) == ["a", "ch", "k", "p"]


def three() -> None:
    print("\n2 THREE writings of the opening: word, start + rest")
    for name, written in WRITINGS.items():
        words = strip_letter(written.split())
        print(f"   {name:12} " + "  ".join(f"{start or '·'}+{rest}" for start, rest in (common.cut(word) for word in words)))


def tail(text: list, rng: random.Random) -> None:
    print("\n3 TAIL")
    after = Counter()
    for page, locus, _, words in text:
        for at, word in enumerate(words):
            if word == "dairal":
                after[(locus, words[at + 1] if at + 1 < len(words) else "(end of line)")] += 1
    print(f"   dairal in paragraph text and the word after it: {dict(after)}")
    share = sum(word == "daiin" for row in text for word in row[3]) / sum(len(row[3]) for row in text)
    second = [row[3][1] for row in text if len(row[3]) > 1]
    print(f"   daiin is {share:.1%} of all words and {sum(word == 'daiin' for word in second) / len(second):.1%} of the second words of lines")

    def is_d(word: str) -> bool:
        return word.startswith("d") and word[1:] in FAMILY

    def is_t(word: str) -> bool:
        return re.fullmatch(r"q?o[tk]al", word) is not None

    def count(rows: list[list[str]]) -> tuple[int, int]:
        anywhere = head = 0
        for words in rows:
            for at in range(len(words) - 2):
                if is_d(words[at]) and words[at + 1] in FAMILY and is_t(words[at + 2]):
                    anywhere += 1
                    head += at == 0
        return anywhere, head

    found = [(locus, " ".join(words[at : at + 3]), at) for _, locus, _, words in text for at in range(len(words) - 2) if is_d(words[at]) and words[at + 1] in FAMILY and is_t(words[at + 2])]
    print(f"   runs 'd+N, N, (q)o+t/k+al' in paragraph text: {len(found)}: " + "; ".join(f"{locus} {run}{' (head of line)' if at == 0 else ''}" for locus, run, at in found))
    real = count([row[3] for row in text])
    by_page: dict[str, list[list[str]]] = {}
    for page, _, _, words in text:
        by_page.setdefault(page, []).append(words)
    in_line, in_page = [], []
    for _ in range(DEALS):
        in_line.append(count([rng.sample(words, len(words)) for words in (row[3] for row in text)]))
        mixed_rows = []
        for rows in by_page.values():
            pool = [word for words in rows for word in words]
            rng.shuffle(pool)
            at = 0
            for words in rows:
                mixed_rows.append(pool[at : at + len(words)])
                at += len(words)
        in_page.append(count(mixed_rows))
    for label, dealt in (("words of every line in shuffled order", in_line), ("words of every page dealt over its lines", in_page)):
        print(f"   {label}: anywhere {sum(a for a, _ in dealt) / DEALS:.1f} on average (real {real[0]}; as many in {sum(a >= real[0] for a, _ in dealt) / DEALS:.0%}); at the head of a line {sum(h for _, h in dealt) / DEALS:.2f} (real {real[1]}; as many in {sum(h >= real[1] for _, h in dealt) / DEALS:.0%})")


def bare(word: str) -> str:
    _, rest = common.cut(word, True)
    rest = re.sub(r"e+", "e", rest)
    return re.sub(r"edy$", "ey", rest)


def runs(lines: list, rng: random.Random) -> None:
    print("\n4 RUNS of three neighbouring words of a ring in the book, starts taken off")
    index: dict[tuple[str, str, str], list[str]] = {}
    for _, locus, _, words in lines:
        rests = [bare(word) for word in strip_letter(words)]
        for at in range(len(rests) - 2):
            index.setdefault(tuple(rests[at : at + 3]), []).append(locus)
    for name, written in (("ring 3", common.RING3), ("ring 1", common.RING1)):
        words = [word for word, is_mark in common.items(written) if not is_mark]
        rests = [bare(word) for word in words]
        hits = [(words[at : at + 3], index[tuple(rests[at : at + 3])]) for at in range(len(rests) - 2) if tuple(rests[at : at + 3]) in index]
        print(f"   {name}: rests {' '.join(rests)}")
        print(f"      runs found in the book: {len(hits)}: " + "; ".join(f"{' '.join(run)} at {', '.join(places)}" for run, places in hits))
        dealt = []
        for _ in range(DEALS):
            mixed = rng.sample(rests, len(rests))
            dealt.append(sum(tuple(mixed[at : at + 3]) in index for at in range(len(mixed) - 2)))
        print(f"      the same words in shuffled order: {sum(dealt) / DEALS:.2f} runs on average, as many as the ring in {sum(value >= len(hits) for value in dealt) / DEALS:.1%}")
        pairs: dict[tuple[str, str], int] = Counter()
        for _, locus, _, row in lines:
            cut = [bare(word) for word in strip_letter(row)]
            for a, b in zip(cut, cut[1:]):
                pairs[a, b] += 1
        real_pairs = sum((a, b) in pairs for a, b in zip(rests, rests[1:]))
        dealt_pairs = []
        for _ in range(DEALS):
            mixed = rng.sample(rests, len(rests))
            dealt_pairs.append(sum((a, b) in pairs for a, b in zip(mixed, mixed[1:])))
        print(f"      pairs of neighbours found in the book: {real_pairs} of {len(rests) - 1}; shuffled order {sum(dealt_pairs) / DEALS:.1f}, as many in {sum(value >= real_pairs for value in dealt_pairs) / DEALS:.1%}")


if __name__ == "__main__":
    main()
