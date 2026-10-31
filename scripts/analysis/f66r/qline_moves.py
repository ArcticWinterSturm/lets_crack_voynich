"""
Question: are the lines of f66r with three or more q-words composed from pieces of the wheel f57v by a small
grammar of moves that starts at qokar on every q-word, more than the same lines are with qokar moved elsewhere?

RemoteFox 28 Oct 2026: q stands on the wheel once; on f66r there are lines with 3+ q-words; the setting of the
wheel may be known since it comes before; "it will not be made like three times this and two back, it will be
something like 'across here', 'a piece of this' and a jump over it". Earlier: q = the act "select qokar"
(27 Oct); the scribe is a human without compute, errors only local; 26 Oct: a thread to the centre or a ruler,
copy what lies on the other side or half of a word.

Grammar (state = a position on the wheel: ring 1-4 and an item of it; a q-word puts the state on qokar):
    across   RemoteFox's "napříč", two readings as an axis (agent): "thread" = what a thread from the centre
             through any letter of the current item cuts on another ring; "ruler" = what a ruler through any
             letter cuts on the other side, on any ring; "both" = either. The cuts are box.wheel's
             (disc.cuts_on_ring, the cut of Wheel.at, on the measured angle of every unit of
             box.sources.wheel.glyphs loaded once), the wheel as drawn (no turn); a line that falls into a gap
             takes the nearer item.
    piece    RemoteFox's "kus tohohle": a contiguous run of the letters of one reading of the current item
             (prefix, suffix, middle or the whole), in wheel letters (canon: ch = e e, a bench letter = e X e,
             the a family one letter). Taking a piece costs no move.
    skip     RemoteFox's "skok nad to": along the ring past the neighbour, +-2 items (agent: the literal
             reading); axis value "+-1 or +-2".
    word     1 to 3 pieces taken in order along a chain of at most 3 moves (across or skip); the state after
             the word is the item of its last piece. A word not explained leaves the state where it was (a
             local error of the scribe); an unexplained q-word leaves it on qokar (agent).
    line     its first word starts from any item (free start); every q-word resets the state to qokar.
    Every chain is enumerated exactly (a vector dynamic programme over all items, all chains, all splits of
    every reading of every word into 1-3 pieces); no sampling. The simplest explanation (fewest moves, then
    fewest pieces) wins; the line maximises explained words, then the fewest moves and pieces.

Score: the simplicity of a set of lines = sum over explained words of 16 - (4 * moves + pieces) (a word with
no move and one piece 15, with 3 moves and 3 pieces 1, not explained 0), on the best path of each line;
explained words are a column beside (they saturate: almost every word is explained on any wheel).
Null a: the same lines on the wheels where the item qokar swaps place with another word-item of ring 1 lying
elsewhere: more than 30 degrees from qokar and from its opposite (all 19 such items; a swap into its own
neighbourhood keeps the neighbourhood the test is about); the item and the rest of the wheel unchanged, only
qokar's position on its ring, and the anchor points to it; same code. "z a" = (score - mean) / sd over them.
Measure (value): the gain of the real qokar = score on the real wheel - mean score over null a. Its null:
the gain of 20 negative texts of the same shape (random words with the same lengths, the letter frequencies of
f66r and q-words at the same places): the place of qokar is good for any q-text with these letters (negative
plants had z a 1 to 4.8 in the probe), so z a alone is inflated; z = (gain - mean) / sd over the negatives.
Main grammar = across both, skip +-2 (registered before the run); the other five grammars are rows beside.
Null b: lines of f66r without q (free start, no anchor), share of words explained, 20 draws of 8 such lines;
read 1: free start only; read 2: plus a free restart at each place where a q-line had a q-word (the same
number of starts as the q-line). Self-citation (Timm & Schinner: each word a copy of one of the last 20 with
0-2 letter edits, seeded with f66r) is a row beside.
Control (box.control): plants = 8 lines in the shape of the q-lines written by this grammar on the real wheel
from Latin (box.control.plant.plain_words) reduced to the 17 letters of f57v_device.fold (RemoteFox 28 Oct:
"a Latin alphabet reduced to 17 letters"); a keyed table over the 17 letters chooses q, moves and pieces;
q = jump to qokar; written by control.write (phi 0: no seam start; 4 % local errors of the box: a unit
miswritten, a unit left out or a start drawn wrong, the state goes on); lines with >= 3 q-words kept. They
must give z >= 3 in >= 90 % of plants, and the true chain should be among the simplest explanations;
independent negative plants must give z >= 3 in <= 10 %.
Merges: nothing; all readings of every word and item are alternatives (sh twelve ways, ZL r/s kept apart).
Sign at the line start (coordinator 28 Oct, after the first run; RemoteFox on f66r.54: "where does it take
them"): the sign of the second column of the paper beside each line (box.sources.f66r.paper_rows paired with
blocks(by="paper")) as the setting before the first word; axis (a) the line starts on the items that read as
the sign (else the items holding it); axis (b) a sign y = a jump to qokar, other signs a free start. Rows
beside (post hoc), the same negatives as nulls with the same signs; per line: the deficit of a start on qokar
against the free start, for lines with y and without.
Text: RemoteFox's reading of f66r from paper (his file of 11 Oct) through box.sources.f66r.blocks(by="paper"),
under every transcription of the battery (the blocks and the signs beside the lines exist only on his paper).
Battery (30 Oct 2026, phase 3a): run(sources) reads the paper lines in the setting's alphabet, the book of the
plants' seam from the setting's hands; every stream was already its own (SEED + k per plant, negative, null).

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/f66r/qline_moves.py > qline_moves_run.txt
"""

from __future__ import annotations

import math
import random
import argparse
import itertools
import dataclasses
import statistics
from collections import Counter
from collections import deque
from dataclasses import dataclass

import numpy as np

from box import report
from box import result
from box import control
from box import sources
from box.control import streams
from box.wheel.device_letters import fold
from box.wheel import BACK
from box.wheel import FRONT
from box.wheel.disc import cuts_on_ring
from box.sources import f66r
from box.sources import wheel

