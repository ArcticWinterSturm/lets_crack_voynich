"""
The plain alphabet shrunk to the number of cells, an axis of the sieve (RemoteFox, 24 Oct 2026, approved the axis;
the merges and their order are the agent's). sieve_grammar folds the plain text to 19 letters (FOLD), but most
inputs of the grammar have fewer cells (ring 2 item 16, sign inputs 10 to 17): the key puts two letters on one
cell, the readback (sieve_axes.Reader.ambiguous counts a piece of such a cell for both letters) cuts the machine,
and the cut comes from the assumption, not from the manuscript. The axis: sieve_grammar.ALPHABET_MODES, fitted
to the input's cells by sieve_grammar.alphabet_name.

Question  (check) do the plants that are lossy under fold (sieve_pool.LOSSY_PLANTS: ring 2 and sign inputs) read
          back under merge / drop, and do they still pass floors 2+3 against their own text; does every plant
          read exactly as in the check of measure 2 under fold (regress).
Measure   readback: share of SEEDS seeds where sieve_axes.judge_readback passes (amb2 <= TAU); floors 2+3: the
          joint P(pass) of the kept conditions over draws as sieve_pool.check_summary (a draw passes when one of
          its 9 languages x 5 F texts has every kept condition inside the plant's band), DRAWS_HERE draws.
Null      the plant's own fold readback (the same core and seeds): what the sieve does today.
Control   regress: every plant of sieve_pool.plants() under fold, the 20 readback seeds and the masks of draw 1
          x 9 languages x 5 F against the RESULT lines of the check parts (bit for bit).
Folds     the plain text: FOLD (v w > u, j y > i, k > c, x z > s), then the alphabet; the wheel's side and the
          manuscript as in sieve_axes (canon_alphabet.unit_readings, coarse()).
Select    (select) from the records of l2xd2 cut under data/checkpoints: the cores whose input has fewer cells
          than the folded letters, that passed floor 1 and were cut by the readback; their readback seconds.

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_alphabet.py letters > sieve_alphabet_letters_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_alphabet.py check > sieve_alphabet_check_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_alphabet.py regress try/<check part> ... > sieve_alphabet_regress_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/sieve_alphabet.py select > sieve_alphabet_select_run.txt
"""

from __future__ import annotations

import sys
import json
import zlib
import base64
import random
import argparse
import statistics
import dataclasses
from pathlib import Path
from collections import Counter, defaultdict

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sieve_grammar as sg  # noqa: E402
import sieve_axes as sx  # noqa: E402
import sieve_pool as sp  # noqa: E402
import sieve_targets as st  # noqa: E402
import sieve_data  # noqa: E402

DRAWS_HERE = 6
EXTRA_PLANTS = (22,)


def input_cells() -> dict[str, int]:
    wheel = sg.wheel()
    return {f"in{r}{g}": len(sg.Device(wheel, sg.Program((r, g), (), (1, "spoke"))).cells) for r in sg.RINGS for g in sg.GRAINS}


def letters(_: argparse.Namespace) -> None:
    print("Letters of the plain text per language and alphabet; cells per input of the grammar.")
    cells = input_cells()
    sizes = sorted({n for n in cells.values() if n < sg.FOLD_LETTERS})
    for group in sg.LANGUAGES:
        words = sg.alphabet_words(group)
        counts = Counter("".join(words))
        total = sum(counts.values())
        print(f"  {group:11} fold {len(counts)}: " + " ".join(f"{c} {100 * n / total:.1f}" for c, n in counts.most_common()))
        for mode in sg.ALPHABET_MODES[1:]:
            for n in sizes:
                name = sg.alphabet_name(mode, n)
                reduced = sg.alphabet_words(group, name)
                kept = Counter("".join(reduced))
                lost = 1 - sum(kept.values()) / total
                print(f"    {name:8} {len(kept):2} letters {''.join(sorted(kept))}  letters left out {100 * lost:.1f} %, words {len(reduced)} of {len(words)}")
    print("\n  cells per input (sieve_grammar.Device; ring 2 f|p one cell):")
    for vin, n in cells.items():
        print(f"   {vin:8} {n:3}{'  < ' + str(sg.FOLD_LETTERS) + ' letters: merge/drop ' + sg.alphabet_name('merge', n)[5:] if n < sg.FOLD_LETTERS else ''}")


