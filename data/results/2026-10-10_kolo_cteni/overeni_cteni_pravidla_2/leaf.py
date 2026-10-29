"""
The step of the reading on leaf f66r: line by line, how many words begin with the same two signs.

Question: does f66r.51 give seven of nine, f66r.54 six of eight, f66r.68 five of nine and the other 29 lines
one to four, as the proposal says? What does each entry of its table (q dropped, t as k) add? And do the
same words dealt anew among the same lines give such lines as often?

Three readings of the leaf: the project reading of pack.json (uncertain spaces closed), the transliteration
with every uncertain space cut (corpus tokens, as written), RemoteFox's own reading of the first six blocks.
Null: the words of the leaf dealt anew among its lines, line lengths kept, DEALS deals. A second null keeps
the seam: a word goes only to a place whose word has the same first and last glyph.

Nothing is merged except what the table says. Run from data/:
PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import json
import random
import corpus
from pathlib import Path
from lines import GLYPHS
from starts import TABLES
from starts import PROPOSAL
from starts import starts_of
from starts import most_alike
from collections import Counter
from collections import defaultdict

PACK = json.loads((Path(__file__).resolve().parent.parent / "pack.json").read_text())
DEALS = 20000
SEED = 66

Leaf = list[tuple[str, list[str]]]


def main() -> None:
    readings = {
        "project reading (pack.json)": project_reading(),
        "transliteration, every uncertain space cut": transliteration(),
        "RemoteFox, first six blocks": remotefox_reading(),
    }
    for name, leaf in readings.items():
        print(f"=== {name}: {len(leaf)} lines, {sum(len(words) for _, words in leaf)} words")
        print_lines(leaf)
        print_summary(leaf)
        print()

    leaf = readings["project reading (pack.json)"]
    print_shares(leaf)
    print()
    print_null(leaf, "words dealt anew among the lines", deal_anew, PROPOSAL)
    print()
    print_null(leaf, "dealt anew, first and last glyph of every place kept", deal_keeping_seam, PROPOSAL)
    print()
    print_null(leaf, "words dealt anew among the lines", deal_anew, "as written")


def project_reading() -> Leaf:
    return [(line["locus"], line["words"]) for block in PACK["leaf_project"] for line in block["lines"] if line["words"]]


def remotefox_reading() -> Leaf:
    out = []
    for block in PACK["leaf_remotefox"]:
        for line in block["lines"]:
            words = [word for column in line["columns"] for word in column]
            out.append((f"{block['column_word']}/{line['sign']}", words))

    return out


def transliteration() -> Leaf:
    lines: dict[str, list[str]] = {}
    for token in corpus.tokens():
        if token.page == "f66r" and token.kind == "P":
            lines.setdefault(token.locus, []).append(token.written)

    return list(lines.items())


def print_lines(leaf: Leaf) -> None:
    for locus, words in leaf:
        cells = []
        for table in TABLES:
            count, start = most_alike(starts_of(words, table))
            cells.append(f"{count} {start.replace('.', ''):<5}")
        print(f"  {locus:<10} {len(words):>2} words | " + " | ".join(cells) + " | " + " ".join(words))

    print("  columns: " + " | ".join(TABLES))


def print_summary(leaf: Leaf) -> None:
    for unit in ("glyph", "eva"):
        for table in TABLES:
            tally = Counter(most_alike(starts_of(words, table, unit))[0] for _, words in leaf)
            top = sorted(((most_alike(starts_of(words, table, unit))[0], len(words), locus) for locus, words in leaf), reverse=True)[:4]
            shown = ", ".join(f"{locus} {count} of {length}" for count, length, locus in top)
            print(f"  [{unit}] {table:<34} lines by most alike: " + ", ".join(f"{k}: {tally[k]}" for k in sorted(tally)) + f" | top: {shown}")


def print_shares(leaf: Leaf) -> None:
    words = [word for _, line in leaf for word in line]
    for table in TABLES:
        counted = Counter(start for start in starts_of(words, table) if start is not None)
        top = ", ".join(f"{start.replace('.', '')} {count} ({100 * count / len(words):.1f} %)" for start, count in counted.most_common(5))
        print(f"  share of the commonest starts on the leaf, {table}: {top}; {len(counted)} different starts in {len(words)} words")


def print_null(leaf: Leaf, name: str, deal, table: str) -> None:
    rng = random.Random(SEED)
    real = profile(leaf, table)
    print(f"  null: {name}, {DEALS} deals; table: {table}")
    print(f"    real leaf: most alike in a line {real[0]}, lines with 7 and more: {real[1]}, with 6 and more: {real[2]}, with 5 and more: {real[3]}")

    reached = Counter()
    most = Counter()
    for _ in range(DEALS):
        dealt = profile(deal(leaf, rng), table)
        most[dealt[0]] += 1
        reached["a line with 7 and more"] += dealt[1] >= 1
        reached["a line with 6 and more"] += dealt[2] >= 1
        reached["two lines with 6 and more"] += dealt[2] >= 2
        reached["two lines with 5 and more"] += dealt[3] >= 2
        reached["three lines with 5 and more"] += dealt[3] >= 3
        reached["all three: 7, two of 6, three of 5"] += dealt[1] >= 1 and dealt[2] >= 2 and dealt[3] >= 3

    print("    most alike in a line over the deals: " + ", ".join(f"{k}: {100 * most[k] / DEALS:.1f} %" for k in sorted(most)))
    for what, count in reached.items():
        print(f"    deals with {what}: {count} of {DEALS} ({100 * count / DEALS:.1f} %)")


def profile(leaf: Leaf, table: str) -> tuple[int, int, int, int]:
    counts = [most_alike(starts_of(words, table))[0] for _, words in leaf]
    return max(counts), sum(c >= 7 for c in counts), sum(c >= 6 for c in counts), sum(c >= 5 for c in counts)


def deal_anew(leaf: Leaf, rng: random.Random) -> Leaf:
    pool = [word for _, words in leaf for word in words]
    rng.shuffle(pool)
    return [(locus, [pool.pop() for _ in words]) for locus, words in leaf]


def deal_keeping_seam(leaf: Leaf, rng: random.Random) -> Leaf:
    pools: dict[tuple[str, str], list[str]] = defaultdict(list)
    for _, words in leaf:
        for word in words:
            pools[edges(word)].append(word)

    for pool in pools.values():
        rng.shuffle(pool)

    return [(locus, [pools[edges(word)].pop() for word in words]) for locus, words in leaf]


def edges(word: str) -> tuple[str, str]:
    glyphs = GLYPHS.findall(word)
    return glyphs[0], glyphs[-1]


if __name__ == "__main__":
    main()
