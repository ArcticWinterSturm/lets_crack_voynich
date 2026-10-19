"""
The skeleton read as the canon asks (TODO.md, RemoteFox 11, 16 and 19 Oct 2026): sh a bench with s, r or d, every
bench eXe / eeX / Xee as alternatives (kostra --sh bench --bench-order open) against the reading the floors and the
gate used until 19 Oct 2026 (sh one glyph, the bench gallows in one order: --sh glyph --bench-order fixed).

Question  1. How much of the manuscript do the best devices of floor 2 (the first TOP rows of
             data/kostra_p2v2_coverage_run.txt, forms A and B) parse under each reading, and is it still the same
             as on a shuffled wheel? 2. Where by word length does it change? 3. How many words with sh parse now?
             4. Does the forward gate (kostra_gate.judge) change its verdict on a sample of SAMPLE device runs?
Measure   coverage = share of the manuscript's words that the unwinder parses (kostra.Unwinder.unwind: every page at
          its best setting), turn vword, step 1, seam none, empty no, q strip, no folds (the setting of the 0.468
          of k2c34copy4wholernearest g2-4 A); per word length (the length in the old reading, so the bins are the
          same words under both readings).
Null      the same device on a shuffled wheel (kostra.shuffled_device: the texts of every ring shuffled among its
          arcs), NULLS seeds, the same reading; the mean and the range of the seeds.
Control   tests/test_bench_reading.py: a plant whose items write e s e, written in the book as sh, parses wholly
          under the new reading.
Gate      kostra_gate.judge per device run under both readings, with the gate's own seed of the old name (the old
          reading repeats data/kostra_gate_run.txt line for line; the new reading draws the same plant).
Merges    kostra's alphabet; the new reading takes every reading of a word and of a piece (kostra module doc).

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/kostra_canon_sh.py > kostra_canon_sh_run.txt
"""

from __future__ import annotations

import sys
import time
import random
import statistics
from pathlib import Path
from collections import Counter
from dataclasses import replace
from multiprocessing import Pool

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kostra  # noqa: E402
import kostra_gate as gate  # noqa: E402

TOP = 10
NULLS = 5
PROCESSES = 3
BEST = "k2c34copy4wholernearest_g2-4_A"
READINGS = {"old": ("glyph", "fixed"), "new": ("bench", "open")}
LENGTHS = (1, 2, 3, 4, 5, 6, 7)
TOP_SH = 12
COVERAGE_FILE = Path("kostra_p2v2_coverage_run.txt")
GATE_SAMPLE = (
    "k4c34copy3last2 B asis",
    "k4c34copy3last2 A asis",
    "k4c34copy3last2 B merge",
    "k2c34copy4proj_above B asis",
    "k2c34copy4proj_above A asis",
    "k2c34copy4proj_below B asis",
    "k2c34copy4proj_below A asis",
    "k4c34copy4proj_above B asis",
    "k4c34copy4proj_below B asis",
    "k2c34copy3proj_below B asis",
    "k4c34copy3proj_above B asis",
    "k2c34copy4wholernearest A asis",
    "k2c34copy4wholernearest B asis",
    "k4c23copy4wholernearest A asis",
    "k4c23copy4wholernearest B asis",
    "k2c23copy4wholernearest A asis",
    "k2c34copy3first1rnearest A asis",
    "k2c23signs2signrnearest A asis",
    "k4c34copy3wholernearest A asis",
    "k4c23copy3proj_abovernearest B asis",
)

Flags = bytes


