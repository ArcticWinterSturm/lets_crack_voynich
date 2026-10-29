"""
Report of the full fingerprint run of the sieve with state (sito_stateful.py --measure fingerprints --fixed-start,
shards sitostav_fp1_fs_<K>of8_ofr plus the control sitostav_fp1_fs_control_ofr): which wheel programs under which
turning rule come closest to the manuscript by the fingerprints of the mechanism, and is that more than chance?

Question  (1) why the rewrite seam_next has a null twice as far as the other rewrites, and does a softer seam_next
          fix it; (2) is the free rewrite held out; (3) what distance a piece of the manuscript has from the rest
          of it, and the planted cipher from itself (the scale for a distance of 2 to 3); (4) the closest
          configurations without the two artefacts, against their null and against the same program without
          state, and the share closer than the null and than static against the share static itself has.
Measure   fingerprints.distance: root mean square of the z of ten fingerprints in units of the spread of the
          manuscript's 8 page groups (a fingerprint the text cannot have counts as |z| = 10).
Null      as in the run: the same program, rule, key and rewrite on the wheel with every ring shuffled.
Static    the same program, unit and rewrite under the rule static (no state), from the same shards.
Control   the planted cipher k2 below whole | word+2 against windows of itself (control checkpoint).
Reference the manuscript against itself, at the size of a cipher: every page group (some 3 400 words) against
          the other seven, and the four groups of odd page index against the four of even index (half v. half).
Probe     (--probe N, default 20; 0 skips) N random scored configurations of shards 0 and 1 run again with three
          seam_next tables: as in the run, without the row for words with no prefix ("-"), and soft (no "-" row,
          every row applied with the shares of the wheel's own examples plus one chance to keep the end).
Merges    as in the run (fingerprints.py alphabet: wheel alphabet with t, f kept); nothing else.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/fingerprints_report.py > fingerprints_report_run.txt
"""

from __future__ import annotations

import sys
import json
import math
import random
import argparse
import statistics
from pathlib import Path
from collections import Counter
from collections import defaultdict

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fingerprints as fp  # noqa: E402

SHARDS = 8
CHECKPOINTS = Path("checkpoints")
SHARD_NAME = "sitostav_fp1_fs_{k}of8_ofr.json"
CONTROL = CHECKPOINTS / "sitostav_fp1_fs_control_ofr.json"
CLEAN_REWRITES = ("none", "end_fwd", "end_rev")
SEAM_PRINTS = ("seam bits", "q after -y", "tall after -y -n vs -l")
TOP = 10


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--probe", type=int, default=20)
    args = p.parse_args()

    records = load_shards()
    rows = scored_rows(records)
    report_rewrites(rows)
    report_free(rows)
    report_reference()
    report_control()
    report_clean(rows)
    if args.probe:
        probe_seam_next(records, args.probe)


def load_shards() -> list[dict]:
    records = []
    print("== shards")
    for k in range(SHARDS):
        data = json.loads((CHECKPOINTS / SHARD_NAME.format(k=k)).read_text())
        mine = data["records"]
        out = sum(1 for r in mine if r.get("out"))
        print(f"   shard {k}: finished {data.get('finished')}, configurations {len(mine)}, put out (degenerate) {out}, scored {len(mine) - out}")
        records.extend(mine)

    configs = Counter(r["config"] for r in records)
    print(f"   all: {len(records)} records, {len(configs)} distinct configurations, scored {sum(1 for r in records if 'variants' in r)}")
    return records


def scored_rows(records: list[dict]) -> list[tuple[dict, str, dict]]:
    return [(r, name, v) for r in records for name, v in r.get("variants", {}).items()]


def report_rewrites(rows: list[tuple[dict, str, dict]]) -> None:
    print("\n== (1) by rewrite: distance and null (scored configurations with a null)")
    print(f"   {'rewrite':<10} {'n':>6} {'med dist':>9} {'med null':>9} {'null>10':>8} {'closer than null':>17}   median z: " + ", ".join(SEAM_PRINTS))
    for rewrite in ("none", "seam_next", "end_fwd", "end_rev", "free"):
        picked = [v for _, name, v in rows if name == rewrite and "null_distance" in v]
        closer = sum(v["distance"] < v["null_distance"] for v in picked)
        zs = "  ".join(f"{statistics.median(v['z'][n] for v in picked):+6.1f}" for n in SEAM_PRINTS)
        print(f"   {rewrite:<10} {len(picked):>6} {statistics.median(v['distance'] for v in picked):>9.2f} {statistics.median(v['null_distance'] for v in picked):>9.2f} {sum(v['null_distance'] > 10 for v in picked):>8} {closer:>8} ({closer / len(picked):5.1%})   {zs}")


