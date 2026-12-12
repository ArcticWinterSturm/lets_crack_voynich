"""
Which setting of the wheel writes how many e (and i) per word on a page, and does that fit the manuscript?

Asked by the controller after RemoteFox (26 Oct: "jak by muselo být kolo nastaveno či používáno, aby se tohle
objevovalo"). I219 / I220: the number of e (and of i in the a family) per word moves with the page, i.e. with the
configuration of the wheel. His axiom: the scribe adds nothing; e and i come from the wheel through the algorithm.
So the question runs backwards: which machines move the number of e / i between settings as much as the manuscript
moves it between pages, and which setting does each page then need?

Machines  wave 1 of geo_readback (locked, imported, not changed): every Batch (unit letter / verbose x shape x piece
          x step) x direction (cw / ccw) x sense of the discs, written by geo_readback.forward (its letter_output is
          wrapped in an lru_cache in this process only: the same function, called millions of times). Shape ruler
          writes exactly as thread (forward takes the first line only; the second side of the ruler is for reading),
          so ruler is left out; the sense of the discs moves nothing under step none, so step none is written once.
          Settings: the state at the start of the page, held for the whole page (no sign inside the page): beak
          sigma (68 positions; places 1-17 are sigma 0-16) and origin of the alphabet (17). Grids: beak = sigma
          0..67 at origin 0 (the main one; the ring4 / order rules reach every sigma); place = sigma 0..16 at origin
          0 (the rule place, his "místo řady 1-17"); pair = PAIR_SETTINGS (sigma, origin) drawn from the 1156 (a
          block's two signs). Clean writing (no foreign units, no slips): a share F of foreign units would dilute
          the setting's effect by about (1 - F).
Text      Latin of box.sources.corpora, folded to the 17 classes of the row (geo_readback.fold); every setting gets
          its own chunk (a page of its own content), the same chunk for every machine. Letter unit: the plain text
          runs across the cipher words, every cipher word is cut at the length (in reading units) of a word of
          hands 2 and 3 in their order (geo_readback's plant shape); verbose: a letter is a word. WORDS words a page.
Measure   exactly the measure of I219 / I220 (f66r_column_e): e = e_state_mark.parse(written).total, key = its
          skeleton; i = the number of i of the a family (ai+n) as i_state_mark, key = the word with the run blanked.
          The machine's units are joined into a string (ch is e e in the canon, a bench e X e; parse counts them as it
          counts the manuscript's ch / bench). sigma = f66r_column_e.page_sigma: the sd of the true page means of the
          excess per word over the key's mean, sqrt(var of the page means - mean sampling variance); for the
          machine a "page" is a setting. Beside: the same without a key (the raw number per word), for both.
          Manuscript: hands 2 and 3 (I220 holds there), hand 1 beside; his reading where it exists, else ZL.
Sieve     (step 1, the main output) a machine fits a hand when sigma_e and sigma_i are both within BAND x the hand's;
          under it the setting does not move the count, over it the setting moves it more than the manuscript.
Inverse   (step 2, only for machines whose sigma_e is within the band for hands 2 and 3; i cannot be, see the
          printout) per page of hands 2 and 3 with >= MIN_PAGE_E tokens, in book order: x = the page's mean e excess;
          the setting = argmin |x + c - mu(s)| over the 68 beak settings (maximum likelihood with a common variance;
          mu(s) = the machine's mean excess at s from step 1; c one offset per hand, the one that fits all its pages
          best, because the hand's baseline is its own pages, not every setting). (a) step = mean circular distance
          of the settings of adjacent pages; z = (null mean - step) / null sd (positive = smaller steps than chance).
          (b) f66r: the lines grouped by the sign of the column (the place rule: the beak on the sign's place); the
          group's setting from its e excess against the sign's place, circular distance on the 17 places; descriptive
          (f66r_column_e: the column is seen only from 6 x sigma).
Null      the pages' excesses permuted among the pages of the hand (NULL_DRAWS); f66r: the signs permuted.
Control   box.control, registered before anything is measured: plant walk = hand-shaped pages written by the machine
          at settings walking +-2 positions a page (every page its own Latin chunk), plant random = the same pages at
          settings drawn uniformly. K1 plant walk median z >= 3; K2 plant random z >= 3 in at most 0.1; K3 plant walk
          recovery (mean distance of the estimated to the true setting against the truth permuted) median rz >= 3.
What is merged   bench orders and s / r / d of sh (e_state_mark.parse counts the e of every reading alike); the
          plain letters into the 17 classes of the row (geo_readback).
Changes   30 Oct 2026 (battery, phase 3a): the hands, their word lengths and the language baseline of f66r from the
          battery's setting (transcription; e and i are counted on the written EVA form, so the battery leaves the
          analysis out under another alphabet profile); every row, its null, the pair settings, the choice of the
          plant machines, every plant (per machine and replicate) and the gate and f66r readouts from their own
          stream (box.control streams="row"; before, one stream for the plants and side_rng). The battery runs step 1
          with one worker (two would take both slots of the machine); step 1 draws nothing, pool.map keeps the
          order, so the numbers do not depend on the number of workers.

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/stranka/wheel_e_inverse.py > wheel_e_inverse_run.txt
"""

