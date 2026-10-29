"""
Where does a word ending get its information from?

Learn on even pages, guess on odd pages: the ending of a word from (a) its own core,
(b) the ending of the previous word, (c) the first glyph of the next word. Score is
the share of the gap between "always the most common ending" and a perfect guess
that the clue closes (0 = the clue says nothing, 1 = it decides the ending).

Controls on Italian: "stamp" gives every token a random ending (core says nothing),
"codebook" gives every word type one fixed random ending (core says almost everything).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/ending_source.py
"""

from __future__ import annotations

import random
from collections import Counter
from collections import defaultdict
from ending_languages import build_texts

Word = tuple[str, ...]
Page = list[Word]
CLUES = ("core", "prev ending", "next start")


def main() -> None:
    texts = build_texts()
    for k in (1, 2):
        rng = random.Random(3)
        texts_k = dict(texts)
        texts_k["control: stamp"] = stamp(texts["Italian"], k, rng)
        texts_k["control: codebook"] = codebook(texts["Italian"], k, rng)

        print(f"\n== ending = last {k} glyph(s); gap closed by each clue (held-out), baseline accuracy")
        print(f"  {'':<18}" + "".join(f"{c:>13}" for c in CLUES) + f"{'baseline':>10}{'endings':>9}")
        rows = []
        for name, pages in texts_k.items():
            baseline, gains, endings = clue_gains(pages, k)
            rows.append((gains, name, baseline, endings))

        for gains, name, baseline, endings in sorted(rows, reverse=True):
            print(f"  {name:<18}" + "".join(f"{g:13.2f}" for g in gains) + f"{baseline:10.2f}{endings:9}")


def clue_gains(pages: list[Page], k: int) -> tuple[float, tuple[float, ...], int]:
    train = samples(pages[0::2], k)
    test = samples(pages[1::2], k)
    overall = Counter(s["ending"] for s in train).most_common(1)[0][0]
    baseline = sum(s["ending"] == overall for s in test) / len(test)

    gains = []
    for clue in CLUES:
        table: dict[object, Counter] = defaultdict(Counter)
        for s in train:
            table[s[clue]][s["ending"]] += 1

        guess = {value: counts.most_common(1)[0][0] for value, counts in table.items()}
        accuracy = sum(guess.get(s[clue], overall) == s["ending"] for s in test) / len(test)
        gains.append((accuracy - baseline) / (1 - baseline))

    endings = len({s["ending"] for s in train})
    return baseline, tuple(gains), endings


def samples(pages: list[Page], k: int) -> list[dict]:
    output = []
    for page in pages:
        for i, word in enumerate(page):
            if len(word) <= k:
                continue

            previous = page[i - 1][-k:] if i > 0 else ("#",)
            following = page[i + 1][0] if i + 1 < len(page) else "#"
            output.append({"ending": word[-k:], "core": word[:-k], "prev ending": previous, "next start": following})

    return output


def stamp(pages: list[Page], k: int, rng: random.Random) -> list[Page]:
    population, weights = ending_distribution(pages, k)
    return [[w[:-k] + rng.choices(population, weights)[0] if len(w) > k else w for w in page] for page in pages]


def codebook(pages: list[Page], k: int, rng: random.Random) -> list[Page]:
    population, weights = ending_distribution(pages, k)
    fixed: dict[Word, Word] = {}
    output = []
    for page in pages:
        new_page = []
        for w in page:
            if len(w) <= k:
                new_page.append(w)
                continue

            if w not in fixed:
                fixed[w] = rng.choices(population, weights)[0]
            new_page.append(w[:-k] + fixed[w])
        output.append(new_page)

    return output


def ending_distribution(pages: list[Page], k: int) -> tuple[list[Word], list[int]]:
    endings = Counter(w[-k:] for page in pages for w in page if len(w) > k)
    return list(endings), list(endings.values())


if __name__ == "__main__":
    main()