COST = "heavy"
ANCHOR = (1, 39)
RINGS = (1, 2, 3, 4)
MAX_MOVES = 3
MAX_PIECES = 3
FULL = 16
SCALE = 32
MOVE_WEIGHT = 4
NEG = -(10**7)
MIN_Q = 3
NULL_B_DRAWS = 20
PLANTS = 10
FAR = 30.0
NEGATIVE_NULLS = 20
PLAIN_WORDS = 4000
PLANT_SPEC = control.PlantSpec(language="latin", phi=0.0, errors=0.04)
SEED = 2810
GRAMMARS = {
    "both, skip 2": ("both", (2,)),
    "both, skip 1|2": ("both", (1, 2)),
    "thread, skip 2": ("thread", (2,)),
    "thread, skip 1|2": ("thread", (1, 2)),
    "ruler, skip 2": ("ruler", (2,)),
    "ruler, skip 1|2": ("ruler", (1, 2)),
}
MAIN = "both, skip 2"
HOLDS = "z >= 3"
RULE = control.Rule(
    holds=HOLDS,
    checks=(
        control.Check("plant", ("plant",), HOLDS, "at least 0.9"),
        control.Check("negative", ("negative plant",), HOLDS, "at most 0.1"),
    ),
    power=control.Power(effect="excess", sd="null sd", reference="plant", share=0.25),
    show=("score", "explained", "z a", "value", "null mean", "null sd", "z"),
    prediction=(
        "plants (grammar 'both, skip 2' from Latin in 17 letters on the real wheel, 4 % local errors): the gain\n"
        "of the real qokar above the negatives' gain, z >= 3 in >= 9 of 10 (probe with 10 negatives: 4 of 4,\n"
        "z 4.1 to 17); the true chain among the simplest explanations for about 60 % of the clean plant words\n"
        "(probe 0.57 to 0.61: the loose grammar often has a simpler chain than the true one).\n"
        "negative plants: z >= 3 in at most 1 of 10, borderline (probe: 1 of 4 at z 4.5, a heavy tail of the\n"
        "gain on 75 words), so the negative check may fail and the verdict be 'control failed'.\n"
        "q-lines of f66r: almost every word explained on every wheel; z a between 1 and 4 like the negatives,\n"
        "z against the negatives between -1 and 2 (no sign beyond the letters); line f66r.54 (qor 1) above the\n"
        "others by eye (sheky on ring 4 on the ray of qokar, karody -> kodary)."
    ),
    changes=(
        "probe of plants and negative plants only, before any look at the manuscript lines:\n"
        "1. explained words saturate (plant 74/75, qokar moved 73): the measure is the simplicity score;\n"
        "2. qokar swapped with any word-item gave plant z 1.2 to 2.8 (swaps into its own neighbourhood keep it);\n"
        "   swaps only outside 45 degrees of qokar and of its opposite gave 2.1 to 6.8; ring 1 only, 30 degrees;\n"
        "3. the plant takes Latin reduced to 17 letters (RemoteFox 28 Oct) through control.write;\n"
        "4. 'napříč' through box.wheel cuts instead of own arc overlaps (standard components);\n"
        "5. negative plants had z 1 to 4.8 against qokar moved: the measure became the gain over null a with the\n"
        "   negatives' gain as its null (z a printed beside);\n"
        "6. with 10 negatives as the null the plant check passed (4 of 4) and the negative one failed (1 of 4 at\n"
        "   z 4.5): the null takes 20 negatives for a steadier sd;\n"
        "7. second run, after a look at the first (coordinator 28 Oct): rows beside (post hoc) for the sign at the\n"
        "   line start, axes (a) and (b), and where each piece of f66r.54 comes from; the rule, the registered rows,\n"
        "   the nulls and the control unchanged (their numbers must equal the first run's);\n"
        "8. third run, display only: a word left out of the best path of f66r.54 is shown with its own best chain,\n"
        "   '=N' counts distinct chains of items (not the readings of sh); every number as in the second run;\n"
        "9. 30 Oct 2026 (battery, phase 3a): the paper lines in the battery's alphabet, the book from its hands."
    ),
)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    parser.add_argument("--plants", type=int, default=PLANTS)
    parser.add_argument("--negatives", type=int, default=NEGATIVE_NULLS)
    parser.add_argument("--probe", action="store_true", help="plants and negatives only, no manuscript")
    args = parser.parse_args()
    measure_all(sources.using(), args.plants, args.negatives, args.probe)


def run(setting: sources.Sources) -> result.Result:
    """The battery: the gain of the real qokar on the q-lines for the main grammar (the verdict) and the five beside."""
    control_run, verdict, banner = measure_all(setting, PLANTS, NEGATIVE_NULLS, False)
    numbers = [
        result.Number("gain", result.row_value(control_run, "q-lines", "value"), "bodu", "zisk pravého `qokar` (obojí, skok 2)"),
        result.Number("z", result.row_value(control_run, "q-lines", "z"), "", "z proti negativům (obojí, skok 2)"),
        result.Number("z a", result.row_value(control_run, "q-lines", "z a"), "", "z proti přesunutému `qokar`"),
        result.Number("explained", result.row_value(control_run, "q-lines", "explained"), "", "vysvětlených slov"),
        result.Number("words", result.row_value(control_run, "q-lines", "words"), "", "slov q-řádků"),
    ]
    for name in GRAMMARS:
        if name != MAIN:
            numbers.append(result.Number(f"z {name}", result.row_value(control_run, f"q-lines {name}", "z"), "", f"z, gramatika {name}"))
    plants = [row for row in control_run.rows if row.name == "plant"]
    negatives = [row for row in control_run.rows if row.name == "negative plant"]
    plant_hits = sum(float(row.values["z"]) >= 3 for row in plants)
    negative_hits = sum(float(row.values["z"]) >= 3 for row in negatives)
    passed = result.control_passed(verdict)
    beside = ", ".join(f"{name} {result.czech(result.row_value(control_run, f'q-lines {name}', 'z'))}" for name in GRAMMARS if name != MAIN)
    return result.Result(
        name="qline_moves",
        title="Gramatika tahů z `qokar` na q-řádcích f66r",
        question="Skládají se q-řádky f66r (3 a víc slov s `q`) z kusů kola f57v malou gramatikou tahů (napříč, kus, skok; každé `q` = skok na `qokar`) víc než s `qokar` přesunutým jinam?",
        sentence=f"Zisk pravého `qokar` na q-řádcích {result.czech(numbers[0].value)} bodu, z {result.czech(numbers[1].value)} proti negativním textům (z a {result.czech(numbers[2].value)}; vysvětleno {int(numbers[3].value)} z {int(numbers[4].value)} slov); vedle gramatiky: {beside}.",
        numbers=tuple(numbers),
        null=f"zisk {NEGATIVE_NULLS} negativních textů téhož tvaru (náhodná slova s písmeny f66r a `q` na týchž místech)",
        check=result.Check(passed, f"zasazená latina (17 písmen, 4 % chyb) má mít z ≥ 3 v ≥ 90 % ({plant_hits} z {len(plants)}), negativy nejvýš v 10 % ({negative_hits} z {len(negatives)})" + (", prošla." if passed else ", neprošla."), bounds=result.control_bounds(control_run)),
        verdict=result.from_control(verdict.word),
        facts=("I242",),
        reads="jeho přepis f66r z papíru po blocích (i pod ZL: bloky a znaky u řádků jsou jen na papíře), všechna čtení slov v abecedě běhu",
        banner=banner,
    )


