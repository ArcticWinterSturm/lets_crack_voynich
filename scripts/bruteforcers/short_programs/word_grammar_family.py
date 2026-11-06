"""
Does any grammar A:B:Z of a family read a page better than the best grammar of the same family reads a page whose units
were dealt among its words? (The family null asked for by the wheel's analyst 6 Nov 2026: the nearest false grammar is
only ~0.1 dW from the truth, so a grammar's own atoms are not enough.)

Question  over a sample of the wave's grammars (short_programs_wordgrammar.grammar_list), is the best grammar's fit to the
          page's words above what the best grammar of the same sample finds on texts with the units dealt among words?
Measure   flat dW: the words the flat reading reads (reading under the best setting per paragraph, no key, the cheap
          stage of scoring.py) on the text minus on the text's own atoms dealt among its words (reading.dealt_words, a
          fixed draw per text). It is I281's dW without the straightener (seconds instead of minutes); `--text plant`
          is its control on a grammar plant with the true grammar put into the sample.
Null      the family null: NULLS texts, each the page's atoms dealt among its words (the same units, freedom and
          lengths), every one through the same sample, its own atoms drawn the same way; the statistic is the family's
          best flat dW per text. Verdict: the page's best above every null's best (and the z over them). `--atoms
          positional`: the units dealt only within their place in the word (first, middle, last, a word's only unit),
          for the null texts and for every text's own atoms: the starts and ends of words stay, only their joining goes.
Then      the best TOP grammars of the page through scoring.score_program (dW, dV against the atoms, I281) and their
          straightened reading in Latin (the first paragraph); a grammar in the band of one role (ROLE_BAND) also its
          roles alone as programs without a grammar (which step of the word carries the fit). Beside it the page's
          babble (neighbouring words the same, or one unit apart) and how much of it each grammar reads.
Merges    the 17 classes of the plain text (latin17); units as the wheel's.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/word_grammar_family.py --page f58r --sample 96 --workers 2 > results/<dir>/word_grammar_family_f58r_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/word_grammar_family.py --text plant --sample 96 --workers 2 > results/<dir>/word_grammar_family_plant_run.txt
"""

from __future__ import annotations

import time
import random
import argparse
import statistics
import multiprocessing

import numpy as np

from vm2 import core
from box import report
from box import sources
from vm2 import lattices
from box.control import streams
from box.battery import models
from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import scoring as sc
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import word_grammar as wg
from bruteforcers.short_programs import word_grammar_control as wc
from bruteforcers.short_programs import short_programs_wordgrammar as wave

SEED = 5806
NULLS = 4
TOP = 3
LATIN_WORDS = 30
PLANT = wc.TRUE_GRAMMARS[0]
PLANT_SEED = 51
WHOLE_GRAMMAR = 0.6
ROLE_BAND = (0.2, 0.6)
PREDICTION = """\
Prediction and bands (written before the run; the wheel's analyst 6 Nov 2026, from word_grammar_control.py: the true
grammar +0.6 to +0.9 over its atoms, a grammar sharing one role with the writing program +0.2 to +0.45):
- dW >= +0.6 over the atoms (full record) and the family's flat best above the family null: a candidate for a whole
  grammar; the best three in Latin.
- +0.2 to +0.45 (to below +0.6): one role may fit; a trace, not a finding. Its roles alone are scored; a role that alone
  gives nearly the same dW is the step of the word that fits.
- below +0.2: nothing.
Plant (--text plant): the true grammar is the family's best, above every null text's best, dW >= +0.6.
Manuscript: as I281, nothing in the band of a whole grammar is the expected answer."""

_WORKER: dict = {}


def main() -> None:
    args = parse_args()
    started = time.perf_counter()
    print(sources.banner(sources.page(args.page)), flush=True)
    names = sample_of(args.sample, args.text == "plant")
    print(
        f"text {args.text}, page {args.page}, {len(names)} grammars of the wave's list, {NULLS} null texts,"
        f" atoms dealt {args.atoms}",
        flush=True,
    )
    print(PREDICTION, flush=True)
    progress = report.Progress(report.job_name(), total=len(names) * 2, part="family", unit="prog")
    with multiprocessing.Pool(args.workers, init_worker, (args.page, args.text, args.atoms)) as pool:
        rows = []
        for row in pool.imap_unordered(flat_row, names):
            rows.append(row)
            progress.advance(1, row["program"])
        print_family(rows)
        print_babble(_babble_of(args.page, args.text))
        best = sorted(rows, key=lambda r: -r["dW"][0])[:TOP]
        for got in pool.imap(full_row, [r["program"] for r in best]):
            print_full(got)
            progress.advance(len(names) / TOP, got["program"])
    progress.finish()
    print(f"\n{time.perf_counter() - started:.0f} s", flush=True)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("--page", default="f58r")
    p.add_argument("--text", choices=("manuscript", "plant"), default="manuscript")
    p.add_argument("--sample", type=int, default=96, help="grammars drawn from the wave's list")
    p.add_argument("--workers", type=int, default=2)
    p.add_argument(
        "--atoms",
        choices=("free", "positional"),
        default="free",
        help="units dealt among words anywhere or within place",
    )
    return p.parse_args()


