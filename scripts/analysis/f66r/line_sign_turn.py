"""
Question: does the sign beside a line of f66r set how far the inner disc of the wheel f57v is turned against the
outer one while the line is written? RemoteFox 28 Oct 2026 (TODO T122): "on other lines it maybe does not come out
because another letter before the line turns the wheel differently"; line f66r.54 (sign y, qor 1) is built from
the ray of qokar on the wheel as drawn, so y should mean turn 0.

Wheel and grammar: the grammar "thread" of qline_moves (I242, its best axis, z +3.23): a q-word jumps to qokar
(ring 1 place 39), a word is 1-3 pieces (contiguous letters of one reading of an item, wheel letters, canon:
ch = e e, a bench letter = e X e, sh = a bench with s|r|d|y, the a family one letter) along a chain of at most
3 moves; a move is a thread (the same angle on another ring, box.wheel cuts) or a skip of 2 items along the ring;
the line maximises the explained words, then the simplicity 16 - (4 * moves + pieces) per word; free start;
every chain enumerated exactly (qline_moves.Engine). New axis: the inner disc turned by delta * 360/68 degrees
clockwise (delta in 0..67, one mean item of the row of seventeen on ring 2), so a thread from a disc to the
other lands elsewhere; skips and threads inside a disc do not change. Disc layouts (box.wheel.LAYOUTS, agent's
axis as in wave 2): T34 = 12|34 (rings 3 4 turn; main, registered), T234 = 1|234 (rings 2 3 4), T4 = 123|4.
Per line and delta the score s(line, delta); g = s - its mean over delta (a line's own level removed).

Measure (b), the verdict: the turn predicted by the sign's place on the row of seventeen (ring 2):
delta = s * (place(sign) - place(y)) + 17 k (mod 68), s = +-1 the direction, k = 0..3 one quarter for the whole
page (8 models; the max over them in the statistic and in its null); y -> 17 k, so the line with y stands as drawn
at k 0; signs off the row (sh, air, s, @195) give no prediction; r stands on places 4 and 12 (the line takes the
better). P = sum over lines of g at the predicted delta. Null: the signs permuted among the 32 lines, PERMUTATIONS
draws, same code; z = (P - mean) / sd. A best score per line over 68 deltas is no verdict (it rises by chance);
the permuted signs keep every freedom of the model. Beside, (b1) consistency without a model: C = sum over sign
groups of max over delta of the sum of g over the group (one free turn per sign), same permutation null, z cons;
the probe gave it no power at this text size (plants z cons 1.2 and 3.3, see the changes). (a) per line: the best
delta (all ties), the score at 0 and at the best, the rank of 0.
Nulls: the permuted signs (above); the dealt wheels: qokar swapped with BOARDS items of ring 1 far from it (as
qline_moves null a), the same consistency on the same lines with the real signs (rows beside).
Control (box.control, registered before any measurement): plants = f66r-shaped texts (the 32 lines, their
lengths, their signs) written by this grammar from Latin reduced to the 17 letters of f57v_device.fold with the
turn of every line set by a fixed map sign -> delta (row signs by their place, k 0, s +; signs off the row a
fixed random delta per plant; y -> 0), 4 % local scribal errors of the box (control.write); a keyed table picks
q (about a fifth of the words), moves and pieces (qline_moves.plant_word). Negative plants: the same with delta
drawn anew for every line. Plants must give z >= 3 in >= 90 %, negative plants in <= 10 %.
Merges: nothing; every reading of every word and item is an alternative (sh twelve ways, ZL r/s kept apart).
Text: RemoteFox's reading of f66r from paper (box.sources.f66r.blocks(by="paper"), the sign of every line from
paper_rows), as qline_moves.load_lines; under every transcription of the battery (the blocks and the signs exist
only on his paper).

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/f66r/line_sign_turn.py [--cache DIR] > line_sign_turn_run.txt
"""

from __future__ import annotations

import hashlib
import argparse
import dataclasses
import multiprocessing
import pickle
import random
import statistics
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

import numpy as np

from box import report
from box import result
from box import control
from box import sources
from box.wheel import BACK
from box.wheel import FRONT
from box.sources import f66r
from box.sources import wheel
from box.control import streams
from box.wheel.disc import cuts_on_ring
from box.wheel.device_letters import fold
from analysis.f66r import qline_moves as qm

