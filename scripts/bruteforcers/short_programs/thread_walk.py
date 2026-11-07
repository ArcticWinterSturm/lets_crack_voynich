"""
Step 2b of peeling the last step: the thread walks along the row's signs and the scribe copies what lies under it
(the brief of the walk, 7 Nov 2026; RemoteFox: "nepůjde jednou o 32° a podruhé o 84°. půjde po čtvrtkách a půlkách,
nebo po znacích nadtím a podtím", "to upřímně taky zapiš, že se krokovalo po znacích. dává mi to větší smysl.",
"počítej s tím, že může rotovat víc než jedno kolo", a word carries 2 to 4 letters). Step 2 (I292) found that one
block a word cannot write `qo-`, `ch-`/`sh-`, the benches or long words; they need 2.6 to 2.7 pieces from different
rings (`qokeeody` = `qok` from ring 1 + `eeody` from ring 4). This is the simplest human procedure that can: the thread
goes from sign to neighbouring sign of the row and the scribe copies a piece of ring 1, 3 or 4 under it.

Question  Does the thread on the drawn wheel walk a shorter way than on a dealt wheel, at the same coverage? Is there
          a step S (in signs of the row) under which the walk writes the text without filler (coverage >= 0.95) and
          the reader with the same wheel reads it back uniquely?

Model     (the brief's choices RemoteFox did not make are axes, reported as such)
  thread  stands on a place N of the row (68 places, across the seams of the quarters); between consecutive pieces,
          inside a word and across the space, it moves by at most S places either way: S = 0, 1, 2, 3, 5 and
          infinity (free). S = 0 is one line for a whole section (I282, I290).
  piece   under the thread, of ring 1, 3 or 4: the whole item, or the part up to and with the sign under the thread
          (`before`), or from it on (`after`) (steps.fixed_cut). The point of the thread inside the row's sign (start,
          middle, end; I291) is the scribe's choice per piece (axis: the middle only). On f66r 1/4 `qok` of ring 1 is
          `before` only from the start of `d` q4 (I292), so without the point the known answer cannot be written.
  word    2 to 4 pieces ("2-4 písmena"); 1 to any for comparison.
  pair    `before` and then `after` of one item under one thread (move 0, the same point): `double`, a piece of its
          own, the sign under the thread written twice; `item`, no pair, the scribe copies the whole item (one piece).
  disc    rings 3 and 4 turn together (12|34) against rings 1 and 2, the turn aimed by a beak at a sign of the row
          (steps.settings: three beaks x 68 places = 204 turns; "po znacích"); held by the section: f66r by line,
          f66r and f58r by paragraph. Two turning discs (12|3|4) not here (cost).
  line    inside a section the thread at a new line is free (`free`) or goes on (`carry`).
  slip    a word that cannot be written: the thread is free after it (`free`) or stays (`stay`). A slip is no word.
Reader    VM2: reading.thread_walk_reader (the thread a state, the letter the move, the setting a hole), the letters'
          values reading.thread_walk_model (minus the move): the best path writes the most words and among them walks
          the shortest way. The scan over the 204 settings and the nulls is the same recursion in numpy (Board,
          section_costs: the cost 1000 x slips + places walked); the VM reads the best setting and gives the
          positions, and a test checks that both give the same value.
Measures  (written before the runs)
  (d)     coverage without filler: the share of words written on the best path (no slip), connected text and the
          labels of f66r apart (a label is its own section);
  path    the places walked on the best path, per line and per piece written; the share of moves 0 / 1 / 2+;
  reader  under the best setting, per word written: the readings (position sequences that write it from the thread
          where the path entered it, within S, 2-4 pieces; median, share with one), against the free reading (any
          entry, S infinite); ties: the share of words with more than one shortest position sequence between the
          path's entry and exit; the settings tied per section;
  pins    where the thread stands at the words with a piece that holds `q`, `p` or starts with `ch` or `sh`, and the
          places walked between them. Read from the wheel before the run: `q` only on ring 1 `qokar` (222.3-231.4
          degrees, the thread over `l` / `d` q4, places 52, 53); `p` on ring 1 `pchchy` (148.3-156.2, `r` / `v` q3,
          37, 38) and also `opaiin` (166.1-174.7, `m` q3, 41; the brief has only `pchchy`); `ch` starts the items
          `chedaiin`, `chety` of ring 3 and the `after` parts of `soefchees`, `pchchy` (ring 1), `ofchey`, `tchor`
          (ring 3). Prediction (the brief): f66r line 1 has `p` in four words (`pdaiin`, `opchedy`, `ypches`,
          `cholpchd`), line 2 four words `qok` (`qokeedar`, `qokeedy`, `qokal`, `qokshd`), so between them the thread
          walks about 12 to 16 places (q3 `r`..`m` -> q4 `l`/`d`) unless the line starts free;
  output  the positions (place of the row, ring, cut, point, piece, setting, move, tie) as JSONL.
Nulls     counted by the same code, the setting chosen again:
  dealt   angle_rings.dealt (the items of rings 1, 3, 4 dealt among the arcs; the row stays): the same model and S,
          20 draws, the best configuration 50. It moves `qokar`, `pchchy`, `chedaiin` and `chety` too, so the pins lie
          elsewhere;
  shuffle the words shuffled inside every line (the path and the positions), 20 draws;
  sign    negative control: one glyph under the thread (`sign` of rings 1, 3, 4), any number of pieces a word;
  S inf   the thread free per piece.
  foreign (added after the control: the drawn wheel read a plant of a dealt wheel better than 20 other dealt wheels,
          S = 1 0.812 against 0.764-0.804, and an evened drawn wheel the same, so not the glyphs' widths) the dealt
          null's bias: FOREIGN_PLANTS plants written by the walk (S = 1) on dealt wheels outside the null's draws, in
          the shape of the measured text, read by the drawn wheel against the same 20 dealt wheels (`calibrate`).
Criterion (written before the manuscript ran; the agent of the wheel, 7 Nov): five foreign plants are too few for a
          spread in sd, so the rule has no distribution: the manuscript counts only where the drawn wheel's z against
          the dealt wheels (coverage up, walk per word down) lies beyond the z of every one of the five foreign
          plants at the same S, and above the shuffled words; even then the verdict is at most "weak". Every value is
          listed, not a mean. S = 1 and S = 5 are reported side by side (I290 is written whole at S = 5, in places of
          the row, a unit other than Fable's clicks). The disc's turn is told in signs of the row (the beak aimed at a
          sign); settings within one sign write the same.
          p = (1 + draws at least as good) / (1 + draws), z = (drawn - mean) / sd of the draws. The rule holds only above both the dealt wheel and the
          shuffled words; the drawn wheel should win mainly by the length of the path at the same coverage. The axes
          of `best` against 20 dealt draws, the pair `item` against 10 (its scan is ten times slower).
Manuscript (prediction written before the nulls ran; the drawn wheel's coverage was seen once while timing the scan,
          2-4 pieces: f66r by line 0.40 / 0.57 / 0.66 / 0.98 at S = 0 / 1 / 2 / inf, f58r 0.29 / 0.46 / 0.56 / 0.94)
          no S <= 5 reaches 0.95, so the walk alone is no rule of the outer layer; at finite S the dealt wheel writes
          about as many words (as in step 2); at S inf the drawn wheel walks shorter than the dealt wheels on f66r by
          line (p <= 0.1, the lines like I290), on f58r not clearly.
Control   (predictions written before the runs; control_run.txt)
  plant   written by the walk (S = 1, the disc held by the line, f58r's lines and word lengths, 2-4 pieces, the point
          a choice, no pair, 4 % of the words with a local slip of the scribe, no filler): coverage at S = 1 >= 0.9,
          at S = 0 clearly lower, from S = 1 on flat (+ <= 0.05 up to S = 5); coverage at S = 1 above every dealt draw
          and the walk at S infinite shorter than every dealt draw (p <= 0.05); the reader recovers the true setting
          in at least half of the lines and the true place for at least half of the pieces.
  dealt   the same plant written on a dealt wheel: the drawn wheel reads it no better than other dealt wheels
          (p > 0.05 in coverage at S = 1 and length at S infinite).
  I290    f66r line 4 (`qokeeody qokeody qokeody qokar sheky qokeeody okedy kodary`) with the disc near -30 degrees
          (settings of I290): Fable's least-movement walk, 9.8 clicks with 1-4 pieces, 10.1 with 2-4, window `f/p` q3
          to `r` q4 (places 42-54). Prediction: 8 of 8 words at S <= 3, the walk 6 to 16 places, all threads on
          places 40 to 56. A reader that cannot repeat it only says it cannot express it.
Merges    the wheel's units (`sh`, `ch` signs of the wheel; the a family by glyphs); r and s apart, k and t apart. His
          reading (box.sources), f66r text lines from paper.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/thread_walk.py control > results/2026-11-07_thread_walk/control_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/thread_walk.py measure --text f66r:line > results/2026-11-07_thread_walk/measure_f66r_line.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/thread_walk.py best --text f66r:line --step 2 --positions results/2026-11-07_thread_walk/positions_f66r_line.jsonl > ...
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/thread_walk.py demo --step 2 > results/2026-11-07_thread_walk/demo_run.txt
"""

