"""
Fixed silent letters (RemoteFox, 17 Oct 2026): the scribe drops a fixed small set of letters (say the vowels) before
enciphering the rest with the wheel. Does our language detector still see such a text as a language?

Text      the groups' texts in data/period, read as kostra_alphabet.py (floor 3) reads them: Language's medieval fold,
          then folded onto BASE (17 letters: k q -> c, z -> s, u w -> v, j y -> i, h dropped), spaces dropped. Then a
          set of letters is dropped from every word: none; the vowels a e i o v (in BASE u is v and y is i, so this
          also drops consonant v/w); the 3 most frequent letters of the group (counted over all its folded text).
Detectors two scorers, bits per letter (lower = more language): `tri` is Language.bits (interpolated trigram, the
          one the breakers use; same formula, vectorised, checked against Language.bits at the start of the run);
          `bi` is floor 3's letter bigrams (add one half, the window scored as one run, no Viterbi over candidates).
          (a) trained on the normal text, scoring the text with the set dropped;
          (b) trained on the text with the same set dropped (the model's alphabet is BASE without the set).
Held-out  by file: for each group up to 3 of its largest files are held out in turn, the model is trained on the
          other files of the group, windows are drawn only from the held-out file.
Lengths   letters per window: 4000 (floor 3's control: odd pages of 20 pages of form B, 1304 words x ~3 letters),
          2000, 1000 (half, quarter), 500, 300 (floor 3's least letters of a hand).
Nulls     per window NULL_DRAWS draws of each: `inword` = the same modified window with the letters shuffled inside
          every word (keeps the letters and the word lengths, loses the order); `subst` = the window under a random
          permutation of the model's alphabet (what a wrong key gives; floor 3's null of random letter orders on the
          row). Under (a) the permutation runs over all 17 letters, so it can put vowels back into the text.
Measure   per window: gap = mean null bits - real bits, z = gap / sd of the null draws. Over the windows: mean gap,
          median z, the 5th percentile of z, and the share of windows the p3 verdict would pass (real below each of
          3 null draws by MARGIN 0.05, `p3ok`) and below all NULL_DRAWS draws by MARGIN (`all`, the best of 30 wrong
          keys or shuffles). Reliable from = the shortest length from which on (to 4000) at least 95 % of
          windows have z >= 3.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/silent_letters_detector.py > silent_letters_detector_run.txt
"""

from __future__ import annotations

import sys
import argparse
from pathlib import Path
from collections import Counter
from dataclasses import dataclass

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from language_model import FOLDS  # noqa: E402
from language_model import Language  # noqa: E402
from kostra_alphabet import BASE  # noqa: E402
from kostra_alphabet import MARGIN  # noqa: E402
from kostra_alphabet import fold_word  # noqa: E402

LANGS = ("latin", "ofr", "italianmed", "frm")
VOWELS = "aeiov"
LENGTHS = (300, 500, 1000, 2000, 4000)
TEST_FILES = 3
WINDOWS_PER_FILE = 10
NULL_DRAWS = 30
RELIABLE_Z = 3.0
RELIABLE_SHARE = 0.95


def main() -> None:
    args = parse_args()
    rng = np.random.default_rng(args.seed)
    print(f"== silent letters vs the language detector; lengths {LENGTHS}, {TEST_FILES} held-out files x {WINDOWS_PER_FILE} windows, {NULL_DRAWS} null draws per window\n")
    check_against_language()
    for lang in args.langs:
        run_language(lang, rng)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    p.add_argument("langs", nargs="*", default=list(LANGS))
    p.add_argument("--seed", type=int, default=1)
    return p.parse_args()


def check_against_language() -> None:
    """The vectorised trigram must give Language.bits on the same counts."""
    train = [drop(w, VOWELS) for w in base_words("latin")]
    model = Model.trained([w for w in train if w])
    stream = "".join(train[-3000:])[:2000]
    reference = Language.__new__(Language)
    joined = "".join(w for w in train if w)
    reference.alphabet = sorted(set(joined))
    reference.uni = Counter(joined)
    reference.bi = Counter(zip(joined, joined[1:]))
    reference.tri = Counter(zip(joined, joined[1:], joined[2:]))
    reference.n_uni = len(joined)
    reference._bi_ctx = Counter(joined[:-1])
    reference._tri_ctx = Counter(zip(joined, joined[1:]))
    ours = model.tri_bits(model.indices(stream)[None, :])[0]
    theirs = reference.bits(stream)
    if abs(ours - theirs) > 1e-9:
        raise ValueError(f"vectorised trigram {ours} != Language.bits {theirs}")
    print(f"check: vectorised trigram {ours:.6f} = Language.bits {theirs:.6f} (latin without vowels, 2000 letters)\n")


