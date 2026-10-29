"""
Primitive rewrite rules from the pairs of marks on the wheel (RemoteFox, 13 Oct 2026: "úplně primitivní debilní
rewrite rules, ala když narazíš na `o d` tak nahraď `o` za `d` ... ze začátku slova po koncovky ... s dalšími páry
co jsou o ±6 boxů vedle ve stejném kole").

Rules     Every two marks standing next to each other in a group of rings 1 and 3 of f57v (the groups of
          f57v_mark_readings.RING1 and RING3, the marks as glyphs, `vs` and `yf` and the numbers left out) give
          two rules: first -> second and second -> first. A rule replaces every glyph A of a word by B in the
          start and the core of the word (word_parts.split); the ending is left as it is.
Measure   Of the words a rule changes, the share whose rewritten form is a word of the book (the types of the
          paragraphs of all hands). A rule that turns words of the book into other words of the book is a rule
          the text "knows"; one that turns them into nothing is not. Null: 200 random ordered pairs drawn from
          the fifteen commonest glyphs (the wheel's pairs are all common glyphs; with rare glyphs the null is
          skewed to zero) with the same statistic; the rank of the wheel's pair among them.
Windows   Every pair together with every other pair standing within six items of it on the same ring: both rules
          applied one after the other; the same share, against the pair alone.
Text      paragraph lines of hands 2 and 3 (lamac.lines_of), words of two glyphs or more; nothing merged.
Control   none needed for the null (it is the same statistic on random pairs); a planted check is the trivial
          rule A -> A (share 1.0 by construction) and is not run.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/wheel_pair_rules.py > wheel_pair_rules_run.txt
"""

from __future__ import annotations

import sys
import random
from pathlib import Path
from collections import Counter

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lines import GLYPHS  # noqa: E402
from lamac import lines_of  # noqa: E402
from word_parts import split  # noqa: E402
from label_pages import read as read_pages  # noqa: E402
from f57v_mark_readings import RING1  # noqa: E402
from f57v_mark_readings import RING3  # noqa: E402

DRAWS = 200
COMMON = 15
WINDOW = 6
SKIP = {"vs", "yf", "169v", "170", "171", "172", "sh", "vo"}


def main() -> None:
    rng = random.Random(7)
    vocabulary = book_vocabulary()
    words = [tuple(GLYPHS.findall(w)) for line in lines_of("23") for w in line if len(GLYPHS.findall(w)) >= 2]
    counts = Counter(g for w in words for g in w)
    inventory = [g for g, _ in counts.most_common(COMMON)]
    print(f"slov {len(words)}, typů v knize {len(vocabulary)}, glyfů {len(inventory)}")
    null = [share(words, vocabulary, a, b) for a, b in random_pairs(inventory, rng)]
    null_rates = sorted(r for r, _ in null if r is not None)
    mean = sum(null_rates) / len(null_rates)
    sd = (sum((r - mean) ** 2 for r in null_rates) / len(null_rates)) ** 0.5
    print(f"nula: {len(null_rates)} náhodných párů z {COMMON} nejčastějších glyfů ({' '.join(inventory)}), podíl slov knihy po přepisu průměr {mean:.3f}, sd {sd:.3f}, medián {null_rates[len(null_rates) // 2]:.3f}\n")

    for name, written in (("prstenec 1", RING1), ("prstenec 3", RING3)):
        items = ring_items(written)
        pairs = adjacent_pairs(items)
        print(f"== {name}: {len(pairs)} párů značek")
        for place, a, b in pairs:
            for first, second in ((a, b), (b, a)):
                rate, n = share(words, vocabulary, first, second)
                if rate is None:
                    print(f"   {first} → {second}: v textu nic")
                    continue
                rank = sum(1 for r in null_rates if r >= rate)
                z = (rate - mean) / sd if sd else 0.0
                print(f"   {first} → {second}: {n:>5} slov přepsáno, slova knihy {rate:.3f}, z {z:+.1f}, lepších náhodných {rank} z {len(null_rates)}")
                for other_place, c, d in pairs:
                    if other_place == place or abs(other_place - place) > WINDOW and abs(other_place - place) < len(items) - WINDOW:
                        continue
                    for third, fourth in ((c, d), (d, c)):
                        rate2, n2 = share(words, vocabulary, first, second, (third, fourth))
                        if rate2 is None:
                            continue
                        print(f"        + {third} → {fourth} (o {other_place - place:+d} políček): {n2:>5} slov, slova knihy {rate2:.3f} ({rate2 - rate:+.3f} proti páru samému)")
        print()


def book_vocabulary() -> set[tuple[str, ...]]:
    out = set()
    for page in read_pages().values():
        for line in page.lines:
            if line.kind.startswith("P"):
                for w in line.words:
                    text = "".join(w)
                    if "?" not in text and text:
                        out.add(tuple(GLYPHS.findall(text)))
    return out


def ring_items(written: str) -> list:
    items, marks, inside = [], [], False
    for token in written.replace("[", " [ ").replace("]", " ] ").split():
        if token == "[":
            inside, marks = True, []
        elif token == "]":
            inside = False
            items.append(tuple(marks))
        elif inside:
            marks.append(token)
        else:
            items.append(token)
    return items


def adjacent_pairs(items: list) -> list[tuple[int, str, str]]:
    out = []
    for place, item in enumerate(items):
        if isinstance(item, tuple):
            marks = [m for m in item if m not in SKIP and not any(ch.isdigit() for ch in m)]
            for a, b in zip(marks, marks[1:]):
                out.append((place, a, b))
    return out


def rewrite(word: tuple[str, ...], a: str, b: str) -> tuple[str, ...]:
    start, core, ending = split(word)
    head = tuple(b if g == a else g for g in start + core)
    return head + ending


def share(words: list, vocabulary: set, a: str, b: str, also: tuple[str, str] | None = None) -> tuple[float | None, int]:
    """The share of changed words whose rewritten form is a word of the book, and how many words changed."""
    hits = changed = 0
    for w in words:
        new = rewrite(w, a, b)
        if also:
            new = rewrite(new, *also)
        if new == w:
            continue
        changed += 1
        hits += new in vocabulary
    return (hits / changed if changed else None), changed


def random_pairs(inventory: list[str], rng: random.Random) -> list[tuple[str, str]]:
    out = set()
    while len(out) < DRAWS:
        a, b = rng.sample(inventory, 2)
        out.add((a, b))
    return sorted(out)


if __name__ == "__main__":
    main()
