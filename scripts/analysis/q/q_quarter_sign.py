"""
Is `q` the sign of the beak passing into the next quarter of the row?

Question  The only `q` on the wheel (`qokar`, ring 1) stands at the start of the row's fourth quarter, right after
          the row's `172` (the controller's hypothesis, 26 Oct 2026): is `q` written when the beak crosses from one
          quarter of the row into the next? Three readouts on the manuscript, by hand, nothing built on the wheel.
Measure   (a) after `qo` the units should follow the row forward from place 1: among adjacent pairs of row letters
          inside a word (o l d v x k m f p t y e; r left out, it stands at two places and is often confused with s;
          the numbered signs have no letter), the share whose second letter stands 1 to 8 places clockwise from the
          first; value = that share in qo- words (after the q o) minus the share in o- words (after the o).
          (b) if q marks a crossing and the beak moves a fixed amount per letter (or per unit), the distances
          between the starts of consecutive q words in a line, in letters (units), fall on one phase mod 17: the
          Rayleigh R of the distances mod 17 (0 = no phase, 1 = all one phase); value = R.
          (c) qo- after the end of a quarter: the ratio P(next word is qo- | last letter of the word before) over
          P(qo-), for -y (place 15), -e (place 16), -y or -e together; D4/D5 know -y 1.69 x; if -e adds over -y it is
          the quarter, not the letter. value = the ratio; the "end against y" row = ratio(-e) - ratio(-y).
Null      (a) the units of every word after its qo / o dealt at random inside the word (DRAWS draws);
          (b), (c) the words of every line dealt at random inside the line (DRAWS draws). z and excess per row.
Control   plant for (b): hand 2 with every q dropped and a q put before the word in which the running count of
          letters crosses a multiple of 17: R must be >= 0.5 and z >= 3. (a) and (c) have no plant: their rows
          can give "holds" or "weak", never "no".
Prediction (written before the run) the plant as the control says. (a): no difference, |z| < 2 (the row's order
          is not visible in the words, I145 found the seam, not the order); (b): R inside the nulls, |z| < 2, in
          both letters and units (a step of one place per letter would make 17 the period of the whole text, and
          nobody has seen it); (c): -y 1.7 x as D4 says, z >= 3 in hands 2 and 3; -e under 1.2 x: the letter, not
          the quarter.
Changes   30 Oct 2026 (battery, phase 3a): the text from the battery's setting (transcription and alphabet), every
          row's null from its own stream (box.control streams="row"; before, one stream through the rows in order).

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/q/q_quarter_sign.py > q_quarter_sign_run.txt
"""

from __future__ import annotations

import sys
import cmath
import random
import argparse
import statistics
from collections import Counter

from box import result
from box import control
from box import sources

COST = "light"
SEED = 2610
DRAWS = 200
HANDS = ("1", "2", "3")
PERIOD = 17
PLACES = {"o": 0, "l": 1, "d": 2, "v": 4, "x": 5, "k": 6, "m": 7, "f": 8, "p": 8, "t": 10, "y": 14, "e": 15}
FORWARD = range(1, 9)
END_OF_QUARTER = ("y", "e")
HOLDS = "z >= 3"
RULE = control.Rule(
    holds=HOLDS,
    checks=(
        control.Check("plant's q on a phase", "plant (b) letters", "value >= 0.5", "every"),
        control.Check("plant above the dealt lines", "plant (b) letters", HOLDS, "every"),
    ),
    power=control.Power(effect="excess", sd="null sd", reference="plant (b) letters", share=0.25),
    show=("value", "n", "null mean", "null sd", "excess", "z"),
    prediction=__doc__.split("Prediction (written before the run) ")[1].split("\nChanges")[0],
    changes=__doc__.split("Changes   ")[1].split("\n\nRun from")[0],
)

Line = list[tuple[str, ...]]


def main() -> None:
    measure_all(sources.using(), parse_args().draws)


