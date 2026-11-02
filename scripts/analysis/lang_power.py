"""
How many letters the period language needs to tell itself apart in the 17 classes of the row: the power curve of the
blind reading's language measure (bruteforcers/f58r_blind), on the plain text alone.

Question  At how many letters N, and at what share q of letters a reading gives back right, is the true language the
          first of the 75 and above the noise floor of the search, under the models of the blind reading?
Measure   per language, per held-out window of N letters with a share 1 - q of its words replaced:
          (a) the gain of the true language over the pooled model (search.letters_ratio, one chain, bits) and the lift,
          the gain on the window minus the gain on its null (the shape of search.lift); (b) the rank of the true
          language among the 75 by the lift; (c) the noise floor: the best lift over the 75 languages between two
          nulls of the same window, sampled; its maximum over K candidates (K = 34, the blind reading's 2 keys x 17
          starts; K = 10^4, a full wave) as the 95 % quantile of a Gumbel fitted by moments. A window is detected
          when the true language is first and its lift is above the floor. Second measure: all of it again with a
          trigram of the 17 classes counted in the same loop as the models.
Null      the window's letters dealt among its words, every word keeping its length (as paragraph.null_page deals
          atoms); the chain runs over the word boundaries, so it is a permutation of the window's letters.
Control   the held-out text itself (q = 1). Broken if: the true language leads on the null by its gain (share
          printed); the held-out text is in the model (the models are rebuilt by the same loop and must equal the
          bundle; the held-out letters are the ones that loop never reads); small corpora win the floor for being
          looser (winners of the floor against their training letters).
Merged    the 17 classes of latin17.fold (j y -> i, v w -> u, k q -> c, x z -> s, p -> f; other letters dropped).
Models    the blind reading's (languages.py: the first readback.LANG_LETTERS letters of box.sources.corpora by the
          model tokenizer, Latin without latin17.PLANT_TEXT, ENHG without the second plant's text). Held out: the
          text the bundle leaves out (Latin, ENHG), else the whole texts after the cut and then the rest of the cut
          text. A language with fewer than HELD_MIN letters left is retrained without its last letters, for its own
          rows only when it is the truth (the others as the bundle's, the pooled model recomputed).
Replaced  the words drawn with probability 1 - q get uniform letters of the 17: the blind reading has no letter
          distribution of its slips (a slip gives no letters, core.decode hides them behind word lengths).

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/lang_power.py --tsv results/2026-11-02_lang_power/lang_power_cells.tsv > results/2026-11-02_lang_power/lang_power_run.txt
"""

from __future__ import annotations

import sys
import math
import argparse
from pathlib import Path
from dataclasses import field
from dataclasses import dataclass

import numpy as np

from box import sources
from box.wheel import readback
from box.plaintext import latin17
from bruteforcers.f58r_blind import plant
from bruteforcers.f58r_blind import languages as blind_languages

NS = (200, 500, 1_000, 2_000, 5_000, 10_000, 20_000)
QS = (1.0, 0.8, 0.6, 0.4)
KS = (34, 10_000)
NP = latin17.NPLACE
HELD_LETTERS = 40_000
HELD_MIN = 10_000
WINDOWS = 20
NOISE = 300
QUANTILE = 0.95
DETECTED = 0.9
SEED = 20261102
PLANT_LETTERS_PER_WORD = (161 / 135, 193 / 135)
EULER = 0.5772156649
MODELS = ("bigram", "trigram")
CRITERIA = ("gain", "lift", "z")
MAD = 1.4826


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("--tsv", type=Path, help="per language, N and q: the cell's numbers")
    p.add_argument("--noise", type=int, default=NOISE, help="null pairs per cell for the floor")
    p.add_argument("--windows", type=int, default=WINDOWS, help="held-out windows per N at most")
    args = p.parse_args()

    print("lang_power: the language measure of f58r_blind on held-out plain text, 17 classes")
    print(f"N {NS}, q {QS}, K {KS}, windows <= {args.windows}, null pairs {args.noise}, floor = {QUANTILE:.0%} quantile")
    print("replaced letters: uniform over the 17 (the blind reading has no letter distribution of its slips)\n")

    bundle = blind_languages.load()
    corpus = read_corpora(bundle.names)
    check_against_bundle(corpus, bundle)
    print_held_out(corpus)
    print_in_model_check(corpus, bundle)
    closest = print_closeness(bundle)
    print_plant_window(bundle, corpus)

    cells = power_grid(corpus, bundle, args.noise, args.windows)
    if args.tsv:
        write_tsv(cells, args.tsv)
    for model in MODELS:
        for criterion in CRITERIA:
            print_summary(cells, model, criterion, closest, bundle.names)
    print_floor_winners(cells, corpus)
    print_pages()


