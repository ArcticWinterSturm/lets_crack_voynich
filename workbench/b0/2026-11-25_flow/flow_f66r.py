"""
f66r read as the tutorial of a whole flow (flow_common.py): how many words of a line the flow writes with one setting
per line, per block and for the page, against the wheel dealt matched.

Question  Does a flow with no thread (sign against sign, pieces by count) write the words of the lines of f66r from
          one state per line (per block, per page) better on the drawn wheel than on a wheel with the items dealt
          among the places of items of as many signs?
Measure   A word is written in a state when some letter (any of the 68 places of the row) writes it there; a word
          with more readings when one of them is. Value = the sum over the lines of the most words one state writes
          (the state chosen per line), the best member of the family; `block` and `page` the same with one state per
          block of the margin and one for the page. Under a step (flows B) word number t of a line is read in state
          + step * t.
Family    flow_common.configs over the five named dials (the bare v of rings 4 and 3, vo of ring 3, x of rings 4 and
          3): A (step plays no part in what can be written), B1 and B2 with steps 0, +1, -1. The quarter of the letter
          is free here: the count is an upper bound of every quarter policy.
Null      the same family, the best member, on wheels dealt matched within each ring (box.wheel.dealt_items; never
          the old free deal): p dealt. Beside it, on the drawn wheel, the words of the page dealt among its lines
          (p words): does the state belong to the line.
Control   box.control. Planted texts in the shape of f66r (its lines, its blocks; no filler, no slips): a share
          SHARE of the words of every line written by one member from a state drawn per line, the letters Latin
          (box.plaintext.latin17), the rest of the words those of f66r dealt over the page. Two planted members
          (A and B1 with a step). A foreign plant: the same written on a dealt wheel, which must not stand.
Merges    nothing; `ch`, `sh` signs of the wheel, a bench with a gallows a sign the wheel does not have.

Run from data/:
  PYTHONPATH=../scripts:../workbench/b0/2026-11-25_flow ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-25_flow/flow_f66r.py > results/2026-11-25_thread_beak_flow/f66r_run.txt
"""

from __future__ import annotations

import random
import hashlib
import argparse
import statistics
from pathlib import Path
from dataclasses import dataclass

import numpy as np

import flow_common as flow
from box import report
from box import control
from box import sources
from box.sources import f66r
from box.plaintext import latin17

SHARE = 0.3
HOLDS = "p dealt <= 0.05"
UNITS = ("line", "block", "page")
PLANTED = (
    ("plant A", flow.Config("A", 4, flow.X3, "firstrow", "droprow", "item"), 0),
    ("plant B1 step", flow.Config("B1", 3, flow.X3, "first3", "lastrow", "item"), 1),
)
FOREIGN = "plant A on a dealt wheel"
SCORES: dict[str, Scored] = {}


@dataclass(frozen=True)
class Text:
    """Lines of words, a word its readings; blocks as the index of the first line of each; where it is scored."""

    name: str
    lines: tuple[tuple[tuple[str, ...], ...], ...]
    blocks: tuple[int, ...]
    every_wheel: bool
    target: tuple[int, int] | None = None


