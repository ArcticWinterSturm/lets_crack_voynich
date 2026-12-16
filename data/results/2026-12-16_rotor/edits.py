"""Read the eight centre captions as examples of edits and turn the four rays."""

from __future__ import annotations

import argparse
import csv
import sys
from collections import Counter
from functools import lru_cache
from itertools import permutations
from pathlib import Path

from box import sources
from box.language.edit_distance import edit_distance

PREV = Path(__file__).resolve().parents[1] / "2026-12-16_opposed"
sys.path.insert(0, str(PREV))
from parts import inventory, options
from opposed import ORDER, save

COPY = ("*", "*")


@lru_cache(None)
def units(text: str) -> tuple:
    return tuple(u for token in sources.CANON.units(text) for u in token[0])


def captions() -> tuple:
    entries = sources.wheel.centre()
    arcs = [(x.text,) for x in entries[:4]]
    rays = [(entries[8].text,), (entries[4].text,), (entries[5].text,), (entries[6].text, entries[7].text)]
    assert arcs[0] == ("otodaram",) and rays[0] == ("arkaldy",) and rays[3] == ("ocfhor", "okear")
    return arcs, rays


@lru_cache(None)
def shortest(a: tuple, b: tuple) -> tuple:
    if not a and not b:
        return ((),)
    d = edit_distance(a, b)
    out = set()
    for i, j in ((1, 1), (1, 0), (0, 1)):
        if len(a) < i or len(b) < j:
            continue
        op = (a[0] if i else "", b[0] if j else "")
        if edit_distance(a[i:], b[j:]) + int(op[0] != op[1]) != d:
            continue
        if op[0] == op[1]:
            op = COPY
        out.update((op,) + script for script in shortest(a[i:], b[j:]))
    return tuple(sorted(out))


def templates(a: tuple, b: tuple, kind: str) -> set:
    if kind == "edit":
        return {
            tuple(tuple(op[k] for op in script if op[k]) for k in (0, 1)) for script in shortest(a, b) if COPY in script
        }
    while a and b and a[0] == b[0]:
        a, b = a[1:], b[1:]
    while a and b and a[-1] == b[-1]:
        a, b = a[:-1], b[:-1]
    return {(a, b)}


def replace(word: tuple, pattern: tuple, repl: tuple):
    for i in range(len(word) - len(pattern) + 1):
        segment = word[i : i + len(pattern)]
        if all(x == "*" or x == v for x, v in zip(pattern, segment)):
            variables = iter(v for x, v in zip(pattern, segment) if x == "*")
            yield word[:i] + tuple(next(variables) if x == "*" else x for x in repl) + word[i + len(pattern) :]


def show(x: tuple) -> str:
    return " ".join(x) or "-"


def targets() -> Counter:
    with (PREV / "unit/sites.tsv").open(encoding="utf-8") as handle:
        return Counter(
            r["word"]
            for r in csv.DictReader(handle, delimiter="\t")
            if r["sample"] == "zl" and r["locus"].split(".")[0] not in ("f57v", "f66r") and r["free"] == "0"
        )


def main(root: Path) -> None:
    root.mkdir(exist_ok=True, parents=True)
    arcs, rays = captions()
    parts, _ = inventory("unit")
    intact = {r: {s for (k, s), labels in parts.items() if k == r and "none" in labels} for r in (1, 3, 4)}
    pool = {a + b for first, second in ORDER for a in intact[first] for b in intact[second]}
    missing = targets()
    assert sum(missing.values()) == 2343 and not set(missing).intersection(pool)
    labels = []
    for group, entries in [("arc", arcs), ("ray", rays)]:
        for i, words in enumerate(entries):
            for word in list(words) + (["".join(words)] if len(words) > 1 else []):
                ops = options(word, parts)
                labels.append(
                    dict(
                        group=group,
                        quarter=i + 1,
                        text=word,
                        units=show(units(word)),
                        plain=ops.get("two", "-"),
                        repairs=" ".join(sorted(set(ops) - {"two"})) or "-",
                    )
                )
    save(root / "captions.tsv", labels)
    print("Source forms", len(pool), "missing types", len(missing), "tokens", sum(missing.values()))
    scores, examples, rules = [], [], []
    for kind in ("edit", "local"):
        matches = {}
        for i, arc in enumerate(arcs):
            for j, ray in enumerate(rays):
                for piece in list(ray) + (["".join(ray)] if len(ray) > 1 else []):
                    found = set()
                    for a, b in [(arc[0], piece), (piece, arc[0])]:
                        for before, after in sorted(templates(units(a), units(b), kind)):
                            assert units(b) in replace(units(a), before, after)
                            rule = dict(
                                kind=kind,
                                arc=i + 1,
                                ray=j + 1,
                                source=a,
                                target=b,
                                before=show(before),
                                after=show(after),
                            )
                            hits = 0
                            for word in missing:
                                for src in replace(units(word), after, before):
                                    text = "".join(src)
                                    if text in pool and units(text) == src:
                                        assert units(word) in replace(src, before, after)
                                        found.add(word)
                                        hits += 1
                                        examples.append(dict(**rule, base=text, word=word, frequency=missing[word]))
                            rules.append(dict(**rule, witnesses=hits))
                    matches[i, piece] = found
        for reading in ("split", "joined", "without_aralarar"):
            for perm in permutations(range(4)):
                union = set()
                for i, j in enumerate(perm):
                    if reading == "without_aralarar" and j == 1:
                        continue
                    for piece in (["".join(rays[j])] if reading == "joined" else rays[j]):
                        union.update(matches[i, piece])
                turn = perm[0] if all(v == (perm[0] + k) % 4 for k, v in enumerate(perm)) else "-"
                scores.append(
                    dict(
                        kind=kind,
                        reading=reading,
                        order="".join(str(v + 1) for v in perm),
                        turn=turn,
                        types=len(union),
                        tokens=sum(missing[w] for w in union),
                    )
                )
            last = scores[-24:]
            print(
                kind,
                reading,
                "turns",
                [(r["turn"], r["tokens"], r["types"]) for r in last if r["turn"] != "-"],
                "best",
                max(r["tokens"] for r in last),
            )
    save(root / "assignments.tsv", scores)
    save(root / "rules.tsv", rules)
    if examples:
        save(root / "examples.tsv", examples)
    # A planted internal deletion learned on a different word.
    test = templates(units("oteeody"), units("oteedy"), "edit")
    assert any(units("qokeedy") in replace(units("qokeeody"), x, y) for x, y in test)
    assert not any(units("qokeedy") in replace(units("qokeedy"), x, y) for x, y in test)
    print("Planted deletion transfer passed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    main(parser.parse_args().out)