def run(setting: sources.Sources) -> result.Result:
    """The battery: (a), (b) in letters and units, (c) per hand as value and z; the plant of (b)."""
    control_run, verdict, banner = measure_all(setting, DRAWS)
    rows = {
        "forward": ("(a) forward after qo, against o", "(a) dopředu po `qo` minus po `o`"),
        "phase letters": (f"(b) R of q distances mod {PERIOD} in letters", "(b) R vzdáleností `q` mod 17 v písmenech"),
        "phase units": (f"(b) R of q distances mod {PERIOD} in units", "(b) R vzdáleností `q` mod 17 v jednotkách"),
        "after y": ("(c) qo- after -y", "(c) `qo-` po `-y`, poměr"),
        "after e": ("(c) qo- after -e", "(c) `qo-` po `-e`, poměr"),
        "e against y": ("(c) -e against -y", "(c) `-e` minus `-y`"),
    }
    numbers = []
    for key, (row, label) in rows.items():
        for hand in HANDS:
            numbers += [
                result.Number(f"{key} {hand}", result.row_value(control_run, f"{row} | hand {hand}", "value"), "", f"{label}, ruka {hand}"),
                result.Number(f"{key} z {hand}", result.row_value(control_run, f"{row} | hand {hand}", "z"), "", f"z, {label}, ruka {hand}"),
            ]

    def said(key: str, what: str) -> str:
        return " / ".join(result.czech(result.row_value(control_run, f"{rows[key][0]} | hand {h}", what)) for h in HANDS)

    plant_r, plant_z = result.row_value(control_run, "plant (b) letters", "value"), result.row_value(control_run, "plant (b) letters", "z")
    passed = result.control_passed(verdict)
    return result.Result(
        name="q_quarter_sign",
        title="Je `q` značka přechodu do další čtvrtiny řady?",
        question="Píše se `q`, když zobáček přejde z jedné čtvrtiny řady do další?",
        sentence=f"(a) po `qo` jdou jednotky po řadě dopředu proti `o` o {said('forward', 'value')} (z {said('forward', 'z')}); (b) R vzdáleností mezi `q`-slovy mod 17 v písmenech z {said('phase letters', 'z')}, v jednotkách z {said('phase units', 'z')}; (c) `qo-` po `-y` {said('after y', 'value')}× (z {said('after y', 'z')}), po `-e` {said('after e', 'value')}× (ruce 1 / 2 / 3).",
        numbers=tuple(numbers),
        null=f"(a) jednotky po `qo` / `o` zamíchané ve slově, (b) a (c) slova zamíchaná v řádku ({DRAWS} losů)",
        check=result.Check(passed, f"ruka 2 s `q` vždy po 17 písmenech má mít R ≥ 0,5 a z ≥ 3 (R {result.czech(plant_r)}, z {result.czech(plant_z)})" + (", prošla." if passed else ", neprošla.") + " (a) a (c) zasazený text nemají.", (result.Number("plant R", plant_r, "", "R zasazeného textu"), result.Number("plant z", plant_z, "", "z zasazeného textu")), bounds=result.control_bounds(control_run)),
        verdict=result.from_control(verdict.word),
        facts=("I232",),
        reads="první čtení jednotek abecedy kola, text odstavců po rukou",
        banner=banner,
    )


def measure_all(setting: sources.Sources, draws: int) -> tuple[control.Control, control.Verdict, str]:
    hands = {hand: setting.pages(hands=hand) for hand in HANDS}
    run = control.Control("q_quarter_sign", RULE, measure_forward, SEED, None, __file__, alphabet=setting.alphabet, streams="row")
    banner = sources.banner(*(text.provenance for text in hands.values()))
    print(run.header(banner))
    lines = {hand: unit_lines(text) for hand, text in hands.items()}
    print("\n".join(f"  hand {hand}: {len(found)} lines, {sum(len(line) for line in found)} words, {sum(word[0] == 'q' for line in found for word in line)} q words" for hand, found in lines.items()))

    plant = plant_lines(lines["2"])
    row = run.candidate("plant (b) letters", "hand 2, q at every 17th letter", (plant, "letters"), measure_phase)
    null_rng = run.stream("null", row.name)
    run.null(row, ((dealt_lines(plant, null_rng), "letters") for _ in range(draws)), "value", measure_phase)
    for hand, found in lines.items():
        row = run.manuscript(f"(a) forward after qo, against o | hand {hand}", found)
        null_rng = run.stream("null", row.name)
        run.null(row, (dealt_units(found, null_rng) for _ in range(draws)), "value")
        for scale in ("letters", "units"):
            row = run.manuscript(f"(b) R of q distances mod {PERIOD} in {scale} | hand {hand}", (found, scale), measure_phase)
            null_rng = run.stream("null", row.name)
            run.null(row, ((dealt_lines(found, null_rng), scale) for _ in range(draws)), "value", measure_phase)
        for label, last in (("-y", ("y",)), ("-e", ("e",)), ("-y or -e", END_OF_QUARTER)):
            row = run.manuscript(f"(c) qo- after {label} | hand {hand}", (found, last), measure_after)
            null_rng = run.stream("null", row.name)
            run.null(row, ((dealt_lines(found, null_rng), last) for _ in range(draws)), "value", measure_after)
        row = run.manuscript(f"(c) -e against -y | hand {hand}", found, measure_end_against_y)
        null_rng = run.stream("null", row.name)
        run.null(row, (dealt_lines(found, null_rng) for _ in range(draws)), "value", measure_end_against_y)
        print(f"  hand {hand} measured", file=sys.stderr, flush=True)

    verdict = run.verdict()
    print(run.report(verdict))
    for hand, found in lines.items():
        print(for_the_eyes(found, hand))
    return run, verdict, banner