def report_free(rows: list[tuple[dict, str, dict]]) -> None:
    print("\n== (2) free: what the table moves (median |z|, the three seam fingerprints against the other seven)")
    print("   the table is fitted to the seam joint of the EVEN pages (sito_stateful.setup: target=seam_joint(texts['even'])),")
    print("   the fingerprint reference is ALL pages of B in 8 groups (fingerprints.manuscript_texts): not held out")
    others = [n for n in fp.NAMES if n not in SEAM_PRINTS]
    for rewrite in ("none", "free"):
        picked = [v for _, name, v in rows if name == rewrite]
        seam = statistics.median(statistics.fmean(abs(v["z"][n]) for n in SEAM_PRINTS) for v in picked)
        rest = statistics.median(statistics.fmean(abs(v["z"][n]) for n in others) for v in picked)
        print(f"   {rewrite:<6} seam fingerprints {seam:5.2f}   other seven {rest:5.2f}   median distance {statistics.median(v['distance'] for v in picked):5.2f}")
    print(f"   closest {TOP} under free, and the same configuration without a rewrite (mean |z| of the seam fingerprints / of the other seven):")
    for r in sorted((r for r, name, _ in rows if name == "free"), key=lambda r: r["variants"]["free"]["distance"])[:TOP]:
        free, none = r["variants"]["free"], r["variants"]["none"]
        print(f"      free {free['distance']:5.2f} ({mean_abs(free, SEAM_PRINTS):5.2f} / {mean_abs(free, others):4.2f})   none {none['distance']:5.2f} ({mean_abs(none, SEAM_PRINTS):5.2f} / {mean_abs(none, others):4.2f})   {r['config']}")
    q = Counter(round(v["z"]["q after -y"]) for _, name, v in rows if name == "none")
    print(f"   q after -y without a rewrite, z rounded: {dict(q.most_common(4))} (the wheel rarely writes q: a floor of |z| 11.6 the free table removes)")


def mean_abs(variant: dict, names) -> float:
    return statistics.fmean(abs(variant["z"][n]) for n in names)


def report_reference() -> None:
    print("\n== (3) the manuscript against itself, at the size of a cipher")
    texts = fp.manuscript_texts()
    values = [fp.measure(t) for t in texts]
    leave_one = []
    for k, v in enumerate(values):
        rest = reference_from([w for j, w in enumerate(values) if j != k])
        leave_one.append(fp.distance(v, rest)[0])
    print("   each page group against the other seven: " + ", ".join(f"{d:.2f}" for d in leave_one) + f"; median {statistics.median(leave_one):.2f}, max {max(leave_one):.2f}")
    half = []
    for odd in (True, False):
        ref = reference_from([v for k, v in enumerate(values) if k % 2 == odd])
        half.extend(fp.distance(v, ref)[0] for k, v in enumerate(values) if k % 2 != odd)
    print("   half v. half (groups of even page index against the odd ones and back): " + ", ".join(f"{d:.2f}" for d in half) + f"; median {statistics.median(half):.2f}, max {max(half):.2f}")


def reference_from(values: list[dict[str, float]]) -> fp.Reference:
    mean = {n: statistics.fmean(v[n] for v in values) for n in fp.NAMES}
    spread = {n: statistics.stdev(v[n] for v in values) for n in fp.NAMES}
    return fp.Reference(mean, spread, tuple(values))


