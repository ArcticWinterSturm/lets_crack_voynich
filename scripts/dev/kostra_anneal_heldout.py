"""
WORK IN PROGRESS, NOT QUEUED (17 Oct 2026): floor 5 on the aligned settings with the key annealed on the even
pages and scored on the odd pages and per hand. Its control FAILED (k2c23copy4whole reach nearest, vword): a symbol
is the set of candidate items, which gives hundreds of symbols; with CAP 4 no key is found (even 3.83 vs nulls
3.82 / 3.97), with CAP 60 every side overfits (even 3.28 for all, odd 3.94 vs nulls 3.87 / 3.62). Next: a key over
the items (68 / 59) and the decoding through the candidates. Runs from scripts/dev only with scripts/ on the path
and kostra_alphabet (the live floor 3) imported first.

Floor 5 of the stateful breaker with the skeleton of the wheel (kostra.py): the key annealed under a language
detector, only over what floors 1 and 2 left standing (a prepared family: queue it after floor 2).

Text      kostra.Unwinder.unwind_aligned on the manuscript (every page of the form): the page settings without a
          key, right up to one offset common to all pages, which only renames the items (the key absorbs it). Every
          written letter of a parsed word becomes one symbol, the set of items that may have written it; silent
          letters and unparsed words are left out, a line is a row.
Key       symbol -> letter, a letter for at most CAP symbols (the four copies of the row and the sets of items make
          one letter several symbols), annealed on lamac.Scorer (trigram bits of the language) in native code
          (lamac_native.single_spec, the moves of lamac.Job.anneal with one state); the Python loop where the native
          library is missing. MOVES moves, SEEDS chains, the best kept.
Held-out  the key is annealed on the even pages only (index in the form) and scored, as it is, on the odd pages and
          on the odd pages of every hand of the form apart (kostra_alphabet.split; a symbol the even pages never
          showed is left out of the odd rows, its share printed): the same program and key must read across hands.
Nulls     the same on NULL_WHEELS shuffled wheels: unwound, aligned, annealed on their even pages with the same
          moves and chains, scored on their odd pages (the same attempts). Stands out = even, odd and every hand's
          odd below every null's by MARGIN: a candidate for reading by eye.
Control   per branch (turn x empty x seam; pf, rs asis, q strip): the language's held-out text enciphered by the
          branch at a random k0 with a random key into CONTROL_PAGES pages of the form, judged the same way; it
          must stand out.
Input     floor 2's checkpoint of the same shard (stands out, or weak), pulled from the store (--after 1: floor
          1's); --all: every configuration (local runs).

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
CONTROL_PAGES = 20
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
    p.add_argument("--pages", type=int, default=0, help="about this many pages of the form, by stride (0 = all)")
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


def anneal(lines: list[list], lang: Language, moves: int, seed: int) -> tuple[float, str, dict]:
    """The best bits per letter of SEEDS chains, a sample of its decoding and its key."""
    rows = symbol_rows(lines)
    if not rows:
        return math.inf, "", {}
    best = (math.inf, "", {})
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
            best = (bits, sc.decoded_rows([0])[0][:60], dict(zip(sc.signs, sc.out)))
    return best


def scored(lines: list[list], lang: Language, key: dict) -> tuple[float | None, float]:
    """Bits per letter of the lines under a fixed key (symbols the key lacks left out), and the share left in."""
    rows = symbol_rows(lines)
    total = sum(len(row[0][1]) for row in rows)
    kept = [[(0, [x for x in row[0][1] if x in key])] for row in rows]
    kept = [row for row in kept if row[0][1]]
    n = sum(len(row[0][1]) for row in kept)
    if not n:
        return None, 0.0
    sc = lamac.Scorer(kept, lang, DROP_COST)
    sc.set_keys([key])
    return sc.score(), n / total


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


def side(unwinder: kostra.Unwinder, parts: dict[str, list[int]], lang: Language, moves: int, seed: int) -> dict:
    """One side (real or a null wheel): the key annealed on the even pages, scored on every part."""
    bits, sample, key = anneal(unwinder.aligned_at(0, parts["train"]).lines, lang, moves, seed)
    out = {"train": None if math.isinf(bits) else round(bits, 4), "sample": sample}
    for name, idx in parts.items():
        if name == "train":
            continue
        lines = unwinder.aligned_at(0, idx).lines
        value, kept = scored(lines, lang, key)
        letters = sum(1 for line in lines for parse in line if parse for c in parse if c is not None)
        enough = letters >= (1 if name == "test" else p3.HAND_LETTERS)
        out[name] = round(value, 4) if value is not None and enough else None
        out[f"kept_{name}"] = round(kept, 3)
    return out


def verdict(real: dict, nulls: list[dict]) -> bool:
    """Stands out: on every part with a value (train, test, each hand's test) below every null by MARGIN."""
    for name, value in real.items():
        if name == "sample" or name.startswith("kept_") or value is None:
            continue
        if not all(n.get(name) is not None and value < n[name] - MARGIN for n in nulls):
            return False
    return True


def judge(sk: kostra.Skeleton, pages: list[kostra.Page], lang: Language, moves: int) -> dict:
    seed = p1.hash_seed(sk.name + lang.group)
    parts = p3.split([p.hand for p in pages])
    real = side(p3.aligned(kostra.Device(sk), sk, pages), parts, lang, moves, seed)
    nulls = [side(p3.aligned(kostra.shuffled_device(sk, s), sk, pages), parts, lang, moves, seed + s) for s in range(1, NULL_WHEELS + 1)]
    return {"real": real, "nulls": nulls, "stands_out": verdict(real, nulls)}


def show(part: dict) -> str:
    return "/".join("-" if part[n] is None else f"{part[n]:.2f}" for n in part if n != "sample" and not n.startswith("kept_"))


def control(branch: kostra.Skeleton, lang: Language, moves: int) -> dict:
    rng = random.Random(p1.hash_seed(branch.name + "anneal" + lang.group))
    device = kostra.Device(branch)
    steps = list(kostra.steps(device))
    k0 = rng.choice(steps[1:]) if len(steps) > 1 else 0
    plant = replace(branch, step=k0, pf="asis", rs="asis", q="strip")
    source = kostra.manuscript(branch.form, "strip", "asis", "asis")[:CONTROL_PAGES]
    layout = kostra.shape(source)
    words = sum(sum(sum(p) for p in page) for page in layout)
    letters = kostra.plain_letters(lang, words * kostra.GROUPS[branch.group][1] + 10, rng)
    key = kostra.random_key(device, letters, rng)
    settings = [rng.randrange(device.n_settings) for _ in layout]
    pages, _ = kostra.encipher(device, plant, key, letters, layout, settings, rng)
    for page, s in zip(pages, source):
        page.hand = s.hand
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
            f"   control {turn}_e{int(empty)} {branch.seam_name:<16} k0 {c['k0']}: bits even/odd/hands {show(c['real'])} (nulls {' | '.join(show(x) for x in c['nulls'])}, plain {c['plain']:.2f}), odd kept {c['real'].get('kept_test', 0):.0%}: {'passed' if c['passed'] else 'FAILED'}  {c['real']['sample']}",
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
        print(f"   {key} {cell:<40} {show(r['real'])} (nulls {' | '.join(show(x) for x in r['nulls'])}){' STANDS OUT' if r['stands_out'] else ''}  {r['real']['sample']}", flush=True)
        p2.write_status(args, len(todo), sum(len(x.get("configs", {})) for x in state["branches"].values()), run_started, done_here, FAMILY)
        p1.save(args, state, False, started_at)
        if lamac.stop_requested():
            p1.save(args, state, False, started_at, force=True)
            sys.exit(lamac.STOPPED)
    p1.save(args, state, True, started_at, force=True)


def write_jobs() -> None:
    """
    Reach nearest after floor 2 (its queued rows: turn vword, empty no), then reach next and read over4 after
    floor 1; group-major, every language per shard.
    """
    nearest, rest = [], []
    for row in p1.job_lines():
        if " --reach " not in row and " --read " not in row:
            continue
        for lang in LANGS:
            line = row.replace(p1.FAMILY, FAMILY).replace(" --ring", f" --lang {lang} --ring").replace(f"--job {FAMILY}_", f"--job {FAMILY}_{lang}_")
            if " --reach nearest" in row and " --read " not in row:
                nearest.append(line + " --after 2 --turns vword --empties no")
            else:
                rest.append(line + " --after 1 --turns vword --empties no")
    check = f"{FAMILY}: --job {FAMILY}_check_nearest --lang latin --ring 2 --cut 23 --family copy --out 4 --emit whole --reach nearest --group 2-4 --form B --turns vword --empties no --check"
    JOBS.write_text(
        "# kostra_anneal.py (floor 5): the controls of one shard, then reach nearest after floor 2, then reach next / read over4 after floor 1 (turn vword, empty no)\n"
        + "\n".join([check, *nearest, *rest])
        + "\n"
    )
    print(f"{1 + len(nearest) + len(rest)} job rows into {JOBS} (nearest {len(nearest)}, next / over4 {len(rest)})")


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        sys.exit(1)