def main() -> None:
    started = time.time()
    names = top_devices(TOP)
    if BEST not in names:
        names.append(BEST)
    tasks = [(name, reading, seed) for name in names for reading in READINGS for seed in (None, *range(1, NULLS + 1))]
    with Pool(PROCESSES) as pool:
        flags = dict(zip(tasks, pool.map(parsed_flags, tasks)))
        gate_runs = [(line, reading) for line in GATE_SAMPLE for reading in READINGS]
        judged = dict(zip(gate_runs, pool.map(judged_run, gate_runs)))

    print(f"kostra read as the canon: old = sh glyph, order fixed; new = sh bench (s, r, d), order open; turn vword step 1, seam none, e0, q strip, no folds; nulls {NULLS}")
    report_coverage(names, flags)
    report_lengths(BEST, flags)
    report_sh(BEST, flags)
    report_gate(judged)
    print(f"\n(run {time.time() - started:.0f} s, {PROCESSES} processes)")


def top_devices(n: int) -> list[str]:
    """The first n device rows of the floor 2 coverage table (name = device_g<group>_<form>)."""
    rows = [line.split()[0] for line in COVERAGE_FILE.read_text().splitlines()[2:] if line.strip()]
    return rows[:n]


def skeleton_of(name: str, reading: tuple[str, str]) -> kostra.Skeleton:
    device, rest = name.split("_g")
    group, form = rest.rsplit("_", 1)
    ring, cut, family, out, emit, reach, read = device_fields()[device]
    return kostra.Skeleton(ring, cut, family, out, emit, "vword", 1, group=group, form=form, reach=reach, read=read, sh=reading[0], bench_order=reading[1])


def device_fields() -> dict[str, tuple]:
    """device_name -> (ring, cut, family, out, emit, reach, read) over every device variant."""
    out = {}
    for fields in kostra.device_variants():
        ring, cut, family, o, emit, reach, read = fields
        out[kostra.Skeleton(ring, cut, family, o, emit, reach=reach, read=read).device_name] = fields
    return out


def parsed_flags(task: tuple[str, str, int | None]) -> Flags:
    """Per word of the manuscript (in order) whether the device (or its null of the seed) parses it."""
    name, reading, seed = task
    sk = skeleton_of(name, READINGS[reading])
    device = kostra.Device(sk) if seed is None else kostra.shuffled_device(sk, seed)
    pages = kostra.manuscript(sk.form, sk.q, sk.pf, sk.rs, sk.sh, sk.bench_order)
    unwound = kostra.Unwinder(device, sk).unwind(pages)
    return bytes(x is not None for line in unwound.lines for x in line)


def manuscript_words(form: str) -> list[tuple[str, ...]]:
    """The words of the form in the old reading (sh one glyph), in the order the unwinder sees them."""
    sh, order = READINGS["old"]
    return [w for page in kostra.manuscript(form, "strip", "asis", "asis", sh, order) for line in page.lines for w in line]


def share(flags: Flags, chosen: list[int] | None = None) -> float:
    picked = flags if chosen is None else [flags[i] for i in chosen]
    return sum(picked) / max(1, len(picked))


def report_coverage(names: list[str], flags: dict) -> None:
    print("\n== 1. coverage of the manuscript, real wheel against the shuffled wheel (null: mean, min..max of the seeds)")
    print(f"   {'device':<38} {'old':>6} {'null old':>20} {'new':>6} {'null new':>20}  new - null")
    for name in names:
        cells = []
        for reading in READINGS:
            real = share(flags[(name, reading, None)])
            nulls = [share(flags[(name, reading, s)]) for s in range(1, NULLS + 1)]
            cells.append((real, nulls))
        (old, old_nulls), (new, new_nulls) = cells
        print(f"   {name:<38} {old:6.3f} {null_text(old_nulls):>20} {new:6.3f} {null_text(new_nulls):>20}  {new - statistics.fmean(new_nulls):+.3f}")


def null_text(values: list[float]) -> str:
    return f"{statistics.fmean(values):.3f} ({min(values):.3f}..{max(values):.3f})"