COST = "heavy"
STEPS = 68
STEP_DEG = 360.0 / STEPS
QUARTER = 17
LAYOUTS = {"T34": (3, 4), "T234": (2, 3, 4), "T4": (4,)}
MAIN = "T34"
SKIPS = (2,)
PLANTS = 10
NEGATIVES = 10
BOARDS = 4
PERMUTATIONS = 2000
PROCESSES = 2
Q_SHARE = 0.2
PLAIN_WORDS = 4000
SEED = 2828
PLANT_SPEC = control.PlantSpec(language="latin", phi=0.0, errors=0.04)
SIGN_ALIAS = {"p": "f"}
HOLDS = "z >= 3"
RULE = control.Rule(
    holds=HOLDS,
    checks=(
        control.Check("plant", ("plant",), HOLDS, "at least 0.9"),
        control.Check("negative", ("negative plant",), HOLDS, "at most 0.1"),
    ),
    power=control.Power(effect="excess", sd="null sd", reference="plant", share=0.25),
    show=("value", "null mean", "null sd", "z", "p", "z cons", "delta y", "delta 0 rank y"),
    prediction=(
        'plants (10; map by the place, k 0, s +; 4 % local errors): z >= 3 in >= 9 of 10 (probe 2 of 2, z 5.5 and 5.7);\n'
        "the y lines' best common delta 0 or next to it in most plants (probe 67 and 0); z cons 1 to 3.5 (no power).\n"
        'negative plants (10, delta anew per line): z >= 3 in at most 1 of 10 (probe 0.07 and 0.66).\n'
        'f66r, layout T34 (verdict): z between -1 and 2, no relation sign -> turn; z cons likewise. Line f66r.54 (y) has\n'
        'delta 0 among its best (its pieces lie on the drawn ray of qokar: sheky, oteeody, otodal); the other three y lines\n'
        'not; the per-line best deltas scattered with many ties. Layouts T234 and T4 and the dealt wheels likewise.\n'
    ),
    changes=(
        'probe of 2 plants and 2 negative plants (layout T34), before any look at the manuscript:\n'
        '1. the registered verdict was the consistency C (one free turn per sign group): plants z 1.25 and 3.29, the\n'
        '   plant check failed; variants on the same matrices (groups of >= 2 lines only; the loss of a common turn\n'
        "   against each line's own best; g smoothed over +-1 and +-2 deltas) gave plant 1 z 1.3 to 1.8 every time: the\n"
        '   groups of 2-4 lines on 287 words carry too little; the position model, pooled over every row sign, gave\n'
        '   z 5.5 and 5.7 with negatives at 0.07 and 0.66;\n'
        '2. so the verdict became the position model (z), C stays beside (z cons); 10 plants and 10 negatives (the probe\n'
        '   took 62 s for 4 texts)\n'
        "3. 30 Oct 2026 (battery, phase 3a): the paper lines in the battery's alphabet, the book of the plants from its\n"
        "   hands; the consistency C sums its sign groups in sorted order (a set walked in hash order moved its last\n"
        "   bits from process to process); the battery scores on one worker.\n"
    ),
)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    parser.add_argument("--plants", type=int, default=PLANTS)
    parser.add_argument("--negatives", type=int, default=NEGATIVES)
    parser.add_argument("--boards", type=int, default=BOARDS)
    parser.add_argument("--probe", action="store_true", help="plants and negative plants only, no manuscript")
    parser.add_argument("--cache", type=Path, default=None, help="directory for the score matrices (reused between runs)")
    args = parser.parse_args()
    measure_all(sources.using(), args.plants, args.negatives, args.boards, args.probe, args.cache, PROCESSES)