from __future__ import annotations

import sys
import math
import time
import random
import argparse
import functools
import statistics
import numpy as np
import multiprocessing
from box.wheel import readback
from box.language import i_tokens
from box.plaintext import latin17
from analysis.stranka import f66r_column_e as fce

from box import result
from box import control
from box import sources
from dataclasses import dataclass
from concurrent.futures import ProcessPoolExecutor
from box.score.sigma_bands import BAND
from box.score.sigma_bands import HANDS
from box.score.sigma_bands import Token
from box.score.sigma_bands import i_raw
from box.score.sigma_bands import in_band
from box.score.sigma_bands import grid_sigmas
from box.score.sigma_bands import hand_lengths
from box.score.sigma_bands import latin_stream
from box.score.sigma_bands import tokens_of_pages
from box.score.sigma_bands import manuscript_sigmas
from box.score.sigma_bands import manuscript_tokens

COST = "heavy"
ALPHABET_AWARE = False
SEED = 2641
WORDS = 400
PAIR_SETTINGS = 68
BESIDE_HANDS = ("1",)
MIN_STEP2_E = 100
NULL_DRAWS = 999
PLANT_REPLICATES = 5
PLANT_MACHINES = 8
OFFSETS = np.linspace(-0.6, 0.6, 61)
WORKERS = 2
SHAPES = ("thread", "beak")

PREDICTION = """\
RemoteFox (the wheel set for the page writes the e and the i, I219 / I220): some machine moves both counts between
  settings as much as the manuscript moves them between pages; inverted, its settings of adjacent pages are small
  steps (6 Oct: "otáčeli stránkovým kolem o moc malý počet") and on f66r the setting from e / i meets the sign of
  the column.
Mine (the agent's, before any machine was measured; seen: the pieces of ring 3 and the a family on every ring,
  the manuscript's sigma_e 0.143 / 0.164 and sigma_i 0.155 / 0.149 of hands 2 / 3 from f66r_column_e_run.txt):
  i: no wave-1 machine can move it. Every a-family item with n on the wheel is aiin (ring 1 saiin opaiin, ring 3
  daiin aiin chedaiin, ring 4 aiin), so a family word of the machine always has two i: sigma_i = 0 for all, the
  sieve fails every machine on i. e: steps that move the beak within the word or after it (one, running, letter,
  length, wordlast, cipherlast, cipherclass) visit the whole wheel within a page and forget the setting: sigma_e
  under the band (< 0.07). Step none (a substitution held for the page) and quarter (the beak keeps its place,
  only the quarter changes) remember it: sigma_e of the raw count far over the band (rotating the alphabet over
  pieces with 0 to 3 e), sigma_e given the skeleton smaller, some of them inside the band. Step 2 runs on those;
  (a) I expect z under 3 (one number per page does not pin one of 68 settings; ties), (b) under resolution.
Gate (fixed here): step 2 runs on the machines whose sigma_e (beak grid, given the skeleton) is within the band for
  both hands 2 and 3; it uses e alone, because no machine can be within the band for i.
Rules (fixed here): holds z >= 3 per hand (the median z over the gate machines); K1 plant walk median z >= 3; K2
  plant random z >= 3 in at most 0.1 of its texts; K3 plant walk median rz >= 3 (the inversion finds the true
  settings); power 1.0 x the median excess of plant walk against each hand's null sd. A failed check: "under
  resolution", no "no"."""