@dataclass
class Scored:
    values: np.ndarray
    best: list[tuple[int, int] | None]
    members: dict[tuple[int, int], int]
    target: tuple[int, int] | None = None


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--plants", type=int, default=6, help="planted texts per planted member")
    parser.add_argument("--dealt", type=int, default=20, help="dealt wheels")
    parser.add_argument("--word-draws", type=int, default=20, help="pages with the words dealt among the lines")
    args = parser.parse_args()

    family = flow.configs(flow.NAMED_DIALS)
    page = manuscript()
    rule = control.Rule(
        holds=HOLDS,
        checks=(
            control.Check("found", tuple(name for name, _, _ in PLANTED), "p dealt <= 0.05", "at least 0.8"),
            control.Check("foreign", FOREIGN, "p dealt <= 0.05", "at most 0.2"),
        ),
        power=control.Power(effect="excess", sd="null sd", reference=PLANTED[0][0], share=1.0),
        show=("value", "null mean", "null sd", "p dealt", "block", "p block", "page", "p page", "p words", "rank"),
        prediction=(
            "the planted members stand above the dealt wheels in at least 0.8 of the planted texts; the plant written"
            " on a dealt wheel does not stand. Manuscript: not expected to"
            " hold. count_cuts (24 Nov 2026) found the dealt wheel to write f66r.54 and his pages as well as the drawn"
            " one, and flow A writes a line of words with one head, which f66r has in one line only."
        ),
        changes=(
            "the family and the planted members fixed after flow_show.py was looked at (25 Nov 2026). After a probe of"
            " this script with two plants and two dealt wheels, which printed the manuscript row too (60 words, dealt"
            " 54 and 54): the check 'rank <= 5' taken out of the checks (the value is the best member of the family,"
            " and the words of f66r that fill a planted text are written by other members better than by the planted"
            " one; the rank stays in the table), nothing else changed"
        ),
    )
    run = control.Control("thread_beak_flow f66r", rule, measure, seed=1125, script=__file__, streams="row")
    print(f"f66r: {len(page.lines)} lines, {sum(map(len, page.lines))} words, {len(page.blocks)} blocks (his reading)")
    print(
        f"family: {len(family)} tables, {len(members(family))} members; dealt wheels {args.dealt}; pages with dealt words {args.word_draws}"
    )
    print(
        run.header(
            f"family module: flow_common.py sha256 {hashlib.sha256(Path(flow.__file__).read_bytes()).hexdigest()}"
        )
    )

    texts = [page]
    for name, config, step in PLANTED:
        print(f"{name}: {config.name(flow.drawn())} step={step:+d}")
        for k in range(args.plants):
            texts.append(
                planted(
                    f"{name} {k}", page, flow.drawn(), config, step, run.stream(name, k), (family.index(config), step)
                )
            )
    for k in range(max(2, args.plants // 2)):
        texts.append(
            planted(f"{FOREIGN} {k}", page, flow.dealt(500 + k), PLANTED[0][1], 0, run.stream(FOREIGN, k), None)
        )
    for k in range(args.word_draws):
        texts.append(dealt_words(f"words {k}", page, run.stream("words", k)))

    wheels = [flow.drawn()] + [flow.dealt(seed) for seed in range(args.dealt)]
    swept(texts, wheels, family)
    for text in texts[1:]:
        if text.name.startswith("words"):
            continue
        row = run.candidate(text.name.rsplit(" ", 1)[0], text.name, (text.name, None))
        print(f"  {text.name}: {brief(row.values)}", flush=True)
    row = run.manuscript("f66r", ("f66r", [f"words {k}" for k in range(args.word_draws)]))
    print(f"  f66r: {brief(row.values)}")
    print(run.report())
    show(page, family)


def members(family: tuple[flow.Config, ...]) -> dict[tuple[int, int], int]:
    """(index of the table, step) -> number of the member; flow A has no step in what it can write."""
    out: dict[tuple[int, int], int] = {}
    for k, config in enumerate(family):
        for step in (0,) if config.family == "A" else flow.STEPS:
            out[(k, step)] = len(out)
    return out


def manuscript() -> Text:
    lines = tuple(
        tuple(tuple(dict.fromkeys("".join(reading) for reading in word.readings())) for word in line)
        for line in f66r.lines()
    )
    blocks, line = [], 0
    for row in f66r.paper_rows():
        if row.word:
            blocks.append(line)
        if row.text:
            line += 1
    if line != len(lines):
        raise ValueError(f"the paper gives {line} lines, the reading {len(lines)}")
    return Text("f66r", lines, tuple(dict.fromkeys(blocks)), True)


def planted(
    name: str,
    page: Text,
    wheel: flow.Wheel,
    config: flow.Config,
    step: int,
    rng: random.Random,
    target: tuple[int, int] | None,
) -> Text:
    """SHARE of the words of every line written by the member from a state drawn for the line, the rest f66r's words dealt over the page."""
    table = flow.table(wheel, config)
    plain = latin_classes(sum(map(len, page.lines)), rng.randrange(20000))
    pool = [word for line in page.lines for word in line]
    rng.shuffle(pool)
    rich = [state for state in range(flow.PLACES) if len(set(table[state]) - {""}) >= 8]
    lines, at = [], 0
    for line in page.lines:
        state = rng.choice(rich)
        made = []
        for t in range(len(line)):
            at += 1
            row, column = flow.cell(config.family, state, step, rng.randrange(4) * flow.SIGNS + plain[at - 1], t)
            word = table[row][column]
            made.append((word,) if word and rng.random() < SHARE else pool[at - 1])
        lines.append(tuple(made))
    return Text(name, tuple(lines), page.blocks, True, target)


def latin_classes(n: int, skip: int) -> list[int]:
    out: list[int] = []
    for line in sources.corpora.words("latin", tokenizer="model", only=latin17.PLANT_TEXT):
        out += latin17.fold("".join(line))
        if len(out) >= skip + n:
            return out[skip : skip + n]
    raise ValueError(f"{latin17.PLANT_TEXT}: {len(out)} letters, {skip + n} needed")


def dealt_words(name: str, page: Text, rng: random.Random) -> Text:
    pool = [word for line in page.lines for word in line]
    rng.shuffle(pool)
    lines, at = [], 0
    for line in page.lines:
        lines.append(tuple(pool[at : at + len(line)]))
        at += len(line)
    return Text(name, tuple(lines), page.blocks, False)


@dataclass
class Indexed:
    words: np.ndarray
    line_starts: np.ndarray
    block_starts: np.ndarray
    stepped: dict[int, np.ndarray]


def indexed(text: Text, vocabulary: dict[str, int]) -> Indexed:
    flat = [word for line in text.lines for word in line]
    most = max(len(word) for word in flat)
    words = np.full((len(flat), most), len(vocabulary))
    for k, word in enumerate(flat):
        words[k, : len(word)] = [vocabulary[reading] for reading in word]
    starts = np.cumsum([0] + [len(line) for line in text.lines[:-1]])
    within = np.concatenate([np.arange(len(line)) for line in text.lines])
    stepped = {step: (np.arange(flow.PLACES)[None, :] + step * within[:, None]) % flow.PLACES for step in (1, -1)}
    return Indexed(words, starts, np.array(text.blocks), stepped)


def swept(texts: list[Text], wheels: list[flow.Wheel], family: tuple[flow.Config, ...]) -> None:
    """Every text on every wheel through every member: SCORES[text] = the best value per wheel and unit."""
    vocabulary: dict[str, int] = {}
    for text in texts:
        for line in text.lines:
            for word in line:
                for reading in word:
                    vocabulary.setdefault(reading, len(vocabulary))
    index = {text.name: indexed(text, vocabulary) for text in texts}
    for text in texts:
        SCORES[text.name] = Scored(np.zeros((len(wheels), len(UNITS)), dtype=int), [None] * len(UNITS), {}, text.target)
    progress = report.Progress(report.job_name(), total=len(wheels) * len(family), part="wheel", unit="table")
    for w, wheel in enumerate(wheels):
        for k, config in enumerate(family):
            can = states_of(flow.table(wheel, config), vocabulary)
            steps = (0,) if config.family == "A" else flow.STEPS
            for text in texts:
                if w and not text.every_wheel:
                    continue
                mine = index[text.name]
                scored = SCORES[text.name]
                base = can[mine.words].any(axis=1)
                for step in steps:
                    got = values(base if step == 0 else np.take_along_axis(base, mine.stepped[step], axis=1), mine)
                    for u, value in enumerate(got):
                        if value > scored.values[w, u]:
                            scored.values[w, u] = value
                            if w == 0:
                                scored.best[u] = (k, step)
                    if w == 0 and text.target is not None:
                        scored.members[(k, step)] = got[0]
            progress.advance(1, f"wheel {w}")
        flow.forget(wheel)
    progress.finish()


def states_of(table: tuple[tuple[str, ...], ...], vocabulary: dict[str, int]) -> np.ndarray:
    """[word of the vocabulary][state] whether some letter writes the word in that state; the last row is no word."""
    can = np.zeros((len(vocabulary) + 1, flow.PLACES), dtype=bool)
    for state, row in enumerate(table):
        for word in set(row):
            k = vocabulary.get(word)
            if k is not None:
                can[k, state] = True
    return can


def values(can: np.ndarray, text: Indexed) -> tuple[int, int, int]:
    """The words written with one state per line, per block, for the page."""
    lines = np.add.reduceat(can.astype(np.int32), text.line_starts, axis=0)
    line_of_block = np.searchsorted(text.line_starts, text.line_starts[text.block_starts])
    blocks = np.add.reduceat(lines, line_of_block, axis=0)
    return int(lines.max(axis=1).sum()), int(blocks.max(axis=1).sum()), int(lines.sum(axis=0).max())


def measure(data, rng: random.Random) -> dict:
    """The values of swept() for a text: the drawn wheel against the dealt wheels, and against the page's words dealt among its lines."""
    name, word_nulls = data
    scored = SCORES[name]
    mine, dealt = scored.values[0], scored.values[1:]
    out = {"value": float(mine[0]), "null mean": float(dealt[:, 0].mean()), "null sd": float(dealt[:, 0].std(ddof=1))}
    out["excess"] = out["value"] - out["null mean"]
    for u, unit in enumerate(UNITS):
        p = (1 + int((dealt[:, u] >= mine[u]).sum())) / (1 + len(dealt))
        out["p dealt" if u == 0 else f"p {unit}"] = p
        if u:
            out[unit] = float(mine[u])
    out["p words"] = float("nan")
    if word_nulls:
        null = [SCORES[other].values[0, 0] for other in word_nulls]
        out["p words"] = (1 + sum(x >= mine[0] for x in null)) / (1 + len(null))
        out["words mean"] = statistics.fmean(null)
    out["rank"] = float("nan")
    if scored.target is not None:
        own = scored.members[scored.target]
        out["rank"] = float(1 + sum(value > own for value in scored.members.values()))
    return out


def brief(found: dict) -> str:
    return "  ".join(f"{key} {value:.3g}" for key, value in found.items())


def show(page: Text, family: tuple[flow.Config, ...]) -> None:
    """Per line of f66r: the sign of the column, the word of the block, the best states and what they write."""
    wheel = flow.drawn()
    rows = [row for row in f66r.paper_rows() if row.text]
    word_of = []
    last = ""
    for row in f66r.paper_rows():
        last = row.word or last
        if row.text:
            word_of.append(last)
    mine = indexed(page, vocabulary_of(page))
    shown = [
        ("the best member with one state per line", SCORES["f66r"].best[0]),
        ("the best member with one state per block", SCORES["f66r"].best[1]),
    ]
    demo = flow.Config("A", 4, flow.X3, "firstrow", "droprow", "item")
    shown.append(("flow A of f66r.54 (dial x of ring 3, firstrow + droprow)", (family.index(demo), 0)))
    for title, (k, step) in shown:
        config = family[k]
        can = states_of(flow.table(wheel, config), vocabulary_of(page))[mine.words].any(axis=1)
        if step:
            can = np.take_along_axis(can, mine.stepped[step], axis=1)
        lines = np.add.reduceat(can.astype(np.int32), mine.line_starts, axis=0)
        print(f"\n== {title}: {config.name(wheel)} step={step:+d} ==")
        print(f"   {int(lines.max(axis=1).sum())} of {can.shape[0]} words with one state per line")
        print(
            "line  sign  block   n/words  best states (sign of the row under which the flow stands)   written | not written"
        )
        same = 0
        for at, (line, row) in enumerate(zip(page.lines, rows)):
            best = lines[at].max()
            states = [state for state in range(flow.PLACES) if lines[at, state] == best]
            first = int(mine.line_starts[at])
            got = [word[0] for t, word in enumerate(line) if can[first + t, states[0]]]
            missed = [word[0] for t, word in enumerate(line) if not can[first + t, states[0]]]
            names = [flow.place_name(state) for state in states]
            sign = row.sign.strip("()")
            same += any(name.split()[0] == sign for name in names) and best > 0
            listed = ", ".join(names[:6]) + (f" (+{len(names) - 6})" if len(names) > 6 else "")
            print(
                f"{at + 1:3d}   {row.sign:5} {word_of[at]:7} {best}/{len(line):<2d}   {listed:44} {' '.join(got)} | {' '.join(missed)}"
            )
        print(
            f"   lines whose sign of the column is the sign of one of the best states: {same} of {len(rows)} (a description, not a test)"
        )


def vocabulary_of(page: Text) -> dict[str, int]:
    out: dict[str, int] = {}
    for line in page.lines:
        for word in line:
            for reading in word:
                out.setdefault(reading, len(out))
    return out


if __name__ == "__main__":
    main()