def read_corpora(names: list[str]) -> dict[str, Corpus]:
    """Every language of the bundle: the model loop's counts, the held-out letters, retrained where none are left."""
    out = {}
    for language in names:
        got = read_language(language, readback.LANG_LETTERS)
        if len(got.held[0]) < HELD_MIN:
            total = got.trained
            cap = total - min(HELD_LETTERS, total - readback.LANG_MIN_LETTERS)
            retrained = read_language(language, cap)
            retrained.retrained = True
            retrained.bundle_counts = got.counts
            got = retrained
        out[language] = got
    return out


def read_language(language: str, cap: int) -> Corpus:
    """
    The loop of languages.train (the bundle's) with a cap on its letters, a trigram counted alongside, the first
    HELD_LETTERS of the letters it never reads and the first ones it does read.
    """
    held_name = blind_languages.HELD_OUT.get(language)
    sequence: list[int] = []
    explicit, free, tail = Stream(), Stream(), Stream()
    taken = read = 0
    cut_text = None
    for text in sources.corpora.texts(language):
        for line in sources.corpora.words(language, tokenizer="model", only=text.name):
            if text.name == held_name:
                explicit.add(line)
                if explicit.full:
                    break
                continue

            if cut_text is None:
                joined = "".join(line)
                read += len(joined)
                letters = latin17.fold(joined)
                sequence += letters
                taken += len(letters)
                if taken >= cap or read >= readback.LANG_CHARACTERS:
                    cut_text = text.name
                continue

            target = tail if text.name == cut_text else free
            target.add(line)
            if target.full:
                break

        if cut_text is not None and free.full and (held_name is None or explicit.full):
            break

    if held_name is not None:
        held, source = explicit, f"text {held_name}"
    else:
        held = free.then(tail)
        source = "texts after the cut" if len(free.letters) >= HELD_LETTERS else f"after the cut ({len(free.letters)} in whole texts)"
    seen = np.array(sequence[:HELD_LETTERS], dtype=np.int64)
    return Corpus(language, Counts.of(np.array(sequence, dtype=np.int64)), held.arrays(), source, taken, seen)


def check_against_bundle(corpus: dict[str, Corpus], bundle: blind_languages.Languages) -> None:
    """
    The same loop must give the bundle's models: then the held-out letters are the ones the bundle never read.

    Raises:
        ValueError: A language whose rebuilt bigram differs from the bundle's.
    """
    worst = 0.0
    for k, name in enumerate(bundle.names):
        c = corpus[name]
        counts = c.bundle_counts if c.retrained else c.counts
        uni, bi, _ = counts.logs()
        diff = max(np.abs(uni - bundle.log_unigram[k]).max(), np.abs(bi - bundle.log_bigram[k]).max())
        worst = max(worst, diff)
        if diff > 1e-5:
            raise ValueError(f"{name}: the rebuilt model differs from the bundle by {diff:.2e}")
    print(f"check: the loop rebuilds all {len(bundle.names)} bundle models, worst difference {worst:.1e} (rounding)\n")