def report_lengths(name: str, flags: dict) -> None:
    form = name.rsplit("_", 1)[1]
    words = manuscript_words(form)
    if len(words) != len(flags[(name, "old", None)]):
        raise ValueError(f"{len(words)} words against {len(flags[(name, 'old', None)])} flags")
    print(f"\n== 2. {name}: coverage by word length (glyphs in the old reading; 7 = 7 and more), real and null mean")
    print(f"   {'length':>6} {'words':>6} {'old':>6} {'null old':>9} {'new':>6} {'null new':>9}")
    for length in LENGTHS:
        chosen = [i for i, w in enumerate(words) if min(len(w), LENGTHS[-1]) == length]
        cells = []
        for reading in READINGS:
            cells.append(share(flags[(name, reading, None)], chosen))
            cells.append(statistics.fmean(share(flags[(name, reading, s)], chosen) for s in range(1, NULLS + 1)))
        print(f"   {length:>6} {len(chosen):>6} " + " ".join(f"{c:6.3f}" if k % 2 == 0 else f"{c:9.3f}" for k, c in enumerate(cells)))


def report_sh(name: str, flags: dict) -> None:
    form = name.rsplit("_", 1)[1]
    words = manuscript_words(form)
    with_sh = [i for i, w in enumerate(words) if "sh" in w]
    old, new = flags[(name, "old", None)], flags[(name, "new", None)]
    null_new = statistics.fmean(share(flags[(name, "new", s)], with_sh) for s in range(1, NULLS + 1))
    null_old = statistics.fmean(share(flags[(name, "old", s)], with_sh) for s in range(1, NULLS + 1))
    print(f"\n== 3. {name}: the {len(with_sh)} words with sh ({len(with_sh) / len(words):.3f} of the words)")
    print(f"   parsed: old {sum(old[i] for i in with_sh)} ({share(old, with_sh):.3f}; null {null_old:.3f}), new {sum(new[i] for i in with_sh)} ({share(new, with_sh):.3f}; null {null_new:.3f})")
    print(f"   words without sh: old {share(old, [i for i in range(len(words)) if i not in set(with_sh)]):.3f}, new {share(new, [i for i in range(len(words)) if i not in set(with_sh)]):.3f}")
    types: Counter = Counter()
    gained: Counter = Counter()
    for i in with_sh:
        label = "".join(words[i])
        types[label] += 1
        gained[label] += new[i]
    print("   commonest sh words (old reading spelled): tokens, parsed old -> new")
    for label, n in types.most_common(TOP_SH):
        print(f"     {label:<10} {n:>5}  {sum(old[i] for i in with_sh if ''.join(words[i]) == label):>5} -> {gained[label]:>5}")


def judged_run(run: tuple[str, str]) -> dict:
    line, reading = run
    device, form, fold = line.split()
    sk = skeleton_of(f"{device}_g2-4_{form}", READINGS[reading])
    sk = replace(sk, pf=fold, rs=fold)
    old_name = replace(sk, sh="glyph", bench_order="fixed").name
    return gate.judge(sk, random.Random(f"1:{old_name}"))


def report_gate(judged: dict) -> None:
    print(f"\n== 4. the forward gate (kostra_gate.judge) on {len(GATE_SAMPLE)} device runs, group 2-4, old -> new reading")
    print(f"   {'device run':<40} {'one old':>7} {'one new':>7} {'thr old':>7} {'thr new':>7} {'shape old':>9} {'shape new':>9}  verdict old -> new")
    for line in GATE_SAMPLE:
        old, new = judged[(line, "old")], judged[(line, "new")]
        print(
            f"   {line:<40} {old['one']:7.3f} {new['one']:7.3f} {threshold(old):>7} {threshold(new):>7} {shape(old):>9} {shape(new):>9}  {old['verdict']} ({old['reason']}) -> {new['verdict']} ({new['reason']})"
        )


def threshold(r: dict) -> str:
    return "-" if r["threshold"] is None else f"{r['threshold']:.3f}"


def shape(r: dict) -> str:
    if not r["shape"]:
        return "-"
    best, _, nulls = r["shape"][0]
    return f"{best}/{r['measures']} n{max(nulls) if nulls else '-'}"


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        sys.exit(1)
