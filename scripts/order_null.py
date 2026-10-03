"""
Is Voynich word order anything more than a topic-local draw plus the boundary rules?

Null model: inside each paragraph the words between the first and the last of each line are permuted,
then every gallows stem (k, p) gets its prefix (qo-, o-, q-, none) redrawn from the real distribution
given the final glyph of its new left neighbour. Measured on the real text and on the nulls: word
MI at lag 1 and 2, the lexical part at lag 1 above lag 3, the boundary glyph MI and the repeated
bigram rate (all inside lines). Without the redraw the same shuffle shows what the boundary rule adds.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/order_null.py
"""

from __future__ import annotations

import random
import statistics
from collections import Counter
from collections import defaultdict
from lines import voynich_paragraphs
from lexical_share import decomposition
from lexical_share import mutual_information

DRAWS = 10
PREFIXES = (("q", "o"), ("o",), ("q",))
GALLOWS = ("k", "p")

Word = tuple[str, ...]
Line = list[Word]


def main() -> None:
    rng = random.Random(8)
    for language in ("B", "A"):
        paragraphs = voynich_paragraphs(language)
        table = prefix_table(paragraphs)
        real = measures([line for p in paragraphs for line in p], rng)
        nulls = {
            "shuffled + rule": [measures(redraw(shuffle(paragraphs, rng), table, rng), rng) for _ in range(DRAWS)],
            "shuffled only": [measures([line for p in shuffle(paragraphs, rng) for line in p], rng) for _ in range(DRAWS)],
        }
        print(f"\n== Voynich {language}  (mbit above globally shuffled; repeated bigrams per 1000 pairs)")
        print(f"  {'':<18}" + "".join(f"{k:>14}" for k in real))
        print(f"  {'real':<18}" + "".join(f"{v:14.1f}" for v in real.values()))
        for name, rows in nulls.items():
            cells = (f"{statistics.mean(r[k] for r in rows):8.1f}±{statistics.stdev(r[k] for r in rows):<5.1f}" for k in real)
            print(f"  {name:<18}" + "".join(f"{c:>14}" for c in cells))


def split(word: Word) -> tuple[Word, Word]:
    for prefix in PREFIXES:
        rest = word[len(prefix):]
        if word[: len(prefix)] == prefix and rest and rest[0] in GALLOWS:
            return prefix, rest
    return (), word


def prefix_table(paragraphs: list[list[Line]]) -> dict[tuple[str, str], Counter]:
    table = defaultdict(Counter)
    for p in paragraphs:
        for line in p:
            for left, word in zip(["^"] + [w[-1] for w in line], line):
                prefix, rest = split(word)
                if rest[0] in GALLOWS:
                    table[left, rest[0]][prefix] += 1
                    table[None, rest[0]][prefix] += 1
    return table


def shuffle(paragraphs: list[list[Line]], rng: random.Random) -> list[list[Line]]:
    output = []
    for p in paragraphs:
        inner = [w for line in p for w in line[1:-1]]
        rng.shuffle(inner)
        feed = iter(inner)
        output.append([line[:1] + [next(feed) for _ in line[1:-1]] + line[-1:] if len(line) > 1 else line for line in p])
    return output


def redraw(paragraphs: list[list[Line]], table: dict, rng: random.Random) -> list[Line]:
    lines = []
    for p in paragraphs:
        for line in p:
            new = []
            for left, word in zip(["^"] + [w[-1] for w in line], line):
                _, rest = split(word)
                if rest[0] in GALLOWS:
                    options = table.get((left, rest[0])) or table[None, rest[0]]
                    word = rng.choices(list(options), weights=list(options.values()))[0] + rest
                new.append(word)
            lines.append(new)
    return lines


def measures(lines: list[Line], rng: random.Random) -> dict[str, float]:
    lines = [["".join(w) for w in line] for line in lines]
    lag = lambda k: [(s[i], s[i + k]) for s in lines for i in range(len(s) - k)]
    total, lexical = decomposition(lag(1), rng)
    lag2, _ = decomposition(lag(2), rng)
    _, far = decomposition(lag(3), rng)
    edges = [(a[-1], b[0]) for a, b in lag(1)]
    right = [b for _, b in edges]
    boundary = mutual_information(edges) - mutual_information(list(zip([a for a, _ in edges], rng.sample(right, len(right)))))
    seen, repeats = set(), 0
    for pair in lag(1):
        repeats += pair in seen
        seen.add(pair)
    return {
        "lag1": total * 1000,
        "lag2": lag2 * 1000,
        "adj-lex": (lexical - far) * 1000,
        "boundary": boundary * 1000,
        "rep. bigrams": repeats / len(lag(1)) * 1000,
    }


if __name__ == "__main__":
    main()
