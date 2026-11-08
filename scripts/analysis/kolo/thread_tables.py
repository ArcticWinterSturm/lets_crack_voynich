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

Clean (the brief's addendum of 8 Nov 05:31): the pool's tables let two pieces of one item share a thread. `types`
recomputes every word type of the checkpoints locally with one piece of an item at a thread (wlr), the two axes
apart (wlr+skip: the glyph under the thread left out, oteedy = oteeody - o; wlr+sandwich: a piece of another item
between the left and the right part of one item), and wlri (+ inner) only as an upper bound (the thread fixes at
most one of an inner piece's two cuts). Per type: the turns delta from one thread (arcs), the same on a grid of
whole degrees, and for wlr the pairs (disc 0, disc 1) that give the thread angles. `nulls` reads them with the
lines of the checkpoints, 100 draws each:
  H2       one-thread words at the line's best turn against every word's turns rotated by a random angle, and
           against the words of every page dealt among its lines (line lengths kept);
  windows  how many lines of a page share a best turn (the most at one degree), against the words of the page dealt
           among its lines (line lengths kept: a line against its page); the same null for the rank of the turn
           carried to the next line and to the line after next (an observation: a line's profile has a few values
           only, ties fill the ranks); the pages' best held turns against every type's turns rotated by its own
           random angle, with the words and pieces that meet at each mode;
  H5       neighbours sharing a thread at the line's best turn: repeated, near, other, against pairs of the same
           kind from different lines of the page at the same turn;
  skip     word types equal to an item with one inner glyph left out, against the glyph left out at random and
           against a wheel whose items have their glyphs shuffled.
`window` holds one turn on every line of f66r and f58r (I290's -30, and +84): one-thread words against words dealt
among the lines (1000 draws), the solver's best turns against the widths of their ties.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/thread_tables.py pool thread_envelope_pool
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/thread_tables.py types thread_envelope_pool --out thread_envelope_pool/clean_types_0.jsonl --part 0 --parts 2
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/thread_tables.py nulls thread_envelope_pool --types thread_envelope_pool/clean_types_0.jsonl thread_envelope_pool/clean_types_1.jsonl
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


def pool_report(paths: list[str]) -> None:
    rng = random.Random(SEED)
    h1 = {name: [0, 0.0, 0, 0] for name in VARIANTS}
    h5 = {name: collections.Counter() for name in VARIANTS}
    two = collections.defaultdict(list)
    family_sets: dict[str, dict[str, list]] = {name: collections.defaultdict(list) for name in VARIANTS}
    pages = 0
    words = 0
    print("# page, kind P: lines, words, one-thread words at the page's best held turn (wlr | wlri)")
    for source, record in records(paths):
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





CLEAN_VARIANTS = {
    "wlr": (frozenset({"whole", "left", "right"}), frozenset()),
    "wlr+skip": (frozenset({"whole", "left", "right"}), frozenset({"skip"})),
    "wlr+sandwich": (frozenset({"whole", "left", "right"}), frozenset({"sandwich"})),
    "wlri": (frozenset({"whole", "left", "right", "inner"}), frozenset()),
}
DRAWS = 100
TOP = 16


def type_list(paths: list[str]) -> dict[str, list[str]]:
    """Every word type of the checkpoints (its key) with its EVA spellings."""
    out = {}
    for _, record in records(paths):
        for key, value in record["types"].items():
            out.setdefault(key, value["variants"])
    return out


def clean_types(args) -> None:
    from box.wheel import thread
    from box.wheel import envelope

    found = sorted(type_list(args.paths).items())
    mine = [item for k, item in enumerate(found) if k % args.parts == args.part]
    with open(args.out, "w") as out:
        for k, (key, spellings) in enumerate(mine):
            variants = envelope.decompose_spellings(tuple(spellings))
            comps = [c for v in variants for c in thread.compositions(v, thread.ALL_CUTS, groupings=("12|34",), same=thread.ANY_SAME)]
            record = {"key": key, "written": spellings[0], "arcs": {}, "grid": {}}
            for name, (cuts, same) in CLEAN_VARIANTS.items():
                chosen = [c for c in comps if c.cuts <= cuts and c.same <= same]
                pairs = thread.disc_pairs(chosen, cuts)
                arcs = thread.turn_arcs(pairs)
                record["arcs"][name] = "any" if arcs is True else [[round(lo, 3), round(hi, 3)] for lo, hi in arcs]
                record["grid"][name] = "".join("1" if thread.holds_at(arcs, float(d)) else "0" for d in range(-180, 180))
                if name == "wlr":
                    record["pairs"] = [[None if a is None else [round(a[0], 3), round(a[1], 3)], None if b is None else [round(b[0], 3), round(b[1], 3)]] for a, b in pairs]
            out.write(json.dumps(record, separators=(",", ":")) + "\n")
            if k % 200 == 0:
                print(f"{k} of {len(mine)} types", flush=True)


def load_types(paths: list[str]) -> dict[str, dict]:
    import numpy as np

    out = {}
    for path in paths:
        with open(path) as found:
            for line in found:
                record = json.loads(line)
                record["vec"] = {name: np.frombuffer(record["grid"][name].encode(), dtype=np.uint8) - 48 for name in CLEAN_VARIANTS}
                del record["grid"]
                out[record["key"]] = record
    return out


def page_lines(paths: list[str]) -> list[dict]:
    """The text of paragraphs: per page its lines (type keys) and paragraphs."""
    out = []
    for _, record in records(paths):
        for entry in record["entries"]:
            if entry["kind"] == "P":
                out.append({"page": entry["page"], "lines": [line["words"] for line in entry["lines"]], "paragraphs": [line["paragraph"] for line in entry["lines"]]})
    return sorted(out, key=lambda page: page["page"])


def best_set(vector) -> set[int]:
    top = vector.max()
    return set(int(k) for k in (vector == top).nonzero()[0])


def recurrence(profiles: list) -> int:
    """The most lines of a page whose best turns hold one degree."""
    import numpy as np

    counts = np.zeros(360, dtype=int)
    for profile in profiles:
        counts[list(best_set(profile))] += 1
    return int(counts.max())


def carried(profiles: list, step: int = 1) -> int:
    """Transfers from a line to the line `step` below whose rank (of the line's best turn on the other line) is <= TOP."""
    import numpy as np

    n = 0
    for a, b in zip(profiles, profiles[step:]):
        best = (a == a.max()).nonzero()[0]
        middle = int(best[len(best) // 2])
        n += int((b > b[middle]).sum()) + 1 <= TOP
    return n


def nulls(args) -> None:
    import numpy as np
    from box.wheel import thread

    types = load_types(args.types)
    pages = page_lines(args.paths)
    rng = np.random.default_rng(SEED)
    print(f"# {len(pages)} pages of paragraphs, {sum(len(l) for p in pages for l in p['lines'])} words, {len(types)} types (clean, one piece of an item at a thread; grid of whole degrees)")

    print("\n## 1. one-thread words at the line's best turn (sum over lines of the line's most), clean and the axes")
    for name in CLEAN_VARIANTS:
        total = per_line = 0
        f66r = None
        for page in pages:
            here = 0
            for line in page["lines"]:
                profile = sum(types[k]["vec"][name].astype(int) for k in line)
                here += int(profile.max())
                total += len(line)
            per_line += here
            if page["page"] == "f66r":
                f66r = (here, sum(len(l) for l in page["lines"]))
        print(f"   {name:13s} {per_line} of {total} ({per_line / total:.3f}); f66r {f66r[0]} of {f66r[1]}")
    for axis in ("wlr+skip", "wlr+sandwich"):
        gained = [k for k, t in types.items() if not t["vec"]["wlr"].any() and t["vec"][axis].any()]
        print(f"   {axis}: {len(gained)} types come from one thread at some turn only with the axis, e.g. {' '.join(types[k]['written'] for k in gained[:12])}")

    for name in ("wlr", "wlri"):
        print(f"\n## 2. nulls, cuts {name}")
        real = sum(int(sum(types[k]["vec"][name].astype(int) for k in line).max()) for page in pages for line in page["lines"])
        draws = []
        for _ in range(DRAWS):
            shift = {k: int(rng.integers(360)) for k in types}
            draws.append(sum(int(sum(np.roll(types[k]["vec"][name], shift[k]).astype(int) for k in line).max()) for page in pages for line in page["lines"]))
        words = sum(len(l) for p in pages for l in p["lines"])
        print(f"   H2: one-thread words at the line's best turn {real} ({real / words:.3f}); every word's turns rotated at random {np.mean(draws):.1f} ({np.mean(draws) / words:.3f}), sd {np.std(draws):.1f}, max {max(draws)}")
        dealt_rng = np.random.default_rng(SEED + 1 + len(name))
        dealt_totals = np.zeros(DRAWS)
        above = 0
        for page in pages:
            lines = page["lines"]
            vec = {k: types[k]["vec"][name].astype(int) for line in lines for k in line}
            here = sum(int(sum(vec[k] for k in line).max()) for line in lines)
            flat = [k for line in lines for k in line]
            sizes = [len(line) for line in lines]
            null = np.zeros(DRAWS)
            for d in range(DRAWS):
                order = dealt_rng.permutation(len(flat))
                at = 0
                for size in sizes:
                    null[d] += int(sum(vec[flat[i]] for i in order[at : at + size]).max())
                    at += size
            dealt_totals += null
            above += here > null.mean()
            if page["page"] in ("f66r", "f58r"):
                print(f"   H2 {page['page']}: {here} against words dealt among its lines {null.mean():.1f} (sd {null.std():.1f})")
        print(f"   H2: against the words of every page dealt among its lines (line lengths kept) {dealt_totals.mean():.1f} (sd {dealt_totals.std():.1f}, max {dealt_totals.max():.0f}); pages above their null mean {above} of {len(pages)}")

        stats = {"recurrence": [0, []], "carried 1": [0, []], "carried 2": [0, []]}
        f66r_rows = None
        for page in pages:
            lines = page["lines"]
            if len(lines) < 3:
                continue
            vec = {k: types[k]["vec"][name].astype(int) for line in lines for k in line}
            profiles = [sum(vec[k] for k in line) for line in lines]
            observed = {"recurrence": recurrence(profiles), "carried 1": carried(profiles, 1), "carried 2": carried(profiles, 2)}
            flat = [k for line in lines for k in line]
            sizes = [len(line) for line in lines]
            null = {key: [] for key in observed}
            for _ in range(DRAWS):
                order = rng.permutation(len(flat))
                dealt, at = [], 0
                for size in sizes:
                    dealt.append(sum(vec[flat[i]] for i in order[at : at + size]))
                    at += size
                null["recurrence"].append(recurrence(dealt))
                null["carried 1"].append(carried(dealt, 1))
                null["carried 2"].append(carried(dealt, 2))
            for key in observed:
                stats[key][0] += observed[key]
                stats[key][1].append(np.array(null[key]))
            if page["page"] in ("f66r", "f58r"):
                windows = {"-30": sum(150 in best_set(p) for p in profiles), "+84": sum(264 in best_set(p) for p in profiles)}
                print(f"   {page['page']}: lines whose best turns hold -30 / +84: {windows['-30']} / {windows['+84']} of {len(lines)}; most lines at one degree {observed['recurrence']} (dealt words {np.mean(null['recurrence']):.1f}); carried to the next line with rank <= {TOP}: {observed['carried 1']} of {len(lines) - 1} (dealt {np.mean(null['carried 1']):.1f}), to the line after next {observed['carried 2']} (dealt {np.mean(null['carried 2']):.1f})")
        for key, (observed, null) in stats.items():
            summed = sum(null)
            print(f"   manuscript {key}: {observed} against words dealt among the lines of their page {summed.mean():.1f} (sd {summed.std():.1f}, share of draws >= observed {(summed >= observed).mean():.2f})")

        page_modes(types, pages, name, rng)

    h5(types, pages)
    skip_null(types)


def page_modes(types: dict, pages: list[dict], name: str, rng) -> None:
    """
    The pages' best held turns (5-degree bins) against the same with every word type's turns rotated by its own
    random angle (one angle for all occurrences of the type); at the top modes the words that come from one thread
    there most and their pieces, only words whose turns are an arc (a word from one disc does not see the turn).
    """
    import numpy as np

    def modes(rolled: dict) -> collections.Counter:
        found = collections.Counter()
        for page in pages:
            profile = sum(rolled[k] for line in page["lines"] for k in line)
            found[int(np.argmax(profile)) // 5 * 5 - 180] += 1
        return found

    vec = {k: t["vec"][name].astype(int) for k, t in types.items()}
    real = modes(vec)
    top_null = []
    for _ in range(DRAWS):
        shifted = {k: np.roll(v, int(rng.integers(360))) for k, v in vec.items()}
        top_null.append(modes(shifted).most_common(1)[0][1])
    print(f"   pages' best held turn (5-degree bins, of {len(pages)} pages): {', '.join(f'{b:+d}..{b + 4:+d} {n}' for b, n in real.most_common(6))}; the largest bin with every type's turns rotated at random: mean {np.mean(top_null):.1f}, max {max(top_null)}")
    for low, n in real.most_common(4):
        chosen = [page for page in pages if int(np.argmax(sum(vec[k] for line in page["lines"] for k in line))) // 5 * 5 - 180 == low]
        delta = low + 2
        counts = collections.Counter(k for page in chosen for line in page["lines"] for k in line if vec[k][delta + 180] and not vec[k].all())
        shown = []
        for key, count in counts.most_common(8):
            shown.append(f"{types[key]['written']} {count}x = {pieces_at(key, float(delta))}")
        print(f"     mode {low:+d}..{low + 4:+d} ({n} pages, at {delta:+d}): " + "; ".join(shown))


def pieces_at(key: str, delta: float) -> str:
    """One composition of a type from one thread at delta (fewest pieces, clean wlr)."""
    from box.wheel import thread
    from box.wheel import envelope

    found = []
    for variant in envelope.decompose_spellings(tuple(key.split("|"))):
        for c in thread.compositions(variant, thread.PROTOTYPE_CUTS, groupings=("12|34",)):
            t = c.turns("12|34")
            if t is True or (t and thread.holds_at((t,), delta)):
                found.append((c.size, c.describe(variant.letters)))
    return min(found)[1] if found else "-"


def h5(types: dict, pages: list[dict]) -> None:
    from box.wheel import thread

    def theta(key: str, delta: float):
        return thread.thread_arcs([(None if a is None else tuple(a), None if b is None else tuple(b)) for a, b in types[key]["pairs"]], delta)

    print("\n## H5 (wlr): neighbours sharing one thread at the line's best turn against pairs of the same kind from different lines of the page at the same turn")
    counts = collections.Counter()
    for page in pages:
        lines = page["lines"]
        deltas = []
        for line in lines:
            profile = sum(types[k]["vec"]["wlr"].astype(int) for k in line)
            best = sorted(best_set(profile))
            deltas.append(float(best[len(best) // 2] - 180))
        words = [(n, i, k) for n, line in enumerate(lines) for i, k in enumerate(line)]
        cache = {}

        def at(key, delta):
            if (key, delta) not in cache:
                cache[key, delta] = theta(key, delta)
            return cache[key, delta]

        for n, line in enumerate(lines):
            for i in range(len(line) - 1):
                a, b = types[line[i]]["written"], types[line[i + 1]]["written"]
                kind = "repeated" if a == b else "near" if close(a, b) else "other"
                ta, tb = at(line[i], deltas[n]), at(line[i + 1], deltas[n])
                counts[("neighbours", kind, bool(ta and tb and thread.arcs_meet(ta, tb)))] += 1
        for x in range(len(words)):
            n, _, ka = words[x]
            for y in range(len(words)):
                m, _, kb = words[y]
                if m == n:
                    continue
                a, b = types[ka]["written"], types[kb]["written"]
                kind = "repeated" if a == b else "near" if close(a, b) else None
                if kind is None:
                    continue
                ta, tb = at(ka, deltas[n]), at(kb, deltas[n])
                counts[("other lines", kind, bool(ta and tb and thread.arcs_meet(ta, tb)))] += 1
    for kind in ("repeated", "near", "other"):
        for where in ("neighbours", "other lines"):
            yes, no = counts[(where, kind, True)], counts[(where, kind, False)]
            if yes + no:
                print(f"   {kind:8s} {where:11s}: {yes} of {yes + no} share ({yes / (yes + no):.3f})")


def skip_null(types: dict) -> None:
    import numpy as np
    from box.sources import wheel

    items = ["".join(g.text for g in item.glyphs) for ring in (1, 2, 3, 4, 0, 5) for item in wheel.glyphs(ring) if "@" not in item.text]
    glyphs = [[g.text for g in item.glyphs] for ring in (1, 2, 3, 4, 0, 5) for item in wheel.glyphs(ring) if "@" not in item.text]
    written = collections.Counter(t["written"] for t in types.values())

    def skipped(sequences, positions) -> set[str]:
        return {"".join(seq[:j] + seq[j + 1 :]) for seq in sequences for j in positions(seq)}

    def inner(seq):
        return range(1, len(seq) - 1)

    real = skipped(glyphs, inner) & set(written)
    rng = np.random.default_rng(SEED)
    random_place, shuffled = [], []
    for _ in range(DRAWS):
        random_place.append(len(skipped(glyphs, lambda seq: [int(j) for j in rng.choice(len(seq), max(0, len(seq) - 2), replace=False)] if len(seq) > 2 else []) & set(written)))
        mixed = [list(rng.permutation(seq)) for seq in glyphs]
        shuffled.append(len(skipped(mixed, inner) & set(written)))
    print("\n## skip (word level): word types equal to an item of the wheel with one inner glyph left out (as written, EVA glyphs)")
    print(f"   real wheel: {len(real)} types ({' '.join(sorted(real)[:30])}); the same number of glyphs left out at random places, edges too: {np.mean(random_place):.1f} (max {max(random_place)}); items with their glyphs shuffled: {np.mean(shuffled):.1f} (max {max(shuffled)})")


def window(args) -> None:
    """
    One turn on every line of a page (I290: -30 from f66r line 5; +84): on the measure of one-thread words, the lines
    whose best turns hold it against the words of the page dealt among its lines (line lengths kept, args.draws
    draws); on the solver's measure (fewest thread positions, the rows kept by thread_extract.py) the lines where it is
    best against the expectation from the widths of the lines' best ties (a random turn; no fair null there).
    """
    import numpy as np
    from pathlib import Path

    types = load_types(args.types)
    pages = {page["page"]: page for page in page_lines(args.paths)}
    rng = np.random.default_rng(SEED)
    print(f"# one turn held on every line; one-thread words (clean wlr, whole degrees), null: words dealt among the lines of the page, {args.draws} draws")
    for name in args.pages:
        lines = pages[name]["lines"]
        vec = {k: types[k]["vec"]["wlr"].astype(int) for line in lines for k in line}
        flat = [k for line in lines for k in line]
        sizes = [len(line) for line in lines]
        for delta in args.deltas:
            at = int(delta) + 180
            observed = sum(at in best_set(sum(vec[k] for k in line)) for line in lines)
            null = []
            for _ in range(args.draws):
                order = rng.permutation(len(flat))
                count, start = 0, 0
                for size in sizes:
                    count += at in best_set(sum(vec[flat[i]] for i in order[start : start + size]))
                    start += size
                null.append(count)
            null = np.array(null)
            print(f"   {name} {delta:+.0f}: lines whose best one-thread turns hold it {observed} of {len(lines)}; dealt words {null.mean():.2f} (share of draws >= observed {(null >= observed).mean():.2f})")
    print("\n# the solver (fewest thread positions, clean wlr): lines where the turn is best, against the expectation from the widths of the best ties (sum of width / 360; a random turn)")
    for name in args.pages:
        path = Path(args.solver) / f"{name}_manuscript_wlr.json"
        rows = json.loads(path.read_text())
        for delta in args.deltas:
            best_lines, expected, widths = [], 0.0, []
            for number, found in sorted(rows.items(), key=lambda kv: int(kv[0])):
                least = min((skipped, positions) for _, positions, skipped in found)
                best = [d for d, positions, skipped in found if (skipped, positions) == least]
                widths.append(len(best))
                if int(number) == args.source_line and name == args.source_page and delta == args.source_turn:
                    continue
                expected += len(best) / 360
                if delta in best:
                    best_lines.append(int(number))
            source = f" without line {args.source_line} (where the turn comes from)" if name == args.source_page and delta == args.source_turn else ""
            print(f"   {name} {delta:+.0f}{source}: best on lines {best_lines or '-'} ({len(best_lines)}), expected {expected:.2f}; widths of the best ties {min(widths)} to {max(widths)} degrees, median {int(np.median(widths))}")


def main() -> None:
    import argparse

    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("command", choices=("pool", "types", "nulls", "window"))
    p.add_argument("paths", nargs="+")
    p.add_argument("--out")
    p.add_argument("--part", type=int, default=0)
    p.add_argument("--parts", type=int, default=1)
    p.add_argument("--types", nargs="*", default=[])
    p.add_argument("--pages", nargs="*", default=["f66r", "f58r"])
    p.add_argument("--deltas", nargs="*", type=float, default=[-30.0, 84.0])
    p.add_argument("--draws", type=int, default=1000)
    p.add_argument("--solver", default="results/2026-11-08_thread_envelope/solver")
    p.add_argument("--source-page", default="f66r")
    p.add_argument("--source-line", type=int, default=5)
    p.add_argument("--source-turn", type=float, default=-30.0)
    args = p.parse_args()
    if args.command == "pool":
        pool_report(args.paths)
    elif args.command == "types":
        clean_types(args)
    elif args.command == "window":
        window(args)
    else:
        nulls(args)


if __name__ == "__main__":
    main()