def run(setting: sources.Sources) -> result.Result:
    """The battery: z of the position model on f66r for the three layouts (12|34 the verdict), z cons, the y lines' turn."""
    control_run, verdict, banner = measure_all(setting, PLANTS, NEGATIVES, BOARDS, False, None, 1)
    numbers = []
    for layout in LAYOUTS:
        row = f"f66r {layout}"
        numbers += [
            result.Number(f"z {layout}", result.row_value(control_run, row, "z"), "", f"z modelu polohy znaku, rozložení {layout}"),
            result.Number(f"z cons {layout}", result.row_value(control_run, row, "z cons"), "", f"z shody otočení ve skupině znaku, rozložení {layout}"),
        ]
    numbers.append(result.Number("delta y", result.row_value(control_run, f"f66r {MAIN}", "delta y"), "", "nejlepší společné otočení řádků se znakem `y`"))
    plants = [row for row in control_run.rows if row.name == "plant"]
    negatives = [row for row in control_run.rows if row.name == "negative plant"]
    plant_z = statistics.median(float(row.values["z"]) for row in plants)
    passed = result.control_passed(verdict)
    said = " / ".join(result.czech(result.row_value(control_run, f"f66r {layout}", "z")) for layout in LAYOUTS)
    return result.Result(
        name="line_sign_turn",
        title="Znak u řádku f66r jako otočení vnitřního disku",
        question="Nastavuje znak vedle řádku f66r, o kolik je vnitřní disk kola f57v otočený proti vnějšímu, když se řádek píše?",
        sentence=f"Model polohy znaku na řadě (δ = ±(místo − místo `y`) + 17k) proti znakům permutovaným mezi řádky: z {said} (rozložení 12|34 / 1|234 / 123|4; 12|34 verdikt); nejlepší společné otočení řádků s `y` {int(numbers[-1].value)}.",
        numbers=tuple(numbers),
        null=f"znaky permutované mezi 32 řádky ({PERMUTATIONS} losů), týž kód",
        check=result.Check(passed, f"zasazená latina s otočením podle znaku má mít z ≥ 3 v ≥ 90 % ({sum(float(r.values['z']) >= 3 for r in plants)} z {len(plants)}, medián z {result.czech(plant_z)}), otočení losované znovu na řádek nejvýš v 10 % ({sum(float(r.values['z']) >= 3 for r in negatives)} z {len(negatives)})" + (", prošla." if passed else ", neprošla."), (result.Number("plant z", plant_z, "", "medián z zasazeného textu"),), bounds=result.control_bounds(control_run)),
        verdict=result.from_control(verdict.word),
        facts=("I245",),
        reads="jeho přepis f66r z papíru po blocích se znakem u řádku (i pod ZL), všechna čtení slov v abecedě běhu; gramatika nit + skok 2 z qline_moves",
        banner=banner,
    )


def measure_all(setting: sources.Sources, plant_count: int, negative_count: int, board_count: int, probe: bool, cache: Path | None, processes: int) -> tuple[control.Control, control.Verdict, str]:
    setup(setting)
    lines, labels, signs = STATE["lines"], STATE["labels"], STATE["signs"]
    run = control.Control("line_sign_turn", RULE, measure, seed=SEED, spec=PLANT_SPEC, script=__file__, alphabet=setting.alphabet, streams="row")
    banner = sources.banner(f66r.lines("paper", setting.alphabet)[0][0], wheel.items(1), wheel.glyphs(1))
    print(run.header(banner))
    print(f"f66r by paper: {len(lines)} lines, {sum(len(x) for x in lines)} words; signs {dict(Counter(signs))}")
    print(f"turn: delta in 0..{STEPS - 1}, {STEP_DEG:.3f} degrees each, clockwise; grammar thread, skip {SKIPS}; layouts {LAYOUTS} (main {MAIN})")
    print("place of each sign on the row (1-based, first quarter): " + ", ".join(f"{s} {[p + 1 for p in row_places(s)] or '-'}" for s in sorted(set(signs))))
    print()

    boards = STATE["boards"]
    texts = []
    for k in range(plant_count):
        texts.append(("plant", k, plant_lines(k, negative=False)))
    for k in range(negative_count):
        texts.append(("negative plant", k, plant_lines(k, negative=True)))
    jobs = [(MAIN, 0, t[2]) for t in texts]
    if not probe:
        jobs += [(layout, 0, lines) for layout in LAYOUTS]
        jobs += [(MAIN, b, lines) for b in range(1, 1 + board_count)]
    progress = report.Progress(report.job_name(), total=len(jobs) * STEPS, part="deltas")
    matrices = score_matrices(jobs, progress, cache, processes)
    progress.finish()

    for (name, k, plines), matrix in zip(texts, matrices):
        run.candidate(name, f"{name} {k}", (matrix, signs))
    print_plants(texts, matrices[: len(texts)], signs)
    if probe:
        verdict = run.verdict()
        print(run.report(verdict))
        return run, verdict, banner

    at = len(texts)
    by_layout = dict(zip(LAYOUTS, matrices[at : at + len(LAYOUTS)]))
    at += len(LAYOUTS)
    run.manuscript(f"f66r {MAIN}", (by_layout[MAIN], signs))
    for layout in LAYOUTS:
        if layout != MAIN:
            run.manuscript(f"f66r {layout}", (by_layout[layout], signs), verdict=False)
    for b, matrix in enumerate(matrices[at:], start=1):
        slot = STATE["geometry"].slots[boards[b].anchor]
        run.manuscript(f"qokar at r1.{slot.place}", (matrix, signs), verdict=False)

    for layout in LAYOUTS:
        print_lines(by_layout[layout], layout, lines, labels, signs)
    print_groups(by_layout[MAIN], signs)
    print_pieces(by_layout[MAIN], lines, labels, signs)
    verdict = run.verdict()
    print(run.report(verdict))
    return run, verdict, banner


