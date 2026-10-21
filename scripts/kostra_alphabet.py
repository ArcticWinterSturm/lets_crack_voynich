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
Input     what floor 2 left standing, from the floor 2 checkpoint of the same shard, pulled from the store (--after
          1: floor 1's); ring 2 devices only (the row is ring 2). --all: every configuration. Floor 2 with measure v2
          (--floor2 kostra_p2v2, kostra_unwind.verdict_v2 / control_v2) leaves standing a configuration that stands
          out (fewer bits per letter than every one of the 19 null wheels) or is weak (the v2 control of its branch
          and seam failed: the plant was not below every null); a configuration below a passed control is ruled out.
          The shard is read whole (checkpoints/<floor2>_<shard>.json) or, with --floor2-parts N (N per shard: the
          number of its part rows in data/kostra_p2v2_parts.txt, written into the floor 3 row), as its N parts
          <floor2>_<shard>_<i>of<N> joined by kostra_p2v2_join (every part finished and measure v2, each part
          exactly its slice of the configurations rebuilt from floor 1 with the turns and empties of this row,
          none duplicated, the controls of a seam equal across parts). A floor 2 checkpoint missing or not finished
          (a split shard with any part unfinished) exits NOT_YET: the runner returns the job later.
Merges    kostra's alphabet, pf and rs on both sides, q on the manuscript; j -> i, u -> v on the plain side.
Silent    --silent none | vowels | top<N> (RemoteFox, 17 Oct 2026): the plain text before the wheel never writes a
          fixed set of letters (Language's silent set: classes of the medieval fold, so vowels = a e i o u, and u is
          also v and w; top<N> = the N most frequent classes of the group). The wheel is as today, no empty items
          (e0); unlike e1, where what is silent depends on the setting. The language (training text, its fold onto
          the alphabet, the bigrams) is learnt on the text without the set; the control's plain text is the
          held-out text without the same set; the nulls are judged by the same bigrams, so real, nulls and control
          go through one treatment. The places of the row: the alphabet still stands on the row in order (place k =
          k-th letter), the silent letters too; the text just never visits their places. Their letters never occur
          in the training text, so their bigram bits are the add-one-half floor (about 15 to 20 bits): the Viterbi
          takes a silent letter only when a candidate set holds nothing else, and a reading that puts a letter
          the text needs on such a place (or a silent letter on a busy place) pays for it. No place is taken off the
          row and no reading is added: 14008 readings as without the set. The job name and the checkpoint carry the
          tag of the set (`_sv`, `_st<N>`; run refuses a checkpoint without it), --write-jobs --silent S writes
          data/kostra_p3<tag>_jobs.txt. --control-silent S (only with --check) plants the control without S but
          judges it with --silent: a planted text without vowels judged with --silent none says whether the set
          adds anything.
          Prediction, written before the check (18 Oct 2026; silent_letters_detector_run.txt: Latin without vowels
          under its own bigrams is 3.2 bits, a wrong key +1.0 above it, under the full-text bigrams a wrong key is
          only +0.2 above, p3 verdict 7-30 %): Latin without vowels, check shard (k2c23copy4wholernearest g2-4 B,
          vword e0), --silent vowels: the control passes on most seam variants (>= 10 of 13), bits lower than with
          the full text and a smaller margin over the nulls; --control-silent vowels --silent none: stands out on
          few and reads letters right below 30 %, so mostly FAILED: the set is needed to find such a text.

Queue     `kostra_p3: --job NAME --lang L --ring 2 --cut C --family F --out O --emit E [--reach R] [--read D]
          --group G --form X --after N [--floor2 P [--floor2-parts N]] [--turns T] [--empties E]`; rows:
          --write-jobs, family kostra_p3v2 (data/kostra_p3v2<tag>_jobs.txt): the check row first, then the
          ring-2 devices of reach nearest after floor 2 v2 (--after 2 --floor2 kostra_p2v2, --floor2-parts N for
          a split shard), turn vword, empty no, every language per shard; devices without state are left out
          (kostra.steps(Device) gives one step: floor 2 v2 has no step to tell from the null there). The rows of
          reach next / read over4 after floor 1 are only counted (they wait for the result of nearest). With a
          silent set every row adds --silent S and its tag ends every job name (kostra_p3v2_latin_<shard>_sv).
          A split floor 2 shard is joined only with measure v2 (the e1 parts of v1, kostra_p2e1, are not read).

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/kostra_alphabet.py --check --turns vword --empties no --reach nearest > kostra_alphabet_run.txt
PYTHONPATH=../scripts uv run --project .. python ../scripts/kostra_alphabet.py --write-jobs
PYTHONPATH=../scripts uv run --project .. python ../scripts/kostra_alphabet.py --write-jobs --silent vowels
PYTHONPATH=../scripts uv run --project .. python ../scripts/kostra_alphabet.py --check --turns vword --empties no --reach nearest --silent vowels > kostra_alphabet_silent_vowels_run.txt
PYTHONPATH=../scripts uv run --project .. python ../scripts/kostra_alphabet.py --check --turns vword --empties no --reach nearest --silent none --control-silent vowels > kostra_alphabet_silent_none_run.txt
"""

from __future__ import annotations

import sys
import json
import math
import time
import shlex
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
import kostra_p2v2_join as p2v2  # noqa: E402
import kostra_fingerprints as p1  # noqa: E402
from language_model import Language  # noqa: E402
from language_model import silent_tag  # noqa: E402

FAMILY = "kostra_p3"
JOBS_FAMILY = "kostra_p3v2"
FLOOR2_V2 = "kostra_p2v2"
FLOOR2_V4 = "kostra_p2v4"
JOBS_V4_FAMILY = "kostra_p3v4"
BASE = "abcdefgilmnoprstv"
RARE = "hkqxyz"
MERGES = {"k": "c", "q": "c", "z": "s", "u": "v", "w": "v", "j": "i", "y": "i"}
ROW = 17
NULL_WHEELS = 2
MARGIN = 0.05
RIGHT = 0.30
HAND_LETTERS = 300
# np.bincount copies its input to int64: counting the stream by chunks keeps that copy small
BIGRAM_CHUNK = 1 << 20
CONTROL_PAGES = 20
TOP = 20
N_OFFSETS = 68
LANGS = ("latin", "ofr", "italianmed", "frm")
DATA = Path(__file__).resolve().parent.parent / "data"
V4_JOBS = DATA / "kostra_p3v4_jobs.txt"


def main() -> None:
    args = parse_args()
    if args.write_jobs:
        write_jobs(args.silent)
        return
    if args.write_v4_jobs:
        write_v4_jobs()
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
    p.add_argument("--floor2-parts", type=int, default=0, help="floor 2 (measure v2) ran this shard in this many parts (--part i/n of kostra_unwind): join <prefix>_<shard>_<i>of<n>")
    p.add_argument("--floor2", default=p2.FAMILY, help="job prefix of the floor 2 checkpoint read with --after 2 (kostra_p2v2 for measure v2)")
    p.add_argument("--align", choices=kostra.ALIGNS, default="histogram", help="the page settings: histogram (default) or coverage (kostra.align_by_coverage)")
    p.add_argument("--max-steps", type=int, default=0)
    p.add_argument("--pages", type=int, default=0, help="about this many pages of the form, by stride (0 = all)")
    p.add_argument("--write-jobs", action="store_true", help="the queue rows into data/kostra_p3<tag>_jobs.txt, for the --silent set")
    p.add_argument("--write-v4-jobs", action="store_true", help=f"the rows after floor 2 measure v4 (kostra_sieve) into {V4_JOBS.name}")
    p.add_argument("--silent", type=silent_option, default="none", help="the letters the plain text never writes: none, vowels or top<N> (see the module)")
    p.add_argument("--control-silent", type=silent_option, default=None, help="with --check: plant the control's text without this set, judge it with --silent (default: the same set)")
    p.add_argument("--checkpoint", type=Path, default=None)
    p.add_argument("--status-dir", type=Path, default=Path("lamac_status"))
    return p.parse_args()


def silent_option(value: str) -> str:
    silent_tag(value)
    return value


def jobs_file(silent: str) -> Path:
    return DATA / f"{JOBS_FAMILY}{silent_tag(silent)}_jobs.txt"


def check_silent_args(args: argparse.Namespace) -> None:
    """A job with a silent set carries its tag (job name = checkpoint stem), and the control is planted with the judged set unless it is only a check."""
    tag = silent_tag(args.silent)
    if tag and args.checkpoint and not args.checkpoint.stem.endswith(tag):
        raise ValueError(f"checkpoint {args.checkpoint} of silent set {args.silent} must end with {tag}")
    if args.control_silent not in (None, args.silent) and not args.check:
        raise ValueError("--control-silent other than --silent only with --check")


def alphabets() -> list[str]:
    out = [BASE]
    for rare in RARE:
        for out_letter in BASE:
            variant = "".join(sorted(BASE.replace(out_letter, rare)))
            if variant not in out:
                out.append(variant)
    return out


@lru_cache(maxsize=8)
def training_stream(lang: str, silent: str = "none") -> str:
    """The training words of the language without its silent set, and without its held-out text (the control's plain text is drawn from that)."""
    return Language.training_text(lang, "medieval", silent)


@lru_cache(maxsize=256)
def bigram_arrays(lang: str, alphabet: str, silent: str = "none") -> tuple[np.ndarray, np.ndarray]:
    """-log2 p(b | a) over the alphabet's index from the folded training text (add one half): start (17,), pair (17, 17)."""
    n = len(alphabet)
    table = {}
    stream = training_stream(lang, silent)
    for c in set(stream):
        target = c if c in alphabet else MERGES.get(c)
        table[ord(c)] = chr(alphabet.index(target)) if target and target in alphabet else None
    codes = np.frombuffer(stream.translate(table).encode("latin-1"), dtype=np.uint8)
    starts = np.zeros(n, dtype=np.int64)
    pairs = np.zeros(n * n, dtype=np.int64)
    for at in range(0, len(codes), BIGRAM_CHUNK):
        piece = codes[at : at + BIGRAM_CHUNK + 1]
        starts += np.bincount(piece[:BIGRAM_CHUNK], minlength=n)
        pairs += np.bincount(piece[:-1].astype(np.uint16) * n + piece[1:], minlength=n * n)
    starts = starts.astype(float)
    pairs = pairs.reshape(n, n).astype(float)
    start = -np.log2((starts + 0.5) / (starts.sum() + 0.5 * n))
    pair = -np.log2((pairs + 0.5) / (pairs.sum(axis=1, keepdims=True) + 0.5 * n))
    return start, pair


@lru_cache(maxsize=256)
def bigram_bits(lang: str, alphabet: str, silent: str = "none") -> tuple[dict, str]:
    """The same bits as a dict (a = None at a run start), for the Viterbi sample."""
    start, pair = bigram_arrays(lang, alphabet, silent)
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


def best_reading(unwinder: kostra.Unwinder, train: list[int], lang: str, scramble: random.Random | None = None, silent: str = "none") -> tuple[float, tuple]:
    """The reading with the fewest Viterbi bits on the train pages among the TOP of the prescore over every
    offset x alphabet x orientation, or (scramble) over as many random orders of the alphabets' letters (drawn
    anew for every offset)."""
    ranked = []
    for offset in range(N_OFFSETS):
        labels, firsts, matrices = [], [], []
        for alphabet in alphabets():
            start, pair = bigram_arrays(lang, alphabet, silent)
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
        bits = decode_bits(unwinder.aligned_at(reading[2], train).lines, letters_of(reading), bigram_bits(lang, reading[0], silent)[0])[0]
        if bits < best[0]:
            best = (bits, reading)
    return best


def split(hands: list[str]) -> dict[str, list[int]]:
    """Page indices: train = even, test = odd, test_<hand> = the odd pages of that hand."""
    out = {"train": [i for i in range(len(hands)) if i % 2 == 0], "test": [i for i in range(len(hands)) if i % 2]}
    for hand in sorted(set(hands)):
        out[f"test_{hand}"] = [i for i in out["test"] if hands[i] == hand]
    return out


def judged_side(unwinder: kostra.Unwinder, parts: dict[str, list[int]], lang: str, scramble: random.Random | None = None, silent: str = "none") -> dict:
    """One side (real, a null wheel, or the scrambled rows): the best reading on train, its bits on every part."""
    bits, reading = best_reading(unwinder, parts["train"], lang, scramble, silent)
    out = {"reading": [x if not isinstance(x, tuple) else list(x) for x in reading]}
    table = bigram_bits(lang, reading[0], silent)[0]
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


def judge(sk: kostra.Skeleton, pages: list[kostra.Page], lang: str, align: str = "histogram", silent: str = "none") -> dict:
    return judged(sk, pages, lang, align, silent)[0]


def judged(sk: kostra.Skeleton, pages: list[kostra.Page], lang: str, align: str = "histogram", silent: str = "none") -> tuple[dict, kostra.Unwinder]:
    """The real unwinding and its nulls (same attempts each), chosen on the even pages, scored on the odd ones."""
    rng = random.Random(p1.hash_seed(sk.name + lang))
    parts = split([p.hand for p in pages])
    real_unwinder = aligned(kostra.Device(sk), sk, pages, align)
    real = judged_side(real_unwinder, parts, lang, silent=silent)
    nulls = [judged_side(aligned(kostra.shuffled_device(sk, seed), sk, pages, align), parts, lang, silent=silent) for seed in range(1, NULL_WHEELS + 1)]
    nulls.append(judged_side(real_unwinder, parts, lang, rng, silent))
    reading = tuple(x if not isinstance(x, list) else tuple(x) for x in real["reading"])
    sample = decode_bits(real_unwinder.aligned_at(reading[2], parts["test"][:2]).lines, letters_of(reading), bigram_bits(lang, reading[0], silent)[0])[2]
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


def control(branch: kostra.Skeleton, lang: str, align: str = "histogram", silent: str = "none", plant_silent: str | None = None) -> dict:
    """
    The row key on the language's text in BASE (see the module): it must stand out and read the letters right.
    The planted text is the held-out text without the plant_silent set (default: the judged silent set).
    """
    rng = random.Random(p1.hash_seed(branch.name + "alphabet" + lang))
    device = kostra.Device(branch)
    steps = list(kostra.steps(device))
    k0 = rng.choice(steps[1:]) if len(steps) > 1 else 0
    plant = replace(branch, step=k0, pf="asis", rs="asis")
    source = kostra.manuscript(branch.form, branch.q, "asis", "asis")[:CONTROL_PAGES]
    layout = kostra.shape(source)
    words = sum(sum(sum(p) for p in page) for page in layout)
    model = Language(lang, "medieval", silent=silent if plant_silent is None else plant_silent)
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
    r, unwinder = judged(plant, pages, lang, align, silent)
    parts = split([p.hand for p in pages])
    reading = tuple(x if not isinstance(x, list) else tuple(x) for x in r["real"]["reading"])
    right = letters_right(unwinder, [truth[i] for i in parts["test"]], parts["test"], reading[2], letters_of(reading), bigram_bits(lang, reading[0], silent)[0])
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


def floor2_standing(base: kostra.Skeleton, prefix: str = p2.FAMILY, parts: int = 0, turns: list[str] | None = None, empties: list[str] | None = None) -> dict[str, set[str]]:
    """
    Branch key -> the cells 'k|pf_rs_seam_q' floor 2 did not rule out: the checkpoint of the job
    <prefix>_<device>_g<group>_<form>, or with parts its parts <...>_<i>of<parts> joined by kostra_p2v2_join
    (measure v2; the slices rebuilt with turns and empties, those of the floor 3 row). Exits NOT_YET while a
    checkpoint is missing or unfinished.
    """
    shard = f"{base.device_name}_g{base.group}_{base.form}"
    if prefix == FLOOR2_V4:
        return floor2_v4_standing(f"{shard}{kostra.READING_TAG}", parts)
    if parts:
        return floor2_parts_standing(base, prefix, shard, parts, turns or ["vword"], empties or ["no"])

    path = Path("checkpoints") / f"{prefix}_{shard}.json"
    pulled_or_not_yet(path, "floor 2")
    data = json.loads(path.read_text())
    if not data.get("finished"):
        lamac.not_yet(f"floor 2 checkpoint {path} is not finished yet")
    return standing_cells(data)


def floor2_parts_standing(base: kostra.Skeleton, prefix: str, shard: str, parts: int, turns: list[str], empties: list[str]) -> dict[str, set[str]]:
    checkpoints = Path("checkpoints")
    for i in range(1, parts + 1):
        pulled_or_not_yet(checkpoints / f"{prefix}_{shard}_{i}of{parts}.json", "floor 2")
    pulled_or_not_yet(checkpoints / f"{p1.FAMILY}_{shard}.json", "floor 1")

    row = argparse.Namespace(turns=turns, empties=empties, p1_only="all", max_steps=0, part=f"1/{parts}")
    expected = p2v2.expected_parts(base, row, checkpoints)
    try:
        joined = p2v2.join_parts(checkpoints, prefix, shard, expected)
    except p2v2.PartNotFinished as e:
        lamac.not_yet(f"floor 2 shard {prefix}_{shard} in {parts} parts: {e}")
    return joined.standing()


def floor2_v4_standing(shard: str, parts: int) -> dict[str, set[str]]:
    """
    What floor 2 measure v4 (kostra_sieve) left standing in the shard: checkpoints/kostra_p2v4_<shard>.json, or its
    parts <...>_<i>of<parts>, joined by kostra_sieve.standing_cells (a part holds raw measures of a seam and a block
    of wheels; the verdict needs them all). NOT_YET while one is missing or unfinished.
    """
    import kostra_sieve

    names = [f"{FLOOR2_V4}_{shard}"] if not parts else [f"{FLOOR2_V4}_{shard}_{i}of{parts}" for i in range(1, parts + 1)]
    datas = []
    for name in names:
        path = Path("checkpoints") / f"{name}.json"
        pulled_or_not_yet(path, "floor 2")
        data = json.loads(path.read_text())
        if not data.get("finished"):
            lamac.not_yet(f"floor 2 checkpoint {path} is not finished yet")
        datas.append(data)
    return kostra_sieve.standing_cells(datas)


def pulled_or_not_yet(path: Path, floor: str) -> None:
    lamac.pull_checkpoint(path)
    if not path.exists():
        lamac.not_yet(f"{floor} has no checkpoint {path}: queue floor 3 after {floor}")


def standing_cells(data: dict) -> dict[str, set[str]]:
    out: dict[str, set[str]] = {}
    for key, record in data["branches"].items():
        for cell, r in record.get("configs", {}).items():
            seam = cell.split("|")[1].split("_")[2]
            if r["stands_out"] or not record["controls"][seam]["passed"]:
                out.setdefault(key, set()).add(cell)
    return out


def standing_after(base: kostra.Skeleton, floor: int, floor2: str = p2.FAMILY, floor2_parts: int = 0, turns: list[str] | None = None, empties: list[str] | None = None) -> dict[str, set[str]]:
    """What the given floor (1 or 2) left standing, as branch key -> cells 'k|pf_rs_seam_q'."""
    if floor == 2:
        return floor2_standing(base, floor2, floor2_parts, turns, empties)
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


def silent_text(args: argparse.Namespace) -> str:
    if args.silent == "none" and args.control_silent in (None, "none"):
        return ""
    plant = args.silent if args.control_silent is None else args.control_silent
    return f" without silent set {args.silent} (control planted without {plant})"


def show(part: dict) -> str:
    return "/".join("-" if part.get(n) is None else f"{part[n]:.2f}" for n in part if n != "reading")


def run(args: argparse.Namespace) -> None:
    if args.ring != 2:
        raise ValueError("floor 3 reads the row: input ring 2 only")
    check_silent_args(args)
    started_at = time.strftime("%Y-%m-%dT%H:%M:%S")
    state = p1.load(args, started_at)
    base = kostra.from_args(args)
    standing = None if args.all or args.check else standing_after(base, args.after, args.floor2, args.floor2_parts, args.turns, args.empties)
    print(
        f"== floor 3, alphabet on the row: device {base.device_name}, group {base.group}, form {base.form}, language {args.lang}{silent_text(args)}; {readings()} readings (alphabet x orientation x page offset), the TOP {TOP} of the prescore by Viterbi, chosen on the even pages",
        flush=True,
    )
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
                record["controls"][branch.seam_name] = control(branch, args.lang, args.align, args.silent, args.control_silent)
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
        r = judge(sk, pages, args.lang, args.align, args.silent)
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


def write_jobs(silent: str = "none") -> None:
    """
    The rows of family kostra_p3v2 into data/kostra_p3v2<tag>_jobs.txt: the check row, then the ring-2 devices of
    reach nearest after floor 2 v2 (N parts of a split shard from data/kostra_p2v2_parts.txt), group-major, every
    language per shard; devices without state left out and counted. The rows of reach next / read over4 after
    floor 1 are counted, not written. A silent set adds --silent and its tag to every job name.
    """
    tag = silent_tag(silent)
    option = "" if not tag else f" --silent {silent}"
    parts_jobs = DATA / f"{FLOOR2_V2}_parts.txt"
    nearest, rest, stateless = [], 0, {"nearest": 0, "next / over4": 0}
    for row in p1.job_lines():
        if " --ring 2 " not in row or " --reach " not in row and " --read " not in row:
            continue
        is_nearest = " --reach nearest" in row and " --read " not in row
        if is_stateless(row_branch(row)):
            stateless["nearest" if is_nearest else "next / over4"] += len(LANGS)
            continue
        if not is_nearest:
            rest += len(LANGS)
            continue

        shard = row.split(" --job ")[1].split()[0].removeprefix(f"{p1.FAMILY}_")
        parts = p2v2.part_count(parts_jobs, FLOOR2_V2, shard)
        floor2 = f" --after 2 --floor2 {FLOOR2_V2}" + (f" --floor2-parts {parts}" if parts else "")
        for lang in LANGS:
            line = row.replace(f"{p1.FAMILY}: --job {p1.FAMILY}_{shard}", f"{FAMILY}: --job {JOBS_FAMILY}_{lang}_{shard}{tag}").replace(" --ring", f" --lang {lang} --ring", 1)
            nearest.append(line + floor2 + " --turns vword --empties no" + option)
    check = f"{FAMILY}: --job {JOBS_FAMILY}_check_nearest{kostra.READING_TAG}{tag} --lang latin --ring 2 --cut 23 --family copy --out 4 --emit whole --reach nearest --group 2-4 --form B --turns vword --empties no --check{option}"
    path = jobs_file(silent)
    set_text = "" if not tag else f", silent set {silent}"
    path.write_text(
        f"# kostra_alphabet.py (floor 3{set_text}): the controls of one shard, then reach nearest after floor 2 measure v2 (turn vword, empty no), devices with state only\n"
        + "\n".join([check, *nearest])
        + "\n"
    )
    print(
        f"{1 + len(nearest)} job rows into {path} (check 1, nearest {len(nearest)}); left out without state: nearest {stateless['nearest']}, next / over4 {stateless['next / over4']}; next / over4 with state not written: {rest}"
    )


def write_v4_jobs() -> None:
    """
    The rows of family kostra_p3v4 into V4_JOBS: the check row, then every ring-2 shard of floor 2 measure v4
    (kostra_sieve's job file: devices with state, in parts) in every language, reading what
    that shard left standing (--after 2 --floor2 kostra_p2v4 --floor2-parts N), the pages aligned by
    kostra.align_pages (--align description). Queue after the p2v4 rows: a missing floor 2 checkpoint exits NOT_YET.
    """
    import kostra_sieve

    shards: dict[str, tuple[str, int]] = {}
    for path in (kostra_sieve.JOBS,):
        for row in path.read_text().splitlines():
            if row.startswith("#") or " --check " in row or " --ring 2 " not in row:
                continue
            job = row.split(" --job ")[1].split()[0]
            parts = int(job.rsplit("of", 1)[1]) if job[-1].isdigit() and "of" in job.rsplit("_", 1)[1] else 0
            shard = job.removeprefix(f"{FLOOR2_V4}_").rsplit("_", 1)[0] if parts else job.removeprefix(f"{FLOOR2_V4}_")
            device = row.split(job, 1)[1].split(" --steps")[0].split(" --part")[0]
            shards[shard] = (device, parts)
    rows = []
    for shard, (device, parts) in shards.items():
        floor2 = f" --after 2 --floor2 {FLOOR2_V4}" + (f" --floor2-parts {parts}" if parts else "")
        rows.extend(f"{FAMILY}: --job {JOBS_V4_FAMILY}_{lang}_{shard} --lang {lang}{device}{floor2} --turns vword --empties no --align description" for lang in LANGS)
    check = f"{FAMILY}: --job {JOBS_V4_FAMILY}_check_nearest{kostra.READING_TAG} --lang latin --ring 2 --cut 23 --family copy --out 4 --emit whole --reach nearest --group 2-4 --form B --turns vword --empties no --check --align description"
    V4_JOBS.write_text(
        "# kostra_alphabet.py (floor 3) after floor 2 measure v4 (kostra_sieve.py): the controls of one shard, then every ring-2 shard of p2v4 x language, pages by kostra.align_pages\n"
        + "\n".join([check, *rows])
        + "\n"
    )
    print(f"{1 + len(rows)} job rows into {V4_JOBS} (check 1, {len(shards)} shards x {len(LANGS)} languages)")


def row_branch(row: str) -> kostra.Skeleton:
    """The vword e0 branch of a floor 1 queue row (the branch floor 3 reads)."""
    p = argparse.ArgumentParser()
    kostra.add_arguments(p)
    p.add_argument("--job")
    options = p.parse_args(shlex.split(row.split(":", 1)[1]))
    return replace(kostra.from_args(options), turn="vword", empty=False)


@lru_cache(maxsize=None)
def is_stateless(branch: kostra.Skeleton) -> bool:
    """One step only (kostra.steps), as data/kostra_p2v2/purge_stateless.py tells the devices without state."""
    return len(kostra.steps(kostra.Device(branch))) == 1


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        sys.exit(1)
