"""
Is the last glyph of a word a key for reading the next word? (RemoteFox, 3 Oct 2026; second version)

The last glyph of a word steers the beginning of the next word and whether it gets a tall glyph (the seam,
FAKTA D1 and D18). That can be an ornament of the neighbour, or an indicator: the next word is read by it.
The first version of this script looked three words deep inside one page and one middle word and did not see
its own planted key. Three looks here, each against a null that keeps what is already known (the first glyph
and the tall glyph of the next word go with the last glyph of the word before) and each run on a planted key.

sharper   Several alphabets switched by a key make the text sharper inside each key. The index of coincidence
          (unbiased) of the core, the ending and the cell core x ending of a word, inside the groups by the
          last glyph of the word before it, against the same last glyphs dealt anew among the words of the
          page that have the same first glyph and a tall glyph or not.
renamed   A key changes what a shape stands for. The words after one last glyph against the words after the
          others: endings matched by their profile over cores and cores by their profile over endings
          (matching of scripts/group_keys.py); how many got another partner than themselves and what the
          matching gains, against the same deal.
deep      Three words in a line, w1 w2 w3. With the first glyph, the tall glyph and the ending of w2 held
          fixed, what does the last glyph of w1 say about the core, the ending and the cell of w3? Under a key
          over a message with an order the symbol of w2 needs the key from w1, so w3 knows about it. The
          colour of the place (neighbours like the same ending) does the same without any key; so the same is
          measured for w0, the word before w1, which carries the colour and is the key of nothing here.
          Null: last glyphs dealt among triples with the same w2 features.

Planted key: a text of the same lines written from the words of the hand. The letter of a word is (rank of
its core + rank of its ending + a shift given by the last glyph of the word before it) mod 20; the words spell
a Latin text; among the words that give the wanted letter one is drawn by its frequency and by how well its
first glyph and tall glyph go with the last glyph before it in the hand, so the seam is there as well.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/seam_key.py > seam_key_run.txt
"""

from __future__ import annotations

import numpy
import random
import statistics
from collections import Counter
from label_pages import read
from word_parts import parts
from lm_gain import read_text
from null_readings import TALL
from null_readings import MERGE
from group_keys import matching
from collections import defaultdict

HANDS = ("1", "2", "3")
DEALS = 60
CORES = 12
ENDINGS = 10
LETTERS = 20
LEAST_GROUP = 600
SOURCE = "latin_herbarium_egerton747"
SYMBOLS = ("core", "ending", "cell")

Glyphs = tuple[str, ...]
Lines = list[tuple[int, list[Glyphs]]]
Ranks = tuple[dict[str, int], dict[str, int]]


def main() -> None:
    for hand in HANDS:
        lines = lines_of(hand)
        rng = random.Random(hand)
        print(f"\nhand {hand}: {sum(len(words) for _, words in lines)} words in {len(lines)} lines")
        for label, text in (("AS WRITTEN", lines), ("PLANTED KEY", keyed(lines, rng))):
            print(f"\n  {label}")
            ranks = ranking(text)
            sharper(text, ranks, rng)
            renamed(text, rng)
            deep(text, ranks, rng)


def lines_of(hand: str) -> Lines:
    out = []
    for number, page in enumerate(read().values()):
        if page.hand != hand:
            continue

        for line in page.lines:
            words = [tuple(MERGE.get(g, g) for g in w) for w in line.words]
            if line.kind.startswith("P") and len(words) >= 4:
                out.append((number, words))
    return out


def ranking(lines: Lines) -> Ranks:
    cut = [parts(w) for _, words in lines for w in words]
    cores = {c: i for i, (c, _) in enumerate(Counter(c[1] for c in cut).most_common(CORES))}
    endings = {e: i for i, (e, _) in enumerate(Counter(c[2] for c in cut).most_common(ENDINGS))}
    return cores, endings


def tall(word: Glyphs) -> bool:
    return any(g in TALL for g in word)


def cell(word: Glyphs, ranks: Ranks) -> tuple[int, int]:
    _, core, ending = parts(word)
    return ranks[0].get(core, CORES), ranks[1].get(ending, ENDINGS)


def symbol(word: Glyphs, ranks: Ranks, kind: str):
    if kind == "cell":
        return cell(word, ranks)
    return parts(word)[1 if kind == "core" else 2]


def followers(lines: Lines) -> list[tuple[int, str, Glyphs]]:
    """
    Every word that has a word before it in the line: the page, the last glyph of the word before, the word.
    """
    return [(page, a[-1], b) for page, words in lines for a, b in zip(words, words[1:])]


def dealt_keys(pairs: list[tuple[int, str, Glyphs]], rng: random.Random) -> list[str]:
    pools = defaultdict(list)
    for page, key, word in pairs:
        pools[page, word[0], tall(word)].append(key)
    for pool in pools.values():
        rng.shuffle(pool)
    return [pools[page, word[0], tall(word)].pop() for page, _, word in pairs]


def sharper(lines: Lines, ranks: Ranks, rng: random.Random) -> None:
    pairs = followers(lines)
    keys = [key for _, key, _ in pairs]
    deals = [dealt_keys(pairs, rng) for _ in range(DEALS)]
    cells = []
    for kind in SYMBOLS:
        symbols = [symbol(word, ranks, kind) for _, _, word in pairs]
        real = coincidence(keys, symbols)
        null = [coincidence(deal, symbols) for deal in deals]
        cells.append(f"{kind} {real:.4f} (dealt {statistics.fmean(null):.4f} ± {statistics.stdev(null):.4f}, z {(real - statistics.fmean(null)) / statistics.stdev(null):+.1f}, {real / statistics.fmean(null) - 1:+.1%})")
    print("    sharper, index of coincidence inside the groups by the last glyph before: " + "; ".join(cells))


