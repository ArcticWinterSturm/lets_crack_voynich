"""
Floor 5 of the stateful breaker with the skeleton of the wheel (kostra.py): the key annealed under a language
detector, only over what floors 1 and 2 left standing (a prepared family: queue it after floor 2).

Text      kostra.Unwinder on the manuscript (about kostra_unwind.MANUSCRIPT_PAGES pages by stride): every written
          letter of a parsed word becomes one symbol, the set of items that may have written it (several items can
          write the same piece at a setting); silent letters and unparsed words are left out, a line is a row.
Key       symbol -> letter, a letter for at most CAP symbols (the four copies of the row and the sets of items make
          one letter several symbols), annealed on lamac.Scorer (trigram bits of the language) in native code
          (lamac_native.single_spec, the moves of lamac.Job.anneal with one state); the Python loop where the native
          library is missing. MOVES moves, SEEDS chains, the best kept.
Nulls     the same on NULL_WHEELS shuffled wheels (unwound and annealed the same way). Verdict: bits per letter of
          the manuscript against the nulls'; below every null by MARGIN = a candidate for reading by eye.
Control   per branch (turn x empty x seam; pf, rs asis, q strip): the language's held-out text enciphered by the
          branch at a random k0 with a random key into CONTROL_PAGES pages of the form, unwound and annealed the
          same way; it must come out below its nulls by MARGIN (letters right printed).
Input     floor 2's checkpoint of the same shard (stands out, or weak), pulled from the store; --all: every
          configuration (local runs).

Queue     `kostra_p5: --job NAME --ring R --cut C --family F --out O --emit E --group G --form X --lang L`;
          rows: --write-jobs (data/kostra_p5_jobs.txt), the check row first.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/kostra_anneal.py --check --turns vword > kostra_anneal_run.txt
"""

from __future__ import annotations

import sys
import math
import time
import random
import argparse
from pathlib import Path
from dataclasses import replace

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lamac  # noqa: E402
import kostra  # noqa: E402
import lamac_native  # noqa: E402
import kostra_unwind as p2  # noqa: E402
import kostra_alphabet as p3  # noqa: E402
import kostra_fingerprints as p1  # noqa: E402
from language_model import Language  # noqa: E402

FAMILY = "kostra_p5"
CAP = 4
MOVES = 200000
SEEDS = 2
NULL_WHEELS = 2
MARGIN = 0.10
CONTROL_PAGES = 12
DROP_COST = 8.0
LANGS = ("latin", "ofr", "italianmed", "frm")
DATA = Path(__file__).resolve().parent.parent / "data"
JOBS = DATA / "kostra_p5_jobs.txt"


def main() -> None:
    args = parse_args()
    if args.write_jobs:
        write_jobs()
        return

    lamac.install_stop()
    run(args)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    kostra.add_arguments(p)
    p.add_argument("--lang", default="latin")
    p.add_argument("--job", default="kostra_p5_local")
    p.add_argument("--turns", nargs="+", default=list(kostra.TURNS), choices=kostra.TURNS)
    p.add_argument("--empties", nargs="+", default=["no", "yes"], choices=("no", "yes"))
    p.add_argument("--check", action="store_true")
    p.add_argument("--all", action="store_true")
    p.add_argument("--after", type=int, choices=(1, 2), default=2, help="read what floor 1 or floor 2 left standing (floor 2 failed its control: 1)")
    p.add_argument("--max-steps", type=int, default=0)
    p.add_argument("--moves", type=int, default=MOVES)
    p.add_argument("--pages", type=int, default=p2.MANUSCRIPT_PAGES)
    p.add_argument("--write-jobs", action="store_true")
    p.add_argument("--checkpoint", type=Path, default=None)
    p.add_argument("--status-dir", type=Path, default=Path("lamac_status"))
    return p.parse_args()


def symbol_rows(lines: list[list]) -> list[list[tuple[int, list[str]]]]:
    """Rows of lamac.Scorer: one per line, every written letter one symbol named by its candidate items."""
    rows = []
    for line in lines:
        symbols = ["i" + ".".join(map(str, cands)) for parse in line if parse is not None for cands in parse if cands is not None]
        if symbols:
            rows.append([(0, symbols)])
    return rows