RULE = control.Rule(
    holds="z >= 3",
    checks=(
        control.Check("K1", "plant walk", "z >= 3", "median"),
        control.Check("K2", "plant random", "z >= 3", "at most 0.1"),
        control.Check("K3", "plant walk", "rz >= 3", "median"),
    ),
    power=control.Power(effect="excess", sd="null sd", reference="plant walk", share=1.0),
    show=("pages", "step", "null mean", "null sd", "excess", "z", "rec", "rz"),
    prediction=PREDICTION,
    changes=__doc__.split("Changes   ")[1].split("\n\nRun from")[0],
)


@dataclass(frozen=True)
class Writer:
    """One wave-1 machine as far as writing goes: the batch, the direction of the alphabet, the sense of the discs."""

    batch: readback.Batch
    direction: int
    discs: str

    @property
    def machine(self) -> readback.Machine:
        return readback.Machine(self.batch, readback.Member(self.discs, "line", "place", "next", self.direction))

    def describe(self) -> str:
        b = self.batch
        sense = "" if b.step == "none" else f" {self.discs}"
        return f"{b.unit} {b.shape} {b.piece} {b.step} {'cw' if self.direction == 1 else 'ccw'}{sense}"


class Fixed:
    """A page with no sign inside it: the beak reset to sigma at the first word, the alphabet's origin held."""

    def __init__(self, sigma: int, origin: int, size: int) -> None:
        self.sigma, self.origin, self.size = sigma, origin, size

    def events(self, table, member) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        reset = np.full(self.size, -1)
        reset[0] = self.sigma
        return reset, np.zeros(self.size, dtype=np.int64), np.full(self.size, self.origin, dtype=np.int64)


def writers() -> list[Writer]:
    out = []
    for unit in readback.UNITS_IN:
        for shape in SHAPES:
            for piece in readback.PIECES:
                for step in readback.STEPS:
                    batch = readback.Batch(unit, shape, piece, step)
                    for direction in readback.DIRECTIONS:
                        for discs in readback.DISCS if step != "none" else ("12|34",):
                            out.append(Writer(batch, direction, discs))
    return out


def settings(rng: random.Random) -> tuple[list[tuple[int, int]], list[tuple[int, int]]]:
    beak = [(s, 0) for s in range(readback.NPOS)]
    every = [(s, o) for s in range(readback.NPOS) for o in range(latin17.NPLACE)]
    return beak, rng.sample(every, PAIR_SETTINGS)


def page_means(tokens: list[Token]) -> dict[object, float]:
    """Mean excess per page over the key's mean in the pooled tokens."""
    by_key: dict[object, list[int]] = {}
    for t in tokens:
        by_key.setdefault(t.key, []).append(t.value)
    means = {k: statistics.fmean(v) for k, v in by_key.items()}
    by_page: dict[object, list[float]] = {}
    for t in tokens:
        by_page.setdefault(t.page, []).append(t.value - means[t.key])
    return {p: statistics.fmean(xs) for p, xs in by_page.items()}


@dataclass
class Shared:
    table: readback.WheelTable
    chunks: list[list[int]]
    lengths: list[list[int]]
    beak: list[tuple[int, int]]
    pair: list[tuple[int, int]]


SHARED: Shared | None = None


def cache_writer() -> None:
    """forward calls geo_readback.letter_output by its module name; a cached copy of the same function, this process only."""
    if not hasattr(readback.letter_output, "cache_info"):
        readback.letter_output = functools.lru_cache(maxsize=None)(readback.letter_output)


def write(writer: Writer, table: readback.WheelTable, sigma: int, origin: int, chunk: list[int], lengths: list[int]) -> list[str]:
    """The machine writing one page at one setting: the cipher words as joined unit strings."""
    machine = writer.machine
    if writer.batch.unit == "verbose":
        words = readback.forward(Fixed(sigma, origin, len(lengths)), table, machine, [(letter,) for letter in chunk[: len(lengths)]])
    else:
        words = readback.forward(Fixed(sigma, origin, len(lengths)), table, machine, [(letter,) for letter in chunk], lengths=lengths)
    return ["".join(word) for word in words]


