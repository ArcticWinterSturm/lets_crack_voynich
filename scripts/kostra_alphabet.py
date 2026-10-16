"""
Floor 3 of the stateful breaker with the skeleton of the wheel (kostra.py): the alphabet on the row. The key is not
searched: the Latin letters stand on the row of seventeen of ring 2 in alphabetical order (remotefox_teorie.md,
"Latin on the row": `a b c d e f g i l m n o p r s t v`, place k = the k-th letter), so a configuration that floors
1 and 2 left standing either decodes the manuscript into a language or it does not. Exhaustive: every alphabet
variant, both orientations.

Alphabets BASE (17 letters) and every variant with one of its letters replaced by a rare letter (h k q x y z),
          sorted again: 1 + 17 x 6 = 103; i/j and u/v merged (j -> i, u -> v). Orientation: place k = k-th letter
          (fwd) or (17 - k)-th (rev). The four copies of the row are one: an item of ring 2 is its place mod 17.
Language  the plain text folded onto the alphabet: a letter of the alphabet stays; else the theory's merges (k q
          -> c, z -> s, u w -> v, j y -> i) when the target is in the alphabet; else dropped. A swapped-out letter
          of BASE is dropped. Letter bigrams of the folded training text (add one half), bits per letter.
Decode    kostra.Unwinder on the manuscript (about MANUSCRIPT_PAGES pages by stride): the letters of every parsed
          word run on into the next parsed word of the line (an unparsed word breaks the run); a letter = the
          letters of its candidate items, a silent letter = any letter; Viterbi under the bigram: bits per letter.
Nulls     the same alphabet decoding the unwinding on NULL_WHEELS shuffled wheels, and the real unwinding decoded
          with SCRAMBLES random orders of the same 17 letters on the row. Stands out = bits below every null by
          MARGIN. Not standing out rules nothing out unless the branch's control passed.
Control   per branch (turn x empty x seam; pf, rs asis, q strip): the language's held-out text in BASE, enciphered
          with the row key (letter at place k, copy drawn per letter) into CONTROL_PAGES pages of the form, decoded
          the same way: it must stand out by MARGIN and read RIGHT of its letters right (a margin alone passes
          by chance: silent letters let the reading take any letter).
Input     what floor 2 left standing (stands out, or weak), from the floor 2 checkpoint of the same shard, pulled
          from the store; ring 2 devices only (the row is ring 2). --all: every configuration.
Merges    kostra's alphabet, pf and rs on both sides, q on the manuscript; j -> i, u -> v on the plain side.

Queue     `kostra_p3: --job NAME --ring 2 --cut C --family F --out O --emit E --group G --form X --lang L`;
          rows: --write-jobs (data/kostra_p3_jobs.txt), the check row first.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/kostra_alphabet.py --check --turns vword > kostra_alphabet_run.txt
PYTHONPATH=../scripts uv run --project .. python ../scripts/kostra_alphabet.py --write-jobs
"""

from __future__ import annotations

import sys
import json
import math
import time
import random
import argparse
from pathlib import Path
from functools import lru_cache
from collections import Counter
from dataclasses import replace

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lamac  # noqa: E402
import kostra  # noqa: E402
import kostra_unwind as p2  # noqa: E402
import kostra_fingerprints as p1  # noqa: E402
from language_model import Language  # noqa: E402

FAMILY = "kostra_p3"
BASE = "abcdefgilmnoprstv"
RARE = "hkqxyz"
MERGES = {"k": "c", "q": "c", "z": "s", "u": "v", "w": "v", "j": "i", "y": "i"}
ROW = 17
NULL_WHEELS = 2
SCRAMBLES = 5
MARGIN = 0.05
RIGHT = 0.30
CONTROL_PAGES = 12
LANGS = ("latin", "ofr", "italianmed", "frm")
DATA = Path(__file__).resolve().parent.parent / "data"
JOBS = DATA / "kostra_p3_jobs.txt"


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
    p.add_argument("--job", default="kostra_p3_local")
    p.add_argument("--turns", nargs="+", default=list(kostra.TURNS), choices=kostra.TURNS)
    p.add_argument("--empties", nargs="+", default=["no", "yes"], choices=("no", "yes"))
    p.add_argument("--check", action="store_true")
    p.add_argument("--all", action="store_true")
    p.add_argument("--after", type=int, choices=(1, 2), default=2, help="read what floor 1 or floor 2 left standing (floor 2 failed its control: 1)")
    p.add_argument("--max-steps", type=int, default=0)
    p.add_argument("--pages", type=int, default=p2.MANUSCRIPT_PAGES)
    p.add_argument("--write-jobs", action="store_true")
    p.add_argument("--checkpoint", type=Path, default=None)
    p.add_argument("--status-dir", type=Path, default=Path("lamac_status"))
    return p.parse_args()