def measure_all(setting: sources.Sources, plant_count: int, negative_count: int, probe: bool) -> tuple[control.Control, control.Verdict, str]:
    geometry = load_geometry()
    real = real_board(geometry)
    book = control.Book.of(control.hands(reading=setting.transcription, alphabet=setting.alphabet), random.Random(streams.salted_seed(SEED + 1)))
    qlines, plain_lines, labels, signs, all_lines = load_lines(setting.alphabet)
    run = control.Control("qline_moves", RULE, measure, seed=SEED, spec=None, script=__file__, alphabet=setting.alphabet, streams="row")
    banner = sources.banner(f66r.lines("paper", setting.alphabet)[0][0], wheel.items(1), wheel.glyphs(1))
    print(run.header(banner))
    print(f"wheel: {len(geometry.slots)} items on rings 1-4 (box.sources.wheel.rings), anchor qokar = ring 1 place 39")
    print(f"q-lines (>= {MIN_Q} q-words) of f66r by paper: {len(qlines)}; lines without q: {len(plain_lines)}")
    if len(qlines) != 7:
        print(f"  note: the brief listed 7 q-lines; the paper reading has {len(qlines)} (the extra one is listed below)")
    for line in qlines:
        print(f"  {labels[line_key(line)]:14} {line[0].locus:8} sign {signs[line_key(line)][0]:5} q-words {sum(w.is_q for w in line)}: {' '.join(w.written for w in line)}")
    print()

    boards = [real, *null_boards(real, geometry)]
    print("null a: qokar swapped with " + ", ".join(f"r{geometry.slots[b.anchor].ring}.{geometry.slots[b.anchor].place} {real.texts[b.anchor]}" for b in boards[1:]))
    STATE.update(geometry=geometry, boards=boards)
    plants = [plant_text(geometry, real, MAIN, qlines, book, k) for k in range(plant_count)]
    negatives = [negative_text(plant.lines, qlines, random.Random(streams.salted_seed(SEED + 500 + k))) for k, plant in enumerate(plants)]
    STATE.update(qlines=qlines, negative_nulls=negative_count)
    progress = report.Progress(report.job_name(), total=(2 * plant_count + 3 + len(GRAMMARS)) * (1 + negative_count), part="rows")

    for plant in plants:
        row_with_null(run, "candidate", "plant", MAIN, plant.lines, progress)
    for k, lines in enumerate(negatives):
        row_with_null(run, "candidate", "negative plant", MAIN, lines, progress)
    print_plant_recovery(geometry, real, plants)
    if probe:
        verdict = run.verdict()
        print(run.report(verdict))
        return run, verdict, banner

    selfcit = self_citation_lines(qlines, plain_lines, random.Random(streams.salted_seed(SEED + 900)))
    row_with_null(run, "post hoc", "self-citation", MAIN, selfcit, progress)
    row_with_null(run, "manuscript", "q-lines", MAIN, qlines, progress)
    for name in GRAMMARS:
        if name != MAIN:
            row_with_null(run, "beside", f"q-lines {name}", name, qlines, progress)
    starts_a = [signs[line_key(line)][1] for line in qlines]
    starts_b = ["anchor" if signs[line_key(line)][0] == "y" else None for line in qlines]
    row_with_null(run, "post hoc", "q-lines start=sign (a)", MAIN, qlines, progress, starts_a)
    row_with_null(run, "post hoc", "q-lines y=qokar (b)", MAIN, qlines, progress, starts_b)
    progress.finish()

    print_signs(geometry, real, qlines, all_lines, signs, labels)

    print_null_b(geometry, real, qlines, plain_lines, random.Random(streams.salted_seed(SEED + 700)))
    print_explanations(geometry, real, qlines, labels)
    for line in qlines:
        if line[0].locus == "f66r.54":
            print_pieces(geometry, real, line, labels[line_key(line)])
    print_axes(run)
    verdict = run.verdict()
    print(run.report(verdict))
    return run, verdict, banner


def measure(data: tuple, rng: random.Random) -> dict:
    """
    The gain of the real qokar on a set of lines (rng unused: the measure is exact): its score on the real
    wheel minus the mean over null a, with the score, the explained words and z a beside.

    data: (grammar name, lines) or (grammar name, lines, start of every line: None free, "anchor", or the
    readings of the sign at the line start).
    """
    grammar, lines, *rest = data
    starts = rest[0] if rest else None
    scores = [score_lines(engine_for(grammar, board), lines, starts) for board in range(len(STATE["boards"]))]
    real, nulls = scores[0], [s for s, _, _ in scores[1:]]
    mean, sd = statistics.fmean(nulls), statistics.stdev(nulls)
    return {"value": real[0] - mean, "score": real[0], "explained": real[1], "words": real[2], "z a": (real[0] - mean) / sd if sd else math.nan}


def score_lines(engine: Engine, lines: list, starts: list | None = None) -> tuple[int, int, int]:
    """Score, explained words and words of a set of lines on one wheel."""
    score = explained = words = 0
    for k, line in enumerate(lines):
        value, _ = line_value(engine, line, start=starts[k] if starts else None)
        score += value // SCALE
        explained += value % SCALE
        words += len(line)
    return score, explained, words


def row_with_null(run: control.Control, kind: str, name: str, grammar: str, lines: list, progress: report.Progress, starts: list | None = None) -> None:
    """A row of the measure on `lines` and its null: the gain of NEGATIVE_NULLS negative texts of the same shape and starts."""
    data = (grammar, lines) if starts is None else (grammar, lines, starts)
    if kind == "candidate":
        row = run.candidate(name, name, data)
    elif kind == "post hoc":
        row = run.post_hoc(name, name, data)
    else:
        row = run.manuscript(name, data, verdict=kind == "manuscript")
    progress.advance(1, name)
    count = STATE["negative_nulls"]
    negatives = [(grammar, negative_text(lines, STATE["qlines"], random.Random(streams.salted_seed(SEED + 1000 + j)))) + ((starts,) if starts is not None else ()) for j in range(count)]
    run.null(row, negatives, "value")
    progress.advance(count, name)


STATE: dict = {}
ENGINES: dict = {}


def engine_for(grammar: str, board: int) -> Engine:
    key = (grammar, board)
    if key not in ENGINES:
        geometry = STATE["geometry"]
        ENGINES[key] = Engine(geometry, moves_for(geometry, grammar), STATE["boards"][board])
    return ENGINES[key]


MOVES: dict = {}


def moves_for(geometry: Geometry, grammar: str) -> Moves:
    if grammar not in MOVES:
        across, skips = GRAMMARS[grammar]
        MOVES[grammar] = build_moves(geometry, across, skips)
    return MOVES[grammar]


def line_value(engine: Engine, line: list, restarts: frozenset = frozenset(), start=None) -> tuple[int, list]:
    """
    The best value of a line, SCALE * score + explained words (score = sum over explained words of
    FULL - MOVE_WEIGHT * moves - pieces), and the history of state vectors (before, after) of every word.
    start: None = any item, "anchor" = qokar, ("slot", k) = item k, or the readings of a sign (its items).
    """
    n = len(engine.geometry.slots)
    state = start_state(engine.board, n, start)
    history = []
    for k, word in enumerate(line):
        if word.is_q:
            best = state.max()
            state = np.full(n, NEG, dtype=np.int64)
            state[engine.board.anchor] = best
        elif k in restarts and k:
            state = np.full(n, state.max(), dtype=np.int64)
        after = np.maximum(engine.word_step(state, word.readings), state)
        history.append((state, after))
        state = after
    return int(state.max()), history