def measure_writer(writer: Writer) -> dict:
    """Step 1 for one machine: sigma per grid, and mu_e(s) on the beak grid."""
    cache_writer()
    s = SHARED
    beak = {k: write(writer, s.table, sigma, origin, s.chunks[k], s.lengths[k]) for k, (sigma, origin) in enumerate(s.beak)}
    offset = len(s.beak)
    pair = {k: write(writer, s.table, sigma, origin, s.chunks[offset + k], s.lengths[offset + k]) for k, (sigma, origin) in enumerate(s.pair)}
    place = {k: beak[k] for k in range(latin17.NPLACE)}
    e_tok = tokens_of_pages(beak)[0]
    mu = page_means(e_tok)
    return {
        "writer": writer,
        "beak": grid_sigmas(beak),
        "place": grid_sigmas(place),
        "pair": grid_sigmas(pair),
        "mu": np.array([mu[k] for k in range(readback.NPOS)]),
        "units per word": statistics.fmean(len(w) for words in beak.values() for w in words),
    }


def circular(a: np.ndarray, b: np.ndarray, n: int) -> np.ndarray:
    d = np.abs(np.asarray(a) - np.asarray(b)) % n
    return np.minimum(d, n - d)


def invert(xs: np.ndarray, mu: np.ndarray) -> np.ndarray:
    """The maximum likelihood setting of every page, with the one offset c that fits the hand's pages best."""
    cost = [float(np.min((xs[:, None] + c - mu[None, :]) ** 2, axis=1).sum()) for c in OFFSETS]
    c = OFFSETS[int(np.argmin(cost))]
    return np.argmin((xs[:, None] + c - mu[None, :]) ** 2, axis=1)


def step_measure(data, rng: random.Random) -> dict:
    """(a): mean circular distance of the settings of adjacent pages, against the excesses permuted among the pages."""
    xs, mu, truth = data
    xs = np.asarray(xs, dtype=float)
    est = invert(xs, mu)
    real = float(circular(est[1:], est[:-1], readback.NPOS).mean())
    nrng = np.random.default_rng(rng.randrange(2**32))
    nulls = np.array([float(circular(p[1:], p[:-1], readback.NPOS).mean()) for p in (nrng.permutation(est) for _ in range(NULL_DRAWS))])
    mean, sd = float(nulls.mean()), float(nulls.std(ddof=1))
    out = {"pages": len(xs), "step": real, "null mean": mean, "null sd": sd, "excess": mean - real, "z": (mean - real) / sd if sd else math.nan, "rec": math.nan, "rz": math.nan}
    if truth is not None:
        truth = np.asarray(truth)
        rec = float(circular(est, truth, readback.NPOS).mean())
        rnull = np.array([float(circular(est, nrng.permutation(truth), readback.NPOS).mean()) for _ in range(NULL_DRAWS)])
        rsd = float(rnull.std(ddof=1))
        out.update({"rec": rec, "rz": (float(rnull.mean()) - rec) / rsd if rsd else math.nan})
    return out


def hand_pages(tokens: list[Token]) -> tuple[list[str], np.ndarray]:
    """The pages of a hand with >= MIN_STEP2_E e tokens in book order and their mean e excess."""
    order = list(dict.fromkeys(t.page for t in tokens))
    means = page_means(tokens)
    count = {p: 0 for p in order}
    for t in tokens:
        count[t.page] += 1
    kept = [p for p in order if count[p] >= MIN_STEP2_E]
    return kept, np.array([means[p] for p in kept])


def plant_pages(writer: Writer, table: readback.WheelTable, walk: list[int], sizes: list[int], stream: list[int], lengths: list[int], rng: random.Random) -> np.ndarray:
    """Hand-shaped pages written at the given settings, each with a Latin chunk from a random place; their mean e excess."""
    pages, lat = {}, 0
    for p, (sigma, size) in enumerate(zip(walk, sizes)):
        page_lengths = [lengths[(lat + k) % len(lengths)] for k in range(size)]
        lat += size
        need = sum(page_lengths)
        at = rng.randrange(len(stream) - need)
        pages[p] = write(writer, table, sigma, 0, stream[at : at + need], page_lengths)
    means = page_means(tokens_of_pages(pages)[0])
    return np.array([means[p] for p in range(len(walk))])


def hand_sizes(tokens: list[Token], pages: list[str]) -> list[int]:
    count = {p: 0 for p in pages}
    for t in tokens:
        if t.page in count:
            count[t.page] += 1
    return [count[p] for p in pages]


def walk_of(n: int, rng: random.Random) -> list[int]:
    out = [rng.randrange(readback.NPOS)]
    for _ in range(n - 1):
        out.append((out[-1] + rng.randint(-2, 2)) % readback.NPOS)
    return out