def alphabets() -> list[str]:
    out = [BASE]
    for rare in RARE:
        for out_letter in BASE:
            variant = "".join(sorted(BASE.replace(out_letter, rare)))
            if variant not in out:
                out.append(variant)
    return out


def orders(alphabet: str) -> dict[str, str]:
    return {"fwd": alphabet, "rev": alphabet[::-1]}


@lru_cache(maxsize=256)
def bigram_bits(lang: str, alphabet: str) -> tuple[dict, str]:
    """-log2 p(b | a) over the alphabet (a = None at a run start), from the folded training text."""
    model = Language(lang, "medieval")
    stream = "".join(fold_word(w, alphabet) for w in model._words())
    pairs = Counter(zip(stream, stream[1:]))
    starts = Counter(stream)
    n = len(alphabet)
    bits = {}
    for a in [None, *alphabet]:
        row = starts if a is None else Counter({b: pairs[a, b] for b in alphabet})
        total = sum(row[b] for b in alphabet) + 0.5 * n
        for b in alphabet:
            bits[a, b] = -math.log2((row[b] + 0.5) / total)
    return bits, alphabet


def fold_word(word: str, alphabet: str) -> str:
    out = []
    for c in word:
        if c in alphabet:
            out.append(c)
        elif c in MERGES and MERGES[c] in alphabet:
            out.append(MERGES[c])
    return "".join(out)


def decode_bits(lines: list[list], letters_of: list[str], bits: dict) -> tuple[float, int, list[str]]:
    """Bits per letter of the best reading of the unwound lines; letters_of[place] = the letter at that place of the row."""
    total, count, texts = 0.0, 0, []
    alphabet = sorted(set(letters_of))
    for line in lines:
        runs, run = [], []
        for parse in line:
            if parse is None:
                if run:
                    runs.append(run)
                run = []
                continue
            for cands in parse:
                run.append(alphabet if cands is None else sorted({letters_of[item % ROW] for item in cands}))
        if run:
            runs.append(run)
        for run in runs:
            cost, text = viterbi(run, bits)
            total += cost
            count += len(run)
            texts.append(text)
    return total / max(1, count), count, texts


def viterbi(run: list[list[str]], bits: dict) -> tuple[float, str]:
    best = {c: (bits[None, c], c) for c in run[0]}
    for cands in run[1:]:
        nxt = {}
        for c in cands:
            prev = min(best.items(), key=lambda kv: kv[1][0] + bits[kv[0], c])
            nxt[c] = (prev[1][0] + bits[prev[0], c], prev[1][1] + c)
        best = nxt
    return min(best.values())


def letters_on_row(alphabet: str, orientation: str) -> list[str]:
    return list(orders(alphabet)[orientation])


