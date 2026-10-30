"""
Setting markers in the manuscript: is a unit at a fixed place of the line or word written by the scribe as a mark of
the wheel's setting rather than by the wheel? (RemoteFox, 22 Oct 2026, explicitly "I don't say it is so, but it can
be and we must count with it": the first unit of a line, or the first or last unit of a word, is a MARKER; the scribe
either copies it from the wheel's current setting (state) or picks it pseudorandomly and sets the wheel by it
(pseudorandom). The wheel itself never writes such a unit.)

Question  for each position P (line_first: the first unit of a line; word_first: the first unit of a word that has
          a word before it in the line; word_last: the last unit of a word of two or more units) two things:
          (a) independence of the PREVIOUS context: I(X; previous), X the unit at P;
          (b) the marker determines what FOLLOWS: I(X; following).
          A pseudorandom marker: (a) about zero AND (b) above zero. A state marker: (a) above zero (the state it
          copies came from what was written before) and (b) above zero. Text without a marker: both as the language
          and the machine give, i.e. (a) and (b) above zero in a text with word structure. So the test separates
          "pseudorandom" from "state or no marker"; state and no marker it cannot tell apart, and a state marker of a
          setting that is itself random at P (a fresh turn per line) is a pseudorandom marker by construction.
Features  previous / following, symbols pooled per position:
          line_first  prev: last symbol of the line before on the page (prev_last), its first symbol (prev_first),
                      every symbol of it (prev_all); next: the rest of word 1 (rest_w1), first symbols of words 3..
                      (first3), every symbol of words 3.. (all3) (first3 and all3 as line_start_state.py)
          word_first  prev: last symbol of the word before (prev_last = the seam), its first symbol (prev_first),
                      every symbol of it (prev_all); next: the rest of the word (rest), every symbol of the next word
                      (next_all)
          word_last   prev: the symbol before X (penult), the rest of the word (rest), the last symbol of the word
                      before (prev_last); next: the first symbol of the next word (next_first = the seam), every
                      symbol of the next word (next_all)
Measure   mutual information in bits over the pooled pairs (line_start_state.mi), minus the mean of NULL_DRAWS nulls
          (excess), z against the nulls' spread.
Nulls     permute X among positions of the same stratum, every context left in place: page = within (page, place:
          line_first first line of a paragraph or not, words the place in the line 1, 2, 3, 4+); holds the page
          (topic, a page's setting, a hand's habits) and the place in the line. For (b) also both = within (page,
          class of the symbol before the following context: line_first the last symbol of word 1 as
          line_start_state's null both, word_first the last symbol of the word before, i.e. the seam into X held);
          word_last's next context starts with the seam itself, so it has only the page null. The seam is NOT held
          in (a): for word_first (a) IS the seam (the seam is strong in the manuscript; read it as such).
Verdict   per position (pre-registered): a = some previous feature with excess > 0 and z > Z; b = some following
          feature with excess > 0 and z > Z over every null of (b). pseudorandom = not a and b; driven (state marker
          or none) = a and b; nothing = not b.
Reading   the canon through sieve_targets.coarse_word (canon_alphabet.unit_readings, canonical reading, benches one
          symbol), as line_start_state.read; hooks off, and on (rs: a bare r and s one symbol, canon rule 6; bn: the
          a-family i-chain before n merged and n = i n). The letters layer is taken off every stack: the extra glyph
          of a line stays on its first word (it is written there). The ZL transcription; with --reading remotefox
          RemoteFox's own readings of the pages he has read in its place.
Text      ONLY the pages f66r, f49v, f58r, f85r1, f85r2 (RemoteFox 22 Oct 2026: "don't analyse the whole text, keep to
          these longer pages"), every paragraph line of each, each page alone and the five together, under every
          stack of metrics.STACKS; lines in the corpus's order on each page.
Check     planted texts of sieve_grammar.generate in the SHAPE OF EACH PAGE SET (its lines and words per line), latin,
          nulls F 0.3 inside words, the generator's 4 % scribe errors, program in2sign twin out4spoke, drivers line
          k1, word k1, prevword k1, each without a marker and with every marker x mode (sieve_grammar Setting),
          PLANT_REPS texts each, then transcription errors 3 % and r <-> s, i n <-> n swaps at 25 %
          (line_start_state.garble). Must read pseudorandom: a pseudorandom plant at P. Must not: a state plant at P
          where the driver carries the state from unit to unit (line_first: line; word_first, word_last: word,
          prevword), and a plant without a marker at word_first or word_last. A position of a page set is
          distinguishable when the first read pseudorandom in >= POWER and the second in <= FALSE; otherwise the
          manuscript's verdict there is printed as INDISTINGUISHABLE.
What RemoteFox said vs what the agent added: RemoteFox said the three positions and the two modes (copy the setting,
or pick and set by it), and to keep to the five pages. The agent chose the features, the nulls, Z = 3, POWER and
FALSE, the plant program and drivers, the row signs as the pseudorandom alphabet (sieve_grammar.ROW_SIGNS) and that
a state marker is the row item at the turn.

Source of the text: default ZL; --reading remotefox puts RemoteFox's readings of the pages he has read from the scan
(page_readings.READ_BY_REMOTEFOX) in place of ZL (corpus.use_reading).
Randomness (page_seed): every page set draws its check, plants and manuscript nulls from its own streams, so a
page's numbers do not move when another page's text changes.
Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/marker_position.py > marker_position_run.txt
(--plant-reps N: more texts per plant in the check; --sets five: only the five pages together)
"""