def f66r_step(mu: np.ndarray, table: readback.WheelTable, rng: random.Random, setting: sources.Sources = sources.using()) -> dict:
    """(b): the setting of every sign group of f66r from its e excess against the sign's place (17 places)."""
    signed = fce.f66r_signed_lines()
    base = fce.baseline(setting.pages(language=fce.language_of("f66r", setting)), fce.VARIABLES["e"])
    lines = fce.lines_of(signed, fce.VARIABLES["e"])
    groups: dict[str, list[float]] = {}
    for line in lines:
        x = fce.excess(line, base)
        place = table.place_of(readback.mark_key(line.sign))
        if not math.isnan(x) and place is not None:
            groups.setdefault(line.sign, []).append(x)
    signs = [s for s, xs in groups.items() if len(xs) >= fce.MIN_LINES]
    if len(signs) < 3:
        return {"signs": len(signs), "dist": math.nan, "z": math.nan}
    xs = np.array([statistics.fmean(groups[s]) for s in signs])
    places = np.array([table.place_of(readback.mark_key(s)) for s in signs])
    est = invert(xs, mu[: latin17.NPLACE]) % latin17.NPLACE
    real = float(circular(est, places, latin17.NPLACE).mean())
    nrng = np.random.default_rng(rng.randrange(2**32))
    nulls = np.array([float(circular(est, nrng.permutation(places), latin17.NPLACE).mean()) for _ in range(NULL_DRAWS)])
    sd = float(nulls.std(ddof=1))
    return {"signs": len(signs), "dist": real, "z": (float(nulls.mean()) - real) / sd if sd else math.nan}


def fmt(x: float) -> str:
    return "  nan" if math.isnan(x) else f"{x:.3f}"


def main() -> None:
    argparse.ArgumentParser(description=__doc__.split("\n\n")[0]).parse_args()
    measure_all(sources.using(), WORKERS)


def run(setting: sources.Sources) -> result.Result:
    """The battery: step 1 (the sieve: machines under / in / over the band) and step 2 (z per hand over the gate machines)."""
    found = measure_all(setting, 1)
    results, ms, gate = found["results"], found["ms"], found["gate"]
    band = {var: {word: sum(all(in_band(r["beak"][var], ms[h][var]) == word for h in HANDS) for r in results) for word in ("under", "in", "over")} for var in ("e", "i")}
    both = sum(all(in_band(r["beak"][v], ms[h][v]) == "in" for h in HANDS for v in ("e", "i")) for r in results)
    numbers = [result.Number("machines", len(results), "", "strojů vlny 1")]
    for var in ("e", "i"):
        numbers += [result.Number(f"sigma {var} {h}", ms[h][var], "", f"σ_{var} rukopisu, ruka {h}") for h in HANDS]
        numbers += [result.Number(f"{var} {word}", n, "", f"strojů s σ_{var} {label} pásma v obou rukou") for word, n, label in ((w, band[var][w], {"under": "pod", "in": "v", "over": "nad"}[w]) for w in ("under", "in", "over"))]
    numbers += [result.Number("e and i in", both, "", "strojů v pásmu v `e` i `i`"), result.Number("gate", len(gate), "", "strojů v kroku 2")]
    control_run, verdict = found["run"], found["verdict"]
    sigmas = f"rukopis σ_e {' / '.join(result.czech(ms[h]['e']) for h in HANDS)}, σ_i {' / '.join(result.czech(ms[h]['i']) for h in HANDS)} (ruce {' / '.join(HANDS)})"
    sentence = f"Ze {len(results)} strojů vlny 1 má σ_i pod pásmem {band['i']['under']}, v pásmu {band['i']['in']}; σ_e pod {band['e']['under']}, v {band['e']['in']}, nad {band['e']['over']}; v `e` i `i` zároveň {both}; {sigmas}."
    if verdict is None:
        return result.Result(
            name="wheel_e_inverse",
            title="Které použití kola vyrobí stránkový počet `e` a `i`",
            question="Které nastavení kola píše kolik `e` (a `i`) na slovo, a sedí to na stránky rukopisu?",
            sentence=sentence + " Krok 2 neběžel: žádný stroj neprošel branou.",
            numbers=tuple(numbers),
            null="krok 2 neběžel",
            check=result.Check(None, "krok 2 neběžel, kontrola se nedělala."),
            verdict=result.NO if both == 0 else result.UNDECIDED,
            facts=("I224",),
            reads="zapsané EVA hlavní podoby slova (počet `e` vůči kostře, počet `i` v rodině `a`; profil abecedy se neuplatní), délky slov rukou pro tvar plantu; latina z box.sources.corpora",
            banner=found["banner"],
        )

    numbers += [result.Number(f"step z {h}", result.row_value(control_run, f"hand {h}", "z"), "", f"z kroku nastavení mezi sousedními stránkami, ruka {h}") for h in HANDS]
    walk_z, walk_rz = result.row_value(control_run, "plant walk", "z"), result.row_value(control_run, "plant walk", "rz")
    passed = result.control_passed(verdict)
    return result.Result(
        name="wheel_e_inverse",
        title="Které použití kola vyrobí stránkový počet `e` a `i`",
        question="Které nastavení kola píše kolik `e` (a `i`) na slovo, a sedí to na stránky rukopisu?",
        sentence=sentence + f" Krok 2 ({len(gate)} strojů): z kroku nastavení mezi sousedními stránkami {' / '.join(result.czech(result.row_value(control_run, f'hand {h}', 'z')) for h in HANDS)}.",
        numbers=tuple(numbers),
        null=f"přebytky stránek zamíchané mezi stránkami ruky ({NULL_DRAWS} losů)",
        check=result.Check(passed, f"stroj s nastavením, které jde po stránkách o ±2, má vyjít z ≥ 3 (medián z {result.czech(walk_z)}) a obrácení má najít pravá nastavení (rz {result.czech(walk_rz)}), náhodná nastavení ne" + (", prošla." if passed else ", neprošla: obrácení je pod rozlišením."), (result.Number("plant walk z", walk_z, "", "z zasazené chůze"), result.Number("plant walk rz", walk_rz, "", "rz nalezení pravých nastavení")), bounds=result.control_bounds(control_run)),
        verdict=result.from_control(verdict.word),
        facts=("I224",),
        reads="zapsané EVA hlavní podoby slova (počet `e` vůči kostře, počet `i` v rodině `a`; profil abecedy se neuplatní), délky slov rukou pro tvar plantu; latina z box.sources.corpora",
        banner=found["banner"],
    )