def start_state(board: Board, n: int, start) -> np.ndarray:
    if start is None:
        return np.zeros(n, dtype=np.int64)
    if start == "anchor":
        slots = [board.anchor]
    elif start[0] == "slot":
        slots = [start[1]]
    else:
        slots = sign_slots(board, start)
    if not slots:
        return np.zeros(n, dtype=np.int64)
    state = np.full(n, NEG, dtype=np.int64)
    state[slots] = 0
    return state


def sign_slots(board: Board, readings: tuple) -> list[int]:
    """The items that read as the sign; where none does, the items holding it as a piece; none: [] (a free start)."""
    exact = [k for k, rs in enumerate(board.readings) if any(r in readings for r in rs)]
    if exact:
        return exact
    return sorted({int(k) for r in readings if r in board.index for k in board.index[r]})


def print_signs(geometry: Geometry, real: Board, qlines: list, all_lines: list, signs: dict, labels: dict) -> None:
    """Per line: the sign, the score free / from the sign's items (a) / y = qokar (b), the free start and the deficit of qokar."""
    engine = engine_for(MAIN, 0)
    print()
    print("=" * 110)
    print(f"SIGN AT THE LINE START (grammar {MAIN}, real wheel): score / explained words per start rule")
    print("  free = any item; (a) = the items that read as the sign; (b) = qokar when the sign is y, else free;")
    print("  best starts = every item from which the line reaches the free optimum (each start run alone); 0 sign items = free start")
    for line in qlines:
        sign, readings = signs[line_key(line)]
        cells = []
        for start in (None, readings, "anchor" if sign == "y" else None):
            value, _ = line_value(engine, line, start=start)
            cells.append(f"{value // SCALE:>4}/{value % SCALE:<2}")
        best = line_value(engine, line)[0]
        optimal = [k for k in range(len(geometry.slots)) if not line[0].is_q and line_value(engine, line, start=("slot", k))[0] == best]
        on_sign = [k for k in optimal if k in set(sign_slots(real, readings))]
        detail = "first word is q: start irrelevant" if line[0].is_q else f"best starts {len(optimal)}, qokar among them: {'yes' if real.anchor in optimal else 'no'}, sign items among them: {len(on_sign)}"
        print(f"  {labels[line_key(line)]:12} {line[0].locus:8} sign {sign:5} ({len(sign_slots(real, readings)):>2} items)  free {cells[0]}  (a) {cells[1]}  (b) {cells[2]}  {detail}")
    print()
    print("  deficit of a start on qokar = score free - score from qokar, every line of f66r (lines starting with a q-word: 0 by rule)")
    deficits: dict[bool, list[int]] = {True: [], False: []}
    for line in all_lines:
        if line[0].is_q:
            continue
        sign = signs[line_key(line)][0]
        free = line_value(engine, line)[0] // SCALE
        anchored = line_value(engine, line, start="anchor")[0] // SCALE
        deficits[sign == "y"].append(free - anchored)
        if sign == "y":
            print(f"    sign y: {labels[line_key(line)]:12} {line[0].locus:8} free {free} from qokar {anchored} deficit {free - anchored}: {' '.join(w.written for w in line)}")
    for flag, label in ((True, "lines with y"), (False, "lines with another sign")):
        xs = deficits[flag]
        print(f"    {label:24} n {len(xs):>2}  deficit mean {statistics.fmean(xs):.2f}  median {statistics.median(xs)}  [{min(xs)} {max(xs)}]")


def print_null_b(geometry: Geometry, real: Board, qlines: list, plain_lines: list, rng: random.Random) -> None:
    engine = engine_for(MAIN, 0)
    q_explained = sum(line_value(engine, line)[0] % SCALE for line in qlines)
    q_words = sum(len(line) for line in qlines)
    q_plain = q_plain_words = 0
    for line in qlines:
        _, history = line_value(engine, line)
        flags = explained_flags(engine, line, history)
        q_plain += sum(f for f, w in zip(flags, line) if not w.is_q)
        q_plain_words += sum(not w.is_q for w in line)
    share = q_explained / q_words
    patterns = [frozenset(k for k, w in enumerate(line) if w.is_q) for line in qlines]

    def draw(restart: bool) -> list[float]:
        shares = []
        for _ in range(NULL_B_DRAWS):
            picked = rng.sample(plain_lines, min(len(qlines), len(plain_lines)))
            explained = words = 0
            for k, line in enumerate(picked):
                restarts = patterns[k % len(patterns)] if restart else frozenset()
                explained += line_value(engine, line, restarts)[0] % SCALE
                words += len(line)
            shares.append(explained / words)
        return shares

    print()
    print("=" * 110)
    print(f"NULL B (lines of f66r without q, grammar {MAIN}, real wheel; share of words explained; {NULL_B_DRAWS} draws of {len(qlines)} of {len(plain_lines)} lines)")
    print(f"  q-lines: {q_explained}/{q_words} = {share:.3f} (non-q words of q-lines {q_plain}/{q_plain_words} = {q_plain / q_plain_words:.3f})")
    for label, restart in (("read 1: free start only", False), ("read 2: + free restart at each q place of a q-line", True)):
        shares = draw(restart)
        mean, sd = statistics.fmean(shares), statistics.stdev(shares)
        z = (share - mean) / sd if sd else math.nan
        print(f"  {label:52} null {mean:.3f} sd {sd:.3f} [{min(shares):.3f} {max(shares):.3f}]  q-lines z {z:+.2f}")


def explained_flags(engine: Engine, line: list, history: list) -> list[bool]:
    return [step is not None for step in backtrack(engine, line, history)]


def backtrack(engine: Engine, line: list, history: list, restarts: frozenset = frozenset()) -> list[Explanation | None]:
    """The explanation of every word on one best path through the line (None = not explained)."""
    return [found[0] if found else None for found in backtrack_all(engine, line, history, restarts)]