from __future__ import annotations

import sys
import random
import argparse
import dataclasses
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import corpus  # noqa: E402
import metrics  # noqa: E402
import sieve_grammar as sg  # noqa: E402
import line_start_state as ls  # noqa: E402
import page_seed  # noqa: E402

Word = tuple[str, ...]

POSITIONS = ("line_first", "word_first", "word_last")
PREV = {"line_first": ("prev_last", "prev_first", "prev_all"), "word_first": ("prev_last", "prev_first", "prev_all"), "word_last": ("penult", "rest", "prev_last")}
NEXT = {"line_first": ("rest_w1", "first3", "all3"), "word_first": ("rest", "next_all"), "word_last": ("next_first", "next_all")}
NEXT_NULLS = {"line_first": ("page", "both"), "word_first": ("page", "both"), "word_last": ("page",)}
PAGES = ("f66r", "f49v", "f58r", "f85r1", "f85r2")
PAGE_SETS = tuple((p,) for p in PAGES) + (PAGES,)
HOOKS = ((False, False), (True, True))
NULL_DRAWS = 200
Z = 3.0
SEED = 13
PLANT_DRIVERS = (("line", 1), ("word", 1), ("prevword", 1))
PLANT_F = 0.3
PLANT_REPS = 6
POWER = 0.8
FALSE = 0.2
CARRIES = {"line_first": ("line",), "word_first": ("word", "prevword"), "word_last": ("word", "prevword")}


@dataclasses.dataclass
class Line:
    words: list[Word]
    opens: bool
    start_ok: bool = True


Page = list[Line]


