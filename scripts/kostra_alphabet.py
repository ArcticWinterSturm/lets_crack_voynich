"""
Floor 3 of the stateful breaker with the skeleton of the wheel (kostra.py): the alphabet on the row. The key is not
searched: the Latin letters stand on the row of seventeen of ring 2 in alphabetical order (remotefox_teorie.md,
"Latin on the row": `a b c d e f g i l m n o p r s t v`, place k = the k-th letter), so a configuration that floors
1 and 2 left standing either decodes the manuscript into a language or it does not. Exhaustive: every alphabet
variant, both orientations, every offset of the page settings.

Alphabets BASE (17 letters) and every variant with one of its letters replaced by a rare letter (h k q x y z),
          sorted again: 1 + 17 x 6 = 103; i/j and u/v merged (j -> i, u -> v). Orientation: place k = k-th letter
          (fwd) or (17 - k)-th (rev). The four copies of the row are one: an item of ring 2 is its place mod 17.
Settings  kostra.Unwinder.unwind_aligned: the page settings without a key, right up to one offset common to all
          pages; the offset decides which item stands under which letter, so every reading is tried at every
          offset (aligned_at): 103 x 2 x 68 = 14008 readings. (A rotation of the row is not a stand-in for the
          offset: the items of ring 2 are not evenly spaced, the control failed with it.)
Language  the plain text folded onto the alphabet: a letter of the alphabet stays; else the theory's merges (k q
          -> c, z -> s, u w -> v, j y -> i) when the target is in the alphabet; else dropped. A swapped-out letter
          of BASE is dropped. Letter bigrams of the folded training text (add one half).
Score     bits per letter of the best path (Viterbi) through the unwound lines under the reading: consecutive
          written letters of a line run on, an unparsed word breaks the run, a letter may be the letter of any of
          its candidate items (reach nearest gives 2-9 of them), a silent letter any letter. The Viterbi runs on
          the TOP readings of a cheap prescore (every start and pair of candidate sets at its cheapest letters).
Held-out  the reading is chosen on the even pages (index in the form, every page aligned together; the alignment
          uses no language), and that one reading is scored on the odd pages, and on the odd pages of every hand
          of the form apart (hands with at least HAND_LETTERS letters): the same program and key must read across
          hands; A and B are separate jobs with their own settings.
Nulls     every null gets the same 14008 attempts (prescore, TOP by Viterbi), chosen on its own even pages, scored
          on its own odd pages: the unwinding on NULL_WHEELS shuffled wheels (lamac_sito.shuffled_wheel) with the
          same readings, and the real unwinding with as many random orders of the alphabets' letters on the row. Stands out
          = even, odd and every hand's odd below every null's by MARGIN. Not standing out rules nothing out unless
          the branch's control passed.
Control   per branch (turn x empty x seam; pf, rs asis, q strip): the language's held-out text in BASE, enciphered
          with the row key (letter at place k, copy drawn per letter) into CONTROL_PAGES pages of the form, judged
          the same way: it must stand out and the Viterbi path of the chosen reading must read RIGHT of the written
          letters of the odd pages as their true letter (from the truth of the encipherment).
Input     what floor 2 left standing (stands out, or weak), from the floor 2 checkpoint of the same shard, pulled
          from the store (--after 1: floor 1's); ring 2 devices only (the row is ring 2). --all: every configuration.
Merges    kostra's alphabet, pf and rs on both sides, q on the manuscript; j -> i, u -> v on the plain side.

Queue     `kostra_p3: --job NAME --lang L --ring 2 --cut C --family F --out O --emit E [--reach R] [--read D]
          --group G --form X --after N [--turns T] [--empties E]`; rows: --write-jobs (data/kostra_p3_jobs.txt),
          the check row first. --floor2 kostra_p2e1 --floor2-parts N reads the floor 2 checkpoints of the e1 rows
          (kostra_p2e1_<shard>_<i>of<N>, N as in data/kostra_p2e1_jobs.txt), joined.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/kostra_alphabet.py --check --turns vword --empties no --reach nearest > kostra_alphabet_run.txt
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

import numpy as np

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
MARGIN = 0.05
RIGHT = 0.30
HAND_LETTERS = 300
CONTROL_PAGES = 20
TOP = 20
N_OFFSETS = 68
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
    p.add_argument("--after", type=int, choices=(1, 2), default=2, help="read what floor 1 or floor 2 left standing")
    p.add_argument("--floor2-parts", type=int, default=0, help="floor 2 ran the shard in this many parts (--part i/n of kostra_unwind): join <prefix>_<shard>_<i>of<n>")
    p.add_argument("--floor2", default=p2.FAMILY, help="job prefix of the floor 2 checkpoint read with --after 2 (kostra_p2e1 for the e1 rows of floor 2)")
    p.add_argument("--align", choices=kostra.ALIGNS, default="histogram", help="the page settings: histogram (default) or coverage (kostra.align_by_coverage)")
    p.add_argument("--max-steps", type=int, default=0)
    p.add_argument("--pages", type=int, default=0, help="about this many pages of the form, by stride (0 = all)")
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


@lru_cache(maxsize=8)
def training_stream(lang: str) -> str:
    """The training words of the language, without its held-out text (the control's plain text is drawn from that)."""
    model = Language(lang, "medieval")
    words = model._words()
    return "".join(words[: len(words) - len(model.held_out)])


@lru_cache(maxsize=256)
def bigram_arrays(lang: str, alphabet: str) -> tuple[np.ndarray, np.ndarray]:
    """-log2 p(b | a) over the alphabet's index from the folded training text (add one half): start (17,), pair (17, 17)."""
    n = len(alphabet)
    table = {}
    for c in set(training_stream(lang)):
        target = c if c in alphabet else MERGES.get(c)
        table[ord(c)] = chr(alphabet.index(target)) if target and target in alphabet else None
    codes = np.frombuffer(training_stream(lang).translate(table).encode("latin-1"), dtype=np.uint8).astype(np.int64)
    starts = np.bincount(codes, minlength=n).astype(float)
    pairs = np.bincount(codes[:-1] * n + codes[1:], minlength=n * n).reshape(n, n).astype(float)
    start = -np.log2((starts + 0.5) / (starts.sum() + 0.5 * n))
    pair = -np.log2((pairs + 0.5) / (pairs.sum(axis=1, keepdims=True) + 0.5 * n))
    return start, pair


@lru_cache(maxsize=256)
def bigram_bits(lang: str, alphabet: str) -> tuple[dict, str]:
    """The same bits as a dict (a = None at a run start), for the Viterbi sample."""
    start, pair = bigram_arrays(lang, alphabet)
    bits = {(None, b): float(start[j]) for j, b in enumerate(alphabet)}
    bits |= {(a, b): float(pair[i, j]) for i, a in enumerate(alphabet) for j, b in enumerate(alphabet)}
    return bits, alphabet


def fold_word(word: str, alphabet: str) -> str:
    out = []
    for c in word:
        if c in alphabet:
            out.append(c)
        elif c in MERGES and MERGES[c] in alphabet:
            out.append(MERGES[c])
    return "".join(out)


def place_runs(lines: list[list]) -> list[list[tuple[int, ...]]]:
    """Runs of consecutive written letters of a line (an unparsed word or a silent letter breaks a run), every
    letter the places (item mod 17) of its candidate items."""
    runs, run = [], []
    for line in lines:
        for parse in line:
            for cands in parse or (None,):
                if cands is None:
                    if run:
                        runs.append(run)
                    run = []
                    continue
                run.append(tuple(sorted({item % ROW for item in cands})))
        if run:
            runs.append(run)
        run = []
    return runs


def place_counts(lines: list[list]) -> tuple[Counter, Counter, int]:
    """Run starts and consecutive pairs of place sets, and the number of letters."""
    starts, pairs, n = Counter(), Counter(), 0
    for run in place_runs(lines):
        starts[run[0]] += 1
        pairs.update(zip(run, run[1:]))
        n += len(run)
    return starts, pairs, n


def readings() -> int:
    return len(alphabets()) * 2 * N_OFFSETS


def letters_of(reading: tuple) -> list[str]:
    """place k -> its letter; reading = (alphabet, orientation fwd / rev / perm, offset, the perm when scrambled)."""
    alphabet, orientation = reading[:2]
    if orientation == "perm":
        return [alphabet[i] for i in reading[3]]
    return list(alphabet) if orientation == "fwd" else list(alphabet[::-1])


def perm_of(orientation: str) -> np.ndarray:
    return np.arange(ROW) if orientation == "fwd" else ROW - 1 - np.arange(ROW)


def prescore(counts: tuple, first: np.ndarray, matrix: np.ndarray) -> np.ndarray:
    """A cheap bound on the bits per letter of every reading (first: (R, 17) start bits per place, matrix: (R, 17,
    17) pair bits per place pair): every start and every pair of place sets at its cheapest letters (not one path).
    Picks the TOP readings for the Viterbi."""
    starts, by_first, n = counts
    if not n:
        return np.full(len(first), math.inf)
    cost = np.zeros(len(first))
    for a, c in starts.items():
        cost += c * first[:, list(a)].min(axis=1)
    for a, (masks, weights) in by_first.items():
        rows = matrix[:, list(a), :].min(axis=1)
        cost += np.where(masks[None, :, :], rows[:, None, :], np.inf).min(axis=2) @ weights
    return cost / n


def side_counts(lines: list[list]) -> tuple:
    """place_counts with the pairs grouped by their first set: first -> (masks of the second sets, counts)."""
    starts, pairs, n = place_counts(lines)
    grouped: dict = {}
    for (a, b), c in pairs.items():
        grouped.setdefault(a, []).append((b, c))
    by_first = {}
    for a, items in grouped.items():
        masks = np.zeros((len(items), ROW), dtype=bool)
        for i, (b, _) in enumerate(items):
            masks[i, list(b)] = True
        by_first[a] = (masks, np.array([c for _, c in items], dtype=float))
    return starts, by_first, n


def best_reading(unwinder: kostra.Unwinder, train: list[int], lang: str, scramble: random.Random | None = None) -> tuple[float, tuple]:
    """The reading with the fewest Viterbi bits on the train pages among the TOP of the prescore over every
    offset x alphabet x orientation, or (scramble) over as many random orders of the alphabets' letters (drawn
    anew for every offset)."""
    ranked = []
    for offset in range(N_OFFSETS):
        labels, firsts, matrices = [], [], []
        for alphabet in alphabets():
            start, pair = bigram_arrays(lang, alphabet)
            for o in ("fwd", "rev"):
                perm = perm_of(o) if scramble is None else np.array(scramble.sample(range(ROW), ROW))
                labels.append((alphabet, o, offset) if scramble is None else (alphabet, "perm", offset, tuple(int(x) for x in perm)))
                firsts.append(start[perm])
                matrices.append(pair[perm[:, None], perm[None, :]])
        counts = side_counts(unwinder.aligned_at(offset, train).lines)
        ranked.extend(zip(prescore(counts, np.array(firsts), np.array(matrices)).tolist(), labels))
    ranked.sort(key=lambda x: x[0])
    best = (math.inf, None)
    for _, reading in ranked[:TOP]:
        bits = decode_bits(unwinder.aligned_at(reading[2], train).lines, letters_of(reading), bigram_bits(lang, reading[0])[0])[0]
        if bits < best[0]:
            best = (bits, reading)
    return best


def split(hands: list[str]) -> dict[str, list[int]]:
    """Page indices: train = even, test = odd, test_<hand> = the odd pages of that hand."""
    out = {"train": [i for i in range(len(hands)) if i % 2 == 0], "test": [i for i in range(len(hands)) if i % 2]}
    for hand in sorted(set(hands)):
        out[f"test_{hand}"] = [i for i in out["test"] if hands[i] == hand]
    return out


def judged_side(unwinder: kostra.Unwinder, parts: dict[str, list[int]], lang: str, scramble: random.Random | None = None) -> dict:
    """One side (real, a null wheel, or the scrambled rows): the best reading on train, its bits on every part."""
    bits, reading = best_reading(unwinder, parts["train"], lang, scramble)
    out = {"reading": [x if not isinstance(x, tuple) else list(x) for x in reading]}
    table = bigram_bits(lang, reading[0])[0]
    for name, idx in parts.items():
        lines = unwinder.aligned_at(reading[2], idx).lines
        value, n, _ = (bits, place_counts(lines)[2], None) if name == "train" else decode_bits(lines, letters_of(reading), table)
        out[name] = round(value, 4) if n >= (1 if name in ("train", "test") else HAND_LETTERS) else None
    return out


def verdict(real: dict, nulls: list[dict]) -> bool:
    """Stands out: on every part with a value (train, test, each hand's test) below every null by MARGIN; a null
    that has no value on a part (too few letters of a hand parsed) is not compared there."""
    for name, value in real.items():
        if name == "reading" or value is None:
            continue
        if not all(n.get(name) is None or value < n[name] - MARGIN for n in nulls):
            return False
    return True


def aligned(device: kostra.Device, sk: kostra.Skeleton, pages: list[kostra.Page], align: str = "histogram") -> kostra.Unwinder:
    unwinder = kostra.Unwinder(device, sk, align=align)
    unwinder.unwind_aligned(pages)
    return unwinder


def judge(sk: kostra.Skeleton, pages: list[kostra.Page], lang: str, align: str = "histogram") -> dict:
    return judged(sk, pages, lang, align)[0]


def judged(sk: kostra.Skeleton, pages: list[kostra.Page], lang: str, align: str = "histogram") -> tuple[dict, kostra.Unwinder]:
    """The real unwinding and its nulls (same attempts each), chosen on the even pages, scored on the odd ones."""
    rng = random.Random(p1.hash_seed(sk.name + lang))
    parts = split([p.hand for p in pages])
    real_unwinder = aligned(kostra.Device(sk), sk, pages, align)
    real = judged_side(real_unwinder, parts, lang)
    nulls = [judged_side(aligned(kostra.shuffled_device(sk, seed), sk, pages, align), parts, lang) for seed in range(1, NULL_WHEELS + 1)]
    nulls.append(judged_side(real_unwinder, parts, lang, rng))
    reading = tuple(x if not isinstance(x, list) else tuple(x) for x in real["reading"])
    sample = decode_bits(real_unwinder.aligned_at(reading[2], parts["test"][:2]).lines, letters_of(reading), bigram_bits(lang, reading[0])[0])[2]
    return {"real": real, "nulls": nulls, "stands_out": verdict(real, nulls), "sample": " ".join(sample)[:80]}, real_unwinder


def decode_bits(lines: list[list], letters_on_places: list[str], bits: dict) -> tuple[float, int, list[str]]:
    """Viterbi reading of the unwound lines (for the sample); letters_on_places[place] = the letter at that place of the row."""
    total, count, texts = 0.0, 0, []
    alphabet = sorted(set(letters_on_places))
    for line in lines:
        runs, run = [], []
        for parse in line:
            if parse is None:
                if run:
                    runs.append(run)
                run = []
                continue
            for cands in parse:
                run.append(alphabet if cands is None else sorted({letters_on_places[item % ROW] for item in cands}))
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


def control(branch: kostra.Skeleton, lang: str, align: str = "histogram") -> dict:
    """The row key on the language's text in BASE (see the module): it must stand out and read the letters right."""
    rng = random.Random(p1.hash_seed(branch.name + "alphabet" + lang))
    device = kostra.Device(branch)
    steps = list(kostra.steps(device))
    k0 = rng.choice(steps[1:]) if len(steps) > 1 else 0
    plant = replace(branch, step=k0, pf="asis", rs="asis", q="strip")
    source = kostra.manuscript(branch.form, "strip", "asis", "asis")[:CONTROL_PAGES]
    layout = kostra.shape(source)
    words = sum(sum(sum(p) for p in page) for page in layout)
    model = Language(lang, "medieval")
    stream = fold_word("".join(model.held_out), BASE)
    need = words * kostra.GROUPS[branch.group][1] + 10
    start = rng.randrange(max(1, len(stream) - need))
    letters = stream[start : start + need]
    copies = [c for c in range(4) if all(any(device.tables[s][ROW * c + i] is not None for s in range(device.n_settings)) for i in range(ROW))] or [0]
    key = {letter: ROW * rng.choice(copies) + BASE.index(letter) for letter in BASE}
    settings = [rng.randrange(device.n_settings) for _ in layout]
    pages, truth = kostra.encipher(device, plant, key, letters, layout, settings, rng)
    for page, s in zip(pages, source):
        page.hand = s.hand
    r, unwinder = judged(plant, pages, lang, align)
    parts = split([p.hand for p in pages])
    reading = tuple(x if not isinstance(x, list) else tuple(x) for x in r["real"]["reading"])
    right = letters_right(unwinder, [truth[i] for i in parts["test"]], parts["test"], reading[2], letters_of(reading), bigram_bits(lang, reading[0])[0])
    return r | {"k0": k0, "right": round(right, 3), "passed": r["stands_out"] and right >= RIGHT}


def letters_right(unwinder: kostra.Unwinder, truth: list, indices: list[int], offset: int, on_places: list[str], bits: dict) -> float:
    """Share of the written letters of the pages that the Viterbi path of the reading reads as their true letter
    (an unparsed word, or a parse with another number of written letters, counts as wrong). Silent letters (empty
    yes) are neither in the count nor in the run: the parse cannot see them."""
    device = unwinder.device
    step_in_word = unwinder.sk.step if unwinder.sk.turn == "char" else 0
    right = total = 0
    for page_truth, p in zip(truth, indices):
        for line_truth, line in zip(page_truth, unwinder.aligned_at(offset, [p]).lines):
            run, true = [], []
            for (setting, items), parse in zip(line_truth, line):
                written = [item for j, item in enumerate(items) if device.tables[(setting + j * step_in_word) % device.n_settings][item] is not None]
                total += len(written)
                seen = [cands for cands in parse or () if cands is not None]
                if parse is None or len(seen) != len(written):
                    if run:
                        right += sum(a == b for a, b in zip(viterbi(run, bits)[1], true))
                    run, true = [], []
                    continue
                for item, cands in zip(written, seen):
                    run.append(sorted({on_places[c % ROW] for c in cands}))
                    true.append(BASE[item % ROW])
            if run:
                right += sum(a == b for a, b in zip(viterbi(run, bits)[1], true))
    return right / max(1, total)


def floor2_standing(base: kostra.Skeleton, prefix: str = p2.FAMILY, parts: int = 0) -> dict[str, set[str]]:
    """branch key -> the cells 'k|pf_rs_seam_q' floor 2 did not rule out (checkpoint of the job
    <prefix>_<device>_g<group>_<form>, or of every part <...>_<i>of<parts> joined)."""
    shard = f"{prefix}_{base.device_name}_g{base.group}_{base.form}"
    names = [f"{shard}_{i}of{parts}" for i in range(1, parts + 1)] if parts else [shard]
    out: dict[str, set[str]] = {}
    for name in names:
        path = Path("checkpoints") / f"{name}.json"
        lamac.pull_checkpoint(path)
        if not path.exists():
            lamac.not_yet(f"floor 2 has no checkpoint {path}: queue floor 3 after floor 2")
        data = json.loads(path.read_text())
        if not data.get("finished"):
            raise ValueError(f"floor 2 checkpoint {path} is not finished")
        for key, cells in standing_cells(data).items():
            out.setdefault(key, set()).update(cells)
    return out


def standing_cells(data: dict) -> dict[str, set[str]]:
    out: dict[str, set[str]] = {}
    for key, record in data["branches"].items():
        for cell, r in record.get("configs", {}).items():
            seam = cell.split("|")[1].split("_")[2]
            if r["stands_out"] or not record["controls"][seam]["passed"]:
                out.setdefault(key, set()).add(cell)
    return out


def standing_after(base: kostra.Skeleton, floor: int, floor2: str = p2.FAMILY, floor2_parts: int = 0) -> dict[str, set[str]]:
    """What the given floor (1 or 2) left standing, as branch key -> cells 'k|pf_rs_seam_q'."""
    if floor == 2:
        return floor2_standing(base, floor2, floor2_parts)
    out: dict[str, set[str]] = {}
    for (key, k), names in p2.floor1_standing(base).items():
        out.setdefault(key, set()).update(f"{k}|{name}" for name in names)
    return out


def todo_of(args: argparse.Namespace, base: kostra.Skeleton, branches: list[kostra.Skeleton], standing: dict | None) -> list[tuple[str, kostra.Skeleton, str]]:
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
    return todo


def show(part: dict) -> str:
    return "/".join("-" if part.get(n) is None else f"{part[n]:.2f}" for n in part if n != "reading")


def run(args: argparse.Namespace) -> None:
    if args.ring != 2:
        raise ValueError("floor 3 reads the row: input ring 2 only")
    started_at = time.strftime("%Y-%m-%dT%H:%M:%S")
    state = p1.load(args, started_at)
    base = kostra.from_args(args)
    standing = None if args.all or args.check else standing_after(base, args.after, args.floor2, args.floor2_parts)
    print(f"== floor 3, alphabet on the row: device {base.device_name}, group {base.group}, form {base.form}, language {args.lang}; {readings()} readings (alphabet x orientation x page offset), the TOP {TOP} of the prescore by Viterbi, chosen on the even pages", flush=True)
    branches = [replace(base, turn=t, empty=e == "yes") for t in args.turns for e in args.empties if p1.n_steps(replace(base, turn=t, empty=e == "yes"), 0)]
    todo = todo_of(args, base, branches, standing)
    seams = {(b.turn, b.empty, s, m, pr) for b in branches for s, m, pr in kostra.seam_variants()} if args.check else {(sk.turn, sk.empty, sk.seam, sk.seam_mode, sk.seam_prob) for _, sk, _ in todo}
    run_started, done_here = time.time(), 0
    for n, (turn, empty, seam, mode, prob) in enumerate(sorted(seams), start=1):
        branch = replace(base, turn=turn, empty=empty, seam=seam, seam_mode=mode, seam_prob=prob)
        record = state["branches"].setdefault(f"{turn}_e{int(empty)}", {"controls": {}, "configs": {}})
        if branch.seam_name not in record["controls"]:
            p1.status(args, FAMILY, 0, len(todo), f"configurations (control {n}/{len(seams)} {turn}_e{int(empty)} {branch.seam_name})", run_started, 0)
            try:
                record["controls"][branch.seam_name] = control(branch, args.lang, args.align)
            except ValueError as e:
                record["impossible"] = str(e)
                print(f"   control {turn}_e{int(empty)} {branch.seam_name}: impossible ({e})", flush=True)
                continue
            p1.save(args, state, False, started_at)
        c = record["controls"][branch.seam_name]
        print(
            f"   control {turn}_e{int(empty)} {branch.seam_name:<16} k0 {c['k0']}: bits even/odd/hands {show(c['real'])} (nulls {' | '.join(show(x) for x in c['nulls'])}), reading {c['real']['reading'][:2]}, letters right {c['right']:.0%}: {'passed' if c['passed'] else 'FAILED'}",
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
        r = judge(sk, pages, args.lang, args.align)
        record["configs"][cell] = r
        done_here += 1
        controlled = record["controls"][sk.seam_name]["passed"]
        verdict_text = "STANDS OUT" if r["stands_out"] else ("ruled out" if controlled else "weak")
        print(f"   {key} {cell:<40} {show(r['real'])} (nulls {' | '.join(show(x) for x in r['nulls'])}) {r['real']['reading'][:2]}: {verdict_text}  {r['sample'][:40]}", flush=True)
        p2.write_status(args, len(todo), sum(len(x.get("configs", {})) for x in state["branches"].values()), run_started, done_here, FAMILY)
        p1.save(args, state, False, started_at)
        if lamac.stop_requested():
            p1.save(args, state, False, started_at, force=True)
            sys.exit(lamac.STOPPED)
    p1.save(args, state, True, started_at, force=True)
    total = sum(r["stands_out"] for x in state["branches"].values() for r in x.get("configs", {}).values())
    print(f"\n== summary: configurations {sum(len(x.get('configs', {})) for x in state['branches'].values())}, standing out (even, odd and hands) {total}", flush=True)


def write_jobs() -> None:
    """
    Ring-2 devices of reach nearest after floor 2 (its queued rows: turn vword, empty no), then reach next and
    read over4 after floor 1; group-major, every language per shard.
    """
    nearest, rest = [], []
    for row in p1.job_lines():
        if " --ring 2 " not in row or " --reach " not in row and " --read " not in row:
            continue
        for lang in LANGS:
            line = row.replace(p1.FAMILY, FAMILY).replace(" --ring", f" --lang {lang} --ring").replace(f"--job {FAMILY}_", f"--job {FAMILY}_{lang}_")
            if " --reach nearest" in row and " --read " not in row:
                nearest.append(line + " --after 2 --turns vword --empties no")
            else:
                rest.append(line + " --after 1 --turns vword --empties no")
    check = f"{FAMILY}: --job {FAMILY}_check_nearest --lang latin --ring 2 --cut 23 --family copy --out 4 --emit whole --reach nearest --group 2-4 --form B --turns vword --empties no --check"
    JOBS.write_text(
        "# kostra_alphabet.py (floor 3): the controls of one shard, then reach nearest after floor 2, then reach next / read over4 after floor 1 (turn vword, empty no)\n"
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