def run_language(lang: str, rng: np.random.Generator) -> None:
    files = largest_files(lang)
    top3 = "".join(c for c, _ in Counter("".join(base_words(lang))).most_common(3))
    sets = {"none": "", "vowels": VOWELS, f"top3 {top3}": top3}
    print(f"=== {lang}: held-out files {', '.join(files)}")
    rows = []
    for set_name, letters in sets.items():
        variants = ("a",) if not letters else ("a", "b")
        windows = {n: [] for n in LENGTHS}
        models = {v: [] for v in variants}
        for stem in files:
            train_normal = base_words(lang, exclude=stem)
            train_dropped = [w for w in (drop(w, letters) for w in train_normal) if w]
            fold_models = {"a": Model.trained(train_normal), "b": Model.trained(train_dropped)}
            test = [w for w in (drop(w, letters) for w in base_words(lang, only=stem)) if w]
            for n in LENGTHS:
                for _ in range(WINDOWS_PER_FILE):
                    windows[n].append((len(models[variants[0]]), window(test, n, rng)))
            for v in variants:
                models[v].append(fold_models[v])
        for v in variants:
            for n in LENGTHS:
                scored = [score_window(models[v][fold], text, word_ids, rng) for fold, (text, word_ids) in windows[n]]
                for scorer in ("tri", "bi"):
                    for null in ("inword", "subst"):
                        rows.append((set_name, v, scorer, null, n, summarize([s[scorer][null] for s in scored], [s[scorer]["real"] for s in scored])))
    print_rows(rows)


def largest_files(lang: str) -> list[str]:
    paths = sorted(Path("period").glob(f"{lang}_*.txt"), key=lambda p: -p.stat().st_size)
    return [p.stem for p in paths[:TEST_FILES]]


def base_words(lang: str, exclude: str | None = None, only: str | None = None) -> list[str]:
    """Words of the group through Language's medieval fold, then onto BASE as floor 3 folds them."""
    reader = Language.__new__(Language)
    reader.group = lang
    reader.fold = FOLDS["medieval"]
    return [w for w in (fold_word(raw, BASE) for raw in reader._words(exclude=exclude, only=only)) if w]


def drop(word: str, letters: str) -> str:
    return "".join(c for c in word if c not in letters)


def window(words: list[str], n: int, rng: np.random.Generator) -> tuple[str, np.ndarray]:
    """n letters of running words from a random word on, and the word index of every letter."""
    start = int(rng.integers(len(words)))
    text, ids = [], []
    for i, w in enumerate(words[start:] + words[:start]):
        text.append(w)
        ids.extend([i] * len(w))
        if len(ids) >= n:
            break
    return "".join(text)[:n], np.array(ids[:n])


def score_window(model: Model, text: str, word_ids: np.ndarray, rng: np.random.Generator) -> dict:
    x = model.indices(text)
    inword = np.stack([x[np.lexsort((rng.random(len(x)), word_ids))] for _ in range(NULL_DRAWS)])
    subst = np.stack([rng.permutation(model.size)[x] for _ in range(NULL_DRAWS)])
    out = {}
    for scorer, bits in (("tri", model.tri_bits), ("bi", model.bi_bits)):
        out[scorer] = {"real": float(bits(x[None, :])[0]), "inword": bits(inword), "subst": bits(subst)}
    return out


def summarize(nulls: list[np.ndarray], reals: list[float]) -> dict:
    gaps = np.array([null.mean() - real for null, real in zip(nulls, reals)])
    z = np.array([(null.mean() - real) / null.std(ddof=1) for null, real in zip(nulls, reals)])
    verdict = np.mean([all(real < x - MARGIN for x in null[:3]) for null, real in zip(nulls, reals)])
    return {"real": float(np.mean(reals)), "gap": float(gaps.mean()), "z_median": float(np.median(z)), "z_p5": float(np.percentile(z, 5)), "z3": float(np.mean(z >= RELIABLE_Z)), "verdict": float(verdict), "below_all": float(np.mean([real < null.min() - MARGIN for null, real in zip(nulls, reals)]))}