def measure_all(setting: sources.Sources, workers: int) -> dict:
    global SHARED
    hand_texts = {h: setting.pages(hands=h) for h in (*HANDS, *BESIDE_HANDS)}
    run = control.Control("wheel_e_inverse", RULE, step_measure, SEED, None, __file__, alphabet=setting.alphabet, streams="row")
    banner = sources.banner(*hand_texts.values())
    print(run.header(banner))

    print("\n" + "=" * 110 + "\nTHE MANUSCRIPT (sigma: sd of the true page means of the excess per word; raw = without a key)")
    ms = {h: manuscript_sigmas(manuscript_tokens(h, setting)) for h in (*HANDS, *BESIDE_HANDS)}
    for h, s in ms.items():
        print(f"  hand {h}: " + "  ".join(f"{k} {fmt(v)}" for k, v in s.items()) + ("  (beside)" if h in BESIDE_HANDS else ""))

    print("\n" + "=" * 110 + "\nTHE a FAMILY ON THE WHEEL (every item with ai+n, its number of i)")
    for ring in (1, 3, 4):
        found = sorted({(g.text, i_raw(g.text)) for g in sources.wheel.glyphs(ring) if i_tokens.FAMILY.search(g.text)})
        print(f"  ring {ring}: " + ", ".join(f"{t} ({n})" for t, n in found))

    table = readback.WheelTable.real()
    assert np.array_equal(table.lines("ruler")[0], table.lines("thread")[0]), "ruler writes as thread"
    beak, pair = settings(run.stream("pair settings"))
    lengths_all = hand_lengths(setting)
    need, lengths, at = [], [], 0
    for _ in range(len(beak) + len(pair)):
        chunk = [lengths_all[(at + k) % len(lengths_all)] for k in range(WORDS)]
        at += WORDS
        lengths.append(chunk)
        need.append(sum(chunk))
    stream = latin_stream(sum(need) + 200_000)
    chunks, pos = [], 0
    for n in need:
        chunks.append(stream[pos : pos + n])
        pos += n
    SHARED = Shared(table, chunks, lengths, beak, pair)
    machines = writers()
    print(f"\nSTEP 1: {len(machines)} writing machines (wave 1: unit {len(readback.UNITS_IN)} x shape {len(SHAPES)} (ruler = thread) x piece {len(readback.PIECES)} x step {len(readback.STEPS)} x direction 2 x discs 2, step none once), settings: beak {len(beak)}, place {latin17.NPLACE}, pair {len(pair)}; {WORDS} words a setting, Latin {pos} letters")

    results = []
    started = time.time()
    with ProcessPoolExecutor(max_workers=workers, mp_context=multiprocessing.get_context("fork")) as pool:
        for k, result in enumerate(pool.map(measure_writer, machines, chunksize=4), 1):
            results.append(result)
            if k % 20 == 0 or k == len(machines):
                spent = time.time() - started
                print(f"wheel_e_inverse step 1 {k}/{len(machines)} {result['writer'].describe()}  {100 * k // len(machines)}%  left {spent / k * (len(machines) - k) / 60:.1f} min", file=sys.stderr)

    report_step1(results, ms)
    gate = [r for r in results if all(in_band(r["beak"]["e"], ms[h]["e"]) == "in" for h in HANDS)]
    print(f"\nGATE (fixed in the registration): sigma_e on the beak grid within {BAND[0]} to {BAND[1]} x hands 2 and 3: {len(gate)} machines")
    for r in gate:
        print(f"  {r['writer'].describe():42} sigma_e {fmt(r['beak']['e'])}  sigma_i {fmt(r['beak']['i'])}")
    found = {"run": run, "verdict": None, "banner": banner, "results": results, "ms": ms, "gate": gate}
    if not gate:
        print("\nSTEP 2 not run: no machine passed the gate.")
        return found
    found["verdict"] = step2(run, gate, ms, table, stream[pos:], lengths_all, setting)
    return found