def report_control() -> None:
    print("\n== (3) the planted cipher against windows of itself (control checkpoint)")
    for block in json.loads(CONTROL.read_text())["records"]:
        for plant, result in block.items():
            got = result["records"]
            mine = got[plant]
            nan_prints = [n for n, z in mine["z"].items() if abs(z) == fp.NAN_Z]
            without = math.sqrt(statistics.fmean(z * z for n, z in mine["z"].items() if n not in nan_prints)) if len(nan_prints) < len(fp.NAMES) else math.nan
            ranked = sorted(got.values(), key=lambda r: r["distance"])
            rank = next(k for k, r in enumerate(ranked, 1) if r["rule"] == plant)
            print(f"   plant {plant:<8} distance {mine['distance']:.2f}, null {mine.get('null_distance', math.nan):.2f}, static {got['static']['distance']:.2f}; rank {rank} of {len(got)}")
            print(f"            fingerprints the plant cannot have (|z| = {fp.NAN_Z:g} on every text): {nan_prints or 'none'}; distance over the other {len(fp.NAMES) - len(nan_prints)}: {without:.2f}")


def report_clean(rows: list[tuple[dict, str, dict]]) -> None:
    print(f"\n== (4) without seam_next and free (rewrites {', '.join(CLEAN_REWRITES)})")
    static = {(r["program"], r["unit"], name): v["distance"] for r, name, v in rows if r["rule"] == "static"}
    clean = [(r, name, v) for r, name, v in rows if name in CLEAN_REWRITES]
    ranked = sorted((x for x in clean if x[0]["rule"] != "static"), key=lambda x: x[2]["distance"])
    print(f"   closest {TOP} with state:")
    print(f"   {'distance':>8} {'null':>6} {'static':>7}  configuration / rewrite")
    for r, name, v in ranked[:TOP]:
        st = static.get((r["program"], r["unit"], name), math.nan)
        print(f"   {v['distance']:>8.2f} {v.get('null_distance', math.nan):>6.2f} {st:>7.2f}  {r['config']} / {name}")

    for rewrite in CLEAN_REWRITES:
        print(f"\n   rewrite {rewrite}:")
        picked = [(r, v) for r, name, v in clean if name == rewrite]
        stateless = [v for r, v in picked if r["rule"] == "static" and "null_distance" in v]
        k = sum(v["distance"] < v["null_distance"] for v in stateless)
        print(f"      static closer than its null: {k} of {len(stateless)} ({k / len(stateless):.1%})  <- the share a wheel without state already has")
        stateful = [(r, v) for r, v in picked if r["rule"] != "static"]
        with_null = [(r, v) for r, v in stateful if "null_distance" in v]
        with_static = [(r, v) for r, v in stateful if (r["program"], r["unit"], rewrite) in static]
        both = [(r, v) for r, v in with_null if (r["program"], r["unit"], rewrite) in static]
        n_null = sum(v["distance"] < v["null_distance"] for _, v in with_null)
        n_static = sum(v["distance"] < static[r["program"], r["unit"], rewrite] for r, v in with_static)
        n_both = sum(v["distance"] < v["null_distance"] and v["distance"] < static[r["program"], r["unit"], rewrite] for r, v in both)
        print(f"      with state closer than null:   {n_null} of {len(with_null)} ({n_null / len(with_null):.1%})")
        print(f"      with state closer than static: {n_static} of {len(with_static)} ({n_static / len(with_static):.1%})")
        print(f"      closer than both:              {n_both} of {len(both)} ({n_both / len(both):.1%})")
        report_by_program(with_static, static, rewrite)


def report_by_program(stateful: list[tuple[dict, dict]], static: dict, rewrite: str) -> None:
    """Rules of one program are not independent: per program the median gain over static, and its sign."""
    gains = defaultdict(list)
    for r, v in stateful:
        gains[r["program"]].append(static[r["program"], r["unit"], rewrite] - v["distance"])
    medians = sorted(statistics.median(g) for g in gains.values())
    positive = sum(m > 0 for m in medians)
    sign_z = (positive - len(medians) / 2) / math.sqrt(len(medians) / 4)
    print(f"      by program: median gain over static > 0 in {positive} of {len(medians)} programs (sign test z {sign_z:+.1f}); medians from {medians[0]:+.2f} to {medians[-1]:+.2f}, middle {statistics.median(medians):+.2f}")