def print_rows(rows: list[tuple]) -> None:
    print("   set          det scorer null    " + "".join(f"| L={n:<4} real gap  zmed  z5  p3ok all " for n in LENGTHS) + "| reliable from")
    keys = sorted({r[:4] for r in rows}, key=lambda k: [r[:4] for r in rows].index(k))
    for key in keys:
        cells = {r[4]: r[5] for r in rows if r[:4] == key}
        line = f"   {key[0]:<12} ({key[1]}) {key[2]:<6} {key[3]:<7} "
        line += "".join(f"| {c['real']:4.2f} {c['gap']:+5.2f} {c['z_median']:5.1f} {c['z_p5']:5.1f} {c['verdict']:4.0%} {c['below_all']:4.0%} " for c in (cells[n] for n in LENGTHS))
        print(line + f"| {reliable_from(cells)}", flush=True)
    print()


def reliable_from(cells: dict[int, dict]) -> str:
    ok = None
    for n in reversed(LENGTHS):
        if cells[n]["z3"] < RELIABLE_SHARE:
            break
        ok = n
    return str(ok) if ok else "never (to 4000)"


@dataclass
class Model:
    """Trigram (Language.prob) and floor 3 bigram tables over the letters of a training stream."""

    alphabet: str
    base_to_model: np.ndarray
    tri_log: np.ndarray
    bi_start: np.ndarray
    bi_pair: np.ndarray

    @property
    def size(self) -> int:
        return len(self.alphabet)

    @classmethod
    def trained(cls, words: list[str]) -> Model:
        stream = "".join(words)
        alphabet = "".join(sorted(set(stream)))
        n = len(alphabet)
        lookup = np.full(256, -1)
        lookup[[ord(c) for c in alphabet]] = np.arange(n)
        x = lookup[np.frombuffer(stream.encode("latin-1"), dtype=np.uint8)]
        uni = np.bincount(x, minlength=n).astype(float)
        bi = np.bincount(x[:-1] * n + x[1:], minlength=n * n).reshape(n, n).astype(float)
        tri = np.bincount((x[:-2] * n + x[1:-1]) * n + x[2:], minlength=n**3).reshape(n, n, n).astype(float)
        bi_ctx = np.bincount(x[:-1], minlength=n).astype(float)
        v = n + 1
        p1 = (uni + 1) / (len(x) + v)
        p2 = np.full((n + 1, n), 1 / v)
        p2[:n] = (bi + 1) / (bi_ctx[:, None] + v)
        p3 = np.full((n + 1, n + 1, n), 1 / v)
        p3[:n, :n] = (tri + 1) / (bi[..., None] + v)
        tri_log = -np.log2(0.6 * p3 + 0.3 * p2[None, :, :] + 0.1 * p1[None, None, :])
        bi_start = -np.log2((uni + 0.5) / (uni.sum() + 0.5 * n))
        bi_pair = -np.log2((bi + 0.5) / (bi.sum(axis=1, keepdims=True) + 0.5 * n))
        base_to_model = np.full(256, -1)
        base_to_model[[ord(c) for c in alphabet]] = np.arange(n)
        return cls(alphabet, base_to_model, tri_log, bi_start, bi_pair)

    def indices(self, text: str) -> np.ndarray:
        x = self.base_to_model[np.frombuffer(text.encode("latin-1"), dtype=np.uint8)]
        if (x < 0).any():
            raise ValueError(f"letters outside the model's alphabet {self.alphabet!r} in the text")
        return x

    def tri_bits(self, streams: np.ndarray) -> np.ndarray:
        n = self.size
        pad = np.full((len(streams), 2), n)
        full = np.concatenate([pad, streams], axis=1)
        return self.tri_log[full[:, :-2], full[:, 1:-1], streams].mean(axis=1)

    def bi_bits(self, streams: np.ndarray) -> np.ndarray:
        total = self.bi_start[streams[:, 0]] + self.bi_pair[streams[:, :-1], streams[:, 1:]].sum(axis=1)
        return total / streams.shape[1]


if __name__ == "__main__":
    main()