def judge(sk: kostra.Skeleton, pages: list[kostra.Page], lang: str) -> dict:
    """Every alphabet and orientation against the null wheels and the scrambled rows; the best per alphabet kept when it stands out."""
    rng = random.Random(p1.hash_seed(sk.name + lang))
    real = kostra.Unwinder(kostra.Device(sk), sk).unwind(pages).lines
    nulls = [kostra.Unwinder(kostra.shuffled_device(sk, seed), sk).unwind(pages).lines for seed in range(1, NULL_WHEELS + 1)]
    out = {"standing": [], "best": None}
    for alphabet in alphabets():
        bits, _ = bigram_bits(lang, alphabet)
        scrambles = []
        for _ in range(SCRAMBLES):
            row = list(alphabet)
            rng.shuffle(row)
            scrambles.append(row)
        floor_scrambled = min(decode_bits(real, row, bits)[0] for row in scrambles)
        for orientation in ("fwd", "rev"):
            row = letters_on_row(alphabet, orientation)
            value, n, texts = decode_bits(real, row, bits)
            floor = min([floor_scrambled] + [decode_bits(null, row, bits)[0] for null in nulls])
            cell = {"alphabet": alphabet, "orientation": orientation, "bits": round(value, 3), "null": round(floor, 3), "letters": n}
            if out["best"] is None or value - floor < out["best"]["bits"] - out["best"]["null"]:
                out["best"] = cell | {"sample": " ".join(texts[:3])[:80]}
            if value < floor - MARGIN:
                out["standing"].append(cell)
    return out


def control(branch: kostra.Skeleton, lang: str) -> dict:
    """The row key on the language's text in BASE (see the module): it must stand out; letters right printed."""
    rng = random.Random(p1.hash_seed(branch.name + "alphabet" + lang))
    device = kostra.Device(branch)
    steps = list(kostra.steps(device))
    k0 = rng.choice(steps[1:]) if len(steps) > 1 else 0
    plant = replace(branch, step=k0, pf="asis", rs="asis", q="strip")
    layout = kostra.shape(kostra.manuscript(branch.form, "strip", "asis", "asis")[:CONTROL_PAGES])
    words = sum(sum(sum(p) for p in page) for page in layout)
    model = Language(lang, "medieval")
    stream = fold_word("".join(model.held_out), BASE)
    start = rng.randrange(max(1, len(stream) - words * 5))
    letters = stream[start : start + words * kostra.GROUPS[branch.group][1] + 10]
    copies = [c for c in range(4) if all(any(device.tables[s][17 * c + i] is not None for s in range(device.n_settings)) for i in range(ROW))] or [0]
    key = {letter: ROW * rng.choice(copies) + BASE.index(letter) for letter in BASE}
    settings = [rng.randrange(device.n_settings) for _ in layout]
    pages, truth = kostra.encipher(device, plant, key, letters, layout, settings, rng)
    bits, _ = bigram_bits(lang, BASE)
    unwinder = kostra.Unwinder(device, plant)
    real = unwinder.unwind(pages).lines
    value, n, texts = decode_bits(real, letters_on_row(BASE, "fwd"), bits)
    nulls = [kostra.Unwinder(kostra.shuffled_device(plant, seed), plant).unwind(pages).lines for seed in range(1, NULL_WHEELS + 1)]
    scrambles = []
    for _ in range(SCRAMBLES):
        row = list(BASE)
        rng.shuffle(row)
        scrambles.append(decode_bits(real, row, bits)[0])
    floor = min(scrambles + [decode_bits(null, letters_on_row(BASE, "fwd"), bits)[0] for null in nulls])
    decoded = "".join(texts)
    right = sum(a == b for a, b in zip(decoded, letters))
    return {
        "k0": k0,
        "bits": round(value, 3),
        "null": round(floor, 3),
        "passed": value < floor - MARGIN and right / max(1, len(decoded)) >= RIGHT,
        "right": round(right / max(1, len(decoded)), 3),
        "plain_bits": round(sum(bits[a, b] for a, b in zip([None, *letters], letters)) / max(1, len(letters)), 3),
    }


def floor2_standing(base: kostra.Skeleton) -> dict[str, set[str]]:
    """branch key -> the cells 'k|pf_rs_seam_q' floor 2 did not rule out."""
    path = Path("checkpoints") / f"kostra_p2_{base.device_name}_g{base.group}_{base.form}.json"
    lamac.pull_checkpoint(path)
    if not path.exists():
        raise ValueError(f"floor 2 has no checkpoint {path}: queue floor 3 after floor 2")
    data = json.loads(path.read_text())
    if not data.get("finished"):
        raise ValueError(f"floor 2 checkpoint {path} is not finished")
    out: dict[str, set[str]] = {}
    for key, record in data["branches"].items():
        for cell, r in record.get("configs", {}).items():
            seam = cell.split("|")[1].split("_")[2]
            if r["stands_out"] or not record["controls"][seam]["passed"]:
                out.setdefault(key, set()).add(cell)
    return out