def report_step1(results: list[dict], ms: dict) -> None:
    ref = {h: ms[h] for h in HANDS}
    print("\n" + "=" * 110 + "\nSTEP 1: SIGMA PER MACHINE (beak grid; median [min max] over direction and discs), against hands 2 / 3")
    print(f"  manuscript: e {fmt(ref['2']['e'])} / {fmt(ref['3']['e'])}  e raw {fmt(ref['2']['e raw'])} / {fmt(ref['3']['e raw'])}  i {fmt(ref['2']['i'])} / {fmt(ref['3']['i'])}  i raw {fmt(ref['2']['i raw'])} / {fmt(ref['3']['i raw'])}")
    print(f"  {'unit shape piece step':34}{'n':>3}{'sigma_e':>24}{'e raw':>24}{'sigma_i':>10}{'i raw':>24}{'e place':>10}{'e pair':>10}{'units/w':>9}")
    by_batch: dict[readback.Batch, list[dict]] = {}
    for r in results:
        by_batch.setdefault(r["writer"].batch, []).append(r)

    def cell(xs: list[float]) -> str:
        xs = [x for x in xs if not math.isnan(x)]
        return "nan" if not xs else f"{statistics.median(xs):.3f} [{min(xs):.3f} {max(xs):.3f}]"

    def med(xs: list[float]) -> str:
        xs = [x for x in xs if not math.isnan(x)]
        return "  nan" if not xs else f"{statistics.median(xs):.3f}"

    for batch, rs in by_batch.items():
        name = f"{batch.unit} {batch.shape} {batch.piece} {batch.step}"
        print(f"  {name:34}{len(rs):>3}{cell([r['beak']['e'] for r in rs]):>24}{cell([r['beak']['e raw'] for r in rs]):>24}{med([r['beak']['i'] for r in rs]):>10}{cell([r['beak']['i raw'] for r in rs]):>24}{med([r['place']['e'] for r in rs]):>10}{med([r['pair']['e'] for r in rs]):>10}{statistics.fmean(r['units per word'] for r in rs):>9.2f}")

    print("\nSTEP 1: THE SIEVE (machines per family; under / in / over the band 0.5 to 2 x the hand's sigma, both hands; i: given the word)")
    for label, key in (("e (given the skeleton), beak grid", ("beak", "e")), ("e, place grid", ("place", "e")), ("e, pair grid", ("pair", "e")), ("e raw, beak grid", ("beak", "e raw")), ("i (given the word), beak grid", ("beak", "i")), ("i raw, beak grid", ("beak", "i raw"))):
        print(f"  {label}")
        var = key[1]
        for family, members in (("all", results), *((f"step {s}", [r for r in results if r["writer"].batch.step == s]) for s in readback.STEPS), *((f"unit {u}", [r for r in results if r["writer"].batch.unit == u]) for u in readback.UNITS_IN), *((f"piece {p}", [r for r in results if r["writer"].batch.piece == p]) for p in readback.PIECES)):
            counts = {"under": 0, "in": 0, "over": 0, "nan": 0, "mixed": 0}
            for r in members:
                words = {in_band(r[key[0]][var], ms[h][var]) for h in HANDS}
                counts[words.pop() if len(words) == 1 else "mixed"] += 1
            print(f"    {family:18} {len(members):>4}: under {counts['under']:>4}  in {counts['in']:>4}  over {counts['over']:>4}  mixed {counts['mixed']:>3}  nan {counts['nan']:>3}")
    both = [r for r in results if all(in_band(r["beak"]["e"], ms[h]["e"]) == "in" and in_band(r["beak"]["i"], ms[h]["i"]) == "in" for h in HANDS)]
    print(f"  machines within the band in e AND i for hands 2 and 3 (beak grid): {len(both)} of {len(results)}")