def sample_of(n: int, with_plant: bool) -> list[str]:
    """n grammars of the wave's list drawn by a fixed seed; on a plant the true grammar replaces the first."""
    names, _ = wave.grammar_list()
    chosen = random.Random(SEED).sample(names, min(n, len(names)))
    if with_plant and PLANT not in chosen:
        chosen[0] = PLANT
    return chosen


def init_worker(page: str, text: str, atoms: str = "free") -> None:
    """The texts (the page or the plant, and the NULLS dealt texts) and each one's own atoms, built once."""
    ctx = wg.context(page)
    if text == "plant":
        ctx = ctx.with_page(plant_sections(ctx))
    deal = rd.dealt_words if atoms == "free" else positional_dealt
    rng = streams.rng(SEED, "family", page, text, atoms)
    texts = [ctx.sections] + [[deal(s, rng) for s in ctx.sections] for _ in range(NULLS)]
    pairs = []
    for sections in texts:
        dealt = [deal(s, rng) for s in sections]
        pairs.append((ctx.with_page(sections), ctx.with_page(dealt)))
    _WORKER.update(ctx=ctx, pairs=pairs)


def positional_dealt(section: list, rng: random.Random) -> list:
    """
    The atoms of a paragraph dealt among its words within their place in the word: first atoms among first places,
    last among last, middle among middle, the words of one atom among themselves. Every word keeps its number of
    atoms and the paragraph its inventory of starts and ends; what goes is which start, middle and end make one word.

    Raises:
        ValueError: No deal in rd.DEAL_TRIES whose words all fit the core.
    """
    atoms = [rd.atoms_of(word) for word in section]
    slots = [place_of(i, len(word)) for word in atoms for i in range(len(word))]
    for _ in range(rd.DEAL_TRIES):
        pools = {
            kind: [a for word in atoms for i, a in enumerate(word) if place_of(i, len(word)) == kind]
            for kind in set(slots)
        }
        for pool in pools.values():
            rng.shuffle(pool)
        taken = {kind: iter(pool) for kind, pool in pools.items()}
        out = [[tuple(next(taken[place_of(i, len(word))]) for i in range(len(word)))] for word in atoms]
        if all(lattices.Graph.of((word[0],)).end <= core.MAXNODE for word in out):
            return out
    raise ValueError(f"no positional deal fits {core.MAXNODE} nodes a word in {rd.DEAL_TRIES} tries")


def place_of(i: int, length: int) -> str:
    if length == 1:
        return "only"
    return "first" if i == 0 else "last" if i == length - 1 else "middle"


def plant_sections(ctx: wg.Context) -> list:
    """A valid draw of the plant's grammar with the scribe's slips (the realistic control of word_grammar_control.py)."""
    program = wg.program_named(PLANT)
    book = ctx.book(program)
    plain = pl.latin_letters(8000)[(PLANT_SEED * wc.TEXT_STEP) % wc.TEXT_ROOM :]
    settings, permutation = pl.valid_draw(book, plain, PLANT_SEED, program.walk)
    units = pl.UnitsOfPage.of(ctx.sections)
    shape = pl.lengths_of(ctx.sections)
    return wg.write(ctx.universe, book, settings, shape, plain, PLANT_SEED, wc.ERRORS, units, permutation).sections


def flat_row(name: str) -> dict:
    """Flat dW of one grammar on the text and on every null text, each against its own atoms."""
    program = wg.program_named(name)
    book = _WORKER["ctx"].book(program)
    if not (book >= 0).any():
        return {"program": name, "dW": [0.0] * (NULLS + 1), "words": [0.0] * (NULLS + 1)}

    dw, words = [], []
    for text, atoms in _WORKER["pairs"]:
        a, b = flat_words(text, book, program), flat_words(atoms, book, program)
        dw.append(round(a - b, 4))
        words.append(round(a, 4))
    return {"program": name, "dW": dw, "words": words}


def flat_words(ctx: wg.Context, book: np.ndarray, program: wg.GrammarProgram) -> float:
    """The share of the words the flat reading reads (the best setting per paragraph)."""
    reading = sc.flat_reading(ctx, book, program, ctx.reader(program))
    total = sum(len(s) for s in ctx.sections)
    return sum(w is not None for s in reading.sections for w in s) / max(1, total)