def standing_after(base: kostra.Skeleton, floor: int) -> dict[str, set[str]]:
    """What the given floor (1 or 2) left standing, as branch key -> cells 'k|pf_rs_seam_q'."""
    if floor == 2:
        return floor2_standing(base)
    out: dict[str, set[str]] = {}
    for (key, k), names in p2.floor1_standing(base).items():
        out.setdefault(key, set()).update(f"{k}|{name}" for name in names)
    return out


def run(args: argparse.Namespace) -> None:
    if args.ring != 2:
        raise ValueError("floor 3 reads the row: input ring 2 only")
    started_at = time.strftime("%Y-%m-%dT%H:%M:%S")
    state = p1.load(args, started_at)
    base = kostra.from_args(args)
    standing = None if args.all or args.check else standing_after(base, args.after)
    print(f"== floor 3, alphabet on the row: device {base.device_name}, group {base.group}, form {base.form}, language {args.lang}; {len(alphabets())} alphabets x 2 orientations", flush=True)
    branches = [replace(base, turn=t, empty=e == "yes") for t in args.turns for e in args.empties if p1.n_steps(replace(base, turn=t, empty=e == "yes"), 0)]
    todo = []
    for branch in branches:
        key = f"{branch.turn}_e{int(branch.empty)}"
        steps = list(kostra.steps(kostra.Device(branch)))[: args.max_steps or None]
        for k in steps:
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
                record["controls"][branch.seam_name] = control(branch, args.lang)
            except ValueError as e:
                record["impossible"] = str(e)
                print(f"   control {turn}_e{int(empty)} {branch.seam_name}: impossible ({e})", flush=True)
                continue
            p1.save(args, state, False, started_at)
        c = record["controls"][branch.seam_name]
        print(
            f"   control {turn}_e{int(empty)} {branch.seam_name:<16} k0 {c['k0']}: {c['bits']:.2f} bits (nulls {c['null']:.2f}, plain {c['plain_bits']:.2f}), letters right {c['right']:.0%}: {'passed' if c['passed'] else 'FAILED'}",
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
        r = judge(sk, pages, args.lang)
        record["configs"][cell] = r
        done_here += 1
        b = r["best"]
        print(f"   {key} {cell:<40} standing {len(r['standing'])}; closest {b['alphabet']} {b['orientation']} {b['bits']:.2f} (nulls {b['null']:.2f}) {b['sample']}", flush=True)
        p2.write_status(args, len(todo), sum(len(x.get("configs", {})) for x in state["branches"].values()), run_started, done_here, FAMILY)
        p1.save(args, state, False, started_at)
        if lamac.stop_requested():
            p1.save(args, state, False, started_at, force=True)
            sys.exit(lamac.STOPPED)
    p1.save(args, state, True, started_at, force=True)
    total = sum(len(r["standing"]) for x in state["branches"].values() for r in x.get("configs", {}).values())
    print(f"\n== summary: configurations {sum(len(x.get('configs', {})) for x in state['branches'].values())}, alphabet readings standing out {total}", flush=True)


def write_jobs() -> None:
    rows = []
    for lang in LANGS:
        for row in p1.job_lines():
            if " --ring 2 " in row:
                rows.append(row.replace(p1.FAMILY, FAMILY).replace(" --ring", f" --lang {lang} --ring").replace(f"--job {FAMILY}_", f"--job {FAMILY}_{lang}_") + " --after 1")
    check = f"{FAMILY}: --job {FAMILY}_check --lang latin --ring 2 --cut 23 --family copy --out 4 --emit whole --group 2-4 --form B --check"
    JOBS.write_text(
        "# kostra_alphabet.py (floor 3): the controls of one shard first, then ring-2 shards x language (each reads what floor 2 left standing; queue after floor 2)\n"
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