def main() -> None:
    global PLANT_REPS, PAGE_SETS
    corpus.reading_from_argv()
    args = argparse.ArgumentParser(description="Setting markers on the five pages.")
    args.add_argument("--plant-reps", type=int, default=PLANT_REPS, help="texts per plant in the check")
    args.add_argument("--sets", choices=("all", "five"), default="all", help="five: only the five pages together")
    opts = args.parse_args()
    PLANT_REPS = opts.plant_reps
    if opts.sets == "five":
        PAGE_SETS = (PAGES,)
    print("SETTING MARKERS ON FIVE PAGES (RemoteFox 22 Oct 2026: only these longer pages, not the whole text): " + ", ".join(PAGES))
    print("  each page alone and the five together. For each position X, (a) I(X; previous context) and (b) I(X; following")
    print(f"  context), excess in bits over the nulls (page = within page x place; both = page x the symbol before the following")
    print(f"  context, for b), z; {NULL_DRAWS} draws. a = some previous feature excess > 0, z > {Z}; b = some following feature")
    print(f"  excess > 0, z > {Z} over every null of b. verdict: pseudorandom = not a and b; driven (state marker or no marker) =")
    print("  a and b; nothing = not b.")
    print(f"  Distinguishable (per page set and position, from the check in the shape of that page set, {PLANT_REPS} texts per plant):")
    print(f"  pseudorandom plants at the position read pseudorandom in >= {POWER:.0%} AND plants that must not read pseudorandom do")
    print(f"  in <= {FALSE:.0%}; otherwise the manuscript's verdict there is INDISTINGUISHABLE.")
    print("PREDICTION (written before the numbers): on one page (100-400 words, 20-40 lines) line_first is indistinguishable")
    print("  everywhere (20-40 lines are too few for z > 3 from one symbol); word_first and word_last are distinguishable on")
    print("  f58r, f66r, f85r1 and the five together, maybe not on f49v and f85r2 (under 150 words). Where distinguishable the")
    print("  manuscript reads driven at word_first (the seam) and word_last (the end hangs on the rest of the word): no")
    print("  pseudorandom marker at a word position; line_first indistinguishable even on the five together.")

    print("\nCHECK (planted texts in the shape of each page set, program in2sign twin out4spoke, latin, F 0.3, scribe errors 4 %,")
    print("  transcription errors 3 %, r/s and n/in swaps 25 %; drivers line, word, prevword k1; each plant without a marker and")
    print("  with every marker x mode; per page set, position and plant class the share read pseudorandom):")
    distinguishable = {}
    for pages in PAGE_SETS:
        distinguishable.update(check(pages))

    print("\nMANUSCRIPT (" + ("ZL" if corpus.READING == "zl" else "RemoteFox's readings of the pages he has read, ZL elsewhere,") + " through the canon):")
    verdicts: dict[tuple[str, str], list[str]] = {}
    for pages in PAGE_SETS:
        name = "+".join(pages) if len(pages) > 1 else pages[0]
        rng = page_seed.np_rng(SEED, page_seed.scope(pages), "manuscript null")
        for stack in metrics.STACKS:
            for rs, bn in HOOKS:
                text = manuscript_pages(pages, stack, rs, bn)
                for position in POSITIONS:
                    m = measure(text, position, rng)
                    verdicts.setdefault((name, position), []).append(m["verdict"])
                    tag = "" if distinguishable[name, position] else "  [INDISTINGUISHABLE]"
                    show(f"{name:28} {stack:8} hooks {'on ' if rs else 'off'} {position:10}", m, tag)

    print("\nSUMMARY (verdicts over 6 stacks x 2 hooks = 12 readings; INDISTINGUISHABLE where the check has no power):")
    for pages in PAGE_SETS:
        name = "+".join(pages) if len(pages) > 1 else pages[0]
        for position in POSITIONS:
            vs = verdicts[name, position]
            label = "distinguishable" if distinguishable[name, position] else "INDISTINGUISHABLE"
            print(f"  {name:28} {position:10} {label:17} " + ", ".join(f"{v} {vs.count(v)}" for v in ("pseudorandom", "driven", "nothing") if vs.count(v)))


def check(pages: tuple[str, ...]) -> dict[tuple[str, str], bool]:
    """Plants in the shape of the page set; whether each position is distinguishable there."""
    name = "+".join(pages) if len(pages) > 1 else pages[0]
    rng = page_seed.np_rng(SEED, page_seed.scope(pages), "check null")
    shape = [[len(line.words) for line in page] for page in manuscript_pages(pages, "bucket", False, False)]
    program = sg.Program((2, "sign"), ("twin",), (4, "spoke"))
    reads: dict[tuple[str, bool | None], list[bool]] = {}
    by_class: dict[tuple[str, str, str], list[bool]] = {}
    saved = sg._SHAPE
    sg._SHAPE = shape
    for driver, k in PLANT_DRIVERS:
        for marker, mode in (("none", "state"),) + sg.MARKER_COMBOS:
            machine = sg.Machine(program, driver, k, "group", marker=marker, marker_mode=mode)
            for rep in range(PLANT_REPS):
                text = plant_pages(machine, page_seed.rng(SEED, page_seed.scope(pages), "plant", driver, marker, mode, rep))
                for rs, bn in HOOKS:
                    hooked = [[dataclasses.replace(ln, words=hook_words(ln.words, rs, bn)) for ln in page] for page in text]
                    for position in POSITIONS:
                        pseudo = measure(hooked, position, rng)["verdict"] == "pseudorandom"
                        reads.setdefault((position, expected(driver, marker, mode, position)), []).append(pseudo)
                        cls = "none" if marker == "none" else f"{marker} {mode}"
                        by_class.setdefault((position, driver, cls), []).append(pseudo)
    sg._SHAPE = saved
    out = {}
    words = sum(sum(page) for page in shape)
    print(f"  {name}: {sum(len(p) for p in shape)} lines, {words} words")
    for position in POSITIONS:
        power = float(np.mean(reads[position, True]))
        false = float(np.mean(reads[position, False]))
        out[name, position] = power >= POWER and false <= FALSE
        print(f"    {position:10} pseudorandom plants read pseudorandom {power:4.0%}, must-not plants {false:4.0%}  -> {'distinguishable' if out[name, position] else 'INDISTINGUISHABLE'}")
        for driver, _ in PLANT_DRIVERS:
            cells = [f"{cls} {np.mean(v):.0%}" for (pos, d, cls), v in by_class.items() if pos == position and d == driver]
            print(f"      {driver:8} " + ", ".join(cells))
    return out