def measure_forward(data, rng) -> dict[str, float]:
    """(a) share of forward pairs of row letters after qo, minus the share after o."""
    lines = data
    qo = forward_share([word[2:] for line in lines for word in line if word[:2] == ("q", "o")])
    o = forward_share([word[1:] for line in lines for word in line if word[0] == "o"])
    return {"value": qo[0] - o[0], "n": qo[1] + o[1], "forward qo": qo[0], "forward o": o[0]}


def forward_share(tails: list[tuple[str, ...]]) -> tuple[float, int]:
    forward = total = 0
    for tail in tails:
        for a, b in zip(tail, tail[1:]):
            if a in PLACES and b in PLACES:
                total += 1
                forward += (PLACES[b] - PLACES[a]) % PERIOD in FORWARD
    return forward / total if total else float("nan"), total


def measure_phase(data, rng) -> dict[str, float]:
    """(b) Rayleigh R of the distances between consecutive q words of a line, in letters or units, mod PERIOD."""
    lines, scale = data
    distances = []
    for line in lines:
        starts = []
        at = 0
        for word in line:
            if word[0] == "q":
                starts.append(at)
            at += len("".join(word)) if scale == "letters" else len(word)
        distances += [b - a for a, b in zip(starts, starts[1:])]
    if not distances:
        return {"value": float("nan"), "n": 0}

    vector = sum(cmath.exp(2j * cmath.pi * d / PERIOD) for d in distances) / len(distances)
    return {"value": abs(vector), "n": len(distances), "phase": cmath.phase(vector) / (2 * cmath.pi) * PERIOD % PERIOD}


def measure_after(data, rng) -> dict[str, float]:
    """(c) P(next word is qo- | the word before ends in one of `last`) over P(qo-), inside lines."""
    lines, last = data
    after = total = qo = words = 0
    for line in lines:
        for a, b in zip(line, line[1:]):
            words += 1
            qo += b[:2] == ("q", "o")
            if a[-1] in last:
                total += 1
                after += b[:2] == ("q", "o")
    base = qo / words
    return {"value": (after / total) / base if total and base else float("nan"), "n": total}


def measure_end_against_y(data, rng) -> dict[str, float]:
    """(c) ratio after -e minus ratio after -y: the quarter's end over the letter alone."""
    e = measure_after((data, ("e",)), rng)
    y = measure_after((data, ("y",)), rng)
    return {"value": e["value"] - y["value"], "n": e["n"] + y["n"]}


def unit_lines(text: sources.Text) -> list[Line]:
    """Every line as words, every word as the canonical reading of its units (the first alternative of each)."""
    out = [[tuple("".join(unit[0]) for unit in word.units) for word in line if word.units] for line in text.lines()]
    return [line for line in out if line]


def plant_lines(lines: list[Line]) -> list[Line]:
    """Hand 2 with every q dropped and a q put before the word in which the letter count crosses a multiple of 17."""
    out: list[Line] = []
    at = 0
    for line in lines:
        new: Line = []
        for word in line:
            bare = word[1:] if word[0] == "q" else word
            if not bare:
                continue

            before = at // PERIOD
            at += len("".join(bare))
            new.append(("q", *bare) if at // PERIOD > before else bare)
        out.append(new)
    return out


def dealt_lines(lines: list[Line], rng: random.Random) -> list[Line]:
    out = []
    for line in lines:
        dealt = list(line)
        rng.shuffle(dealt)
        out.append(dealt)
    return out


def dealt_units(lines: list[Line], rng: random.Random) -> list[Line]:
    """The units after the leading qo / o of every word dealt at random inside the word."""
    out = []
    for line in lines:
        new = []
        for word in line:
            head = 2 if word[:2] == ("q", "o") else 1 if word[0] == "o" else 0
            tail = list(word[head:])
            rng.shuffle(tail)
            new.append(word[:head] + tuple(tail))
        out.append(new)
    return out


def for_the_eyes(lines: list[Line], hand: str) -> str:
    """The distances between q words mod 17 as a histogram, and the ratio of qo- after every last letter."""
    phase = Counter()
    for line in lines:
        starts = []
        at = 0
        for word in line:
            if word[0] == "q":
                starts.append(at)
            at += len("".join(word))
        phase.update((b - a) % PERIOD for a, b in zip(starts, starts[1:]))
    total = sum(phase.values()) or 1
    histogram = " ".join(f"{k}:{phase[k] / total:.3f}" for k in range(PERIOD))
    by_last: Counter = Counter()
    qo_after: Counter = Counter()
    for line in lines:
        for a, b in zip(line, line[1:]):
            by_last[a[-1]] += 1
            qo_after[a[-1]] += b[:2] == ("q", "o")
    base = sum(qo_after.values()) / sum(by_last.values())
    ratios = ", ".join(f"-{last} {qo_after[last] / n / base:.2f} ({n})" for last, n in by_last.most_common(10))
    return f"\nfor the eyes, hand {hand}: q distances in letters mod {PERIOD}: {histogram}\n  qo- after the last letter, ratio over {base:.3f} (pairs): {ratios}"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--draws", type=int, default=DRAWS)
    return parser.parse_args()


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