def anneal(lines: list[list], lang: Language, moves: int, seed: int) -> tuple[float, str]:
    """The best bits per letter of SEEDS chains, and a sample of its decoding."""
    rows = symbol_rows(lines)
    if not rows:
        return math.inf, ""
    best = (math.inf, "")
    for chain in range(SEEDS):
        rng = random.Random(seed * 101 + chain)
        sc = lamac.Scorer(rows, lang, DROP_COST)
        signs = sorted(set(sc.signs))
        key = lamac.starting_key(signs, sc.letters, rng, CAP)
        sc.set_keys([key])
        if lamac_native.LIB is not None:
            annealer = lamac_native.Annealer(lamac_native.single_spec(sc, key, set(), CAP, [rng.getrandbits(64) for _ in range(4)]))
            annealer.run(0, moves, moves)
            found = annealer.best()
            sc.set_keys([found[1] if found else annealer.key()])
        else:
            python_anneal(sc, key, signs, moves, rng)
        bits = sc.score()
        if bits < best[0]:
            best = (bits, sc.decoded_rows([0])[0][:60])
    return best


def python_anneal(sc: lamac.Scorer, key: dict, signs: list[str], moves: int, rng: random.Random) -> None:
    """The fallback: one symbol re-lettered or two swapped, Metropolis on the total bits."""
    occurring = set(sc.signs)
    for m in range(moves):
        t = 0.08 * (1 - m / moves) + 0.001
        x = rng.choice(signs)
        if rng.random() < 0.4:
            y = rng.choice(signs)
            if x == y or key[x] == key[y]:
                continue
            changes = [(x, key[y]), (y, key[x])]
        else:
            new = rng.choice(sc.letters)
            if new == key[x] or not lamac.allowed(new, x, key, occurring, CAP):
                continue
            changes = [(x, new)]
        d, undo, bits = sc.try_changes([(z, sc.where[(0, z)], key[z], new) for z, new in changes])
        touched = sum(len(sc.where[(0, z)]) for z, _ in changes)
        if d <= 0 or rng.random() < math.exp(-d * sc.n / (t * 3 * max(1, touched))):
            for z, new in changes:
                key[z] = new
            sc.total_bits = bits
        else:
            sc.undo_all(undo)
    sc.set_keys([key])


def judge(sk: kostra.Skeleton, pages: list[kostra.Page], lang: Language, moves: int) -> dict:
    seed = p1.hash_seed(sk.name + lang.group)
    real = kostra.Unwinder(kostra.Device(sk), sk).unwind(pages).lines
    bits, sample = anneal(real, lang, moves, seed)
    nulls = [anneal(kostra.Unwinder(kostra.shuffled_device(sk, s), sk).unwind(pages).lines, lang, moves, seed + s)[0] for s in range(1, NULL_WHEELS + 1)]
    return {"bits": round(bits, 3), "nulls": [round(x, 3) for x in nulls], "stands_out": bits < min(nulls) - MARGIN, "sample": sample}


def control(branch: kostra.Skeleton, lang: Language, moves: int) -> dict:
    rng = random.Random(p1.hash_seed(branch.name + "anneal" + lang.group))
    device = kostra.Device(branch)
    steps = list(kostra.steps(device))
    k0 = rng.choice(steps[1:]) if len(steps) > 1 else 0
    plant = replace(branch, step=k0, pf="asis", rs="asis", q="strip")
    layout = kostra.shape(kostra.manuscript(branch.form, "strip", "asis", "asis")[:CONTROL_PAGES])
    words = sum(sum(sum(p) for p in page) for page in layout)
    letters = kostra.plain_letters(lang, words * kostra.GROUPS[branch.group][1] + 10, rng)
    key = kostra.random_key(device, letters, rng)
    settings = [rng.randrange(device.n_settings) for _ in layout]
    pages, _ = kostra.encipher(device, plant, key, letters, layout, settings, rng)
    result = judge(plant, pages, lang, moves)
    return result | {"k0": k0, "passed": result["stands_out"], "plain": round(lang.bits(list(letters[:2000])), 3)}