def plant_text(core: sx.Core, scribe: sx.Scribe, i: int, d: int, l: int, fi: int, bench: str | None = None) -> dict[str, float]:
    """sieve_pool.check_text for a plant's core given here (another alphabet); bench 'e': the bare bench as e."""
    if d == 0:
        rng = random.Random(sp.SEED * 7919 + i)
        group, f = sp.centre_of(i)
    else:
        rng = random.Random(sp.SEED * 1_000_003 + i * 10007 + d * 101 + l)
        group, f = sp.draw_languages(i, d)[l], sx.f_grid(2)[fi]
    if bench:
        with sg.bench_reading(bench):
            device = sx.Device(sg.wheel(), core.program)
            pages, _ = sx.generate(device, core, scribe, group, f, rng, sx.HANDS[i % 3])
            return st.measures(pages, rng, set(sp.candidates()))
    pages, _ = sx.generate(sp.device_of(core.program), core, scribe, group, f, rng, sx.HANDS[i % 3])
    return st.measures(pages, rng, set(sp.candidates()))


def floors23(core: sx.Core, scribe: sx.Scribe, i: int, kept: list[str], draws: int) -> float:
    """The joint P(pass) of the kept conditions over draws 1..draws (check_summary's p_pass, early stop per draw)."""
    tg = sg.load_targets()
    conditions, targets = tg["conditions"], tg["targets"]
    targets_e = sieve_data.load("sieve_targets")["variants"][st.BENCH_VARIANTS["plain"]]["targets"]
    centre = plant_text(core, scribe, i, 0, 0, 0)
    centre_e = plant_text(core, scribe, i, 0, 0, 0, bench="e")
    nan = {c for c in kept if centre[c] != centre[c] or centre_e[c] != centre_e[c]}
    bands = {c: sp.hull(sg.band_around(centre, targets, conditions, c), sg.band_around(centre_e, targets_e, conditions, c)) for c in kept if c not in nan}
    passed = 0
    for d in range(1, draws + 1):
        for l in range(sp.CHECK_LANGUAGES):
            hit = False
            for fi in range(len(sx.f_grid(2))):
                v = plant_text(core, scribe, i, d, l, fi)
                if all(c in nan or sg.inside(v[c], *bands[c]) for c in kept):
                    hit = True
                    break
            if hit:
                break
        passed += hit
    return passed / draws


def check(args: argparse.Namespace) -> None:
    kept = sp.kept_conditions()
    ps = sp.plants()
    chosen = list(sp.LOSSY_PLANTS) + list(EXTRA_PLANTS)
    print("CHECK of the alphabet axis: the plants lossy under fold (ring 2 and sign inputs) and plant 22 (ring 4 sign,")
    print(f"17 cells, readable under fold) under fold, merge and drop fitted to their cells; readback over {sp.SEEDS} seeds")
    print(f"(3 keys each), floors 2+3 joint of the {len(kept)} kept conditions over {DRAWS_HERE} draws (the check had {sp.DRAWS}).")
    print("PREDICTION (written before the numbers): under fold the lossy plants read back in 0-45 % of the seeds as in")
    print("  the check of measure 2; under merge and drop >= 95 % (the key is injective, what is left is the codebook);")
    print("  floors 2+3 joint >= 95 % in every alphabet (the conditions are on the cipher text, the alphabet only")
    print("  changes the letter frequencies); plant 22 reads back in every alphabet.")
    cells = input_cells()
    for i in chosen:
        core, scribe, label = ps[i]
        n = cells[f"in{core.program.vin[0]}{core.program.vin[1]}"]
        print(f"\n  plant {i:2}: {core} || {scribe}  ({label}; {n} cells)", flush=True)
        for mode in sg.ALPHABET_MODES:
            c = dataclasses.replace(core, alphabet=mode)
            device = sp.device_of(c.program)
            rb = [sx.judge_readback(device, c, 1000 * i + s) for s in range(sp.SEEDS)]
            rate = statistics.fmean(r["passed"] for r in rb)
            amb = statistics.median(r["amb2"] for r in rb)
            joint = floors23(c, scribe, i, kept, DRAWS_HERE) if not args.no_floors else float("nan")
            verdict = "PASS" if rate >= sp.KEEP and (joint != joint or joint >= sp.KEEP) else "fail"
            print(f"   {sg.alphabet_name(mode, n):8} readback {rate:5.0%} (amb2 median {amb:.3f})  floors 2+3 joint {joint:5.0%}  {verdict}", flush=True)