def expected(driver: str, marker: str, mode: str, position: str) -> bool | None:
    """True: must read pseudorandom; False: must not; None: no requirement (printed only)."""
    if marker == position and mode == "pseudorandom":
        return True
    if marker == position and mode == "state" and driver in CARRIES[position]:
        return False
    if marker == "none" and position != "line_first":
        return False
    return None


def plant_pages(machine: sg.Machine, rng: random.Random) -> list[Page]:
    device = sg.Device(sg.wheel(), machine.program)
    pages, _ = sg.generate(device, machine, "latin", PLANT_F, rng)
    symbols = sorted({s for p in pages for ln in p for w in ln for s in w})
    out = []
    for page in pages:
        lines = []
        for line in page:
            words = [w for w in (ls.garble(w, symbols, rng) for w in line) if w]
            if words:
                lines.append(Line(words, False))
        out.append(lines)
    return out


def hook_words(words: list[Word], rs: bool, bn: bool) -> list[Word]:
    out = []
    for w in words:
        w = tuple("rs" if rs and s in ("r", "s") else s for s in w)
        out.append(ls.bn_merge(w) if bn else w)
    return out


def manuscript_pages(page_set: tuple[str, ...], stack: str, rs: bool, bn: bool) -> list[Page]:
    layers = tuple(layer for layer in metrics.STACKS[stack] if layer != "letters")
    pages: dict[str, Page] = {}
    for paragraph in corpus.paragraph_tokens(pages=frozenset(page_set)):
        for k, line in enumerate(paragraph):
            words = [ls.read("".join(g), rs, bn) for t in line for g in corpus.words_of(t, layers)]
            words = [w for w in words if w]
            if words:
                pages.setdefault(line[0].page, []).append(Line(words, k == 0, line[0].noise != "unreadable"))
    return list(pages.values())


def samples(pages: list[Page], position: str) -> tuple[list[str], dict[str, list], dict[str, list[list[str]]]]:
    """X per position, the strata of the nulls, every context feature as a list of symbols per position."""
    xs: list[str] = []
    strata: dict[str, list] = {"page": [], "both": []}
    feats: dict[str, list[list[str]]] = {f: [] for f in PREV[position] + NEXT[position]}

    def add(x: str, page_key, both_key, values: dict[str, list[str]]) -> None:
        xs.append(x)
        strata["page"].append(page_key)
        strata["both"].append(both_key)
        for f, v in values.items():
            feats[f].append(v)

    for pn, page in enumerate(pages):
        prev_line = None
        for line in page:
            ws = line.words
            if position == "line_first":
                if line.start_ok:
                    before = prev_line.words if prev_line else None
                    add(ws[0][0], (pn, line.opens), (pn, ls.ending(ws[0][-1])), {
                        "prev_last": [before[-1][-1]] if before else [],
                        "prev_first": [before[0][0]] if before else [],
                        "prev_all": [s for w in before for s in w] if before else [],
                        "rest_w1": list(ws[0][1:]),
                        "first3": [w[0] for w in ws[2:]],
                        "all3": [s for w in ws[2:] for s in w],
                    })
                prev_line = line
                continue
            for i, w in enumerate(ws):
                before = ws[i - 1] if i else None
                after = ws[i + 1] if i + 1 < len(ws) else None
                place = (pn, min(i, 4))
                if position == "word_first" and before:
                    add(w[0], place, (pn, ls.ending(before[-1])), {
                        "prev_last": [before[-1]], "prev_first": [before[0]], "prev_all": list(before),
                        "rest": list(w[1:]), "next_all": list(after) if after else [],
                    })
                elif position == "word_last" and len(w) > 1:
                    add(w[-1], place, place, {
                        "penult": [w[-2]], "rest": list(w[:-1]), "prev_last": [before[-1]] if before else [],
                        "next_first": [after[0]] if after else [], "next_all": list(after) if after else [],
                    })
            prev_line = line
    return xs, strata, feats