STATE: dict = {}


def setup(setting: sources.Sources = sources.using()) -> None:
    """The geometry, the wheels (real and dealt), the lines of f66r with their signs: loaded once, before the workers fork."""
    geometry = qm.load_geometry()
    real = qm.real_board(geometry)
    dealt = qm.null_boards(real, geometry)
    boards = [real, *dealt[:: max(1, len(dealt) // BOARDS)][:BOARDS]]
    _, _, labels, sign_of, everything = qm.load_lines(setting.alphabet)
    STATE.update(geometry=geometry, boards=boards, lines=everything, hands=control.hands(reading=setting.transcription, alphabet=setting.alphabet))
    STATE["labels"] = [labels[qm.line_key(line)] for line in everything]
    STATE["signs"] = [sign_of[qm.line_key(line)][0] for line in everything]


def turns_of(layout: str, delta: int) -> tuple[float, ...]:
    """The turn of rings 0-4 in degrees: the rings of the inner disc of the layout by delta steps, the rest 0."""
    return tuple(delta * STEP_DEG if ring in LAYOUTS[layout] else 0.0 for ring in range(5))


@dataclass(frozen=True)
class TurnedGeometry(qm.Geometry):
    """qline_moves' geometry with every ring turned: a thread from a letter lands where its turned angle meets a ring turned by its own disc."""

    turns: tuple = (0.0,) * 5

    def cut(self, k: int, offset: float) -> list[int]:
        out = []
        side = FRONT if offset == 0 else BACK
        own = self.turns[self.slots[k].ring]
        for angle in self.slots[k].angles:
            theta = (angle + own + offset) % 360
            for ring in qm.RINGS:
                for cut in cuts_on_ring(self.glyphs[ring], ring, theta, self.turns[ring], side):
                    item = cut.item or qm.nearer(cut, (theta - self.turns[ring]) % 360)
                    out.append(self.index(ring, item.place))
        return list(dict.fromkeys(out))


MOVES: dict = {}


def moves_of(layout: str, delta: int) -> tuple[TurnedGeometry, qm.Moves]:
    key = (layout, delta % STEPS)
    if key not in MOVES:
        base = STATE["geometry"]
        geometry = TurnedGeometry(base.slots, base.glyphs, turns_of(layout, delta % STEPS))
        MOVES[key] = (geometry, qm.build_moves(geometry, "thread", SKIPS))
    return MOVES[key]


def line_scores(task: tuple) -> list[int]:
    """The simplicity score of every line on one wheel (layout, board, delta)."""
    layout, board, delta, lines = task
    geometry, moves = moves_of(layout, delta)
    engine = qm.Engine(geometry, moves, STATE["boards"][board])
    return [qm.line_value(engine, line)[0] // qm.SCALE for line in lines]


def score_matrices(jobs: list, progress: report.Progress, cache: Path | None, processes: int) -> list[np.ndarray]:
    """For every job (layout, board, lines): the matrix lines x STEPS of scores; computed on PROCESSES workers, cached by content."""
    out: list[np.ndarray | None] = []
    todo = []
    for layout, board, lines in jobs:
        key = hashlib.sha256(pickle.dumps((layout, board, SKIPS, STEPS, [[w.readings for w in line] for line in lines], [w.is_q for line in lines for w in line]))).hexdigest()[:20]
        path = cache / f"{key}.npy" if cache else None
        if path and path.exists():
            out.append(np.load(path))
            progress.advance(STEPS, f"{layout} cached")
        else:
            out.append(None)
            todo.append((len(out) - 1, path, layout, board, lines))
    tasks = [(j, delta, (layout, board, delta, lines)) for j, _, layout, board, lines in todo for delta in range(STEPS)]
    results: dict[int, dict[int, list[int]]] = {j: {} for j, *_ in todo}
    with multiprocessing.get_context("fork").Pool(processes) as pool:
        for (j, delta, _), scores in zip(tasks, pool.imap(line_scores, [t for _, _, t in tasks], chunksize=1)):
            results[j][delta] = scores
            progress.advance(1, f"job {j} delta {delta}")
            if len(results[j]) == STEPS:
                matrix = np.array([results[j][d] for d in range(STEPS)], dtype=np.int64).T
                out[j] = matrix
                path = next(p for i, p, *_ in todo if i == j)
                if path:
                    path.parent.mkdir(parents=True, exist_ok=True)
                    np.save(path, matrix)
    return out


def row_places(sign: str) -> list[int]:
    """0-based places of the first quarter of the row (ring 2) that read as the sign (p and f one place); [] off the row."""
    readings = {r for r in wheel_readings(sign)}
    places = []
    for item in wheel.row()[:QUARTER]:
        units = {tuple(alt) for unit in item.units for alt in unit}
        if readings & units:
            places.append(item.place)
    return places


def wheel_readings(sign: str) -> set[tuple]:
    word = next((w for b in f66r.blocks(by="paper") for w in b.signs if w.word.written == sign), None)
    readings = set(word.word.readings()) if word else {tuple(sign)}
    alias = SIGN_ALIAS.get(sign)
    return readings | ({(alias,)} if alias else set())


Y_PLACE = 14


def predicted(sign: str, direction: int, k: int) -> list[int]:
    return [(direction * (p - Y_PLACE) + QUARTER * k) % STEPS for p in PLACES.get(sign, [])]


PLACES: dict = {}


def measure(data: tuple, rng: random.Random) -> dict:
    """
    Consistency of the turn among lines with the same sign (C, its null by permuted signs, z) and the score at the
    turn predicted by the sign's place on the row (P, z pos); beside: the best common delta of the y lines and the
    rank of delta 0 among them.
    """
    matrix, signs = data
    for s in set(signs):
        if s not in PLACES:
            PLACES[s] = row_places(s)
    g = matrix - matrix.mean(axis=1, keepdims=True)
    labels = np.array(signs)
    c, p = consistency(g, labels), position(g, labels)
    cs, ps = [], []
    shuffled = list(signs)
    for _ in range(PERMUTATIONS):
        rng.shuffle(shuffled)
        perm = np.array(shuffled)
        cs.append(consistency(g, perm))
        ps.append(position(g, perm))
    mean, sd = statistics.fmean(cs), statistics.stdev(cs)
    pmean, psd = statistics.fmean(ps), statistics.stdev(ps)
    y = g[labels == "y"].sum(axis=0)
    return {
        "value": p,
        "null mean": pmean,
        "null sd": psd,
        "excess": p - pmean,
        "z": (p - pmean) / psd if psd else float("nan"),
        "p": (1 + sum(x >= p for x in ps)) / (1 + len(ps)),
        "C": c,
        "z cons": (c - mean) / sd,
        "p cons": (1 + sum(x >= c for x in cs)) / (1 + len(cs)),
        "delta y": int(np.argmax(y)),
        "delta 0 rank y": int((y > y[0]).sum()),
    }


def consistency(g: np.ndarray, labels: np.ndarray) -> float:
    return float(sum(g[labels == s].sum(axis=0).max() for s in sorted(set(labels.tolist()))))


def position(g: np.ndarray, labels: np.ndarray) -> float:
    best = -np.inf
    for direction in (1, -1):
        for k in range(STEPS // QUARTER):
            total = 0.0
            for line, sign in enumerate(labels.tolist()):
                deltas = predicted(sign, direction, k)
                if deltas:
                    total += max(g[line, d] for d in deltas)
            best = max(best, total)
    return best


def plant_lines(k: int, negative: bool) -> list:
    """
    An f66r-shaped text (its 32 lines, their lengths and signs) written by the grammar with the turn of each line
    from a fixed map sign -> delta (negative: delta drawn anew per line), from the k-th Latin text in 17 letters.
    """
    lines, signs = STATE["lines"], STATE["signs"]
    real = STATE["boards"][0]
    rng = random.Random(streams.salted_seed(SEED + (5000 if negative else 100) + k))
    for s in set(signs):
        PLACES.setdefault(s, row_places(s))
    if negative:
        per_line = [rng.randrange(STEPS) for _ in lines]
    else:
        table = {s: (PLACES[s][0] - Y_PLACE) % STEPS if PLACES[s] else rng.randrange(STEPS) for s in sorted(set(signs))}
        table["y"] = 0
        per_line = [table[s] for s in signs]
    texts = sources.corpora.texts("latin")
    plain = [tuple(w) for w in fold(control.plain_words(texts[k % len(texts)].name, "latin", PLAIN_WORDS))]
    plain = plain[: sum(len(x) for x in lines)]
    key = {c: rng.randrange(1000) for c in sorted({c for w in plain for c in w})}
    initials = Counter(w[0] for w in plain)
    q_letters, share = set(), 0.0
    for c in sorted(initials, key=lambda c: key[c]):
        if share >= Q_SHARE:
            break
        q_letters.add(c)
        share += initials[c] / len(plain)
    state = [rng.choice([s for s in range(len(real.texts)) if qm.plain_letters(real.readings[s][0])])]

    def encode(word: tuple[str, ...], place: control.Place) -> tuple[str, ...]:
        line = int(place.page.split(":")[1])
        _, moves = moves_of(MAIN, per_line[line])
        truth = qm.plant_word(word, word[0] in q_letters, state[0], key, real, moves)
        state[0] = truth.end
        return truth.letters

    shape = control.Written("f66r", [[w.readings[0] for w in line] for line in lines], [str(j) for j in range(len(lines))], [str(j) for j in range(len(lines))])
    book = control.Book.of(STATE["hands"], random.Random(streams.salted_seed(SEED + 1)))
    written = control.write(plain, control.lay_out(len(plain), shape), encode, control.Cipher.of(plain, book, rng), book, PLANT_SPEC, rng)
    return [[qm.WordForm("".join(u), "plant", u[0] == "q", (tuple(u),)) for u in units] for units in written.lines]


def best_deltas(row: np.ndarray) -> list[int]:
    return np.flatnonzero(row == row.max()).tolist()


def short(deltas: list[int]) -> str:
    return ",".join(map(str, deltas[:6])) + (f" (+{len(deltas) - 6})" if len(deltas) > 6 else "")


def print_plants(texts: list, matrices: list, signs: list) -> None:
    print("=" * 110)
    print("PLANTS (main layout): per text the best common delta of the y lines (truth 0 for plants) and how the per-line best delta meets the truth")
    for (name, k, _), matrix in zip(texts, matrices):
        g = matrix - matrix.mean(axis=1, keepdims=True)
        y = g[np.array(signs) == "y"].sum(axis=0)
        print(f"  {name:15} {k}: y lines best delta {short(best_deltas(y))}; lines whose best set holds delta 0: {sum(0 in best_deltas(r) for r in matrix)}/{len(matrix)}")


def print_lines(matrix: np.ndarray, layout: str, lines: list, labels: list, signs: list) -> None:
    print()
    print("=" * 110)
    print(f"(a) PER LINE, layout {layout}: best delta (all ties), score at 0 / best / mean over delta, rank of 0 (deltas strictly better), delta predicted by the place (s +, k 0)")
    print(f"  {'line':12} {'locus':8} {'sign':6} {'q':>2} {'best delta':24} {'at 0':>5} {'best':>5} {'mean':>6} {'rank0':>5}  pred")
    for line, label, sign, row in zip(lines, labels, signs, matrix):
        pred = predicted(sign, 1, 0)
        print(f"  {label:12} {line[0].locus:8} {sign:6} {sum(w.is_q for w in line):>2} {short(best_deltas(row)):24} {row[0]:>5} {row.max():>5} {row.mean():>6.1f} {int((row > row[0]).sum()):>5}  {pred or '-'}")
    gain = matrix.max(axis=1) - matrix[:, 0]
    print(f"  total: at 0 {matrix[:, 0].sum()}, sum of per-line best {matrix.max(axis=1).sum()} (gain {gain.sum()}, the free choice of 68 per line; not a verdict)")


def print_groups(matrix: np.ndarray, signs: list) -> None:
    g = matrix - matrix.mean(axis=1, keepdims=True)
    labels = np.array(signs)
    print()
    print("=" * 110)
    print(f"(b) SIGN GROUPS, layout {MAIN}: best common delta of the group, its summed gain over the lines' means, the members' own best deltas, the predicted delta")
    for s in sorted(set(signs), key=lambda s: (-signs.count(s), s)):
        rows = g[labels == s]
        total = rows.sum(axis=0)
        own = "; ".join(short(best_deltas(r)) for r in matrix[labels == s])
        print(f"  {s:6} n {len(rows)}  common {short(best_deltas(total)):18} gain {total.max():+6.1f}  at 0 {total[0]:+6.1f}  pred {predicted(s, 1, 0) or '-'}  own: {own}")
    print("  position models (direction s, quarter k): sum of g at the predicted delta over the lines with a row sign")
    for direction in (1, -1):
        cells = []
        for k in range(STEPS // QUARTER):
            total = sum(max(g[j, d] for d in predicted(sign, direction, k)) for j, sign in enumerate(signs) if predicted(sign, direction, k))
            cells.append(f"k {k}: {total:+6.1f}")
        print(f"    s {direction:+d}  " + "   ".join(cells))


def print_pieces(matrix: np.ndarray, lines: list, labels: list, signs: list) -> None:
    """Where each word of the three lines most improved by a turn takes its pieces, on the turned wheel: item, ring, place, arcs as drawn and on the page."""
    gain = matrix.max(axis=1) - matrix[:, 0]
    order = sorted(range(len(lines)), key=lambda j: -gain[j])[:3]
    real = STATE["boards"][0]
    for j in order:
        delta = min(best_deltas(matrix[j]), key=lambda d: min(d, STEPS - d))
        geometry, moves = moves_of(MAIN, delta)
        engine = qm.Engine(geometry, moves, real)
        value, history = qm.line_value(engine, lines[j])
        print()
        print("=" * 110)
        print(f"WHERE IT TAKES: {labels[j]} ({lines[j][0].locus}, sign {signs[j]}), layout {MAIN} turned delta {delta} = {delta * STEP_DEG:.1f} deg; score {value // qm.SCALE} (at 0 {matrix[j, 0]})")
        print("  item = ring.place text, arc as drawn and [on the page] after the turn; pieces in wheel letters")
        for word, step in zip(lines[j], qm.backtrack(engine, lines[j], history)):
            if step is None:
                print(f"  {word.written:12} -- not explained")
                continue
            parts, here = [], step.start
            for slot, piece in zip(step.slots, step.pieces):
                for move, node in moves.path_nodes(here, slot):
                    parts.append(f"{move} -> {name(geometry, node, real)}")
                parts.append(f"'{qm.show(piece)}' of {name(geometry, slot, real)}")
                here = slot
            print(f"  {word.written:12} [{step.moves} moves, {step.n_pieces} pieces] from {name(geometry, step.start, real)}: " + " | ".join(parts))


def name(geometry: TurnedGeometry, k: int, board: qm.Board) -> str:
    s = geometry.slots[k]
    t = geometry.turns[s.ring]
    page = f" [{(s.start + t) % 360:.1f}-{(s.end + t) % 360:.1f}]" if t else ""
    return f"r{s.ring}.{s.place} {board.texts[k]} {s.start:.1f}-{s.end:.1f}{page}"


if __name__ == "__main__":
    main()