from __future__ import annotations

import sys
import json
import random
import argparse
import statistics
import collections
import dataclasses
from dataclasses import dataclass

import numpy as np

from vm2 import core
from vm2 import lattices
from box.wheel import angle_rings
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import positions as ps

RINGS = (1, 3, 4)
CUT_KINDS = tuple(
    (r, out) for r in range(len(RINGS)) for out in ("item", "before", "after")
)
SIGN_KINDS = tuple((r, "sign") for r in range(len(RINGS)))
POINT_SETS = {3: ("start", "middle", "end"), 1: ("middle",)}
LAYOUT = "12|34"
STEPS = (0, 1, 2, 3, 5, None)
SLIP = 1000.0
INF = np.float32(1e9)
TEXTS = ("f66r:line", "f58r:paragraph", "f66r:paragraph")
DRAWS = 20
BEST_DRAWS = 50
SHUFFLES = 20
NULL_SEED = 8100
SHUFFLE_SEED = 8200
PLANT_SEED = 8300
PLANT_ERRORS = 0.04
PLANT_TRIES = 40
FOREIGN_SEED = 8400
FOREIGN_PLANTS = 3
I290_LINE = 4
I290_SETTINGS = (63, 64, 129, 130, 173, 174)
DEMO_LINES = (0, 1, 4)
SIGN_NAMES = {"@169;v": "169v", "@170;": "170", "@171;": "171", "@172;": "172"}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.strip().split("\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("control", help="the plants and the known answer of I290")
    calibrate = commands.add_parser(
        "calibrate", help="the drawn wheel on plants of dealt wheels in a text's shape"
    )
    calibrate.add_argument("--text", choices=TEXTS, required=True)
    calibrate.add_argument("--plants", type=int, default=FOREIGN_PLANTS)
    calibrate.add_argument(
        "--start", type=int, default=0, help="the first plant's index"
    )
    calibrate.add_argument("--draws", type=int, default=DRAWS)
    measure = commands.add_parser(
        "measure", help="coverage and path over S on a text against the nulls"
    )
    measure.add_argument("--text", choices=TEXTS, required=True)
    measure.add_argument("--draws", type=int, default=DRAWS)
    measure.add_argument("--shuffles", type=int, default=SHUFFLES)
    best = commands.add_parser(
        "best",
        help="one walk on a text: 50 dealt draws, the axes, reader, pins, positions",
    )
    best.add_argument("--text", choices=TEXTS, required=True)
    best.add_argument("--step", type=int, required=True)
    best.add_argument("--draws", type=int, default=BEST_DRAWS)
    best.add_argument("--positions", help="JSONL of the positions")
    demo = commands.add_parser(
        "demo", help="f66r lines 1, 2, 4 and the first paragraph of f58r, word by word"
    )
    demo.add_argument("--step", type=int, required=True)
    demo.add_argument("--draws", type=int, default=DRAWS)
    args = parser.parse_args()
    if args.command == "control":
        control()
        return
    if args.command == "calibrate":
        calibrate_text(args.text, args.plants, args.draws, args.start)
        return
    if args.command == "measure":
        measure_text(args.text, args.draws, args.shuffles)
        return
    if args.command == "best":
        best_walk(args.text, args.step, args.draws, args.positions)
        return
    demo_rows(args.step, args.draws)


def control() -> None:
    """The module's Control: the plant on the drawn wheel, the plant on a dealt wheel, the known answer of I290."""
    universe = Universe()
    drawn = Board(universe)
    shape = ps.manuscript_text("f58r:line")
    emit({"control": "predictions", "text": CONTROL_PREDICTIONS})

    plant = write_plant(drawn, shape, 1, PLANT_SEED, "plant:drawn")
    words = universe.text(plant.text)
    emit(
        {
            "control": "plant on the drawn wheel",
            "sections": len(plant.text.sections),
            "words": len(words.word_type),
        }
    )
    for step in STEPS:
        found = score(drawn, words, Walk(step=step))
        emit(
            {
                "walk": Walk(step=step).name,
                "coverage": found.coverage,
                "walked_per_word": found.per_word,
            }
        )
    against_dealt(
        universe,
        words,
        drawn,
        DRAWS,
        NULL_SEED,
        "dealt wheels reading the plant of the drawn wheel",
    )
    recovered(universe, drawn, words, plant)

    dealt = Board(universe, angle_rings.dealt(angle_rings.load(), NULL_SEED - 1))
    plant = write_plant(dealt, shape, 1, PLANT_SEED + 1, "plant:dealt")
    words = universe.text(plant.text)
    emit(
        {
            "control": "plant on a dealt wheel: the drawn wheel against other dealt wheels"
        }
    )
    against_dealt(
        universe,
        words,
        drawn,
        DRAWS,
        NULL_SEED,
        "dealt wheels reading the plant of a dealt wheel",
    )

    i290(universe, drawn)


CONTROL_PREDICTIONS = (
    "plant S=1 on the drawn wheel: coverage at S=1 >= 0.9, S=0 clearly lower, S=1..5 within 0.05; S=1 coverage "
    "above every dealt draw, walk at S inf shorter than every dealt draw (p <= 0.05); true setting >= 0.5 of the "
    "lines, true place >= 0.5 of the pieces. Plant on a dealt wheel: the drawn wheel p > 0.05 in both. I290 at the "
    "settings near -30: 8 of 8 words at S <= 3, walk 6-16 places, threads on places 40-56."
)


def against_dealt(
    universe: Universe, words: WalkText, drawn: Board, draws: int, seed: int, what: str
) -> None:
    """Coverage at S = 1 and the walk per word at S infinite: the drawn wheel against dealt wheels."""
    walks = (Walk(step=1), Walk(step=None))
    real = [score(drawn, words, walk) for walk in walks]
    null = []
    for draw in range(draws):
        board = Board(universe, angle_rings.dealt(angle_rings.load(), seed + draw))
        null.append([score(board, words, walk) for walk in walks])
    coverage = [n[0].coverage for n in null]
    per_word = [n[1].per_word for n in null]
    emit(
        {
            "null": what,
            "draws": draws,
            "S=1 coverage": real[0].coverage,
            "dealt": spread(coverage),
            "p": p_high(real[0].coverage, coverage),
            "S=inf coverage": real[1].coverage,
            "dealt S=inf coverage": spread([n[1].coverage for n in null]),
            "S=inf walked per word": real[1].per_word,
            "dealt walked": spread(per_word),
            "p walked": p_low(real[1].per_word, per_word),
        }
    )


def recovered(universe: Universe, board: Board, words: WalkText, plant: Plant) -> None:
    """The plant read back by the VM at S = 1: the true setting per line, the true place per piece."""
    walk = Walk(step=1)
    found = score(board, words, walk)
    read = read_walk(universe, board, words, walk, found.settings)
    same_setting = sum(a == b for a, b in zip(found.settings, plant.settings))
    near = sum(
        abs(
            board.wheel.settings[board.settings[a]].rotation.turns[0]
            - board.wheel.settings[board.settings[b]].rotation.turns[0]
        )
        < 2.0
        for a, b in zip(found.settings, plant.settings)
    )
    pieces = same = within = 0
    for row, truth in zip(read.words, plant.truth):
        for got, true in zip(row, truth):
            if got is None or len(got) != len(true):
                continue
            for x, y in zip(got, true):
                pieces += 1
                same += x.place == y.place
                within += (
                    min(
                        (x.place - y.place) % st.PLACES, (y.place - x.place) % st.PLACES
                    )
                    <= 1
                )
    emit(
        {
            "recovered": "plant of the drawn wheel read by the VM at S=1",
            "lines": len(plant.settings),
            "true setting": round(same_setting / len(plant.settings), 3),
            "setting within 2 degrees": round(near / len(plant.settings), 3),
            "pieces compared (words of the true count)": pieces,
            "true place": round(same / max(1, pieces), 3),
            "place within 1": round(within / max(1, pieces), 3),
            "VM value = scan": [-v for v in read.values] == found.costs,
        }
    )


def i290(universe: Universe, board: Board) -> None:
    """f66r line 4 under the settings of I290 (the disc near -30 degrees), read by the VM, against Fable's walk."""
    text = ps.manuscript_text("f66r:line")
    one = ps.Text(
        "f66r:line4",
        [text.sections[I290_LINE]],
        [text.lines[I290_LINE]],
        [text.written[I290_LINE]],
    )
    words = universe.text(one)
    emit(
        {
            "control": "I290",
            "line": " ".join(one.written[0]),
            "settings": list(I290_SETTINGS),
        }
    )
    for pieces in ((2, 4), (1, 4), None):
        for step in (1, 2, 3, 5, None):
            walk = Walk(step=step, pieces=pieces)
            found = score(board, words, walk, I290_SETTINGS)
            row = {
                "walk": walk.name,
                "written": f"{found.words - found.slips}/{found.words}",
                "walked": found.walked,
            }
            if step is not None:
                read = read_walk(universe, board, words, walk, found.settings)
                places = [p.place for word in read.words[0] if word for p in word]
                row["setting"] = describe_setting(board, found.settings[0])
                row["places"] = f"{min(places)}..{max(places)}" if places else None
                row["window"] = (
                    f"{place_name(universe, min(places))} .. {place_name(universe, max(places))}"
                    if places
                    else None
                )
            emit(row)
    walk = Walk(step=3)
    found = score(board, words, walk, I290_SETTINGS)
    read = read_walk(universe, board, words, walk, found.settings)
    print(f"# I290 line, {walk.name}, {describe_setting(board, found.settings[0])}")
    for word, pieces in zip(one.written[0], read.words[0]):
        print("  " + describe_word(universe, board, word, pieces))


def measure_text(name: str, draws: int, shuffles: int) -> None:
    """Coverage and the walk per word over S on a text: the drawn wheel, dealt wheels, shuffled words, `sign`."""
    universe = Universe()
    drawn = Board(universe)
    text = ps.manuscript_text(name)
    words = universe.text(text)
    labels = ps.labels_text(name.split(":")[0])
    label_words = universe.text(labels) if labels is not None else None
    families = {"cut 2-4": {}, "cut any": {"pieces": None}}
    walks = {
        (family, step): Walk(step=step, **kw)
        for family, kw in families.items()
        for step in STEPS
    }
    real = {key: score(drawn, words, walk) for key, walk in walks.items()}
    real_labels = (
        {key: score(drawn, label_words, walk) for key, walk in walks.items()}
        if label_words
        else {}
    )
    moves = {
        key: move_shares(read_walk(universe, drawn, words, walk, real[key].settings))
        for key, walk in walks.items()
        if walk.step is not None
    }
    sign = Board(universe, kind="sign")
    signs = {
        step: score(sign, words, Walk(step=step, pieces=None, kind="sign"))
        for step in STEPS
    }

    dealt = collections.defaultdict(list)
    dealt_labels = collections.defaultdict(list)
    for draw in range(draws):
        board = Board(universe, angle_rings.dealt(angle_rings.load(), NULL_SEED + draw))
        for key, walk in walks.items():
            dealt[key].append(score(board, words, walk))
            if label_words:
                dealt_labels[key].append(score(board, label_words, walk))
        print(f"# dealt draw {draw + 1}/{draws}", file=sys.stderr, flush=True)
    shuffled = collections.defaultdict(list)
    rng = random.Random(SHUFFLE_SEED)
    for draw in range(shuffles):
        mixed = universe.text(shuffled_lines(text, rng, f"{name}:shuffled{draw}"))
        for key, walk in walks.items():
            if key[0] == "cut 2-4":
                shuffled[key].append(score(drawn, mixed, walk))
        print(f"# shuffle {draw + 1}/{shuffles}", file=sys.stderr, flush=True)

    emit(
        {
            "text": name,
            "words": len(words.word_type),
            "sections": len(text.sections),
            "draws": draws,
            "shuffles": shuffles,
        }
    )
    for key, walk in walks.items():
        row = {"family": key[0], "S": "inf" if key[1] is None else key[1]}
        row.update(compared(real[key], dealt[key], shuffled[key]))
        if key in moves:
            row["moves 0/1/2+"] = moves[key]
        if real_labels:
            row["labels coverage"] = real_labels[key].coverage
            row["labels dealt"] = spread([x.coverage for x in dealt_labels[key]])
        emit(row)
    for step, found in signs.items():
        emit(
            {
                "family": "sign any (negative control)",
                "S": "inf" if step is None else step,
                "coverage": found.coverage,
                "walked per word": found.per_word,
            }
        )


def compared(real: Score, dealt: list[Score], shuffled: list[Score]) -> dict:
    """The drawn wheel's coverage and walk per word against the dealt wheels and the shuffled words."""
    out = {"coverage": real.coverage, "walked per word": real.per_word}
    for name, null in (("dealt", dealt), ("shuffled", shuffled)):
        coverage = [x.coverage for x in null]
        per_word = [x.per_word for x in null]
        out[f"{name} coverage"] = spread(coverage)
        out[f"{name} p"] = p_high(real.coverage, coverage)
        out[f"{name} walked"] = spread(per_word)
        out[f"{name} p walked"] = p_low(real.per_word, per_word)
        out[f"{name} z"] = zscore(real.coverage, coverage)
        out[f"{name} z walked"] = zscore(real.per_word, per_word)
    return out


def calibrate_text(name: str, plants: int, draws: int, start: int = 0) -> None:
    """
    The bias of the dealt null (control, plant on a dealt wheel): plants written by the walk (S = 1) on dealt wheels
    that are not among the null's draws, in the shape of the text, read by the drawn wheel and by the null's dealt
    wheels at every S. Their z (and rank) is what the drawn wheel gains on a text it did not write; the manuscript
    counts only beyond it.
    """
    universe = Universe()
    drawn = Board(universe)
    shape = ps.manuscript_text(name)
    boards = [
        Board(universe, angle_rings.dealt(angle_rings.load(), NULL_SEED + draw))
        for draw in range(draws)
    ]
    emit({"calibrate": name, "plants": plants, "draws": draws})
    for k in range(start, start + plants):
        writer = Board(
            universe, angle_rings.dealt(angle_rings.load(), FOREIGN_SEED + k)
        )
        plant = write_plant(writer, shape, 1, PLANT_SEED + 10 + k, f"{name}:foreign{k}")
        words = universe.text(plant.text)
        for step in STEPS:
            walk = Walk(step=step)
            row = {"plant": k, "S": "inf" if step is None else step}
            row.update(
                compared(
                    score(drawn, words, walk),
                    [score(b, words, walk) for b in boards],
                    [],
                )
            )
            emit(
                {
                    key: value
                    for key, value in row.items()
                    if not key.startswith("shuffled")
                }
            )
        print(f"# foreign plant {k + 1}/{start + plants}", file=sys.stderr, flush=True)


def shuffled_lines(text: ps.Text, rng: random.Random, name: str) -> ps.Text:
    """The words shuffled inside every line of every section (the lines and the sections stay)."""
    sections, written = [], []
    for words, lines, strings in zip(text.sections, text.lines, text.written):
        order = list(range(len(words)))
        for line in sorted(set(lines)):
            at = [k for k, n in enumerate(lines) if n == line]
            mixed = at[:]
            rng.shuffle(mixed)
            for k, j in zip(at, mixed):
                order[k] = j
        sections.append([words[j] for j in order])
        written.append([strings[j] for j in order])
    return ps.Text(name, sections, text.lines, written)


def best_walk(name: str, step: int, draws: int, positions: str | None) -> None:
    """One walk on a text: its nulls with more draws, the axes, the reader, the pins and the positions."""
    universe = Universe()
    drawn = Board(universe)
    text = ps.manuscript_text(name)
    words = universe.text(text)
    walk = Walk(step=step)
    found = score(drawn, words, walk)
    read = read_walk(universe, drawn, words, walk, found.settings)
    emit(
        {
            "text": name,
            "walk": walk.name,
            "coverage": found.coverage,
            "walked per word": found.per_word,
            "moves 0/1/2+": move_shares(read),
            "VM value = scan": [-v for v in read.values] == found.costs,
        }
    )
    emit(
        {
            "settings tied per section": spread(found.tied),
            "settings": [describe_setting(drawn, x) for x in found.settings[:6]],
        }
    )
    reader_rows(universe, drawn, words, read)
    pins_rows(universe, words, read)
    if positions:
        with open(positions, "w") as out:
            out.writelines(
                json.dumps(row, ensure_ascii=False) + "\n"
                for row in position_rows(universe, drawn, words, read)
            )

    null = []
    for draw in range(draws):
        board = Board(universe, angle_rings.dealt(angle_rings.load(), NULL_SEED + draw))
        null.append(score(board, words, walk))
        print(f"# dealt draw {draw + 1}/{draws}", file=sys.stderr, flush=True)
    rng = random.Random(SHUFFLE_SEED)
    mixed = [
        score(drawn, universe.text(shuffled_lines(text, rng, f"{name}:best{k}")), walk)
        for k in range(DRAWS)
    ]
    emit({"walk": walk.name, **compared(found, null, mixed)})

    axes = [
        Walk(step=step, pair="item"),
        Walk(step=step, slip="stay"),
        Walk(step=step, points=1),
        Walk(step=step, pieces=None),
    ]
    if not name.endswith(":line"):
        axes.insert(1, Walk(step=step, line="carry"))
    for axis in axes:
        board = Board(universe, points=axis.points) if axis.points != 3 else drawn
        real = score(board, words, axis)
        null = []
        for draw in range(DRAWS if axis.pair == "double" else DRAWS // 2):
            dealt = Board(
                universe,
                angle_rings.dealt(angle_rings.load(), NULL_SEED + draw),
                points=axis.points,
            )
            null.append(score(dealt, words, axis))
        row = {
            "axis": axis.name,
            "coverage": real.coverage,
            "walked per word": real.per_word,
        }
        row.update(
            {k: v for k, v in compared(real, null, []).items() if k.startswith("dealt")}
        )
        emit(row)
        if axis.line == "carry":
            pins_rows(
                universe, words, read_walk(universe, board, words, axis, real.settings)
            )


def reader_rows(
    universe: Universe, board: Board, words: WalkText, read: WalkRead
) -> None:
    """Readings per word from the path's entry under the rule, the free reading, the ties between entry and exit."""
    walk = read.walk
    free = dataclasses.replace(walk, step=None)
    readings, loose, ties = [], [], []
    for s, row in enumerate(read.words):
        setting = read.settings[s]
        for k, word in enumerate(row):
            if word is None:
                continue
            ty = words.types[words.word_type[words.bounds[s] + k]]
            entry = (
                None
                if word[0].move is None
                else (word[0].place - word[0].move) % st.PLACES
            )
            readings.append(word_readings(board, ty, setting, entry, walk))
            loose.append(word_readings(board, ty, setting, None, free))
            ties.append(word_ties(board, ty, setting, entry, word[-1].place, walk))
    emit(
        {
            "reader": "per word written, under its section's setting",
            "words": len(readings),
            "readings median": statistics.median(readings) if readings else None,
            "readings one": round(
                sum(r == 1 for r in readings) / max(1, len(readings)), 3
            ),
            "free readings median": statistics.median(loose) if loose else None,
            "free readings one": round(
                sum(r == 1 for r in loose) / max(1, len(loose)), 3
            ),
            "ties (more than one shortest between entry and exit)": round(
                sum(t > 1 for t in ties) / max(1, len(ties)), 3
            ),
        }
    )


def pins_rows(universe: Universe, words: WalkText, read: WalkRead) -> None:
    """Per section the pieces with pins, where the thread stood, and the places walked between them."""
    for s, row in enumerate(read.words):
        found, since = [], 0
        for k, word in enumerate(row):
            if word is None:
                continue
            for i, placed in enumerate(word):
                since += abs(placed.move) if placed.move is not None else 0
                for pin in pins_of(universe, placed.piece):
                    found.append(
                        f"{words.text.written[s][k]}:{pin}@{place_name(universe, placed.place)}(+{since})"
                    )
                    since = 0
        if found:
            print(f"# pins section {s}: " + " ".join(found))


def demo_rows(step: int, draws: int) -> None:
    """
    f66r lines 1, 2, 4 and the first paragraph of f58r word by word, and f66r lines 1 and 2 as one section with the
    thread carried across the line (the pins `p` -> `qok`), on the drawn wheel and on the best dealt one.
    """
    universe = Universe()
    drawn = Board(universe)
    walk = Walk(step=step)
    lines = ps.manuscript_text("f66r:line")
    para = ps.manuscript_text("f58r:paragraph")
    first = ps.manuscript_text("f66r:paragraph")
    keep = [k for k, line in enumerate(first.lines[0]) if line < 2]
    texts = [
        (
            ps.Text(
                "demo:f66r",
                [lines.sections[k] for k in DEMO_LINES],
                [lines.lines[k] for k in DEMO_LINES],
                [lines.written[k] for k in DEMO_LINES],
            ),
            walk,
        ),
        (
            ps.Text("demo:f58r", para.sections[:1], para.lines[:1], para.written[:1]),
            walk,
        ),
        (
            ps.Text(
                "demo:f66r lines 1-2 carried",
                [[first.sections[0][k] for k in keep]],
                [[first.lines[0][k] for k in keep]],
                [[first.written[0][k] for k in keep]],
            ),
            dataclasses.replace(walk, line="carry"),
        ),
    ]
    dealt = [
        Board(universe, angle_rings.dealt(angle_rings.load(), NULL_SEED + k))
        for k in range(draws)
    ]
    for text, rule in texts:
        words = universe.text(text)
        ranked = sorted(
            range(draws), key=lambda k: sum(score(dealt[k], words, rule).costs)
        )
        for title, board in (
            ("drawn wheel", drawn),
            (f"best of {draws} dealt wheels (draw {ranked[0]})", dealt[ranked[0]]),
        ):
            found = score(board, words, rule)
            read = read_walk(universe, board, words, rule, found.settings)
            print(
                f"\n## {text.name}, {title}, {rule.name}: written {found.words - found.slips}/{found.words}, "
                f"walked {found.walked} places"
            )
            for s, row in enumerate(read.words):
                print(
                    f"# section {s}: {describe_setting(board, found.settings[s])}, walked {walked(read)[s]}"
                )
                for word, pieces in zip(text.written[s], row):
                    print("  " + describe_word(universe, board, word, pieces))
            pins_rows(universe, words, read)


def move_shares(read: WalkRead) -> list[float]:
    """The share of moves 0, 1 and 2 or more among the pieces whose thread was not free."""
    moves = [
        abs(p.move)
        for row in read.words
        for word in row
        if word
        for p in word
        if p.move is not None
    ]
    if not moves:
        return []
    return [
        round(sum(m == 0 for m in moves) / len(moves), 3),
        round(sum(m == 1 for m in moves) / len(moves), 3),
        round(sum(m >= 2 for m in moves) / len(moves), 3),
    ]


def position_rows(
    universe: Universe, board: Board, words: WalkText, read: WalkRead
) -> list[dict]:
    rows = []
    for s, row in enumerate(read.words):
        for k, word in enumerate(row):
            if word is None:
                rows.append(
                    {
                        "text": words.text.name,
                        "section": s,
                        "word": k,
                        "written": words.text.written[s][k],
                        "slip": True,
                    }
                )
                continue
            for i, placed in enumerate(word):
                ring, out = board.kinds[placed.block]
                rows.append(
                    {
                        "text": words.text.name,
                        "section": s,
                        "line": words.text.lines[s][k],
                        "word": k,
                        "written": words.text.written[s][k],
                        "piece_index": i,
                        "place": placed.place,
                        "sign": place_name(universe, placed.place),
                        "ring": RINGS[ring],
                        "cut": out,
                        "point": POINT_SETS[board.points][placed.point],
                        "piece": piece_text(universe, placed.piece),
                        "move": placed.move,
                        "setting": int(board.settings[read.settings[s]]),
                        "turn": board.wheel.settings[
                            board.settings[read.settings[s]]
                        ].rotation.turns[0],
                    }
                )
    return rows


def describe_word(
    universe: Universe, board: Board, word: str, pieces: list[Placed] | None
) -> str:
    if pieces is None:
        return f"{word:>10}  slip (no walk writes it)"
    parts = []
    for placed in pieces:
        ring, out = board.kinds[placed.block]
        move = "free" if placed.move is None else f"{placed.move:+d}"
        parts.append(
            f"{piece_text(universe, placed.piece)} = r{RINGS[ring]} {out} under {place_name(universe, placed.place)} "
            f"({POINT_SETS[board.points][placed.point]}, place {placed.place}, move {move})"
        )
    return f"{word:>10}  " + " + ".join(parts)


def describe_setting(board: Board, setting: int) -> str:
    index = int(board.settings[setting])
    found = board.wheel.settings[index]
    turn = found.rotation.turns[0]
    return f"setting {index}: {found.describe()}, disc turned {turn:+.2f} deg = {turn / (360 / st.PLACES):+.1f} signs of the row"


def place_name(universe: Universe, place: int) -> str:
    sign = universe.wheel.rings[st.ROW_RING].texts[place]
    return f"{SIGN_NAMES.get(sign, sign)} q{place // st.QUARTER + 1}"


def piece_text(universe: Universe, piece: int) -> str:
    return "".join(SIGN_NAMES.get(x, x) for x in universe.reading.pieces[piece])


def spread(values: list) -> str | None:
    values = [v for v in values if v is not None]
    if not values:
        return None
    return f"{min(values)} .. {round(statistics.mean(values), 3)} .. {max(values)}"


def zscore(real: float | None, null: list) -> float | None:
    values = [v for v in null if v is not None]
    if real is None or len(values) < 2 or statistics.pstdev(values) == 0:
        return None
    return round((real - statistics.mean(values)) / statistics.pstdev(values), 2)


def p_high(real: float | None, null: list) -> float | None:
    if real is None:
        return None
    return round(
        (1 + sum(x is not None and x >= real for x in null)) / (1 + len(null)), 3
    )


def p_low(real: float | None, null: list) -> float | None:
    if real is None:
        return None
    return round(
        (1 + sum(x is not None and x <= real for x in null)) / (1 + len(null)), 3
    )


def emit(row: dict) -> None:
    print(json.dumps(row, ensure_ascii=False), flush=True)


@dataclass(frozen=True)
class Walk:
    """The rule the reader is given (the module, Model): step S (None infinite), pieces a word, pair, line, slip."""

    step: int | None = 1
    pieces: tuple[int, int] | None = (2, 4)
    pair: str = "double"
    line: str = "free"
    slip: str = "free"
    kind: str = "cut"
    points: int = 3

    @property
    def name(self) -> str:
        step = "inf" if self.step is None else self.step
        pieces = "any" if self.pieces is None else f"{self.pieces[0]}-{self.pieces[1]}"
        return f"S={step} pieces={pieces} pair={self.pair} line={self.line} slip={self.slip} kind={self.kind} points={self.points}"

    @property
    def kinds(self) -> tuple[tuple[int, str], ...]:
        return CUT_KINDS if self.kind == "cut" else SIGN_KINDS


class Universe:
    """The drawn wheel's universe of pieces: every board translates into it, the pages are built over it once."""

    def __init__(self) -> None:
        self.wheel = st.Wheel(fixed_cuts=True, points=POINT_SETS[3])
        self.reading = rd.Universe.of(self.wheel)
        self.ids = dict(self.wheel.universe)
        self.row = self.wheel.row
        self.texts: dict[str, WalkText] = {}

    def text(self, text: ps.Text) -> WalkText:
        if text.name not in self.texts:
            self.texts[text.name] = WalkText.of(self, text)
        return self.texts[text.name]


class Board:
    """
    What lies under the thread: at[T, N, B, P] the piece (an id of the drawn wheel's universe, -1 nothing) of block B
    (a ring and an output, Walk.kinds) under the setting T (the 12|34 settings of steps.settings), the thread on place
    N of the row (q x 17 + sign) at the point P of its sign. rings: a dealt wheel (angle_rings.dealt), None the drawn.
    """

    def __init__(
        self,
        universe: Universe,
        rings: dict | None = None,
        kind: str = "cut",
        points: int = 3,
    ) -> None:
        wheel = st.Wheel(fixed_cuts=True, points=POINT_SETS[points], rings=rings)
        composer = st.Composer(wheel)
        self.wheel = wheel
        self.settings = np.array(
            [i for i, s in enumerate(wheel.settings) if s.layout == LAYOUT]
        )
        self.kinds = CUT_KINDS if kind == "cut" else SIGN_KINDS
        self.points = points
        self.names = universe.reading.pieces
        names = {v: k for k, v in wheel.universe.items()}
        translate = np.array(
            [universe.ids.get(names[i], -1) for i in range(len(names))] + [-1],
            dtype=np.int64,
        )
        n = len(self.settings)
        self.at = np.full((n, st.PLACES, len(self.kinds), points), -1, dtype=np.int64)
        for b, (ring, out) in enumerate(self.kinds):
            book = composer.codebook(
                st.Program("any", (f"thread{RINGS[ring]}",), out), "none"
            )[self.settings]
            book = (
                book.reshape(n, st.NP, st.QUARTERS, points)
                .transpose(0, 2, 1, 3)
                .reshape(n, st.PLACES, points)
            )
            self.at[:, :, b, :] = translate[book]
        self.masks: dict[int, np.ndarray | None] = {}
        self.parts: dict[int, list] = {}
        self.groups: dict[int, tuple] = {}

    @property
    def n_settings(self) -> int:
        return len(self.settings)

    def mask(self, piece: int) -> np.ndarray | None:
        """[T, N] where some block and point write the piece; None where none does anywhere."""
        if piece not in self.masks:
            found = (self.at == piece).any(axis=(2, 3))
            self.masks[piece] = found if found.any() else None
        return self.masks[piece]

    def parts_of(self, piece: int) -> list[tuple[str, int, np.ndarray]]:
        """Per block and point that write the piece somewhere: its output class, the pair slot (1 + ring x P + point), [T, N]."""
        if piece not in self.parts:
            out = []
            for b, (ring, kind) in enumerate(self.kinds):
                for p in range(self.points):
                    found = self.at[:, :, b, p] == piece
                    if found.any():
                        out.append((kind, 1 + ring * self.points + p, found))
            self.parts[piece] = out
        return self.parts[piece]

    def grouped(
        self, piece: int
    ) -> tuple[np.ndarray | None, dict[int, np.ndarray], dict[int, np.ndarray]]:
        """parts_of by what the pair rule needs: [T, N] of the outputs that end a pair, of `before` and `after` per slot."""
        if piece not in self.groups:
            plain, before, after = None, {}, {}
            for kind, slot, found in self.parts_of(piece):
                if kind == "before":
                    before[slot] = found
                elif kind == "after":
                    after[slot] = found
                else:
                    plain = found if plain is None else plain | found
            self.groups[piece] = (plain, before, after)
        return self.groups[piece]

    def book(self) -> np.ndarray:
        """[T, 68, blocks x points]: the world of thread_walk_reader."""
        return self.at.reshape(self.n_settings, st.PLACES, -1)


@dataclass
class WalkText:
    """A text over the drawn universe: per section its words (types of the page's lattice) and lines, the page."""

    text: ps.Text
    page: rd.Page
    types: list[tuple[int, list[tuple[int, int, int]]]]
    word_type: np.ndarray
    bounds: list[int]

    @classmethod
    def of(cls, universe: Universe, text: ps.Text) -> WalkText:
        page = rd.page_of(
            universe.reading, text.sections, slip_cost=-SLIP, lines=text.lines
        )
        coverage = rd.Coverage(universe.reading, page)
        types = [(end, sorted(spans)) for end, spans in coverage.types]
        return cls(text, page, types, np.asarray(coverage.word_type), coverage.bounds)

    def section_words(self, s: int) -> range:
        return range(self.bounds[s], self.bounds[s + 1])


def section_costs(board: Board, words: WalkText, walk: Walk) -> np.ndarray:
    """
    [sections, T] the best path's cost per section and setting: 1000 x slips + places walked (the value the VM gives
    with a minus, thread_walk_model). The thread is free at the section's start, and at a new line or after a slip
    when the walk says so.
    """
    out = np.empty((len(words.text.sections), board.n_settings), dtype=np.float64)
    for s in range(len(words.text.sections)):
        cost = np.zeros((board.n_settings, st.PLACES), dtype=np.float32)
        lines = words.text.lines[s]
        for k, t in enumerate(words.section_words(s)):
            if k and lines[k] != lines[k - 1] and walk.line == "free":
                cost = np.broadcast_to(cost.min(1, keepdims=True), cost.shape).copy()
            written = word_end(board, words.types[words.word_type[t]], cost, walk)
            slipped = (
                cost.min(1, keepdims=True) if walk.slip == "free" else cost
            ) + np.float32(SLIP)
            cost = np.minimum(written, slipped)
        out[s] = cost.min(1)
    return out


def word_end(
    board: Board, word_type: tuple[int, list], cost: np.ndarray, walk: Walk
) -> np.ndarray:
    """[T, N] the cost after the word's last piece with the thread on N, from the cost before it (INF: not written)."""
    if walk.pair == "item":
        return word_end_pairs(board, word_type, cost, walk)

    end, spans = word_type
    counted = walk.pieces is not None
    width = walk.pieces[1] + 1 if counted else 1
    nodes: list[np.ndarray | None] = [None] * (end + 1)
    nodes[0] = np.full(cost.shape + (width,), INF, dtype=np.float32)
    nodes[0][:, :, 0] = cost
    reached: dict[int, np.ndarray] = {}
    for a, b, piece in spans:
        if nodes[a] is None:
            continue
        mask = board.mask(piece)
        if mask is None:
            continue
        if a not in reached:
            reached[a] = reach(nodes[a], walk.step)
        moved = reached[a]
        if counted:
            candidate = np.where(mask[:, :, None], moved[:, :, :-1], INF)
            target = np.full_like(moved, INF)
            target[:, :, 1:] = candidate
        else:
            target = np.where(mask[:, :, None], moved, INF)
        nodes[b] = target if nodes[b] is None else np.minimum(nodes[b], target)

    last = nodes[end]
    if last is None:
        return np.full(cost.shape, INF, dtype=np.float32)
    return last[:, :, walk.pieces[0] :].min(2) if counted else last[:, :, 0]


def word_end_pairs(
    board: Board, word_type: tuple[int, list], cost: np.ndarray, walk: Walk
) -> np.ndarray:
    """word_end under the pair `item`: a state L (1 + ring x P + point of a `before` just copied, 0 otherwise)."""
    end, spans = word_type
    counted = walk.pieces is not None
    width = walk.pieces[1] + 1 if counted else 1
    slots = 1 + len(RINGS) * board.points
    nodes: list[np.ndarray | None] = [None] * (end + 1)
    nodes[0] = np.full(cost.shape + (width, slots), INF, dtype=np.float32)
    nodes[0][:, :, 0, 0] = cost
    prepared: dict[int, tuple] = {}
    for a, b, piece in spans:
        if nodes[a] is None or not board.parts_of(piece):
            continue
        if a not in prepared:
            order = np.argsort(nodes[a], axis=3)
            first = np.take_along_axis(nodes[a], order[..., :1], axis=3)[..., 0]
            second = np.take_along_axis(nodes[a], order[..., 1:2], axis=3)[..., 0]
            prepared[a] = (
                reach(first, walk.step),
                reach_away(first, walk.step),
                order[..., 0],
                first,
                second,
            )
        moved, away, lowest, first, second = prepared[a]
        plain, before, after = board.grouped(piece)
        target = np.full(nodes[a].shape, INF, dtype=np.float32)
        writes = [(plain, moved, 0)] if plain is not None else []
        writes += [(found, moved, slot) for slot, found in before.items()]
        writes += [
            (found, np.minimum(away, np.where(lowest == slot, second, first)), 0)
            for slot, found in after.items()
        ]
        for found, source, into in writes:
            if counted:
                candidate = np.where(found[:, :, None], source[:, :, :-1], INF)
                target[:, :, 1:, into] = np.minimum(target[:, :, 1:, into], candidate)
            else:
                target[:, :, :, into] = np.minimum(
                    target[:, :, :, into], np.where(found[:, :, None], source, INF)
                )
        nodes[b] = target if nodes[b] is None else np.minimum(nodes[b], target)

    last = nodes[end]
    if last is None:
        return np.full(cost.shape, INF, dtype=np.float32)
    last = last.min(3)
    return last[:, :, walk.pieces[0] :].min(2) if counted else last[:, :, 0]


def reach(values: np.ndarray, step: int | None) -> np.ndarray:
    """values[T, N, ...] moved by at most `step` places around the row, each place walked costing 1 (None: any)."""
    out = values.copy()
    if step is None:
        shift = 1
        while shift < st.PLACES:
            out = np.minimum(
                out,
                np.minimum(np.roll(out, shift, axis=1), np.roll(out, -shift, axis=1))
                + shift,
            )
            shift *= 2
        return out
    for m in range(1, step + 1):
        out = np.minimum(
            out, np.minimum(np.roll(values, m, axis=1), np.roll(values, -m, axis=1)) + m
        )
    return out


def reach_away(values: np.ndarray, step: int | None) -> np.ndarray:
    """reach() without the move 0: the thread left the place it stood on."""
    if step == 0:
        return np.full(values.shape, INF, dtype=np.float32)
    if step is None:
        right = np.roll(values, 1, axis=1) + 1
        left = np.roll(values, -1, axis=1) + 1
        shift = 1
        while shift < st.PLACES:
            right = np.minimum(right, np.roll(right, shift, axis=1) + shift)
            left = np.minimum(left, np.roll(left, -shift, axis=1) + shift)
            shift *= 2
        return np.minimum(right, left)
    out = np.full(values.shape, INF, dtype=np.float32)
    for m in range(1, step + 1):
        out = np.minimum(
            out, np.minimum(np.roll(values, m, axis=1), np.roll(values, -m, axis=1)) + m
        )
    return out


@dataclass
class Score:
    """A text's best walk: per section the setting (board index) and cost, the words and slips, the places walked."""

    settings: list[int]
    costs: list[float]
    tied: list[int]
    words: int

    @property
    def slips(self) -> int:
        return int(sum(c // SLIP for c in self.costs))

    @property
    def coverage(self) -> float:
        return round(1 - self.slips / max(1, self.words), 4)

    @property
    def walked(self) -> int:
        return int(round(sum(c % SLIP for c in self.costs)))

    @property
    def per_word(self) -> float | None:
        written = self.words - self.slips
        return round(self.walked / written, 3) if written else None


def score(
    board: Board, words: WalkText, walk: Walk, only: tuple[int, ...] | None = None
) -> Score:
    """The best setting per section (the first on a tie; among `only`, steps.settings indices, when given)."""
    costs = section_costs(board, words, walk)
    if only is not None:
        allowed = np.isin(board.settings, only)
        costs = np.where(allowed[None, :], costs, np.inf)
    best = costs.argmin(1)
    tied = (costs == costs.min(1, keepdims=True)).sum(1)
    return Score(
        [int(x) for x in best],
        [float(costs[s, x]) for s, x in enumerate(best)],
        [int(x) for x in tied],
        int(len(words.word_type)),
    )


@dataclass(frozen=True)
class Placed:
    """One piece of the best path: the place of the row, the block and point, the piece, the move that led there."""

    place: int
    block: int
    point: int
    piece: int
    move: int | None


@dataclass
class WalkRead:
    """A text read by the VM under a walk: per section the setting (board index) and value, per word its pieces."""

    walk: Walk
    settings: list[int]
    values: list[float]
    words: list[list[list[Placed] | None]]


def read_walk(
    universe: Universe, board: Board, words: WalkText, walk: Walk, settings: list[int]
) -> WalkRead:
    """
    VM2 (thread_walk_reader) reads every section under its setting (a hole per line), the best path: per word its
    pieces with their places, blocks, points and moves (None: the thread was free before the piece).

    Raises:
        ValueError: An infinite step (a letter moves the thread at most rd.MOVE_CENTRE places).
    """
    if walk.step is None:
        raise ValueError(
            "the VM reader moves the thread by a letter, at most 8 places: no infinite step"
        )

    compiled = rd.thread_walk_reader(
        board.n_settings,
        walk.step,
        walk.kinds,
        board.points,
        walk.pieces,
        walk.pair,
        walk.line,
        walk.slip,
    )
    machine = core.Machine(compiled, universe.reading.world(board.book()))
    page = words.page.under(rd.thread_walk_model())
    section_of = (
        np.searchsorted(words.bounds, np.arange(len(words.word_type)), side="right") - 1
    )
    line_of = np.asarray(page.text.line_of_word)
    holes = np.zeros((int(line_of.max()) + 1, 1), dtype=np.int32)
    holes[line_of, 0] = np.array(settings)[section_of]
    got = core.sections(
        machine, page.built.lattice, dataclasses.replace(page.text, holes=holes), "best"
    )
    states: dict[int, dict] = {}

    def decoded(state: int) -> dict:
        if state not in states:
            states[state] = compiled.decode_state(state)
        return states[state]

    out, values = [], []
    for s in range(len(words.text.sections)):
        span = words.section_words(s)
        values.append(float(got.section_value[span.start]))
        row = []
        for t in span:
            if got.letters[t] is None or got.way[t] == -2:
                row.append(None)
                continue
            pieces = []
            for k, (letter, step) in enumerate(zip(got.letters[t], got.path[t])):
                place = decoded(step[1])["N"]
                block, point = divmod(int(step[4]), board.points)
                pieces.append(
                    Placed(
                        place,
                        block,
                        point,
                        int(board.at[settings[s], place, block, point]),
                        letter - rd.MOVE_CENTRE,
                    )
                )
            row.append(pieces)
        out.append(row)
    free_moves(out, words.text.lines, walk)
    return WalkRead(walk, list(settings), values, out)


def free_moves(
    words: list[list[list[Placed] | None]], lines: list[list[int]], walk: Walk
) -> None:
    """The move of a piece after which the thread was free (a section's or a free line's start, a free slip): None."""
    for s, row in enumerate(words):
        free = True
        for k, word in enumerate(row):
            if k and lines[s][k] != lines[s][k - 1] and walk.line == "free":
                free = True
            if word is None:
                free = free or walk.slip == "free"
                continue
            if free:
                row[k] = [dataclasses.replace(word[0], move=None)] + word[1:]
            free = False


def walked(read: WalkRead) -> list[int]:
    """Per section the places the path walked (the moves of pieces whose thread was not free)."""
    return [
        sum(abs(p.move) for word in row if word for p in word if p.move is not None)
        for row in read.words
    ]


def word_readings(
    board: Board,
    word_type: tuple[int, list],
    setting: int,
    entry: int | None,
    walk: Walk,
) -> float:
    """
    The reader's readings of a word under the setting: the position sequences (place, block, point per piece) that
    write it from the thread on `entry` within the walk's step and pieces; entry None: the first piece anywhere.
    """
    end, spans = word_type
    width = walk.pieces[1] + 1 if walk.pieces else 1
    slots = 1 + len(RINGS) * board.points if walk.pair == "item" else 1
    nodes: list[np.ndarray | None] = [None] * (end + 1)
    nodes[0] = np.zeros((st.PLACES, width, slots))
    if entry is None:
        nodes[0][:, 0, 0] = 1.0 / st.PLACES
    else:
        nodes[0][entry, 0, 0] = 1.0
    for a, b, piece in spans:
        if nodes[a] is None or not board.parts_of(piece):
            continue
        here = nodes[a].sum(2)
        everywhere = move_sum(here, walk.step)
        if entry is None:
            everywhere[:, 0] = here[:, 0].sum()
        target = np.zeros_like(nodes[a])
        for kind, slot, found in board.parts_of(piece):
            source = everywhere
            if walk.pair == "item" and kind == "after":
                source = everywhere - nodes[a][:, :, slot]
            into = slot if walk.pair == "item" and kind == "before" else 0
            hit = found[setting]
            if walk.pieces:
                target[hit, 1:, into] += source[hit, :-1]
            else:
                target[hit, :, into] += source[hit]
        nodes[b] = target if nodes[b] is None else nodes[b] + target
    if nodes[end] is None:
        return 0.0
    last = nodes[end].sum(2)
    total = last[:, walk.pieces[0] :].sum() if walk.pieces else last.sum()
    return float(round(total, 6))


def move_sum(values: np.ndarray, step: int | None) -> np.ndarray:
    """values[N, ...] summed over the moves of at most `step` places onto every place (None: from anywhere)."""
    if step is None:
        return np.broadcast_to(values.sum(0, keepdims=True), values.shape).copy()
    out = values.copy()
    for m in range(1, step + 1):
        out += np.roll(values, m, axis=0) + np.roll(values, -m, axis=0)
    return out


def word_ties(
    board: Board,
    word_type: tuple[int, list],
    setting: int,
    entry: int | None,
    exit_place: int,
    walk: Walk,
) -> int:
    """How many shortest position sequences write the word from the thread on `entry` to the last piece on exit_place."""
    end, spans = word_type
    width = walk.pieces[1] + 1 if walk.pieces else 1
    slots = 1 + len(RINGS) * board.points if walk.pair == "item" else 1
    cost: list[np.ndarray | None] = [None] * (end + 1)
    count: list[np.ndarray | None] = [None] * (end + 1)
    cost[0] = np.full((st.PLACES, width, slots), np.inf)
    count[0] = np.zeros((st.PLACES, width, slots))
    if entry is None:
        cost[0][:, 0, 0] = 0.0
        count[0][:, 0, 0] = 1.0
    else:
        cost[0][entry, 0, 0] = 0.0
        count[0][entry, 0, 0] = 1.0
    for a, b, piece in spans:
        if cost[a] is None or not board.parts_of(piece):
            continue
        least, ways = fold_min(cost[a], count[a], axis=2)
        moved = move_min(least, ways, walk.step, keep=True)
        away = move_min(least, ways, walk.step, keep=False)
        if entry is None:
            moved = (
                np.where(np.arange(width) == 0, least, moved[0]),
                np.where(np.arange(width) == 0, ways, moved[1]),
            )
        new_cost = np.full_like(cost[a], np.inf)
        new_count = np.zeros_like(count[a])
        for kind, slot, found in board.parts_of(piece):
            source = moved
            if walk.pair == "item" and kind == "after":
                rest = np.delete(cost[a], slot, axis=2), np.delete(
                    count[a], slot, axis=2
                )
                source = merge_min(away, fold_min(*rest, axis=2))
            into = slot if walk.pair == "item" and kind == "before" else 0
            hit = found[setting]
            c_src, n_src = source
            if walk.pieces:
                c_src, n_src = c_src[:, :-1], n_src[:, :-1]
                c_new, n_new = new_cost[hit, 1:, into], new_count[hit, 1:, into]
            else:
                c_new, n_new = new_cost[hit, :, into], new_count[hit, :, into]
            merged = merge_min((c_new, n_new), (c_src[hit], n_src[hit]))
            if walk.pieces:
                new_cost[hit, 1:, into], new_count[hit, 1:, into] = merged
            else:
                new_cost[hit, :, into], new_count[hit, :, into] = merged
        if cost[b] is None:
            cost[b], count[b] = new_cost, new_count
        else:
            cost[b], count[b] = merge_min((cost[b], count[b]), (new_cost, new_count))
    if cost[end] is None:
        return 0
    least, ways = fold_min(cost[end], count[end], axis=2)
    if walk.pieces:
        least, ways = fold_min(
            least[:, walk.pieces[0] :], ways[:, walk.pieces[0] :], axis=1
        )
    else:
        least, ways = least[:, 0], ways[:, 0]
    return int(round(ways[exit_place])) if np.isfinite(least[exit_place]) else 0


def fold_min(
    cost: np.ndarray, count: np.ndarray, axis: int
) -> tuple[np.ndarray, np.ndarray]:
    least = cost.min(axis)
    ways = np.where(cost == np.expand_dims(least, axis), count, 0.0).sum(axis)
    return least, np.where(np.isfinite(least), ways, 0.0)


def merge_min(
    x: tuple[np.ndarray, np.ndarray], y: tuple[np.ndarray, np.ndarray]
) -> tuple[np.ndarray, np.ndarray]:
    least = np.minimum(x[0], y[0])
    ways = np.where(x[0] == least, x[1], 0.0) + np.where(y[0] == least, y[1], 0.0)
    return least, np.where(np.isfinite(least), ways, 0.0)


def move_min(
    cost: np.ndarray, count: np.ndarray, step: int | None, keep: bool
) -> tuple[np.ndarray, np.ndarray]:
    """The (min, count) semiring over the moves of at most `step` places (None: any, by the shorter way); keep: move 0."""
    limit = st.PLACES // 2 if step is None else step
    out = (
        (cost.copy(), count.copy())
        if keep
        else (np.full_like(cost, np.inf), np.zeros_like(count))
    )
    for m in range(1, limit + 1):
        for shift in {m, -m} if m != st.PLACES // 2 else {m}:
            out = merge_min(
                out, (np.roll(cost, shift, axis=0) + m, np.roll(count, shift, axis=0))
            )
    return out


def pins_of(universe: Universe, piece: int) -> list[str]:
    """The pins a piece carries: `q`, `p`, a start `ch` or `sh` (the module, pins)."""
    signs = universe.reading.pieces[piece]
    out = [x for x in ("q", "p") if x in signs]
    if signs and signs[0] in ("ch", "sh"):
        out.append(signs[0])
    return out


@dataclass
class Plant:
    """A plant written by the walk: the text, per section the setting (board index), per word its true pieces."""

    text: ps.Text
    settings: list[int]
    truth: list[list[list[Placed]]]


def write_plant(board: Board, shape: ps.Text, step: int, seed: int, name: str) -> Plant:
    """
    A text written by the walk (the module, Control): per section (a line of the shape) a random setting and thread
    place, per word 2 to 4 pieces each moving the thread by at most `step` places, a random block and point among
    those that write something there, never `before` and then `after` of one item under one thread; of PLANT_TRIES
    random tries the one whose length in units is nearest the shape's word. PLANT_ERRORS of the words get one local
    slip of the scribe (positions.miswritten). No filler.
    """
    rng = random.Random(seed)
    sections, written, truth, settings = [], [], [], []
    for words in shape.sections:
        setting = rng.randrange(board.n_settings)
        place = rng.randrange(st.PLACES)
        row, strings, true_row = [], [], []
        for word in words:
            target = len(word[0])
            tries = [
                plant_word(board, setting, place, step, rng) for _ in range(PLANT_TRIES)
            ]
            tries = [t for t in tries if t]
            if not tries:
                raise ValueError(
                    f"no walk of {step} writes a word from place {place} under setting {setting}"
                )
            best = min(
                abs(sum(len(board.names[p.piece]) for p in t) - target) for t in tries
            )
            pieces = rng.choice(
                [
                    t
                    for t in tries
                    if abs(sum(len(board.names[p.piece]) for p in t) - target) == best
                ]
            )
            units = [u for p in pieces for u in board.names[p.piece]]
            if rng.random() < PLANT_ERRORS:
                units = ps.miswritten(units, rng)
            place = pieces[-1].place
            row.append([lattices.chain_of_units(tuple(units))])
            strings.append("".join(units))
            true_row.append(pieces)
        sections.append(row)
        written.append(strings)
        truth.append(true_row)
        settings.append(setting)
    text = ps.Text(name, sections, [[0] * len(s) for s in sections], written)
    return Plant(text, settings, truth)


def plant_word(
    board: Board, setting: int, place: int, step: int, rng: random.Random
) -> list[Placed] | None:
    """2 to 4 random pieces of a walk from `place`, or None when the walk gets stuck."""
    pieces: list[Placed] = []
    last = None
    for _ in range(rng.choice((2, 3, 4))):
        options = []
        for move in range(-step, step + 1):
            at = (place + move) % st.PLACES
            for block, (ring, kind) in enumerate(board.kinds):
                for point in range(board.points):
                    piece = int(board.at[setting, at, block, point])
                    if piece < 0:
                        continue
                    if (
                        move == 0
                        and kind == "after"
                        and last == (ring, point, "before")
                    ):
                        continue
                    options.append(Placed(at, block, point, piece, move))
        if not options:
            return None
        chosen = rng.choice(options)
        ring, kind = board.kinds[chosen.block]
        last = (ring, chosen.point, kind)
        place = chosen.place
        pieces.append(chosen)
    return pieces


if __name__ == "__main__":
    main()