def probe_seam_next(records: list[dict], n: int) -> None:
    print(f"\n== (1) probe: {n} random scored configurations of shards 0 and 1 again, three seam_next tables")
    sys.argv = [sys.argv[0], "--measure", "fingerprints", "--fixed-start"]
    import sito_stateful as ss
    import lamac_sito as sito

    ss.setup(ss.parse_args())
    examples = wheel_examples_by_start(ss)
    as_run = dict(ss.SHARED["tables"]["seam_next"])
    print(f"   wheel examples by start of the next word: {({k: dict(v) for k, v in examples.items()})}; table as run: {as_run}")
    rewrite_as_run = ss.rewritten

    def soft(text, rewrite):
        if rewrite != "seam_next":
            return rewrite_as_run(text, rewrite)
        return soft_seam_next(ss, text, examples, random.Random(7))

    shards01 = {json.dumps(r, sort_keys=True): r for k in (0, 1) for r in json.loads((CHECKPOINTS / SHARD_NAME.format(k=k)).read_text())["records"] if "variants" in r}
    chosen = list(shards01.values())
    random.Random(5).shuffle(chosen)
    where = {(c[1], c[2]): i for i, c in enumerate(ss.all_configs(ss.FP_UNITS))}
    tables = {"as run": as_run, "no '-' row": {k: v for k, v in as_run.items() if k != "-"}, "soft": None}
    found = {name: [] for name in ("none", *tables)}
    for r in chosen[: n + n // 2]:
        out = {}
        for name, table in tables.items():
            ss.rewritten = soft if table is None else rewrite_as_run
            if table is not None:
                ss.SHARED["tables"]["seam_next"] = table
            rec = ss.fingerprint_one(sito.parse_program(r["program"]), ss.SHARED["rules"][r["rule"]], ss.SHARED["units"]["word"], ss.SHARED["fp_reference"], random.Random(1000 + where[r["program"], r["rule"]]), ("none", "seam_next"))
            v = rec.get("variants", {})
            out["none"], out[name] = v.get("none", {}), v.get("seam_next", {})
        if any("null_distance" not in v for v in out.values()):
            continue

        for name, v in out.items():
            found[name].append((v["distance"], v["null_distance"]))
        if len(found["none"]) == n:
            break

    ss.rewritten = rewrite_as_run
    for name, pairs in found.items():
        closer = sum(d < u for d, u in pairs)
        print(f"   {name:<11} n {len(pairs)}  median distance {statistics.median(d for d, _ in pairs):5.2f}  median null {statistics.median(u for _, u in pairs):5.2f}  null > 10: {sum(u > 10 for _, u in pairs)}  closer than null: {closer}")


def wheel_examples_by_start(ss) -> dict[str, Counter]:
    """Start of the word after a group of marks on rings 1 and 3 -> the group's last mark, as sito_stateful.wheel_tables reads them."""
    import canon_alphabet as canon
    import f57v_mark_readings as marks
    from word_parts import parts

    by_start: dict[str, Counter] = {}
    for ring, written in (("1", marks.RING1), ("3", marks.RING3)):
        for e in marks.groups(ring, written):
            glyphs = [canon.wheel_glyphs(f"@{m};" if m.isdigit() else m) for m in e.marks]
            by_start.setdefault(parts(canon.wheel_glyphs(e.after))[0], Counter())[glyphs[-1][-1]] += 1
    return by_start


def soft_seam_next(ss, text, examples: dict[str, Counter], rng: random.Random):
    """Every word before a start the wheel shows (not "-") gets one of that start's marks by their shares, or keeps its end with one share."""
    from word_parts import parts

    out = []
    for paragraph in text:
        new_paragraph = []
        for line in paragraph:
            nexts = [parts(line[k + 1])[0] if k + 1 < len(line) else ss.LINE_END for k in range(len(line))]
            new_line = []
            for word, after in zip(line, nexts):
                seen = examples.get(after)
                if seen and after != "-":
                    pick = rng.randrange(sum(seen.values()) + 1)
                    for glyph, count in seen.items():
                        if pick < count:
                            word = (*word[:-1], glyph)
                            break
                        pick -= count
                new_line.append(word)
            new_paragraph.append(new_line)
        out.append(new_paragraph)
    return out


if __name__ == "__main__":
    main()