def print_family(rows: list[dict]) -> None:
    text = [r["dW"][0] for r in rows]
    nulls = [max(r["dW"][k] for r in rows) for k in range(1, NULLS + 1)]
    best = max(rows, key=lambda r: r["dW"][0])
    print("\nflat dW per grammar (text, then the null texts):", flush=True)
    for r in sorted(rows, key=lambda r: -r["dW"][0])[:12]:
        nulls_of = " ".join(f"{x:+.3f}" for x in r["dW"][1:])
        print(f"  {r['program']:56s} text {r['dW'][0]:+.3f} (words {r['words'][0]:.3f})  nulls {nulls_of}", flush=True)
    spread = statistics.pstdev(nulls) or 1e-9
    print(
        f"\nfamily of {len(rows)}: text best {max(text):+.3f} ({best['program']}), median {statistics.median(text):+.3f}"
        f"\nnull texts' best {' '.join(f'{x:+.3f}' for x in nulls)}; text best - max null {max(text) - max(nulls):+.3f},"
        f" z {(max(text) - statistics.mean(nulls)) / spread:+.1f}"
        f"\nverdict: {'above the family null' if max(text) > max(nulls) else 'not above the family null'}",
        flush=True,
    )


def _babble_of(page: str, text: str) -> dict:
    ctx = wg.context(page)
    if text == "plant":
        ctx = ctx.with_page(plant_sections(ctx))
    pairs = babble_pairs(ctx.sections)
    return {kind: len(found) for kind, found in pairs.items()} | {"words": sum(len(s) for s in ctx.sections)}


def babble_pairs(sections: list) -> dict[str, list[tuple[int, int]]]:
    """Neighbouring words (paragraph, index of the first) written the same, or one unit apart (first spellings)."""
    out: dict[str, list[tuple[int, int]]] = {"same": [], "one unit": []}
    for k, section in enumerate(sections):
        units = [tuple("".join(u[0][0]) for u in word[0]) for word in section]
        for i in range(len(units) - 1):
            if units[i] == units[i + 1]:
                out["same"].append((k, i))
            elif one_unit_apart(units[i], units[i + 1]):
                out["one unit"].append((k, i))
    return out


def one_unit_apart(a: tuple[str, ...], b: tuple[str, ...]) -> bool:
    """One unit changed, put in or left out."""
    if len(a) == len(b):
        return sum(x != y for x, y in zip(a, b)) == 1
    short, long = (a, b) if len(a) < len(b) else (b, a)
    if len(long) - len(short) != 1:
        return False
    return any(long[:i] + long[i + 1 :] == short for i in range(len(long)))


def print_babble(counts: dict) -> None:
    print(
        f"\nbabble of the text: {counts['words']} words, neighbours the same {counts['same']}, one unit apart"
        f" {counts['one unit']}",
        flush=True,
    )


def full_row(name: str) -> dict:
    """
    I281's record of one grammar on the text, its straightened reading in Latin, the babble it reads; in the band of one
    role, its roles alone as programs.
    """
    ctx = _WORKER["pairs"][0][0]
    program = wg.program_named(name)
    record, stage = sc.score_program(ctx, program)
    numbers = wc.numbers_of(record)
    latin = ""
    babble = {}
    if stage.got is not None:
        mapping = np.asarray(record["mapping"])
        words = stage.got.reading.sections[0][:LATIN_WORDS]
        latin = " ".join("-" if w is None else "".join(models.LATIN[mapping[x]] for x in w) for w in words)
        read = stage.got.reading.sections
        for kind, found in babble_pairs(ctx.sections).items():
            both = sum(read[k][i] is not None and read[k][i + 1] is not None for k, i in found)
            babble[kind] = f"{both} of {len(found)}"
    roles = {}
    if numbers["dW_atoms"] is not None and ROLE_BAND[0] <= numbers["dW_atoms"] < ROLE_BAND[1]:
        for label, role in zip("ABZ", program.roles):
            alone = program.part(role)
            got, _ = sc.score_program(ctx, alone)
            roles[f"{label} {alone.name}"] = wc.numbers_of(got)
    return {"program": name, "describe": program.describe(), "latin": latin, "babble": babble, "roles": roles} | numbers


def print_full(got: dict) -> None:
    print(
        f"\n{got['program']}\n  {got['describe']}\n  V {wc.fmt(got['V'], 1)}  words {wc.fmt(got['words'], 3)}"
        f"  dW {wc.fmt(got['dW_atoms'], 3)}  dV {wc.fmt(got['dV_atoms'], 0)}"
        + (f"  dropped {got['dropped']}" if got["dropped"] else "")
        + f"\n  babble read (both words): {got['babble'] or '-'}"
        + f"\n  Latin, paragraph 1: {got['latin'] or '-'}",
        flush=True,
    )
    for role, numbers in got["roles"].items():
        print(
            f"  role alone {role:44s} words {wc.fmt(numbers['words'], 3)}  dW {wc.fmt(numbers['dW_atoms'], 3)}"
            f"  dV {wc.fmt(numbers['dV_atoms'], 0)}"
            + (f"  dropped {numbers['dropped']}" if numbers["dropped"] else ""),
            flush=True,
        )


if __name__ == "__main__":
    main()
