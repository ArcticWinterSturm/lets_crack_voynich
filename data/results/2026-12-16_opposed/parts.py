"""Measure permissive inventory changes before requiring a position or a turn."""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from pathlib import Path

import csv
from opposed import RINGS, ORDER, save, discs


def inventory(atom: str) -> tuple:
    book = discs(atom)
    parts = defaultdict(dict)
    skips = set()
    for ring in RINGS:
        for item in book.items(ring):
            for i in range(len(item)):
                for j in range(i + 1, len(item) + 1):
                    span = item[i:j]
                    parts[ring, "".join(span)].setdefault("none", "".join(item))
                    for k in range(1, len(span) - 1):
                        skips.add(span[k])
                        short = "".join(span[:k] + span[k + 1 :])
                        parts[ring, short].setdefault(span[k], "".join(item))
    return parts, sorted(skips)


def options(word: str, parts: dict) -> dict:
    result = {}
    if any("none" in parts.get((ring, word), {}) for ring in RINGS):
        result["alone"] = word
    for i in range(1, len(word)):
        left, right = word[:i], word[i:]
        for a, b in list(ORDER) + [(r, r) for r in RINGS]:
            u, v = parts.get((a, left), {}), parts.get((b, right), {})
            for sa, x in u.items():
                for sb, y in v.items():
                    label = f"{a}/{x}/{left} + {b}/{y}/{right}"
                    if sa == sb == "none":
                        result.setdefault("two" if a != b else "same", label)
                    elif a != b and "none" in (sa, sb):
                        key = sa if sa != "none" else sb
                        result.setdefault(key, label)
    return result


def main(root: Path, atom: str) -> None:
    with (root / "sites.tsv").open(encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f, delimiter="\t") if r["sample"] == "zl"]
    counts = Counter(r["word"] for r in rows)
    parts, skips = inventory(atom)
    results = {word: options(word, parts) for word in counts}
    assert all(r["free"] == "0" or "two" in results[r["word"]] for r in rows)
    by_word = []
    for word, n in counts.most_common():
        ways = results[word]
        by_word.append(
            dict(
                word=word,
                count=n,
                two=ways.get("two", "-"),
                same=ways.get("same", "-"),
                alone=ways.get("alone", "-"),
                omit_o=ways.get("o", "-"),
                possible_skips=" ".join(sorted(set(ways) & set(skips))) or "-",
            )
        )
    save(root / "parts.tsv", by_word)
    for filename, sample in [
        ("inventory.tsv", rows),
        (
            "outside.tsv",
            [r for r in rows if r["locus"].split(".")[0] not in ("f57v", "f66r")],
        ),
    ]:
        counts = Counter(r["word"] for r in sample)
        totals = []
        for subset in ("all", "without_qok"):
            pool = {w for w in counts if subset == "all" or not w.startswith("qok")}
            base = {w for w in pool if "two" in results[w]}
            for key in ["two", "alone", "same", "any"] + skips:
                keys = set(skips if key == "any" else [key])
                extra = {w for w in pool - base if keys.intersection(results[w])}
                totals.append(
                    dict(
                        subset=subset,
                        allow=key,
                        tokens=sum(counts[w] for w in pool),
                        types=len(pool),
                        covered=sum(counts[w] for w in base | extra),
                        covered_types=len(base | extra),
                        gain=sum(counts[w] for w in extra),
                        extra_types=len(extra),
                    )
                )
        save(root / filename, totals)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--atom", choices=("unit", "sign"), default="unit")
    args = parser.parse_args()
    main(args.out, args.atom)