def coincidence(keys: list[str], symbols: list) -> float:
    groups = defaultdict(Counter)
    for key, value in zip(keys, symbols):
        groups[key][value] += 1

    hits, total = 0.0, 0
    for seen in groups.values():
        n = sum(seen.values())
        if n < 2:
            continue

        hits += n * sum(c * (c - 1) for c in seen.values()) / (n * (n - 1))
        total += n
    return hits / total


def renamed(lines: Lines, rng: random.Random) -> None:
    pairs = followers(lines)
    keys = [key for _, key, _ in pairs]
    words = [parts(word) for _, _, word in pairs]
    deals = [dealt_keys(pairs, rng) for _ in range(DEALS)]
    for glyph, count in Counter(keys).most_common():
        if count < LEAST_GROUP:
            continue

        cells = []
        for name, slot in (("endings", 2), ("cores", 1)):
            gain, moved, shown = split_matching(keys, words, glyph, slot)
            null = [split_matching(deal, words, glyph, slot) for deal in deals]
            gains = [n[0] for n in null]
            spread = max(statistics.stdev(gains), 0.002)
            cells.append(f"{name} moved {len(moved)} (dealt {statistics.fmean(len(n[1]) for n in null):.1f}), gain {gain:.3f} (dealt {statistics.fmean(gains):.3f} ± {spread:.3f}, z {(gain - statistics.fmean(gains)) / spread:+.1f})" + (f" [{'; '.join(shown[:4])}]" if moved else ""))
        print(f"    renamed, after -{glyph} against after the others ({count} words): " + "; ".join(cells))


def split_matching(keys: list[str], words: list[tuple[str, str, str]], glyph: str, slot: int) -> tuple[float, list[str], list[str]]:
    inside = [w for key, w in zip(keys, words) if key == glyph]
    outside = [w for key, w in zip(keys, words) if key != glyph]
    return matching([inside], [outside], slot)


def deep(lines: Lines, ranks: Ranks, rng: random.Random) -> None:
    for back, name in ((1, "w1, the word before w2"), (2, "w0, the word before w1")):
        cells = []
        for kind in SYMBOLS:
            triples = []
            for _, words in lines:
                for at in range(back, len(words) - 2):
                    w2, w3 = words[at + 1], words[at + 2]
                    held = (w2[0], tall(w2), parts(w2)[2])
                    triples.append((words[at + 1 - back][-1], held, symbol(w3, ranks, kind)))
            real = held_information(triples)
            null = [held_information(dealt_triples(triples, rng)) for _ in range(DEALS)]
            cells.append(f"{kind} {real:.4f} (dealt {statistics.fmean(null):.4f} ± {statistics.stdev(null):.4f}, z {(real - statistics.fmean(null)) / statistics.stdev(null):+.1f})")
        print(f"    deep, bits the last glyph of {name} says about w3 with w2 fixed: " + "; ".join(cells))


def held_information(triples: list[tuple]) -> float:
    groups = defaultdict(list)
    for key, held, target in triples:
        groups[held].append((key, target))

    total = 0.0
    for pairs in groups.values():
        n = len(pairs)
        joint = Counter(pairs)
        left = Counter(k for k, _ in pairs)
        right = Counter(t for _, t in pairs)
        total += sum(c * numpy.log2(c * n / (left[k] * right[t])) for (k, t), c in joint.items())
    return total / len(triples)


def dealt_triples(triples: list[tuple], rng: random.Random) -> list[tuple]:
    pools = defaultdict(list)
    for key, held, _ in triples:
        pools[held].append(key)
    for pool in pools.values():
        rng.shuffle(pool)
    return [(pools[held].pop(), held, target) for _, held, target in triples]


def keyed(lines: Lines, rng: random.Random) -> Lines:
    """
    The lines written anew from the words of the hand so that they spell a Latin text under the key of the last
    glyph of the word before.
    """
    ranks = ranking(lines)
    frequency = Counter(w for _, words in lines for w in words)
    edge = Counter((a[-1], b[0], tall(b)) for _, words in lines for a, b in zip(words, words[1:]))
    after = Counter(a[-1] for _, words in lines for a in words[:-1])
    shape = Counter((b[0], tall(b)) for _, words in lines for b in words[1:])
    total = sum(shape.values())
    by_letter = defaultdict(list)
    for word in frequency:
        by_letter[sum(cell(word, ranks)) % LETTERS].append(word)

    shift = {g: rng.randrange(LETTERS) for g in after}
    alphabet = [c for c, _ in Counter("".join(read_text(SOURCE))).most_common(LETTERS)]
    feed = iter([alphabet.index(c) for c in "".join(read_text(SOURCE)) if c in alphabet])
    weights = {}

    def options(need: int, before: str) -> tuple[list[Glyphs], list[float]]:
        if (need, before) not in weights:
            words = by_letter[need]
            lift = [(edge[before, w[0], tall(w)] + 0.5) / (after[before] + 0.5) / ((shape[w[0], tall(w)] + 0.5) / total) for w in words]
            weights[need, before] = (words, [frequency[w] * x for w, x in zip(words, lift)])
        return weights[need, before]

    everything = list(frequency)
    counts = [frequency[w] for w in everything]
    out = []
    for page, words in lines:
        new = [rng.choices(everything, counts)[0]]
        for _ in words[1:]:
            before = new[-1][-1]
            found, weight = options((next(feed) - shift.get(before, 0)) % LETTERS, before)
            new.append(rng.choices(found, weight)[0])
        out.append((page, new))
    return out


if __name__ == "__main__":
    main()