def print_held_out(corpus: dict[str, Corpus]) -> None:
    print("held-out text per language (letters in 17 classes; model = letters the model of the truth is trained on)")
    for c in corpus.values():
        mark = "  RETRAINED without its last letters" if c.retrained else ""
        print(f"  {c.name:16s} held {len(c.held[0]):6d}  model {c.trained:7d}  {c.source}{mark}")
    retrained = [c.name for c in corpus.values() if c.retrained]
    print(f"retrained ({len(retrained)}): {', '.join(retrained)}\n")


def print_in_model_check(corpus: dict[str, Corpus], bundle: blind_languages.Languages) -> None:
    """Gain a letter of the true language on its first trained letters against its held-out letters (N = 5000)."""
    n = 5_000
    rows = []
    for k, name in enumerate(bundle.names):
        c = corpus[name]
        if len(c.held[0]) < n or len(c.seen) < n:
            continue
        models = ModelSet.for_truth(bundle, corpus, name)
        inside = ratios(c.seen[:n], models)[0][k] / n
        outside = ratios(c.held[0][:n].astype(np.int64), models)[0][k] / n
        rows.append((name, inside, outside))
    diffs = np.array([r[1] - r[2] for r in rows])
    print(f"check: gain a letter of the true language, {n} trained letters minus {n} held-out letters, {len(rows)} languages:")
    print(f"  median {np.median(diffs):+.3f}, range {diffs.min():+.3f} to {diffs.max():+.3f} bits a letter")
    for name, inside, outside in rows:
        if name == "latin":
            print(f"  latin: trained {inside:+.3f}, held out {outside:+.3f}")
    print()


def print_closeness(bundle: blind_languages.Languages) -> str:
    """The KL rate of every language from the pooled model under its own letters; the smallest = nearest the mixture."""
    _, pooled_bi = bundle.pooled()
    rate = []
    for k, name in enumerate(bundle.names):
        stationary = np.exp2(bundle.log_unigram[k])
        own = np.exp2(bundle.log_bigram[k])
        rate.append(float(stationary @ (own * (bundle.log_bigram[k] - pooled_bi)).sum(1)))
    order = np.argsort(rate)
    latin = int((np.array(rate) < rate[bundle.index("latin")]).sum()) + 1
    print("nearest the pooled model (KL rate of the language from the pooled bigram, bits a letter):")
    print("  " + ", ".join(f"{bundle.names[k]} {rate[k]:.3f}" for k in order[:6]))
    print(f"  latin {rate[bundle.index('latin')]:.3f} ({latin}. of {len(rate)}); farthest {bundle.names[order[-1]]} {rate[order[-1]]:.3f}\n")
    return bundle.names[int(order[0])]


def print_plant_window(bundle: blind_languages.Languages, corpus: dict[str, Corpus]) -> None:
    """The f58r.1 Latin plant's 193 plain letters (I257: +3.0 bits) against 100 windows of the same length after them."""
    n, windows = 193, 100
    models = ModelSet.for_truth(bundle, corpus, "latin")
    k = bundle.index("latin")
    letters = np.array(plant.letters("latin", latin17.PLANT_TEXT, n * windows), dtype=np.int64)
    gains, ranks = [], []
    for w in range(windows):
        gain = ratios(letters[w * n : (w + 1) * n], models)[0]
        gains.append(gain[k])
        ranks.append(int((gain > gain[k]).sum()) + 1)
    low, high = np.percentile(gains, [10, 90])
    print(f"the Latin plant's {n} letters: latin gain {gains[0]:+.1f} bits, rank {ranks[0]}; over {windows} windows of {n} from it:")
    print(f"  median {np.median(gains):+.1f}, 10 to 90 % {low:+.1f} to {high:+.1f}, rank 1 in {np.mean(np.array(ranks) == 1):.0%}\n")