def backtrack_all(engine: Engine, line: list, history: list, restarts: frozenset = frozenset()) -> list[list[Explanation]]:
    """
    Every equally simple explanation of every word on one best path through the line ([] = not explained).
    A q-word (or a restart) takes the best value of the line so far, so the word before it ends where the
    line so far was best, not where the q-word starts.
    """
    end = int(np.argmax(history[-1][1]))
    out: list[list[Explanation]] = []
    for k in range(len(line) - 1, -1, -1):
        before, after = history[k]
        found = explanations(engine, line[k].readings, {int(s): int(before[s]) for s in np.nonzero(before > NEG // 2)[0]}, end=end, target=int(after[end]))
        out.append(found)
        if found:
            end = found[0].start
        if k and (line[k].is_q or k in restarts):
            end = int(np.argmax(history[k - 1][1]))
    return out[::-1]


def print_explanations(geometry: Geometry, real: Board, qlines: list, labels: dict) -> None:
    engine = engine_for(MAIN, 0)
    moves = engine.moves
    print()
    print("=" * 110)
    print(f"EXPLANATIONS (grammar {MAIN}, real wheel): word -> simplest explanation on one best path of the line")
    print("  item = ring.place text [start-end deg]; piece in wheel letters; moves between pieces; '=N' = N equally simple chains (distinct items)")
    for line in qlines:
        value, history = line_value(engine, line)
        steps = backtrack(engine, line, history)
        explained = sum(s is not None for s in steps)
        print()
        print(f"{labels[line_key(line)]} ({line[0].locus}): {explained}/{len(line)} words explained, score {value // SCALE}")
        for word, step in zip(line, steps):
            if step is None:
                print(f"  {word.written:12} -- not explained (state stays)")
                continue
            print(f"  {word.written:12} {step.describe(geometry, real, moves)}")


def print_pieces(geometry: Geometry, real: Board, line: list, label: str) -> None:
    """Where every piece of every word of one line is taken from: item, ring, place, angles, the moves to it."""
    engine = engine_for(MAIN, 0)
    moves = engine.moves
    print()
    print("=" * 110)
    print(f"WHERE EACH PIECE COMES FROM: {label} ({line[0].locus}), grammar {MAIN}, real wheel, the best path of the line")
    print("  piece = letters of the wheel's alphabet; [a-b] = the arc of those letters on the scan; up to 3 equally simple chains")
    print("  (one chain per distinct path of items; readings of sh on the same items are one chain)")
    _, history = line_value(engine, line)
    for k, (word, found) in enumerate(zip(line, backtrack_all(engine, line, history))):
        print()
        if not found:
            before = history[k][0]
            found = explanations(engine, word.readings, {int(s): int(before[s]) for s in np.nonzero(before > NEG // 2)[0]})
            print(f"  {word.written}: left out of the best path of the line (the state it would leave is worse for the next words);")
            print("    its own best chain from the state before it:" if found else "    no chain at all")
            if not found:
                continue
        distinct: dict[tuple, Explanation] = {}
        for e in found:
            distinct.setdefault((e.start, e.slots), e)
        distinct = list(distinct.values())
        print(f"  {word.written}  [{found[0].moves} moves, {found[0].n_pieces} pieces; {len(distinct)} equally simple chain(s)]")
        for n, e in enumerate(distinct[:3]):
            print(f"    chain {n + 1}: start on {geometry.name(e.start, real)}{' (q: jump to qokar)' if word.is_q else ''}")
            here = e.start
            for slot, piece in zip(e.slots, e.pieces):
                for move, node in moves.path_nodes(here, slot):
                    print(f"      {move:10} -> {geometry.name(node, real)}")
                span = geometry.piece_span(slot, piece, real)
                arc = f"[{span[0]:.1f}-{span[1]:.1f}]" if span else ""
                print(f"      piece '{show(piece)}' {arc} of {geometry.name(slot, real)}")
                here = slot


def show(letters: tuple) -> str:
    """Wheel letters as text; the row's glyphs 169-172 (private use characters) as @169 ... @172."""
    return "".join(f"@{ord(c) - 0xE0A9 + 169}" if len(c) == 1 and ord(c) >= 0xE000 else c for c in letters)


def print_axes(run: control.Control) -> None:
    print()
    print("=" * 110)
    print("AXES (q-lines, every grammar: z a against qokar moved, z of the gain against negative texts; only 'both, skip 2' is the verdict)")
    for row in run.rows:
        if row.name.startswith("q-lines"):
            v = row.values
            print(f"  {row.name:28} score {v['score']}  explained {v['explained']}/{v['words']}  z a {v['z a']:+.2f}  gain {v['value']:+.1f}  negatives' gain {v['null mean']:+.1f} sd {v['null sd']:.1f}  z {v['z']:+.2f}")


def print_plant_recovery(geometry: Geometry, real: Board, plants: list) -> None:
    """For every clean plant word: is the true chain among the simplest explanations from its true start?"""
    engine = engine_for(MAIN, 0)
    exact = simpler = clean = 0
    for plant in plants:
        for truth in plant.truths:
            if truth.error:
                continue
            clean += 1
            found = explanations(engine, (truth.letters,), {truth.start: 0})
            if not found:
                continue
            best = found[0].cost
            if (truth.moves, truth.pieces_count) == best and any(e.signature() == truth.signature() for e in found):
                exact += 1
            elif best < (truth.moves, truth.pieces_count):
                simpler += 1
    errors = sum(t.error for p in plants for t in p.truths)
    print()
    print("=" * 110)
    print(f"PLANT RECOVERY ({len(plants)} plants, grammar {MAIN}; clean words {clean}, words with a scribal error {errors})")
    print(f"  true chain among the simplest explanations from the true start: {exact}/{clean} = {exact / clean:.3f}")
    print(f"  a simpler explanation than the true chain exists: {simpler}/{clean} = {simpler / clean:.3f}")
    print(f"  example plant line: {' '.join(''.join(t.letters) for t in plants[0].truths[:9])}")
    for truth in plants[0].truths[:9]:
        print(f"    {''.join(truth.letters):12} latin {truth.latin:14} true: {truth.describe(geometry, real)}")


def load_geometry() -> Geometry:
    """The items of rings 1-4 (box.sources.wheel.rings) with the measured angle of every unit (glyphs)."""
    slots = []
    glyph_rings = wheel.glyph_rings()
    for ring, items in wheel.rings().items():
        if ring not in RINGS:
            continue
        glyph_items = {g.place: g for g in glyph_rings[ring]}
        for item in items:
            spelled = {}
            for choice in itertools.product(*[[(r, k) for r in unit] for k, unit in enumerate(item.units)]):
                letters = tuple(itertools.chain.from_iterable(r for r, _ in choice))
                spelled.setdefault(letters, tuple(k for r, k in choice for _ in r))
            units = glyph_items[item.place].units
            angles = tuple(u.start + ((u.end - u.start) % 360) / 2 for u in units)
            spans = tuple((u.start, u.end) for u in units) if len(units) == len(item.units) else ()
            slots.append(Slot(ring, item.place, item.start, item.end, item.kind, item.text, tuple(spelled), angles, tuple(spelled.values()), spans))
    return Geometry(tuple(slots), {ring: glyph_rings[ring] for ring in RINGS})


def real_board(geometry: Geometry) -> Board:
    anchor = geometry.index(*ANCHOR)
    if geometry.slots[anchor].text != "qokar":
        raise ValueError(f"ring 1 place 39 is {geometry.slots[anchor].text}, not qokar")
    return Board(tuple(s.text for s in geometry.slots), tuple(s.readings for s in geometry.slots), anchor)


def null_boards(real: Board, geometry: Geometry) -> list[Board]:
    """qokar swapped with every word-item of its ring lying more than FAR degrees from qokar and from its opposite."""
    anchor = geometry.slots[real.anchor]
    elsewhere = [k for k, s in enumerate(geometry.slots) if s.ring == anchor.ring and s.kind == "word" and len(s.text) > 1 and min(angle_apart(s.middle, anchor.middle), angle_apart(s.middle, anchor.middle + 180)) > FAR]
    return [real.swapped(k) for k in elsewhere]


def load_lines(alphabet: sources.Alphabet = sources.CANON) -> tuple[list, list, dict, dict, list]:
    """
    The q-lines, the lines without q, a label per line (block word, line of the block), the sign beside every
    line (text, readings: the k-th row of a block on paper carries the block's k-th sign) and all lines.
    """
    by_locus = {line[0].locus: line for line in f66r.lines("paper", alphabet)}
    blocks = f66r.blocks(by="paper", alphabet=alphabet)
    sign_of: dict[str, tuple[str, tuple]] = {}
    block, row, text = -1, 0, 0
    for paper in f66r.paper_rows():
        if paper.word:
            block, row, text = block + 1, 0, 0
        if paper.text:
            sign = blocks[block].signs[row].word
            sign_of[blocks[block].lines[text]] = (sign.written, tuple(dict.fromkeys(sign.readings())))
            text += 1
        row += 1
    qlines, plain, everything, labels, signs = [], [], [], {}, {}
    for block in blocks:
        for k, locus in enumerate(block.lines):
            line = [WordForm(w.written, w.locus, w.written.startswith("q"), tuple(dict.fromkeys(w.readings()))) for w in by_locus[locus]]
            labels[line_key(line)] = f"{block.word.word.written} l.{k + 1}"
            signs[line_key(line)] = sign_of[locus]
            everything.append(line)
            q = sum(w.is_q for w in line)
            if q >= MIN_Q:
                qlines.append(line)
            elif q == 0:
                plain.append(line)
    return qlines, plain, labels, signs, everything


def line_key(line: list) -> tuple:
    return tuple(w.written for w in line)


def plant_text(geometry: Geometry, real: Board, grammar: str, qlines: list, book: control.Book, k: int) -> PlantText:
    """
    Eight lines in the shape of the q-lines written by the grammar on the real wheel from the k-th Latin text
    reduced to 17 letters. A keyed table (letter -> number) picks for each word: q or not (q = jump to qokar),
    the number of moves and pieces, each move and each piece; control.write lays the words on the lines of the
    q-lines (cycled) and adds the box's local errors; lines with >= MIN_Q q-words are kept.
    """
    rng = random.Random(streams.salted_seed(SEED + 100 + k))
    texts = sources.corpora.texts("latin")
    plain = [tuple(w) for w in fold(control.plain_words(texts[k % len(texts)].name, "latin", PLAIN_WORDS))]
    moves = moves_for(geometry, grammar)
    key = {c: rng.randrange(1000) for c in sorted({c for w in plain for c in w})}
    initials = Counter(w[0] for w in plain)
    q_letters, share = set(), 0.0
    for c in sorted(initials, key=lambda c: key[c]):
        if share >= 0.4:
            break
        q_letters.add(c)
        share += initials[c] / len(plain)
    truths: list[Truth] = []
    state = [rng.choice([s for s in range(len(geometry.slots)) if plain_letters(real.readings[s][0])])]

    def encode(word: tuple[str, ...], place: control.Place) -> tuple[str, ...]:
        truth = plant_word(word, word[0] in q_letters, state[0], key, real, moves)
        state[0] = truth.end
        truths.append(truth)
        return truth.letters

    shape = control.Written("q-lines", [[w.readings[0] for w in line] for line in qlines], ["f66r"] * len(qlines), ["q"] * len(qlines))
    written = control.write(plain, control.lay_out(len(plain), shape), encode, control.Cipher.of(plain, book, rng), book, PLANT_SPEC, rng)
    lines, kept, at = [], [], 0
    for units in written.lines:
        line_truths = truths[at : at + len(units)]
        at += len(units)
        if len(lines) == len(qlines) or sum(t.letters[0] == "q" for t in line_truths) < MIN_Q:
            continue
        line_truths = [dataclasses.replace(t, error=tuple(u) != t.letters) for u, t in zip(units, line_truths)]
        lines.append([WordForm("".join(u), "plant", u[0] == "q", (tuple(u),)) for u in units])
        kept += line_truths
    return PlantText(lines, kept)


def plain_letters(reading: tuple) -> bool:
    """A reading the plant may take a piece of: not one of the row's glyphs 169-172 (no letter of the manuscript)."""
    return bool(reading) and all(ord(c[0]) < 0xE000 for c in reading)


def plant_word(latin: tuple[str, ...], is_q: bool, state: int, key: dict, board: Board, moves: Moves) -> Truth:
    values = [key[c] for c in latin]
    if is_q:
        state = board.anchor
    start = state
    n_moves = len(latin) % (MAX_MOVES + 1)
    n_pieces = 1 + values[0] % MAX_PIECES
    if is_q and n_pieces == 1:
        n_moves = 0
    at = [0] * n_pieces if n_moves == 0 else [round(j * n_moves / (n_pieces - 1)) if n_pieces > 1 else n_moves for j in range(n_pieces)]
    if is_q:
        at[0] = 0
    chain, ops = [state], []
    for i in range(n_moves):
        v = values[(i + 1) % len(values)]
        options = [(label, t) for label, t in moves.neighbours[chain[-1]] if plain_letters(board.readings[t][0])]
        kinds = sorted({label.split()[0] for label, _ in options})
        kind = kinds[v % len(kinds)]
        picks = [(label, t) for label, t in options if label.startswith(kind)]
        label, target = picks[(v // 7) % len(picks)]
        chain.append(target)
        ops.append(label)
    pieces, slots = [], []
    for j, c in enumerate(at):
        slot = chain[c]
        reading = board.readings[slot][0]
        v = values[(j + 2) % len(values)]
        if is_q and j == 0:
            length = 2 + v % (len(reading) - 1)
            begin = 0
        else:
            length = min(len(reading), 2 + v % 3)
            begin = (v // 3) % (len(reading) - length + 1)
        pieces.append(reading[begin : begin + length])
        slots.append(slot)
    letters = tuple(itertools.chain.from_iterable(pieces))
    return Truth("".join(latin), start, chain[at[-1]], letters, tuple(pieces), tuple(slots), tuple(ops), n_moves, n_pieces, False)


def negative_text(lines: list, qlines: list, rng: random.Random) -> list:
    inventory = letter_inventory(qlines)
    letters, weights = list(inventory), list(inventory.values())
    out = []
    for line in lines:
        words = []
        for word in line:
            body = rng.choices(letters, weights, k=len(word.readings[0]) - (1 if word.is_q else 0))
            form = tuple(["q", *body]) if word.is_q else tuple(body)
            words.append(WordForm("".join(form), "negative", word.is_q, (form,)))
        out.append(words)
    return out


def letter_inventory(lines: list) -> Counter:
    return Counter(c for line in lines for w in line for c in w.readings[0] if c != "q")


def self_citation_lines(qlines: list, plain_lines: list, rng: random.Random) -> list:
    """Timm & Schinner: each word a copy of one of the last 20 words with 0-2 letter edits; seeded with f66r."""
    seed = [w.readings[0] for line in qlines + plain_lines for w in line][:20]
    inventory = letter_inventory(qlines + plain_lines)
    letters, weights = list(inventory), list(inventory.values())
    words = list(seed)
    while len(words) < 4000:
        word = list(rng.choice(words[-20:]))
        for _ in range(rng.choice((0, 1, 1, 2))):
            action = rng.choice(("substitute", "insert", "delete"))
            position = rng.randrange(len(word) + (action == "insert"))
            if action == "substitute" and word and word[min(position, len(word) - 1)] != "q":
                word[min(position, len(word) - 1)] = rng.choices(letters, weights)[0]
            elif action == "insert" and position:
                word.insert(position, rng.choices(letters, weights)[0])
            elif action == "delete" and len(word) > 1 and position:
                del word[min(position, len(word) - 1)]
        words.append(tuple(word))
    lines, lengths, k = [], [len(line) for line in qlines], 20
    while len(lines) < len(qlines) and k < len(words) - 12:
        size = lengths[len(lines)]
        line = [WordForm("".join(w), "self-citation", w[0] == "q", (w,)) for w in words[k : k + size]]
        k += size
        if sum(w.is_q for w in line) >= MIN_Q:
            lines.append(line)
    return lines


def explanations(engine: Engine, readings: tuple, starts: dict[int, int], end: int | None = None, target: int | None = None) -> list[Explanation]:
    """
    Every explanation of the word with the best value (starts[s] + SCALE * (FULL - cost) + 1), explicitly: all readings,
    all splits into 1-3 pieces, all chains of <= 3 moves. With end: only chains ending there; with target: only
    those reaching that score. Sorted, the first is the simplest.
    """
    D = engine.moves.distance
    index = engine.board.index
    src = np.array(sorted(starts))
    base = np.array([starts[s] for s in src], dtype=np.int64)
    found: list[Explanation] = []
    best = NEG
    for reading in readings:
        for split in splits(reading, index):
            sets = [index[p] for p in split]
            if end is not None:
                if end not in set(sets[-1].tolist()):
                    continue
                sets[-1] = np.array([end])
            cost = D[np.ix_(src, sets[0])].astype(np.int64)[..., None]
            shape = [len(src), len(sets[0])]
            for prev, nxt in zip(sets, sets[1:]):
                step = D[np.ix_(prev, nxt)].astype(np.int64)
                cost = cost.reshape(*shape, 1) + step.reshape(*([1] * (len(shape) - 1)), len(prev), len(nxt))
                shape.append(len(nxt))
            cost = cost.reshape(shape)
            score = base.reshape(-1, *([1] * (len(shape) - 1))) + SCALE * (FULL - MOVE_WEIGHT * cost - len(split)) + 1
            score = np.where(cost <= MAX_MOVES, score, NEG)
            top = int(score.max())
            if top < best or top <= NEG // 2 or (target is not None and top != target):
                continue
            if top > best:
                found, best = [], top
            for ix in zip(*np.nonzero(score == top)):
                chain = (int(src[ix[0]]), *(int(sets[j][ix[j + 1]]) for j in range(len(split))))
                found.append(Explanation(chain[0], chain[1:], tuple(split), int(cost[ix]), len(split)))
    found.sort(key=lambda e: (e.cost, e.slots))
    chains = len({(e.start, e.slots) for e in found})
    for e in found:
        e.alternatives = chains
    return found


def splits(reading: tuple, index: dict, prefix: tuple = ()):
    """Every split of the reading into 1-3 contiguous pieces that each stand on some item of the wheel."""
    for end in range(1, len(reading) + 1):
        piece = reading[:end]
        if piece not in index:
            break
        if end == len(reading):
            yield (*prefix, piece)
        elif len(prefix) + 1 < MAX_PIECES:
            yield from splits(reading[end:], index, (*prefix, piece))


def build_moves(geometry: Geometry, across: str, skips: tuple[int, ...]) -> Moves:
    """The moves of every item (skip along its ring; thread and ruler cuts of box.wheel) and the distances."""
    slots = geometry.slots
    by_ring = {r: [k for k, s in enumerate(slots) if s.ring == r] for r in RINGS}
    neighbours: list[list[tuple[str, int]]] = []
    for k, s in enumerate(slots):
        out = []
        ring = by_ring[s.ring]
        pos = ring.index(k)
        for step in skips:
            for sign in (1, -1):
                out.append((f"skip {'+' if sign > 0 else '-'}{step}", ring[(pos + sign * step) % len(ring)]))
        if across in ("thread", "both"):
            out += [(f"thread r{slots[t].ring}", t) for t in geometry.cut(k, 0.0) if slots[t].ring != s.ring]
        if across in ("ruler", "both"):
            out += [(f"ruler r{slots[t].ring}", t) for t in geometry.cut(k, 180.0) if t != k]
        neighbours.append(list(dict.fromkeys(out)))
    n = len(slots)
    distance = np.full((n, n), MAX_MOVES + 1, dtype=np.int8)
    parent: list[dict[int, tuple[int, str]]] = []
    for source in range(n):
        distance[source, source] = 0
        tree: dict[int, tuple[int, str]] = {}
        queue = deque([source])
        while queue:
            node = queue.popleft()
            if distance[source, node] >= MAX_MOVES:
                continue
            for label, t in neighbours[node]:
                if distance[source, t] > distance[source, node] + 1:
                    distance[source, t] = distance[source, node] + 1
                    tree[t] = (node, label)
                    queue.append(t)
        parent.append(tree)
    masks = [np.where(distance == d, 0, NEG).astype(np.int64) for d in range(MAX_MOVES + 1)]
    return Moves(neighbours, distance, parent, masks)


def angle_apart(a: float, b: float) -> float:
    d = (a - b) % 360
    return min(d, 360 - d)


class Engine:
    """One grammar on one wheel: the vector step of the line programme over every chain of one word."""

    def __init__(self, geometry: Geometry, moves: Moves, board: Board) -> None:
        self.geometry = geometry
        self.moves = moves
        self.board = board

    def word_step(self, state: np.ndarray, readings: tuple) -> np.ndarray:
        """
        new[e] = max over starts s, readings, splits into 1-3 pieces and chains s -> ... -> e of <= 3 moves of
        state[s] + SCALE * (FULL - MOVE_WEIGHT * moves - pieces) + 1 (NEG where the word cannot end at e).
        """
        n = len(state)
        start = np.full((MAX_MOVES + 1, n), NEG, dtype=np.int64)
        start[0] = state
        best = np.full(n, NEG, dtype=np.int64)
        memo: dict[tuple, np.ndarray] = {}
        for reading in readings:
            for split in splits(reading, self.board.index):
                walk = start
                for j in range(len(split)):
                    key = split[: j + 1]
                    if key not in memo:
                        memo[key] = self.advance(walk, self.board.index[split[j]])
                    walk = memo[key]
                    if walk.max() <= NEG // 2:
                        break
                else:
                    weights = (SCALE * MOVE_WEIGHT * np.arange(MAX_MOVES + 1))[:, None]
                    best = np.maximum(best, (walk - weights).max(axis=0) + SCALE * (FULL - len(split)) + 1)
        return np.where(best > NEG // 2, best, NEG)

    def advance(self, walk: np.ndarray, targets: np.ndarray) -> np.ndarray:
        """walk[m, x] = best value at item x after m moves; move to an item of `targets` and take its piece."""
        n = walk.shape[1]
        out = np.full((MAX_MOVES + 1, n), NEG, dtype=np.int64)
        support = np.nonzero((walk > NEG // 2).any(axis=0))[0]
        if not support.size:
            return out
        sub = walk[:, support]
        for d, mask in enumerate(self.moves.masks):
            block = mask[np.ix_(support, targets)]
            cand = (sub[: MAX_MOVES + 1 - d, :, None] + block[None]).max(axis=1)
            out[d:, targets] = np.maximum(out[d:, targets], cand)
        return np.where(out > NEG // 2, out, NEG)


@dataclass(frozen=True)
class Slot:
    ring: int
    place: int
    start: float
    end: float
    kind: str
    text: str
    readings: tuple
    angles: tuple
    letter_units: tuple
    unit_spans: tuple

    @property
    def middle(self) -> float:
        return self.start + ((self.end - self.start) % 360) / 2


@dataclass(frozen=True)
class Geometry:
    """The positions of the items of rings 1-4 and their glyph items (box.sources.wheel.glyph_rings) to cut."""

    slots: tuple
    glyphs: dict

    def index(self, ring: int, place: int) -> int:
        return next(k for k, s in enumerate(self.slots) if s.ring == ring and s.place == place)

    def piece_span(self, k: int, piece: tuple, board: Board) -> tuple[float, float] | None:
        """The arc of the letters of a piece in item k (its first place in the item; None where unknown)."""
        slot = self.slots[k]
        if board.texts[k] != slot.text or not slot.unit_spans:
            other = next(j for j, s in enumerate(self.slots) if s.text == board.texts[k])
            slot = self.slots[other]
        for reading, units in zip(slot.readings, slot.letter_units):
            for i in range(len(reading) - len(piece) + 1):
                if reading[i : i + len(piece)] == piece and slot.unit_spans:
                    return slot.unit_spans[units[i]][0], slot.unit_spans[units[i + len(piece) - 1]][1]
        return None

    def cut(self, k: int, offset: float) -> list[int]:
        """Items cut on rings 1-4 by a line through every letter of item k, turned by `offset` (0 thread, 180 ruler)."""
        out = []
        side = FRONT if offset == 0 else BACK
        for angle in self.slots[k].angles:
            for ring in RINGS:
                for cut in cuts_on_ring(self.glyphs[ring], ring, (angle + offset) % 360, 0.0, side):
                    item = cut.item or nearer(cut, (angle + offset) % 360)
                    out.append(self.index(ring, item.place))
        return list(dict.fromkeys(out))

    def name(self, k: int, board: Board) -> str:
        s = self.slots[k]
        return f"r{s.ring}.{s.place} {board.texts[k]} [{s.start:.1f}-{s.end:.1f}]"


def nearer(cut, angle: float):
    """The item nearer to a line that fell into a gap."""
    before, after = cut.neighbours
    return before if (angle - before.end) % 360 <= (after.start - angle) % 360 else after


@dataclass
class Board:
    """The contents of the slots (text and readings per position) and the anchor of q."""

    texts: tuple
    readings: tuple
    anchor: int

    def __post_init__(self) -> None:
        index: dict[tuple, set[int]] = {}
        for k, readings in enumerate(self.readings):
            for reading in readings:
                for i in range(len(reading)):
                    for j in range(i + 1, len(reading) + 1):
                        index.setdefault(reading[i:j], set()).add(k)
        self.index = {piece: np.array(sorted(ks)) for piece, ks in index.items()}

    def swapped(self, k: int) -> Board:
        texts, readings = list(self.texts), list(self.readings)
        a = self.anchor
        texts[a], texts[k] = texts[k], texts[a]
        readings[a], readings[k] = readings[k], readings[a]
        return Board(tuple(texts), tuple(readings), k)


@dataclass
class Moves:
    neighbours: list
    distance: np.ndarray
    parent: list
    masks: list

    def path(self, source: int, target: int) -> list[str]:
        return [label for label, _ in self.path_nodes(source, target)]

    def path_nodes(self, source: int, target: int) -> list[tuple[str, int]]:
        """The moves of one shortest chain from source to target with the item each lands on."""
        out = []
        while target != source:
            previous, label = self.parent[source][target]
            out.append((label, target))
            target = previous
        return out[::-1]


@dataclass
class Explanation:
    start: int
    slots: tuple
    pieces: tuple
    moves: int
    n_pieces: int
    alternatives: int = 1

    @property
    def cost(self) -> tuple[int, int]:
        return self.moves, self.n_pieces

    def signature(self) -> tuple:
        return self.slots, self.pieces

    def describe(self, geometry: Geometry, board: Board, moves: Moves) -> str:
        parts, here = [], self.start
        for slot, piece in zip(self.slots, self.pieces):
            path = moves.path(here, slot)
            if path:
                parts.append(" > ".join(path))
            parts.append(f"'{''.join(piece)}' of {geometry.name(slot, board)}")
            here = slot
        alt = f" ={self.alternatives}" if self.alternatives > 1 else ""
        return f"[{self.moves} moves, {self.n_pieces} pieces{alt}] from {geometry.name(self.start, board)}: " + " | ".join(parts)


@dataclass(frozen=True)
class WordForm:
    written: str
    locus: str
    is_q: bool
    readings: tuple


@dataclass(frozen=True)
class Truth:
    latin: str
    start: int
    end: int
    letters: tuple
    pieces: tuple
    slots: tuple
    ops: tuple
    moves: int
    pieces_count: int
    error: bool

    def signature(self) -> tuple:
        return self.slots, self.pieces

    def describe(self, geometry: Geometry, board: Board) -> str:
        pieces = " + ".join(f"'{''.join(p)}' of {geometry.name(s, board)}" for p, s in zip(self.pieces, self.slots))
        ops = ", ".join(self.ops) or "no move"
        err = " (scribal error)" if self.error else ""
        return f"{ops}; {pieces}{err}"


@dataclass
class PlantText:
    lines: list
    truths: list


if __name__ == "__main__":
    main()
