"""
Babble from the wheel: where can two neighbouring words that differ only in the number of e or i come from? (RemoteFox
3 Nov 2026: "musíme najít něco co vygeneruje qokeedy i qokedy vedle sebe", "ne předpokládat že je to chyba, ale
doslova najít jak. to nám pomůže zredukovat stavový prostor".) A hypothesis, one example (controller): `qokeey qokey`
(f76r.3) = q of qokar + the whole item okeey (r1:37), and q + the whole item okey (r1:12), the two items across the
centre; the number of e is then which item the same step hit, not a step that writes e.

Pair      two words whose letters (wheel profile, every variant of the envelope: sh and ch one letter, a bench in its
          readings) have the same signs other than e and i and differ in the count of e or i in exactly one gap
          between them (a count of 0 included: oky / okey). `+q`: the same after a leading q of one of them.
Wheel     1) Siblings on the wheel: two items (rings 1, 3, 4), or two runs of signs inside items with the changed run
          between two other signs, that are such a pair. Their relation: the same item (two cuts), opposite (same
          ring, middles 180 degrees apart within half the ring's mean item pitch), neighbour (same ring, places next to
          each other), radial (adjacent rings, arcs overlapping in the drawn position), other.
Words     2) Neighbouring words of a line that are a pair, on f76r, f66r, f58r and the whole manuscript (his reading
          where there is one, else ZL; box.sources). Explained by "the same pieces, one piece from another item": a
          decomposition of each word (box.wheel.envelope) identical but for one piece (a `+q` pair: the q one piece of
          its own besides), the two differing pieces standing at locations in one of the relations above. The
          hypothesis is "opposite or neighbour"; the same item (another cut) is listed apart.
Null      the items of every ring dealt anew among its places (ring 2: one permutation of the seventeen places on all
          four copies), DRAWS draws: the same pairs, the same pieces and locations, the relations recomputed. Keeps the
          stock of pieces and how often each piece stands on the wheel, breaks where. The same item is no geometry and
          does not move.
Control   none for a verdict: this counts, it does not decide. The null says whether opposite / neighbour are more
          often reachable than on a wheel with the same items elsewhere.

Run from data/: PYTHONPATH=../scripts python3 ../scripts/bruteforcers/short_programs/ei_wheel.py --out DIR
"""

from __future__ import annotations

import json
import random
import argparse
import functools
import itertools
from pathlib import Path
from collections import Counter
from dataclasses import field
from dataclasses import dataclass

import numpy as np

from box import sources
from box.sources import wheel
from box.wheel import envelope

RINGS = (1, 2, 3, 4)
ITEM_RINGS = (1, 3, 4)
PAGES = ("f76r", "f66r", "f58r")
DRAWS = 2000
SEED = 20261103
RELATIONS = ("same", "opposite", "neighbour", "radial", "other")
HYPOTHESIS = ("opposite", "neighbour")

Letters = tuple[str, ...]


def skeleton(letters: Letters) -> tuple[Letters, tuple[tuple[int, int], ...]]:
    """The signs other than e and i, and per gap between them (and at both ends) the count of e and of i."""
    signs, gaps, e, i = [], [], 0, 0
    for x in letters:
        if x == "e":
            e += 1
        elif x == "i":
            i += 1
        else:
            gaps.append((e, i))
            e = i = 0
            signs.append(x)
    gaps.append((e, i))
    return tuple(signs), tuple(gaps)


def ei_difference(a: Letters, b: Letters) -> tuple[str, int] | None:
    """The kind of pair (e, i, ei) and the gap where a and b differ, None when they are not a pair."""
    sa, ga = skeleton(a)
    sb, gb = skeleton(b)
    if sa != sb or ga == gb:
        return None
    differ = [k for k, (x, y) in enumerate(zip(ga, gb)) if x != y]
    if len(differ) != 1:
        return None
    (ea, ia), (eb, ib) = ga[differ[0]], gb[differ[0]]
    return ("e" if ia == ib else "i" if ea == eb else "ei"), differ[0]