def step2(run: control.Control, gate: list[dict], ms: dict, table: readback.WheelTable, stream: list[int], lengths_all: list[int], setting: sources.Sources) -> control.Verdict:
    print("\n" + "=" * 110 + "\nSTEP 2: THE INVERSE (e alone)")
    hands = {h: hand_pages(manuscript_tokens(h, setting)["e"]) for h in HANDS}
    for h, (pages, xs) in hands.items():
        print(f"  hand {h}: {len(pages)} pages with >= {MIN_STEP2_E} e tokens, excess sd {xs.std(ddof=1):.3f}")
    chosen = gate if len(gate) <= PLANT_MACHINES else run.stream("plant machines").sample(gate, PLANT_MACHINES)
    sizes = hand_sizes(manuscript_tokens("3", setting)["e"], hands["3"][0])
    for r in chosen:
        for rep in range(PLANT_REPLICATES):
            plant_rng = run.stream("plant", r["writer"].describe(), rep)
            walk = walk_of(len(sizes), plant_rng)
            xs = plant_pages(r["writer"], table, walk, sizes, stream, lengths_all, plant_rng)
            run.candidate("plant walk", f"{r['writer'].describe()} #{rep}", (xs, r["mu"], walk))
            spread = [plant_rng.randrange(readback.NPOS) for _ in sizes]
            xs = plant_pages(r["writer"], table, spread, sizes, stream, lengths_all, plant_rng)
            run.candidate("plant random", f"{r['writer'].describe()} #{rep}", (xs, r["mu"], spread))
        print(f"  plants of {r['writer'].describe()} done", file=sys.stderr)

    for h, (pages, xs) in hands.items():
        gate_rng = run.stream("gate", h)
        zs = [step_measure((xs, r["mu"], None), gate_rng)["z"] for r in gate]
        print(f"  hand {h}: z over the {len(gate)} gate machines median {statistics.median(zs):+.2f} [{min(zs):+.2f} {max(zs):+.2f}]")
        best = gate[int(np.argmax(zs))]
        print(f"    settings of the machine with the largest z ({best['writer'].describe()}), page:sigma")
        print("    " + "  ".join(f"{p}:{s}" for p, s in zip(pages, invert(xs, best["mu"]))))
        median = gate[int(np.argsort(zs)[len(zs) // 2])]
        print(f"    the hand's row (the verdict): the machine with the median z, {median['writer'].describe()}")
        run.manuscript(f"hand {h}", (xs, median["mu"], None))

    print("\n  (b) f66r: the setting of every sign group from its e excess against the sign's place (descriptive)")
    f66_rng = run.stream("f66r")
    f66 = [f66r_step(r["mu"], table, f66_rng, setting) for r in gate]
    zs = [row["z"] for row in f66 if not math.isnan(row["z"])]
    if zs:
        print(f"    {f66[0]['signs']} signs with >= {fce.MIN_LINES} lines; z over the gate machines median {statistics.median(zs):+.2f} [{min(zs):+.2f} {max(zs):+.2f}]")
    else:
        print("    fewer than 3 signs on the row with enough lines")
    verdict = run.verdict()
    print(run.report(verdict))
    return verdict


if __name__ == "__main__":
    main()
