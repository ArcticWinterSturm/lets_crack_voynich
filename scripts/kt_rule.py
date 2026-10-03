from __future__ import annotations

import re
import math
import random
from pathlib import Path
from q_marker import LOCUS
from q_marker import PAGE_VAR
from q_marker import tokenize
from collections import Counter
from q_marker import PAGE_HEADER

UNITS = re.compile(r"c[ktpf]h|[cs]h|.")


def main() -> None:
    occurrences = collect_occurrences(Path("ZL3b-n.txt"))
    choices = Counter(o["choice"] for o in occurrences)
    print(f"plain k/t occurrences in paragraph text: {dict(choices)}")

    factors = {
        "left glyph": lambda o: o["left"],
        "right glyph": lambda o: o["right"],
        "left + right glyph": lambda o: (o["left"], o["right"]),
        "word frame (qo_edy)": lambda o: o["frame"],
        "word position in line": lambda o: o["line_position"],
        "first line of paragraph": lambda o: o["paragraph_first"],
        "scribe": lambda o: o["scribe"],
        "Currier language": lambda o: o["language"],
        "section": lambda o: o["section"],
        "page": lambda o: o["page"],
        "previous k/t on the line": lambda o: o["previous"],
        "scribe + right glyph": lambda o: (o["scribe"], o["right"]),
        "scribe + word frame": lambda o: (o["scribe"], o["frame"]),
    }

    train = [o for o in occurrences if o["page_index"] % 2 == 0]
    test = [o for o in occurrences if o["page_index"] % 2 == 1]
    base = Counter(o["choice"] for o in train).most_common(1)[0][0]
    base_accuracy = sum(1 for o in test if o["choice"] == base) / len(test)
    total_entropy = entropy(Counter(o["choice"] for o in occurrences))
    print(f"always guess '{base}': {base_accuracy:.1%} on held-out pages; uncertainty {total_entropy:.3f} bit\n")

    rng = random.Random(408)
    print(f"  {'factor':<28} {'held-out accuracy':>18} {'information':>13}")
    for name, factor in factors.items():
        accuracy = held_out_accuracy(train, test, factor, base)
        information = adjusted_information(occurrences, factor, rng)
        print(f"  {name:<28} {accuracy:17.1%} {information / total_entropy:12.0%}")


def collect_occurrences(transcription: Path) -> list[dict]:
    """
    Every plain k or t in paragraph text, with the circumstances it was written in.

    Returns:
        One dict per occurrence: the choice (k/t) plus neighbour glyphs, word
        frame, position in line and paragraph, scribe, language, section, page,
        and the previous k/t on the same line.
    """
    occurrences = []
    page_vars: dict[str, str] = {}
    page_order: dict[str, int] = {}
    for raw in transcription.read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            page_vars = dict(PAGE_VAR.findall(header.group(2)))
            continue

        locus = LOCUS.match(raw)
        if not locus or locus.group(4) != "P":
            continue

        page, _, position, _, _, text = locus.groups()
        page_order.setdefault(page, len(page_order))
        words = tokenize(text)
        previous = "none"
        for word_index, word in enumerate(words):
            units = UNITS.findall(word)
            for unit_index, unit in enumerate(units):
                if unit not in ("k", "t"):
                    continue

                occurrences.append(
                    {
                        "choice": unit,
                        "left": units[unit_index - 1] if unit_index > 0 else "#",
                        "right": units[unit_index + 1] if unit_index + 1 < len(units) else "#",
                        "frame": "".join(units[:unit_index]) + "_" + "".join(units[unit_index + 1 :]),
                        "line_position": line_position(word_index, len(words)),
                        "paragraph_first": position in "@*",
                        "scribe": page_vars.get("H", "?"),
                        "language": page_vars.get("L", "?"),
                        "section": page_vars.get("I", "?"),
                        "page": page,
                        "page_index": page_order[page],
                        "previous": previous,
                    }
                )
                previous = unit

    return occurrences


def line_position(index: int, count: int) -> str:
    if count == 1:
        return "only"
    if index == 0:
        return "first"
    return "last" if index == count - 1 else "middle"


def held_out_accuracy(train: list[dict], test: list[dict], factor, base: str) -> float:
    by_category: dict = {}
    for o in train:
        by_category.setdefault(factor(o), Counter())[o["choice"]] += 1

    rule = {category: counts.most_common(1)[0][0] for category, counts in by_category.items()}
    return sum(1 for o in test if rule.get(factor(o), base) == o["choice"]) / len(test)


def adjusted_information(occurrences: list[dict], factor, rng: random.Random) -> float:
    """
    Mutual information between factor and choice, minus what shuffled choices give.

    Shuffling removes the real dependence but keeps the number of categories, so
    the difference is the information not explained by having many categories.
    """
    categories = [factor(o) for o in occurrences]
    choices = [o["choice"] for o in occurrences]
    real = mutual_information(categories, choices)
    shuffled = []
    for _ in range(20):
        permuted = rng.sample(choices, len(choices))
        shuffled.append(mutual_information(categories, permuted))
    return real - sum(shuffled) / len(shuffled)


def mutual_information(categories: list, choices: list[str]) -> float:
    joint = Counter(zip(categories, choices))
    by_category = Counter(categories)
    by_choice = Counter(choices)
    n = len(choices)
    return sum(c / n * math.log2(c * n / (by_category[cat] * by_choice[ch])) for (cat, ch), c in joint.items())


def entropy(counts: Counter) -> float:
    total = sum(counts.values())
    return -sum(c / total * math.log2(c / total) for c in counts.values())


if __name__ == "__main__":
    main()