def pair_kind(a: Letters, b: Letters) -> str | None:
    """e / i / ei, with +q when only after a leading q of one word."""
    found = ei_difference(a, b)
    if found:
        return found[0]
    if a[:1] == ("q",) and b[:1] != ("q",):
        found = ei_difference(a[1:], b)
    elif b[:1] == ("q",) and a[:1] != ("q",):
        found = ei_difference(a, b[1:])
    return f"{found[0]}+q" if found else None


@dataclass(frozen=True)
class Slot:
    ring: int
    place: int
    text: str
    start: float
    end: float

    @property
    def middle(self) -> float:
        return envelope.middle(self.start, self.end)


@functools.cache
def slots() -> dict[int, list[Slot]]:
    return {
        ring: [Slot(ring, g.place, g.text, g.glyphs[0].start, g.glyphs[-1].end) for g in wheel.glyphs(ring)]
        for ring in RINGS
    }


def identity() -> dict[int, np.ndarray]:
    return {ring: np.arange(len(s)) for ring, s in slots().items()}


def dealt(rng: random.Random) -> dict[int, np.ndarray]:
    """Per ring the new place of every item: rings 1, 3, 4 permuted; ring 2 one permutation of 17 on all four copies."""
    out = {}
    for ring, ring_slots in slots().items():
        n = len(ring_slots)
        if ring == wheel.ROW_RING:
            row = list(range(wheel.ROW_PLACES))
            rng.shuffle(row)
            out[ring] = np.array(
                [(p // wheel.ROW_PLACES) * wheel.ROW_PLACES + row[p % wheel.ROW_PLACES] for p in range(n)]
            )
        else:
            perm = list(range(n))
            rng.shuffle(perm)
            out[ring] = np.array(perm)
    return out


def arc_overlap(a: Slot, b: Slot) -> bool:
    la, lb = (a.end - a.start) % 360, (b.end - b.start) % 360
    return (b.start - a.start) % 360 < la or (a.start - b.start) % 360 < lb


def relation(a: tuple[int, int], b: tuple[int, int], where: dict[int, np.ndarray]) -> str:
    """The relation of two items (ring, place) with every item at its place under `where`."""
    if a == b:
        return "same"
    ring_slots = slots()
    sa, sb = ring_slots[a[0]][where[a[0]][a[1]]], ring_slots[b[0]][where[b[0]][b[1]]]
    if a[0] == b[0]:
        n = len(ring_slots[a[0]])
        if abs(abs((sa.middle - sb.middle + 180) % 360 - 180) - 180) <= 180 / n:
            return "opposite"
        if (sa.place - sb.place) % n in (1, n - 1):
            return "neighbour"
        return "other"
    if abs(a[0] - b[0]) == 1 and arc_overlap(sa, sb):
        return "radial"
    return "other"


def relations(pairs: list[tuple[tuple[int, int], tuple[int, int]]], where: dict[int, np.ndarray]) -> set[str]:
    return {relation(a, b, where) for a, b in pairs}


def item_letters(ring: int) -> list[tuple[int, list[Letters]]]:
    return [(item.place, [r.letters for r in envelope.item_readings(item)]) for item in wheel.glyphs(ring)]


def wheel_siblings() -> tuple[list[dict], list[dict]]:
    """Whole items that are a pair, and runs inside items that are a pair with the changed gap inside the run."""
    items = [
        (ring, place, letters) for ring in ITEM_RINGS for place, readings in item_letters(ring) for letters in readings
    ]
    whole = []
    for (ra, pa, la), (rb, pb, lb) in itertools.combinations(items, 2):
        kind = pair_kind(la, lb) if (ra, pa) != (rb, pb) else None
        if kind and "q" not in kind:
            whole.append({"a": (ra, pa), "b": (rb, pb), "letters": ("".join(la), "".join(lb)), "kind": kind})
    index = envelope.index(envelope.MODE, ITEM_RINGS)
    by_skeleton: dict[Letters, list[Letters]] = {}
    for piece in index:
        signs, _ = skeleton(piece)
        if len(signs) >= 2:
            by_skeleton.setdefault(signs, []).append(piece)
    runs = []
    for signs, pieces in by_skeleton.items():
        for pa, pb in itertools.combinations(pieces, 2):
            found = ei_difference(pa, pb)
            if not found or not 0 < found[1] < len(signs):
                continue
            locations = [
                ((x.ring, x.place), (y.ring, y.place))
                for x in index.locations(pa)
                for y in index.locations(pb)
                if (x.ring, x.place) != (y.ring, y.place)
            ]
            if locations:
                runs.append({"pieces": ("".join(pa), "".join(pb)), "kind": found[0], "items": sorted(set(locations))})
    return whole, runs


@dataclass
class WordPair:
    locus: str
    words: tuple[str, str]
    kind: str
    candidates: list[dict]
    varied: list[dict] = field(default_factory=list)

    def item_pairs(self) -> list[tuple[tuple[int, int], tuple[int, int]]]:
        return [pair for c in self.candidates for pair in c["items"]]


@functools.cache
def variants_of(spellings: tuple[str, ...]) -> tuple[envelope.Variant, ...]:
    return envelope.decompose_spellings(spellings, envelope.MODE, RINGS)


def reach(variant: envelope.Variant, start: int) -> set[int]:
    """The positions a run of pieces from `start` reaches."""
    seen, stack = {start}, [start]
    while stack:
        at = stack.pop()
        if at == len(variant.letters):
            continue
        for end in variant.edges[at]:
            if end not in seen:
                seen.add(end)
                stack.append(end)
    return seen


def decomposable(variant: envelope.Variant, a: int, b: int) -> bool:
    return a == b or b in reach(variant, a)


def one_piece_apart(va: envelope.Variant, vb: envelope.Variant, skip_a: int = 0, free: str = "") -> list[dict]:
    """
    Every split pre + piece + suffix of a (from skip_a: a leading q as a piece of its own) and b with pre and suffix the
    same letters and pieces on both, the two middles single pieces; per split the item pairs of the middles. free "a"
    or "b": that middle need not stand on the wheel (it is the other one varied by a step, ei_count).
    """
    if skip_a and not (skip_a in va.edges[0] and len(va.edges[0])):
        return []
    a, b = va.letters[skip_a:], vb.letters
    lcp = next((k for k, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
    lcs = next((k for k, (x, y) in enumerate(zip(reversed(a), reversed(b))) if x != y), min(len(a), len(b)))
    index = envelope.index(envelope.MODE, RINGS)
    out = []
    for pre in range(lcp + 1):
        for suf in range(lcs + 1):
            if pre + suf >= len(a) or pre + suf >= len(b):
                continue
            ma, mb = a[pre : len(a) - suf], b[pre : len(b) - suf]
            if ma == mb:
                continue
            if free != "a" and len(a) - suf + skip_a not in va.edges[pre + skip_a]:
                continue
            if free != "b" and len(b) - suf not in vb.edges[pre]:
                continue
            if not (decomposable(va, skip_a, pre + skip_a) and decomposable(vb, 0, pre)):
                continue
            if not (
                decomposable(va, len(va.letters) - suf, len(va.letters)) and decomposable(vb, len(b) - suf, len(b))
            ):
                continue
            la, lb = index.locations(ma), index.locations(mb)
            items = sorted({((x.ring, x.place), (y.ring, y.place)) for x in la for y in lb})
            whole = sorted({((x.ring, x.place), (y.ring, y.place)) for x in la for y in lb if x.whole and y.whole})
            out.append({"middles": ("".join(ma), "".join(mb)), "pre": pre, "suf": suf, "items": items, "whole": whole})
    return out


def word_pair(w1: sources.Word, w2: sources.Word) -> WordPair | None:
    kind, candidates, varied = None, [], []
    for va in variants_of(tuple(w1.variants)):
        for vb in variants_of(tuple(w2.variants)):
            found = pair_kind(va.letters, vb.letters)
            if not found:
                continue
            kind = kind or found
            first, second = (va, vb) if not found.endswith("+q") or va.letters[:1] == ("q",) else (vb, va)
            skip = 1 if found.endswith("+q") else 0
            candidates += one_piece_apart(first, second, skip_a=skip)
            varied += one_piece_apart(first, second, skip_a=skip, free="a")
            varied += one_piece_apart(first, second, skip_a=skip, free="b")
    if kind is None:
        return None
    return WordPair(f"{w1.locus}", (w1.written, w2.written), kind, candidates, varied)


def neighbour_pairs(lines: list[list[sources.Word]]) -> tuple[list[WordPair], int]:
    pairs, total = [], 0
    for line in lines:
        for w1, w2 in itertools.pairwise(line):
            total += 1
            found = word_pair(w1, w2)
            if found:
                pairs.append(found)
    return pairs, total


def explained(pair: WordPair, where: dict[int, np.ndarray], whole_only: bool = False) -> set[str]:
    key = "whole" if whole_only else "items"
    return {relation(a, b, where) for c in pair.candidates for a, b in c[key]}


def shares(pairs: list[WordPair], where: dict[int, np.ndarray], whole_only: bool = False) -> dict[str, int]:
    out = Counter()
    for pair in pairs:
        found = explained(pair, where, whole_only)
        for name in RELATIONS:
            out[name] += name in found
        out["hypothesis"] += bool(found & set(HYPOTHESIS))
        out["no split"] += not pair.candidates
    return dict(out)


def null_of(count, draws: int, seed: int) -> list[dict[str, int]]:
    rng = random.Random(seed)
    return [count(dealt(rng)) for _ in range(draws)]


def z_of(real: float, null: list[float]) -> tuple[float, float, float]:
    mean, sd = float(np.mean(null)), float(np.std(null))
    p = (1 + sum(x >= real for x in null)) / (1 + len(null))
    return mean, (real - mean) / sd if sd else float("nan"), p


def describe_item(item: tuple[int, int]) -> str:
    s = slots()[item[0]][item[1]]
    return f"r{s.ring}:{s.place} {s.text} {s.start:.1f}-{s.end:.1f}"


def best_story(pair: WordPair) -> str:
    """One split per relation the pair reaches, whole items first, for people."""
    ident = identity()
    out = []
    for name in RELATIONS:
        for c in sorted(pair.candidates, key=lambda c: (-len(c["whole"]), c["pre"] + c["suf"])):
            hit = [(a, b) for a, b in (c["whole"] or c["items"]) if relation(a, b, ident) == name]
            if hit:
                a, b = hit[0]
                out.append(f"{name}: {c['middles'][0]} / {c['middles'][1]} at {describe_item(a)} / {describe_item(b)}")
                break
    return "; ".join(out) or "no one-piece split"


def report_pairs(name: str, pairs: list[WordPair], total: int, draws: int, out: list[str], rows: list[dict]) -> None:
    ident = identity()
    real = shares(pairs, ident)
    real_whole = shares(pairs, ident, whole_only=True)
    out.append(
        f"\n## {name}: {len(pairs)} pairs among {total} neighbouring word pairs ({len(pairs) / max(1, total):.3f})"
    )
    out.append("kinds: " + ", ".join(f"{k} {v}" for k, v in sorted(Counter(p.kind for p in pairs).items())))
    if not pairs:
        return
    null = null_of(lambda where: shares(pairs, where), draws, SEED)
    null_whole = null_of(lambda where: shares(pairs, where, whole_only=True), draws, SEED)
    out.append("| relation reachable | pairs | null mean | z | p (one-sided) | whole items only | null mean | z |")
    out.append("|---|---|---|---|---|---|---|---|")
    for key in RELATIONS[:-1] + ("hypothesis",):
        m, z, p = z_of(real.get(key, 0), [n.get(key, 0) for n in null])
        mw, zw, _ = z_of(real_whole.get(key, 0), [n.get(key, 0) for n in null_whole])
        out.append(
            f"| {key} | {real.get(key, 0)} | {m:.1f} | {z:+.2f} | {p:.3f} | {real_whole.get(key, 0)} | {mw:.1f} | {zw:+.2f} |"
        )
    out.append(f"no one-piece split at all: {real.get('no split', 0)}")
    out.append("\nExplained by opposite or neighbour (a split each):")
    for pair in pairs:
        found = explained(pair, ident)
        rows.append(
            {
                "set": name,
                "locus": pair.locus,
                "words": pair.words,
                "kind": pair.kind,
                "relations": sorted(found),
                "whole": sorted(explained(pair, ident, whole_only=True)),
                "story": best_story(pair),
            }
        )
        if found & set(HYPOTHESIS):
            out.append(f"- {pair.locus} `{pair.words[0]}` `{pair.words[1]}` ({pair.kind}): {best_story(pair)}")
    out.append("\nNot explained by opposite or neighbour:")
    for pair in pairs:
        if not explained(pair, ident) & set(HYPOTHESIS):
            out.append(f"- {pair.locus} `{pair.words[0]}` `{pair.words[1]}` ({pair.kind}): {best_story(pair)}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--draws", type=int, default=DRAWS)
    parser.add_argument("--whole-book", action="store_true", help="also every line of the manuscript")
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)

    text = sources.pages()
    out = [sources.banner(text), f"profile {envelope.MODE}, rings {RINGS}, draws {args.draws}, seed {SEED}"]
    out.append(
        "Prediction (written before the run): the wheel has one whole-item e pair (okey r1:12 / okeey r1:37, opposite); "
        "with so few siblings the wheel test cannot be strong. Among word pairs, opposite / neighbour will be reachable "
        "for many pairs on the real wheel AND under the null, because short pieces (e, ee, ey) stand in many places: "
        "the hypothesis is only informative where z is clearly above 0, likeliest for whole items."
    )
    print("\n".join(out), flush=True)

    whole, runs = wheel_siblings()
    ident = identity()
    out.append("\n## 1) Siblings on the wheel (rings 1, 3, 4)")
    out.append(f"whole items that differ only in e / i: {len(whole)}")
    for s in whole:
        out.append(
            f"- {s['letters'][0]} / {s['letters'][1]} ({s['kind']}): {describe_item(s['a'])} / {describe_item(s['b'])}, {relation(s['a'], s['b'], ident)}"
        )
    item_pairs = sorted({pair for r in runs for pair in r["items"]})
    out.append(
        f"runs inside items that differ only in e / i (changed gap inside the run): {len(runs)} piece pairs, {len(item_pairs)} item pairs"
    )
    for r in sorted(runs, key=lambda r: (-len(r["pieces"][0]), r["pieces"])):
        rel = Counter(relation(a, b, ident) for a, b in r["items"])
        out.append(
            f"- {r['pieces'][0]} / {r['pieces'][1]} ({r['kind']}): "
            + ", ".join(f"{k} {v}" for k, v in rel.items())
            + "; "
            + "; ".join(f"{describe_item(a)} / {describe_item(b)}" for a, b in r["items"][:4])
        )

    def wheel_count(where):
        rel = Counter(relation(a, b, where) for a, b in item_pairs)
        whole_rel = Counter(relation(s["a"], s["b"], where) for s in whole)
        return {
            **{f"runs {k}": rel.get(k, 0) for k in RELATIONS},
            **{f"whole {k}": whole_rel.get(k, 0) for k in RELATIONS},
        }

    real = wheel_count(ident)
    null = null_of(wheel_count, args.draws, SEED)
    out.append("| item pairs in relation | wheel | null mean | z | p (one-sided) |")
    out.append("|---|---|---|---|---|")
    for key in [f"whole {k}" for k in RELATIONS[1:4]] + [f"runs {k}" for k in RELATIONS[1:4]]:
        m, z, p = z_of(real[key], [n[key] for n in null])
        out.append(f"| {key} | {real[key]} | {m:.2f} | {z:+.2f} | {p:.3f} |")
    print("\n".join(out[-(len(whole) + len(runs) + 12) :]), flush=True)

    rows: list[dict] = []
    for page in PAGES:
        t = sources.page(page)
        pairs, total = neighbour_pairs(t.lines())
        out.append(f"\nsource {page}: {t.lines()[0][0].source}")
        report_pairs(page, pairs, total, args.draws, out, rows)
        print(f"{page}: {len(pairs)} pairs", flush=True)
    if args.whole_book:
        pairs, total = neighbour_pairs(text.lines())
        report_pairs("whole manuscript", pairs, total, max(200, args.draws // 10), out, rows)
        print(f"whole manuscript: {len(pairs)} pairs", flush=True)

    (args.out / "ei_wheel_run.txt").write_text("\n".join(out) + "\n")
    with (args.out / "ei_wheel_pairs.jsonl").open("w") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
    print(f"written {args.out}", flush=True)


if __name__ == "__main__":
    main()