def unpack(packed: str) -> list[int]:
    data = zlib.decompress(base64.b85decode(packed))
    xs = [int.from_bytes(data[k : k + 4], "little") for k in range(0, len(data), 4)]
    return xs[: len(xs) // 3]


def regress(args: argparse.Namespace) -> None:
    recs = {}
    for path in args.files:
        for line in Path(path).read_text().splitlines():
            if line.startswith("RESULT ") and '"kind": "plant"' in line:
                r = json.loads(line[7:])
                recs[r["i"]] = r
    print(f"REGRESS: the plants of sieve_pool.plants() under fold against {len(recs)} RESULT lines of the check of measure 2")
    print(f"  ({len(args.files)} parts): floor 1, the {sp.SEEDS} readback seeds, the masks of draw 1 x {sp.CHECK_LANGUAGES} languages x {len(sx.f_grid(2))} F, bit for bit.")
    tg = sg.load_targets()
    conditions, targets = tg["conditions"], tg["targets"]
    targets_e = sieve_data.load("sieve_targets")["variants"][st.BENCH_VARIANTS["plain"]]["targets"]
    codes = sp.candidates()
    ps = sp.plants()
    differ = 0
    for i in sorted(recs):
        r = recs[i]
        core, scribe, _ = ps[i]
        device = sp.device_of(core.program)
        rb = []
        for s in range(sp.SEEDS):
            x = sx.judge_readback(device, core, 1000 * i + s)
            rb.append([round(x["amb2"], 3), x["passed"], round(x["lost"], 3)])
        centre = sp.check_text(i, 0, 0, 0)
        centre_e = sp.bench_centre(i)
        f1 = sg.floor1(sx.static(device, core), max(centre["M19"], centre_e["M19"]), max(centre["M22"], centre_e["M22"]))
        nan = [c for c in codes if centre[c] != centre[c] or centre_e[c] != centre_e[c]]
        bands = {c: sp.hull(sg.band_around(centre, targets, conditions, c), sg.band_around(centre_e, targets_e, conditions, c)) for c in codes if c not in nan}
        masks = unpack(r["packed"])
        same_masks = nan == r["nan"]
        for l in range(sp.CHECK_LANGUAGES):
            for fi in range(len(sx.f_grid(2))):
                v = sp.check_text(i, 1, l, fi)
                bits = sum(1 << k for k, c in enumerate(codes) if c in nan or sg.inside(v[c], *bands[c]))
                same_masks &= bits == masks[l * len(sx.f_grid(2)) + fi]
        same = str(core) == r["core"] and f1 == r["f1"] and rb == r["rb"] and same_masks
        differ += not same
        print(f"  plant {i:2}: core {'same' if str(core) == r['core'] else 'DIFF'}, floor 1 {'same' if f1 == r['f1'] else 'DIFF'}, readback {'same' if rb == r['rb'] else 'DIFF'}, masks {'same' if same_masks else 'DIFF'}", flush=True)
    print(f"\n  plants that differ: {differ} of {len(recs)}")


def select(_: argparse.Namespace) -> None:
    cells = input_cells()
    small = {k for k, v in cells.items() if v < sg.FOLD_LETTERS}
    by: dict[str, Counter] = defaultdict(Counter)
    secs: Counter = Counter()
    files = sorted(Path("checkpoints").glob("sieve_pool_l2xd2_cut_*.json"))
    finished = 0
    for path in files:
        kind = "c" if "_cut_c" in path.name else "s"
        state = json.loads(path.read_text())
        finished += bool(state.get("finished"))
        for rec in state["records"]:
            for x in sp.expand(rec):
                if "core" not in x:
                    continue
                vin = x["core"].split()[0]
                k = by[vin]
                k["cores"] += 1
                secs[kind, "all"] += x.get("sec", 0.0)
                if x["f1"]:
                    k["floor 1 cut"] += 1
                    continue
                k["readback pass" if x.get("rbp") else "readback cut"] += 1
                if vin in small and not x.get("rbp"):
                    secs[kind, "selected"] += x.get("rb_sec", 0.0)
                    k["selected"] += 1
                    for t in (0.2, 0.3, 0.5):
                        k[f"amb2 <= {t}"] += x["rb"] <= t
    print(f"SELECT from {len(files)} checkpoints of l2xd2 cut ({finished} finished): cores whose input has < {sg.FOLD_LETTERS} cells,")
    print("passed floor 1, cut by the readback (twins and rule-blind placeholders are not cores here).")
    for vin in sorted(by):
        k = by[vin]
        print(f"  {vin:8} cells {cells[vin]:2}: " + ", ".join(f"{name} {k[name]}" for name in ("cores", "floor 1 cut", "readback cut", "readback pass", "selected", "amb2 <= 0.2", "amb2 <= 0.3", "amb2 <= 0.5") if name in k or name == "selected"))
    total = sum(k["selected"] for k in by.values())
    print(f"\n  selected cores {total}; readback core-hours of the selected {(secs['s', 'selected'] + secs['c', 'selected']) / 3600:.1f} (s jobs {secs['s', 'selected'] / 3600:.1f}, c jobs {secs['c', 'selected'] / 3600:.1f}); all core-hours of these records {(secs['s', 'all'] + secs['c', 'all']) / 3600:.1f}")


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("what", choices=("letters", "check", "regress", "select"))
    p.add_argument("--no-floors", action="store_true", help="check: the readback only")
    p.add_argument("files", nargs="*")
    a = p.parse_args()
    {"letters": letters, "check": check, "regress": regress, "select": select}[a.what](a)


if __name__ == "__main__":
    main()