def run(args: argparse.Namespace) -> None:
    started_at = time.strftime("%Y-%m-%dT%H:%M:%S")
    state = p1.load(args, started_at)
    base = kostra.from_args(args)
    lang = Language(args.lang, "medieval")
    standing = None if args.all or args.check else p3.standing_after(base, args.after)
    lamac_native.announce()
    print(f"== floor 5, annealing: device {base.device_name}, group {base.group}, form {base.form}, language {args.lang}, {args.moves} moves x {SEEDS} chains", flush=True)
    branches = [replace(base, turn=t, empty=e == "yes") for t in args.turns for e in args.empties if p1.n_steps(replace(base, turn=t, empty=e == "yes"), 0)]
    todo = []
    for branch in branches:
        key = f"{branch.turn}_e{int(branch.empty)}"
        for k in list(kostra.steps(kostra.Device(branch)))[: args.max_steps or None]:
            for pf in kostra.SENT_PF:
                for rs in kostra.SENT_RS:
                    for seam, mode, prob in kostra.seam_variants():
                        for q in ("strip", "keep"):
                            sk = replace(branch, step=k, pf=pf, rs=rs, seam=seam, seam_mode=mode, seam_prob=prob, q=q)
                            cell = f"{k}|{pf}_{rs}_{sk.seam_name}_{q}"
                            if standing is None or cell in standing.get(key, set()):
                                todo.append((key, sk, cell))
    seams = {(b.turn, b.empty, s, m, pr) for b in branches for s, m, pr in kostra.seam_variants()} if args.check else {(sk.turn, sk.empty, sk.seam, sk.seam_mode, sk.seam_prob) for _, sk, _ in todo}
    run_started, done_here = time.time(), 0
    for n, (turn, empty, seam, mode, prob) in enumerate(sorted(seams), start=1):
        branch = replace(base, turn=turn, empty=empty, seam=seam, seam_mode=mode, seam_prob=prob)
        record = state["branches"].setdefault(f"{turn}_e{int(empty)}", {"controls": {}, "configs": {}})
        if branch.seam_name not in record["controls"]:
            p1.status(args, FAMILY, 0, len(todo), f"configurations (control {n}/{len(seams)} {turn}_e{int(empty)} {branch.seam_name})", run_started, 0)
            try:
                record["controls"][branch.seam_name] = control(branch, lang, args.moves)
            except ValueError as e:
                record["impossible"] = str(e)
                print(f"   control {turn}_e{int(empty)} {branch.seam_name}: impossible ({e})", flush=True)
                continue
            p1.save(args, state, False, started_at)
        c = record["controls"][branch.seam_name]
        print(
            f"   control {turn}_e{int(empty)} {branch.seam_name:<16} k0 {c['k0']}: {c['bits']:.2f} bits (nulls {c['nulls']}, plain {c['plain']:.2f}): {'passed' if c['passed'] else 'FAILED'}  {c['sample']}",
            flush=True,
        )
    if args.check:
        p1.save(args, state, True, started_at, force=True)
        return

    pages_cache: dict = {}
    for key, sk, cell in todo:
        record = state["branches"][key]
        if cell in record["configs"] or "impossible" in record:
            continue
        pages = pages_cache.setdefault((sk.q, sk.pf, sk.rs), p2.pages_of(sk, args.pages))
        r = judge(sk, pages, lang, args.moves)
        record["configs"][cell] = r
        done_here += 1
        print(f"   {key} {cell:<40} {r['bits']:.2f} bits (nulls {r['nulls']}){' STANDS OUT' if r['stands_out'] else ''}  {r['sample']}", flush=True)
        p2.write_status(args, len(todo), sum(len(x.get("configs", {})) for x in state["branches"].values()), run_started, done_here, FAMILY)
        p1.save(args, state, False, started_at)
        if lamac.stop_requested():
            p1.save(args, state, False, started_at, force=True)
            sys.exit(lamac.STOPPED)
    p1.save(args, state, True, started_at, force=True)


def write_jobs() -> None:
    rows = []
    for lang in LANGS:
        for row in p1.job_lines():
            rows.append(row.replace(p1.FAMILY, FAMILY).replace(" --ring", f" --lang {lang} --ring").replace(f"--job {FAMILY}_", f"--job {FAMILY}_{lang}_") + " --after 1")
    check = f"{FAMILY}: --job {FAMILY}_check --lang latin --ring 2 --cut 23 --family copy --out 4 --emit whole --group 2-4 --form B --check"
    JOBS.write_text(
        "# kostra_anneal.py (floor 5, prepared): the controls of one shard first, then shards x language (each reads what floor 2 left standing; queue after floor 2)\n"
        + "\n".join([check, *rows])
        + "\n"
    )
    print(f"{1 + len(rows)} job rows into {JOBS}")


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        sys.exit(1)
