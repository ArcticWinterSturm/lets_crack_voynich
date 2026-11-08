"""
The pool's tables of the envelope under a thread (thread_envelope_NNNN checkpoints) read for the whole manuscript
(RemoteFox 8 Nov 2026: "to samy musi platit i o radek niz"; Fable's hypotheses H1, H3, H5 of the brief, carried over
unchanged). Grouping 12|34 unless said; cuts wlr (whole, left, right) and wlri (+ inner); text of paragraphs (P).

H1        per page: neighbouring lines whose best one-thread arcs of delta meet, against the lines of the page in
          shuffled order (SHUFFLES per page, summed over the manuscript; the same code); per paragraph the held turn.
H3        families qo- / ch- sh- / the rest over the manuscript: the turn at which most words of the family come from
          one thread, as a share of the family.
H5        neighbouring pairs sharing one thread at the line's best one-thread turn: repeated, nearly repeated (one
          letter changed, added or dropped) and other neighbours. The baseline of words that are alike whether they
          are neighbours or not comes from thread_extract.py (f66r, f58r), not from the tables.
Two discs per line, the most one-thread words over the 2-degree grid of 1|2|34, 1|23|4, 12|3|4 against 12|34.
No verdict: counts and the pages they come from.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/thread_tables.py <checkpoint or folder> ...
"""

from __future__ import annotations

import sys
import gzip
import json
import random
import collections
from pathlib import Path

SHUFFLES = 500
SEED = 8_11_2026
VARIANTS = ("wlr", "wlri")


def records(paths: list[str]):
    """Every finished checkpoint given (files or folders of *.json), one at a time."""
    files = []
    for name in paths:
        path = Path(name)
        files += sorted(path.glob("thread_envelope_*.json*")) if path.is_dir() else [path]
    for path in files:
        raw = path.read_bytes()
        record = json.loads(gzip.decompress(raw) if raw[:2] == b"\x1f\x8b" else raw)
        yield path.name, record


def best_arcs(profile: list) -> tuple[int, list[tuple[float, float]]]:
    top = max(count for _, _, count in profile)
    return top, [(lo, hi) for lo, hi, count in profile if count == top]


def meet(first: list, second: list) -> bool:
    return any(a0 <= b1 and b0 <= a1 for a0, a1 in first for b0, b1 in second)


def neighbours_meeting(best: list, order: list[int]) -> int:
    return sum(meet(best[a], best[b]) for a, b in zip(order, order[1:]))


def holds(arcs, delta: float) -> bool:
    if arcs == "any":
        return True
    return any(lo - 1e-9 <= delta <= hi + 1e-9 or lo - 1e-9 <= delta + 360 <= hi + 1e-9 for lo, hi in arcs)


def close(a: str, b: str) -> bool:
    if a == b or abs(len(a) - len(b)) > 1:
        return a == b
    if len(a) == len(b):
        return sum(x != y for x, y in zip(a, b)) == 1
    short, long = sorted((a, b), key=len)
    return any(long[:k] + long[k + 1 :] == short for k in range(len(long)))


def main() -> None:
    rng = random.Random(SEED)
    h1 = {name: [0, 0.0, 0, 0] for name in VARIANTS}
    h5 = {name: collections.Counter() for name in VARIANTS}
    two = collections.defaultdict(list)
    family_sets: dict[str, dict[str, list]] = {name: collections.defaultdict(list) for name in VARIANTS}
    pages = 0
    words = 0
    print("# page, kind P: lines, words, one-thread words at the page's best held turn (wlr | wlri)")
    for source, record in records(sys.argv[1:]):
        types = record["types"]
        for entry in record["entries"]:
            if entry["kind"] != "P":
                continue
            pages += 1
            lines = entry["lines"]
            words += sum(len(line["words"]) for line in lines)
            shown = []
            for name in VARIANTS:
                top, arcs = best_arcs(entry["summed12"][name]["page"])
                shown.append(f"{top} at {arcs[0][0]:+.1f}..{arcs[0][1]:+.1f}")
                best = [best_arcs(line["12|34"][name]["one"])[1] for line in lines]
                observed = neighbours_meeting(best, list(range(len(lines))))
                null = []
                for _ in range(SHUFFLES):
                    order = list(range(len(lines)))
                    rng.shuffle(order)
                    null.append(neighbours_meeting(best, order))
                h1[name][0] += observed
                h1[name][1] += sum(null) / len(null)
                h1[name][2] += max(0, len(lines) - 1)
                h1[name][3] += sum(n >= observed for n in null) / len(null) <= 0.05
                for line in lines:
                    top_line, arcs_line = best_arcs(line["12|34"][name]["one"])
                    k = int(round((arcs_line[0][0] + arcs_line[0][1]) / 2)) % 360
                    k = (k + 180) % 360
                    for p, mask in enumerate(line["12|34"][name]["pairs"]):
                        a, b = types[line["words"][p]]["written"], types[line["words"][p + 1]]["written"]
                        kind = "repeated" if a == b else "near" if close(a, b) else "other"
                        h5[name][(kind, bool(int(mask, 16) >> k & 1))] += 1
                    for grouping, by_name in line["two"].items():
                        two[(grouping, name)].append((by_name[name]["max"], top_line, len(line["words"])))
                    for key in line["words"]:
                        written = types[key]["written"]
                        family = "qo-" if written.startswith("qo") else "ch-/sh-" if written.startswith(("ch", "sh")) else "rest"
                        family_sets[name][family].append(types[key]["one12"][f"{name}/1"])
            print(f"   {entry['page']:7s} {len(lines):3d} lines {sum(len(l['words']) for l in lines):4d} words: {' | '.join(shown)}")
    print(f"\n# {pages} pages of paragraphs, {words} words")
    for name in VARIANTS:
        observed, null, pairs, pages_low_p = h1[name]
        print(f"\n## cuts {name}")
        print(f"   H1: neighbouring lines with meeting best arcs {observed} of {pairs}; lines in shuffled order {null:.1f}; pages where the share of shuffles >= observed is <= 0.05: {pages_low_p}")
        for kind in ("repeated", "near", "other"):
            yes, no = h5[name][(kind, True)], h5[name][(kind, False)]
            print(f"   H5: {kind:8s} neighbours sharing one thread at the line's best turn: {yes} of {yes + no} ({yes / max(1, yes + no):.3f})")
        for family, sets in family_sets[name].items():
            counts = [sum(holds(arcs, float(d)) for arcs in sets) for d in range(-180, 180)]
            best = max(counts)
            print(f"   H3: {family:8s} at most {best} of {len(sets)} ({best / max(1, len(sets)):.3f}) from one thread at {counts.index(best) - 180:+d} deg (one turn for the manuscript)")
        for grouping in ("1|2|34", "1|23|4", "12|3|4"):
            rows = two[(grouping, name)]
            if rows:
                gain = sum(a - b for a, b, _ in rows)
                print(f"   two discs {grouping}: one-thread words per line {sum(a for a, _, _ in rows)} against 12|34 {sum(b for _, b, _ in rows)} of {sum(n for _, _, n in rows)} words (+{gain})")


if __name__ == "__main__":
    main()
