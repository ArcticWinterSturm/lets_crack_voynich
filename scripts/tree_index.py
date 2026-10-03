"""
Words as indices into a tree-shaped dictionary (a friend's hypothesis, 2 Oct 2026).

The hypothesis: a word is a path prefix -> core -> suffix into a dictionary ("0.0.3" = qo.k.al = qokal); the
tree is redundant (several paths lead to the same entry) and a rule of the kind "a path already used in this
line may not be used again, take the next free one" makes the gradients along the line.

What follows from it and is measured here, for hands 1, 2 and 3:
1. The same word form should stand twice in one line less often than by chance. Counted against the words
   shuffled inside the page.
2. When the same entry (core + suffix) stands twice in one line, its two paths (prefixes qo / o / none, and the
   gallows k or t) should differ. Counted: share of such pairs with the same prefix, the same gallows, against
   pairs of the same entry on different lines of the page.
3. The choice of the path should depend on what was used earlier in the line. Counted: how well the prefix of a
   word is guessed from (a) the last glyph of the word before, (b) that and the prefixes used earlier in the line.
4. An index keeps the order of the words it stands for. Counted: the gain from the previous entry (core + suffix,
   gallows merged) in bits, as for whole words; texts have at least 0.02.
Control: the manuscript's own text with the paths dealt again by the rule (in every line the first use of an
entry takes the first path, the second use the next one), to see what the measures give when the rule holds.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/tree_index.py
"""

from __future__ import annotations

import random
import statistics
from facts import Context
from collections import Counter
from label_pages import read
from word_parts import parts
from facts import word_bigram_gain
from collections import defaultdict

SHUFFLES = 200
PATHS = ("qo", "o", "")
GALLOWS = {"t": "k", "f": "p", "cth": "ckh", "cfh": "cph"}

Word = tuple[str, ...]


def main() -> None:
    pages = read()
    for hand in ("1", "2", "3"):
        text = {name: [line.words for line in page.lines if line.kind.startswith("P") and len(line.words) > 2] for name, page in pages.items() if page.hand == hand}
        text = {name: lines for name, lines in text.items() if lines}
        ruled = {name: [deal(line) for line in lines] for name, lines in text.items()}
        print(f"\n  hand {hand}: {sum(len(line) for lines in text.values() for line in lines)} words")
        for title, source in (("manuscript", text), ("control: paths dealt by the rule", ruled)):
            print(f"   {title}")
            twice(source)
            paths(source)
            guess(source)
        entries = [[[entry(word) for word in line] for line in lines] for lines in text.values()]
        print(f"   gain from the previous entry (core + suffix): {word_bigram_gain(Context(entries)):.3f} bits; whole words: {word_bigram_gain(Context(list(text.values()))):.3f}")


def entry(word: Word) -> Word:
    _, core, ending = parts(word)
    return tuple(GALLOWS.get(g, g) for g in core) + ("|",) + tuple(ending)


def takes_paths(word: Word) -> bool:
    core = parts(word)[1]
    return bool(core) and core[0] in ("k", "t")


def deal(line: list[Word]) -> list[Word]:
    """
    The line with the prefixes of the k and t words dealt by the rule: first use of an entry qo-, second o-, third none.
    """
    used = Counter()
    out = []
    for word in line:
        if not takes_paths(word) or "".join(parts(word)[0]) not in PATHS:
            out.append(word)
            continue
        key = entry(word)
        prefix = PATHS[used[key] % len(PATHS)]
        used[key] += 1
        out.append(tuple(prefix and (("q", "o") if prefix == "qo" else ("o",))) + tuple(parts(word)[1]) + tuple(parts(word)[2]))
    return out


def twice(text: dict) -> None:
    rng = random.Random(7)
    real = repeats(text)
    mixed = []
    for _ in range(SHUFFLES):
        shuffled = {}
        for name, lines in text.items():
            words = [w for line in lines for w in line]
            rng.shuffle(words)
            at = 0
            shuffled[name] = []
            for line in lines:
                shuffled[name].append(words[at : at + len(line)])
                at += len(line)
        mixed.append(repeats(shuffled))
    print(f"     1. the same form again in its line, per 1000 words: {real:.1f}; words shuffled inside the page {statistics.mean(mixed):.1f} ± {statistics.pstdev(mixed):.1f}")


def repeats(text: dict) -> float:
    again = total = 0
    for lines in text.values():
        for line in lines:
            again += sum(n - 1 for n in Counter(line).values() if n > 1)
            total += len(line)
    return 1000 * again / total


def paths(text: dict) -> None:
    same_line = Counter()
    other_line = Counter()
    for lines in text.values():
        places = defaultdict(list)
        for number, line in enumerate(lines):
            for word in line:
                if takes_paths(word) and "".join(parts(word)[0]) in PATHS:
                    places[entry(word)].append((number, "".join(parts(word)[0]), parts(word)[1][0]))
        for found in places.values():
            for i, a in enumerate(found):
                for b in found[i + 1 :]:
                    target = same_line if a[0] == b[0] else other_line
                    target["pairs"] += 1
                    target["prefix"] += a[1] == b[1]
                    target["gallows"] += a[2] == b[2]
    for title, counts in (("in one line", same_line), ("on different lines of the page", other_line)):
        n = max(counts["pairs"], 1)
        print(f"     2. the same entry twice {title}: {counts['pairs']} pairs, the same prefix in {counts['prefix'] / n:.0%}, the same gallows in {counts['gallows'] / n:.0%}")


def guess(text: dict) -> None:
    """
    Held-out accuracy of guessing the prefix of a k/t word: the commonest prefix after a context, on every second page.
    """
    names = sorted(text)
    rows = {"train": [], "test": []}
    for index, name in enumerate(names):
        for line in text[name]:
            earlier = set()
            for position, word in enumerate(line):
                prefix = "".join(parts(word)[0])
                if position and takes_paths(word) and prefix in PATHS:
                    last = line[position - 1][-1]
                    rows["train" if index % 2 == 0 else "test"].append((prefix, last, (last, tuple(sorted(earlier)))))
                if takes_paths(word) and prefix in PATHS:
                    earlier.add(prefix)
    base = Counter(row[0] for row in rows["train"]).most_common(1)[0][0]
    results = []
    for column in (1, 2):
        table = defaultdict(Counter)
        for row in rows["train"]:
            table[row[column]][row[0]] += 1
        hits = sum((table[row[column]].most_common(1)[0][0] if row[column] in table else base) == row[0] for row in rows["test"])
        results.append(hits / len(rows["test"]))
    always = sum(row[0] == base for row in rows["test"]) / len(rows["test"])
    print(f"     3. guessing the prefix of a k/t word: always the commonest {always:.1%}; from the last glyph before {results[0]:.1%}; from that and the prefixes used earlier in the line {results[1]:.1%}")


if __name__ == "__main__":
    main()