def power_grid(corpus: dict[str, Corpus], bundle: blind_languages.Languages, noise: int, max_windows: int) -> list[Cell]:
    rng = np.random.default_rng(SEED)
    cells = []
    for name in bundle.names:
        models = ModelSet.for_truth(bundle, corpus, name)
        truth = bundle.index(name)
        letters, words = corpus[name].held
        for n in NS:
            windows = min(max_windows, len(letters) // n)
            if not windows:
                continue
            for q in QS:
                texts = [corrupt(letters[w * n : (w + 1) * n], words[w * n : (w + 1) * n], q, rng) for w in range(windows)]
                cells.append(measure_cell(name, truth, n, q, texts, models, noise, rng))
        print(f"  {name} done", file=sys.stderr)
    return cells


def corrupt(letters: np.ndarray, words: np.ndarray, q: float, rng: np.random.Generator) -> np.ndarray:
    """The window with its words kept with probability q, the others' letters uniform over the 17."""
    out = letters.astype(np.int64)
    if q >= 1.0:
        return out
    local = words - words[0]
    replaced = (rng.random(local[-1] + 1) >= q)[local]
    out[replaced] = rng.integers(0, NP, int(replaced.sum()))
    return out


def measure_cell(name: str, truth: int, n: int, q: float, texts: list[np.ndarray], models: ModelSet, noise: int, rng: np.random.Generator) -> Cell:
    """
    Every measure on the same draws. The gain (the task's (a) to (c)): ratio on the window, floor = the best ratio over
    the languages on a null. The lift (search.lift): ratio on the window minus on its null, floor = the best lift over
    the languages between two nulls. The z (f58r_blind_floor's verdict, z per language over the family): the lift
    less its median over the null pairs, over MAD x 1.4826, per language; floor = the best z of a null pair.
    """
    size = len(models.names)
    noise_first = np.empty((2, noise, size))
    noise_second = np.empty_like(noise_first)
    for m in range(noise):
        text = texts[m % len(texts)]
        noise_first[:, m] = ratios(rng.permutation(text), models)
        noise_second[:, m] = ratios(rng.permutation(text), models)
    window_gains = np.empty((2, len(texts), size))
    window_nulls = np.empty_like(window_gains)
    for w, text in enumerate(texts):
        window_gains[:, w] = ratios(text, models)
        window_nulls[:, w] = ratios(rng.permutation(text), models)

    cell = Cell(name, n, q, len(texts))
    for kind, model in enumerate(MODELS):
        null_first = float((window_nulls[kind].argmax(1) == truth).mean())
        for criterion in CRITERIA:
            scores, noisy = window_gains[kind] - window_nulls[kind], noise_first[kind] - noise_second[kind]
            if criterion == "gain":
                scores, noisy = window_gains[kind], noise_first[kind]
            elif criterion == "z":
                median = np.median(noisy, 0)
                mad = MAD * np.median(np.abs(noisy - median), 0)
                scores, noisy = (scores - median) / mad, (noisy - median) / mad
            cell.measures[model, criterion] = Measure(
                scores=scores[:, truth],
                ranks=(scores > scores[:, truth : truth + 1]).sum(1) + 1,
                floors=gumbel_quantiles(noisy.max(1)),
                null_first=null_first,
                winners=np.bincount(noisy.argmax(1), minlength=size),
                firsts=np.bincount(scores.argmax(1), minlength=size),
            )
    return cell


def gumbel_quantiles(samples: np.ndarray) -> dict[int, float]:
    """The QUANTILE of the maximum of K draws, for K in KS, by a Gumbel fitted to the samples by moments."""
    beta = samples.std() * math.sqrt(6) / math.pi
    mu = samples.mean() - EULER * beta
    return {k: float(mu + beta * (math.log(k) - math.log(-math.log(QUANTILE)))) for k in KS}


def ratios(letters: np.ndarray, models: ModelSet) -> tuple[np.ndarray, np.ndarray]:
    """log2 P_L / P_pooled of one chain of letters for every language: bigram (search.letters_ratio) and trigram."""
    pairs = np.bincount(letters[:-1] * NP + letters[1:], minlength=NP * NP)
    triples = np.bincount(letters[:-2] * NP * NP + letters[1:-1] * NP + letters[2:], minlength=NP**3)
    start = models.d_uni[:, letters[0]]
    bigram = start + models.d_bi @ pairs
    trigram = start + models.d_bi[:, letters[0] * NP + letters[1]] + models.d_tri @ triples
    return bigram, trigram


def write_tsv(cells: list[Cell], path: Path) -> None:
    head = ["language", "n", "q", "windows"]
    for model in MODELS:
        for criterion in CRITERIA:
            head += [f"{model}_{criterion}_{k}" for k in ("median", "rank_median", "first", "floor34", "floor1e4", "detected34", "detected1e4")]
        head.append(f"{model}_null_first")
    rows = ["\t".join(head)]
    for c in cells:
        row = [c.name, str(c.n), f"{c.q:.1f}", str(c.windows)]
        for model in MODELS:
            for criterion in CRITERIA:
                m = c.measures[model, criterion]
                row += [
                    f"{np.median(m.scores):.1f}",
                    f"{np.median(m.ranks):.0f}",
                    f"{m.first():.2f}",
                    f"{m.floors[34]:.1f}",
                    f"{m.floors[10_000]:.1f}",
                    f"{m.detected(34):.2f}",
                    f"{m.detected(10_000):.2f}",
                ]
            row.append(f"{c.measures[model, 'gain'].null_first:.2f}")
        rows.append("\t".join(row))
    path.write_text("\n".join(rows) + "\n")


def print_summary(cells: list[Cell], model: str, criterion: str, closest: str, languages: list[str]) -> None:
    key = (model, criterion)
    names = sorted({c.name for c in cells})
    print(f"===== {model}, {criterion} =====")
    for name in ("latin", closest):
        print(f"{name}: median {criterion} / floor K=34 / floor K=1e4 (bits); share of windows first, detected at K=34, at K=1e4; columns q {QS}")
        for n in NS:
            parts = []
            for q in QS:
                c = find(cells, name, n, q)
                if c is None:
                    parts.append(" " * 41)
                    continue
                m = c.measures[key]
                parts.append(f"{np.median(m.scores):+8.1f}/{m.floors[34]:7.1f}/{m.floors[10_000]:7.1f} {m.first():.2f} {m.detected(34):.2f} {m.detected(10_000):.2f}")
            top = find(cells, name, n, 1.0)
            rival = "" if top is None else names_of(top.measures[key].firsts, languages)
            print(f"  N {n:6d}  " + " | ".join(parts) + f"   first at q 1: {rival}")
        print()

    print(f"all languages: share of windows (over languages) first / detected at K=34 / at K=1e4; columns q {QS}; truth first on its null by gain (q 1)")
    for n in NS:
        parts = []
        for q in QS:
            got = [c.measures[key] for c in cells if c.n == n and c.q == q]
            ranks = np.concatenate([m.ranks for m in got])
            det34 = np.concatenate([m.detection(34) for m in got])
            det1e4 = np.concatenate([m.detection(10_000) for m in got])
            parts.append(f"{(ranks == 1).mean():.2f} {det34.mean():.2f} {det1e4.mean():.2f}")
        null = np.mean([c.measures[key].null_first for c in cells if c.n == n and c.q == 1.0])
        languages = len({c.name for c in cells if c.n == n})
        print(f"  N {n:6d} ({languages:2d} languages)  " + " | ".join(parts) + f"   null first {null:.2f}")
    print()

    print(f"fewest letters N with at least {DETECTED:.0%} of windows detected (first and above the floor):")
    for k in KS:
        for q in QS:
            latin = fewest(cells, "latin", q, k, key)
            near = fewest(cells, closest, q, k, key)
            reached = [x for x in (fewest(cells, name, q, k, key) for name in names) if x is not None]
            median = int(np.median(reached)) if len(reached) > len(names) / 2 else None
            print(f"  K {k:5d} q {q:.1f}: latin {show(latin)}, {closest} {show(near)}, median language {show(median)} ({len(reached)} of {len(names)} reach it by {NS[-1]})")
    print()


def names_of(counts: np.ndarray, names: list[str]) -> str:
    order = np.argsort(-counts)
    return ", ".join(f"{names[k]} {counts[k]}" for k in order[:3] if counts[k])


def fewest(cells: list[Cell], name: str, q: float, k: int, key: tuple[str, str]) -> int | None:
    for n in NS:
        c = find(cells, name, n, q)
        if c is not None and c.measures[key].detected(k) >= DETECTED:
            return n
    return None


def show(n: int | None) -> str:
    return f"{n:6d}" if n is not None else f">{NS[-1]}"


def find(cells: list[Cell], name: str, n: int, q: float) -> Cell | None:
    return next((c for c in cells if c.name == name and c.n == n and c.q == q), None)


def print_floor_winners(cells: list[Cell], corpus: dict[str, Corpus]) -> None:
    """Who wins the noise floor, against the letters it was trained on: small corpora must not win for being looser."""
    names = list(corpus)
    trained = np.array([min(corpus[n].trained, readback.LANG_LETTERS) for n in names], dtype=float)
    for model in MODELS:
        for criterion in CRITERIA:
            wins = sum(c.measures[model, criterion].winners for c in cells)
            share = wins / wins.sum()
            order = np.argsort(-share)[:6]
            print(f"floor winners ({model}, {criterion}): " + ", ".join(f"{names[k]} {share[k]:.3f} ({int(trained[k])})" for k in order))
            print(f"  Spearman of the share of wins against the model's letters {spearman(share, trained):+.2f}; uniform share {1 / len(names):.3f}")
    print()


def spearman(a: np.ndarray, b: np.ndarray) -> float:
    ra = np.argsort(np.argsort(a)).astype(float)
    rb = np.argsort(np.argsort(b)).astype(float)
    return float(np.corrcoef(ra, rb)[0, 1])


def print_pages() -> None:
    low, high = PLANT_LETTERS_PER_WORD
    print(f"how much text there is (text of paragraphs; plain letters estimated at {low:.2f} to {high:.2f} a word, the two f58r.1 plants)")
    for name in sources.read_pages():
        for page in sources.page(name):
            sizes = [sum(len(line) for line in paragraph) for paragraph in page.paragraphs]
            print(f"  {name:6s} (his reading) {len(sizes)} paragraphs, words {sizes}, {sum(sizes)} words, ~{sum(sizes) * low:.0f} to {sum(sizes) * high:.0f} letters")
    for page in sources.page("f85r2", reading="zl"):
        sizes = [sum(len(line) for line in paragraph) for paragraph in page.paragraphs]
        print(f"  f85r2  (ZL, not his reading yet) {len(sizes)} paragraphs, words {sizes}, {sum(sizes)} words")
    total = 0
    for name in sources.read_pages():
        total += sum(len(line) for page in sources.page(name) for paragraph in page.paragraphs for line in paragraph)
    print(f"  his read pages together: {total} words, ~{total * low:.0f} to {total * high:.0f} letters")
    for reading in ("remotefox", "zl"):
        text = sources.pages(reading)
        sizes = [sum(len(line) for line in paragraph) for page in text for paragraph in page.paragraphs]
        print(
            f"  the whole book ({reading}): {len(text)} pages, {len(sizes)} paragraphs, {sum(sizes)} words "
            f"(~{sum(sizes) * low:.0f} to {sum(sizes) * high:.0f} letters), median paragraph {int(np.median(sizes))} words"
        )


@dataclass
class Counts:
    """The counts of languages.train with 0.5 added; the chain runs over lines and texts."""

    uni: np.ndarray
    bi: np.ndarray
    tri: np.ndarray

    @classmethod
    def of(cls, x: np.ndarray) -> Counts:
        return cls(
            np.bincount(x, minlength=NP) + 0.5,
            np.bincount(x[:-1] * NP + x[1:], minlength=NP * NP).reshape(NP, NP) + 0.5,
            np.bincount(x[:-2] * NP * NP + x[1:-1] * NP + x[2:], minlength=NP**3).reshape(NP, NP, NP) + 0.5,
        )

    def logs(self) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        return (
            np.log2(self.uni / self.uni.sum()),
            np.log2(self.bi / self.bi.sum(1, keepdims=True)),
            np.log2(self.tri / self.tri.sum(2, keepdims=True)),
        )


@dataclass
class Stream:
    """Folded letters with the index of their word, up to HELD_LETTERS."""

    letters: list[int] = field(default_factory=list)
    words: list[int] = field(default_factory=list)
    count: int = 0

    @property
    def full(self) -> bool:
        return len(self.letters) >= HELD_LETTERS

    def add(self, line: list[str]) -> None:
        for word in line:
            if self.full:
                return
            folded = latin17.fold(word)
            if folded:
                self.letters += folded
                self.words += [self.count] * len(folded)
                self.count += 1

    def then(self, other: Stream) -> Stream:
        out = Stream(list(self.letters), list(self.words), self.count)
        for k, x in enumerate(other.letters):
            if out.full:
                break
            out.letters.append(x)
            out.words.append(self.count + other.words[k])
        return out

    def arrays(self) -> tuple[np.ndarray, np.ndarray]:
        n = min(len(self.letters), HELD_LETTERS)
        return np.array(self.letters[:n], dtype=np.int16), np.array(self.words[:n], dtype=np.int32)


@dataclass
class Corpus:
    name: str
    counts: Counts
    held: tuple[np.ndarray, np.ndarray]
    source: str
    trained: int
    seen: np.ndarray
    retrained: bool = False
    bundle_counts: Counts | None = None

    def trigram(self, bundle_rows: bool) -> np.ndarray:
        """log2 trigram; bundle_rows: of the bundle's loop also when retrained."""
        counts = self.bundle_counts if (bundle_rows and self.retrained) else self.counts
        return counts.logs()[2]


@dataclass
class ModelSet:
    """Log ratios against the pooled model, flattened per language: unigram [L, 17], bigram [L, 289], trigram [L, 4913]."""

    names: list[str]
    d_uni: np.ndarray
    d_bi: np.ndarray
    d_tri: np.ndarray

    @classmethod
    def for_truth(cls, bundle: blind_languages.Languages, corpus: dict[str, Corpus], truth: str) -> ModelSet:
        """The bundle's models (trigrams of the same loop); a retrained truth's own rows replaced, pooled recomputed."""
        uni = bundle.log_unigram.copy()
        bi = bundle.log_bigram.copy()
        tri = np.array([corpus[name].trigram(bundle_rows=True) for name in bundle.names])
        if corpus[truth].retrained:
            k = bundle.index(truth)
            uni[k], bi[k], tri[k] = corpus[truth].counts.logs()
        pooled_uni = np.log2(np.exp2(uni).mean(0))
        pooled_uni -= np.log2(np.exp2(pooled_uni).sum())
        pooled_bi = np.exp2(bi).mean(0)
        pooled_tri = np.exp2(tri).mean(0)
        pooled_bi = np.log2(pooled_bi / pooled_bi.sum(1, keepdims=True))
        pooled_tri = np.log2(pooled_tri / pooled_tri.sum(2, keepdims=True))
        size = len(bundle.names)
        return cls(
            bundle.names,
            uni - pooled_uni,
            (bi - pooled_bi).reshape(size, NP * NP),
            (tri - pooled_tri).reshape(size, NP**3),
        )


@dataclass
class Measure:
    """One measure on one cell: the truth's score and rank per window, the floors, who won the noise and the windows."""

    scores: np.ndarray
    ranks: np.ndarray
    floors: dict[int, float]
    null_first: float
    winners: np.ndarray
    firsts: np.ndarray

    def first(self) -> float:
        return float((self.ranks == 1).mean())

    def detection(self, k: int) -> np.ndarray:
        return (self.ranks == 1) & (self.scores > self.floors[k])

    def detected(self, k: int) -> float:
        return float(self.detection(k).mean())


@dataclass
class Cell:
    name: str
    n: int
    q: float
    windows: int
    measures: dict[tuple[str, str], Measure] = field(default_factory=dict)


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