def measure(pages: list[Page], position: str, rng: np.random.Generator, draws: int = NULL_DRAWS) -> dict:
    xs, strata, feats = samples(pages, position)
    alphabet = sorted(set(xs))
    xi = np.array([alphabet.index(x) for x in xs])
    groups = {name: stratum_ids(keys) for name, keys in strata.items()}
    nulls = {name: permutations(xi, g, rng, draws) for name, g in groups.items()}
    out: dict = {"n": len(xs), "x_values": len(alphabet), "features": {}}
    for f, values in feats.items():
        nulls_of = ("page",) if f in PREV[position] else NEXT_NULLS[position]
        out["features"][f] = excess(xi, len(alphabet), values, {n: nulls[n] for n in nulls_of})
    a = any(feature_found(out["features"][f]) for f in PREV[position])
    b = any(feature_found(out["features"][f]) for f in NEXT[position])
    out["a"], out["b"] = a, b
    out["verdict"] = "nothing" if not b else "driven" if a else "pseudorandom"
    out["position"] = position
    return out


def stratum_ids(keys: list) -> np.ndarray:
    ids: dict = {}
    return np.array([ids.setdefault(k, len(ids)) for k in keys])


def permutations(xi: np.ndarray, groups: np.ndarray, rng: np.random.Generator, draws: int) -> list[np.ndarray]:
    """X permuted within each group, `draws` times."""
    base = np.argsort(groups, kind="stable")
    out = []
    for _ in range(draws):
        order = np.lexsort((rng.random(len(xi)), groups))
        perm = np.empty_like(xi)
        perm[base] = xi[order]
        out.append(perm)
    return out


def excess(xi: np.ndarray, nx: int, values: list[list[str]], nulls: dict[str, list[np.ndarray]]) -> dict:
    alphabet = sorted({s for v in values for s in v})
    idx = {s: j for j, s in enumerate(alphabet)}
    rest = np.zeros((len(values), max(1, len(alphabet))), dtype=np.float32)
    for i, v in enumerate(values):
        for s in v:
            rest[i, idx[s]] += 1
    eye = np.eye(nx, dtype=np.float32)
    observed = ls.mi((eye[xi].T @ rest).astype(np.float64))
    row = {"mi": observed, "pairs": int(rest.sum())}
    for name, perms in nulls.items():
        vals = [ls.mi((eye[p].T @ rest).astype(np.float64)) for p in perms]
        mean, sd = float(np.mean(vals)), float(np.std(vals))
        row[name] = (observed - mean, (observed - mean) / sd if sd > 0 else 0.0)
    return row


def feature_found(row: dict) -> bool:
    return all(row[n][0] > 0 and row[n][1] > Z for n in ("page", "both") if n in row)


def show(label: str, m: dict, note: str = "") -> None:
    cells = []
    for f, r in m["features"].items():
        nulls = [n for n in ("page", "both") if n in r]
        cells.append(f"{f} ex " + "/".join(f"{r[n][0]:+.3f}" for n in nulls) + " z " + "/".join(f"{r[n][1]:+.0f}" for n in nulls) + ("*" if feature_found(r) else ""))
    print(f"  {label} n {m['n']:5} X {m['x_values']:2} {m['verdict']:12} a | " + "  ".join(cells[: len(PREV[m['position']])]) + " | b | " + "  ".join(cells[len(PREV[m['position']]):]) + note, flush=True)


if __name__ == "__main__":
    main()
