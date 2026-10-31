"""
Does the bond `-y` -> `qo-` change from page to page?

Question  qo- follows a word ending in -y 1.6 to 1.8 times as often as it follows any word (D4, q_quarter_sign (c), the
          same in all three hands). RemoteFox (26 Oct 2026): "that tells you something about the configuration",
          and the only q of the wheel is `qokar` (ring 1, 222 to 231 degrees), with `sheky` of ring 4 right under
          it on the same ray, so in the wheel's drawn position -y -> qo is a step from ring 4 to ring 1 on one ray
          (f76r.3: shky -> qotedy). If the bond is a trace of the turn of ring 4 against ring 1, it changes with
          the page (the wheel is set per page): does the bond's strength vary over the pages of a hand more than
          sampling alone would make it?
Measure   per page: pairs of adjacent words inside a line; n_y = pairs whose first word ends in y; k = those whose
          second word begins qo; base = the share of second words beginning qo among all the page's pairs; ratio =
          (k / n_y) / base. For the hand: R = the ratio over all its pairs; value = sum over pages of n_y x (ratio
          - R)^2 / sum n_y, the spread of the pages' ratios weighted by their pairs. Beside, the same over blocks
          of consecutive pages of the hand with at least BLOCK pairs on -y, and f66r by its paper blocks (n given).
Null      the bond the same on every page: k ~ Binomial(n_y, min(1, R x base)) per page (DRAWS draws), the spread
          under sampling alone: z. Beside, the words dealt inside every page (the bond gone): the ratio per hand.
Control   plant: hand 2 with the words of every second page dealt inside the page (the bond gone there, kept
          elsewhere): its spread above the sampling null with z >= 3.
Prediction (written before the run) the plant as the control says. Hands 2 and 3: the spread inside the sampling
          null (|z| < 2): the bond is a property of the writing (-y and qo- are the seam's commonest pair) and not of
          the page's setting; hand 1 fewer qo words, the same. f66r: too few pairs for a word.
Changes   30 Oct 2026 (battery, phase 3a): every row, its null and the plant from their own stream (box.control
          streams="row"; before, one stream through the rows in their order).

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/q/qo_after_y_pages.py > qo_after_y_pages_run.txt
"""

from __future__ import annotations

import sys
import random
import argparse
from dataclasses import dataclass

from box import result
from box import control
from box import sources

COST = "light"
SEED = 2610
DRAWS = 200
BLOCK = 40
HANDS = ("1", "2", "3")
HOLDS = "z >= 3"
RULE = control.Rule(
    holds=HOLDS,
    checks=(control.Check("plant's spread above sampling", "plant", HOLDS, "every"),),
    power=control.Power(effect="excess", sd="null sd", reference="plant", share=0.25),
    show=("value", "R", "pages", "pairs on y", "null mean", "null sd", "excess", "z"),
    prediction=__doc__.split("Prediction (written before the run) ")[1].split("\nChanges")[0],
    changes=__doc__.split("Changes   ")[1].split("\n\nRun from")[0],
)


@dataclass(frozen=True)
class Counts:
    """One page (or block): its pairs, those on -y, those -y -> qo-, and the qo- share of second words."""

    name: str
    pairs: int
    on_y: int
    y_qo: int
    qo: int

    @property
    def base(self) -> float:
        return self.qo / self.pairs if self.pairs else float("nan")

    @property
    def ratio(self) -> float:
        return (self.y_qo / self.on_y) / self.base if self.on_y and self.base else float("nan")


def main() -> None:
    args = parse_args()
    measure_all(sources.using(), args.draws)


def run(setting: sources.Sources) -> result.Result:
    """The battery: the whole run under the sources it is given, the hands' spread and the plant as numbers."""
    control_run, verdict, banner = measure_all(setting, DRAWS)
    numbers = []
    for hand in HANDS:
        row = f"pages | hand {hand}"
        numbers += [
            result.Number(f"R {hand}", result.row_value(control_run, row, "R"), "×", f"poměr ruky {hand}"),
            result.Number(f"spread z {hand}", result.row_value(control_run, row, "z"), "", f"z rozptylu stránek, ruka {hand}"),
            result.Number(f"pages {hand}", result.row_value(control_run, row, "pages"), "", f"stránek, ruka {hand}"),
        ]
    plant_z = result.row_value(control_run, "plant", "z")
    ratios = " / ".join(result.czech(result.row_value(control_run, f"pages | hand {hand}", "R")) for hand in HANDS)
    spreads = " / ".join(result.czech(result.row_value(control_run, f"pages | hand {hand}", "z")) for hand in HANDS)
    passed = result.control_passed(verdict)
    return result.Result(
        name="qo_after_y_pages",
        title="Vazba `-y` → `qo-` po stránkách",
        question="Mění se síla vazby `-y` → `qo-` od stránky ke stránce víc, než udělá samo vzorkování?",
        sentence=f"Slovo na `qo-` stojí po slově na `-y` {ratios}× častěji než jinde (ruce 1 / 2 / 3) a rozptyl té vazby mezi stránkami je proti vzorkování z {spreads}" + (": stránky se v ní neliší víc, než dá náhoda." if passed else "."),
        numbers=tuple(numbers),
        null=f"vazba stejná na každé stránce, k ~ Binomial(n_y, R × base), {DRAWS} losů",
        check=result.Check(passed, f"zasazený text (ruka 2, každá druhá stránka bez vazby) má vyjít nad nulou se z ≥ 3, vyšel se z {result.czech(plant_z)}" + (" (prošla)." if passed else "."), (result.Number("plant z", plant_z, "", "z zasazeného textu"),), bounds=result.control_bounds(control_run)),
        verdict=result.from_control(verdict.word),
        facts=("I234",),
        reads="kanonická (první) čtení jednotek, text odstavců po rukou",
        banner=banner,
    )


def measure_all(setting: sources.Sources, draws: int) -> tuple[control.Control, control.Verdict, str]:
    hands = {hand: setting.pages(hands=hand) for hand in HANDS}
    run = control.Control("qo_after_y_pages", RULE, measure, SEED, None, __file__, alphabet=setting.alphabet, streams="row")
    banner = sources.banner(*(text.provenance for text in hands.values()))
    print(run.header(banner))
    pages = {hand: [page_lines(page) for page in text] for hand, text in hands.items()}
    print("\n".join(f"  hand {hand}: {len(found)} pages, {sum(len(lines) for lines in found)} lines" for hand, found in pages.items()))

    plant_rng = run.stream("plant")
    plant = [dealt(lines, plant_rng) if i % 2 else lines for i, lines in enumerate(pages["2"])]
    row = run.candidate("plant", "hand 2, the bond gone on every second page", counts_of(plant))
    null_rng = run.stream("sampled", row.name)
    run.null(row, (sampled(counts_of(plant), null_rng) for _ in range(draws)), "value")
    for hand, found in pages.items():
        counts = counts_of(found)
        row = run.manuscript(f"pages | hand {hand}", counts)
        null_rng = run.stream("sampled", row.name)
        run.null(row, (sampled(counts, null_rng) for _ in range(draws)), "value")
        blocks = blocks_of(counts)
        row = run.manuscript(f"blocks of >= {BLOCK} pairs on y | hand {hand}", blocks, verdict=False)
        null_rng = run.stream("sampled", row.name)
        run.null(row, (sampled(blocks, null_rng) for _ in range(draws)), "value")
        gone_rng = run.stream("bond gone", hand)
        row = run.manuscript(f"the bond gone (words dealt inside pages) | hand {hand}", counts_of([dealt(lines, gone_rng) for lines in found]), verdict=False)
        null_rng = run.stream("sampled", row.name)
        run.null(row, (sampled(counts_of([dealt(lines, null_rng) for lines in found]), null_rng) for _ in range(draws)), "value")
        print(f"  hand {hand} measured", file=sys.stderr, flush=True)
    verdict = run.verdict()
    print(run.report(verdict))
    for hand, found in pages.items():
        print(table(counts_of(found), f"hand {hand}, pages"))
        print(table(blocks_of(counts_of(found)), f"hand {hand}, blocks"))
    print(f66r_blocks(setting))
    return run, verdict, banner


def measure(data, rng) -> dict[str, float]:
    """The spread of the units' ratios round the hand's ratio, weighted by their pairs on -y (units without a pair on -y or without a qo- word out); data = list of Counts."""
    counts = [c for c in data if c.on_y and c.qo]
    whole = Counts("all", sum(c.pairs for c in counts), sum(c.on_y for c in counts), sum(c.y_qo for c in counts), sum(c.qo for c in counts))
    spread = sum(c.on_y * (c.ratio - whole.ratio) ** 2 for c in counts) / whole.on_y
    return {"value": spread, "R": whole.ratio, "pages": len(counts), "pairs on y": whole.on_y}


def page_lines(page: sources.Page) -> list[list[tuple[str, ...]]]:
    """The page's lines as words, every word the canonical units (first alternative), empty words out."""
    return [[tuple("".join(unit[0]) for unit in word.units) for word in line if word.units] for line in page.lines() if line]


def counts_of(pages: list[list[list[tuple[str, ...]]]], names: list[str] | None = None) -> list[Counts]:
    out = []
    for i, lines in enumerate(pages):
        pairs = on_y = y_qo = qo = 0
        for line in lines:
            for a, b in zip(line, line[1:]):
                pairs += 1
                is_qo = b[:2] == ("q", "o")
                qo += is_qo
                if a[-1] == "y":
                    on_y += 1
                    y_qo += is_qo
        out.append(Counts(names[i] if names else str(i), pairs, on_y, y_qo, qo))
    return out


def sampled(counts: list[Counts], rng: random.Random) -> list[Counts]:
    """The same pages with k drawn from Binomial(n_y, R x base): the bond the same everywhere."""
    whole = measure(counts, rng)["R"]
    out = []
    for c in counts:
        p = min(1.0, whole * c.base) if c.pairs else 0.0
        out.append(Counts(c.name, c.pairs, c.on_y, sum(rng.random() < p for _ in range(c.on_y)), c.qo))
    return out


def dealt(lines: list[list[tuple[str, ...]]], rng: random.Random) -> list[list[tuple[str, ...]]]:
    """The words of the page dealt at random over its lines (the lines keep their lengths)."""
    words = [word for line in lines for word in line]
    rng.shuffle(words)
    out = []
    at = 0
    for line in lines:
        out.append(words[at : at + len(line)])
        at += len(line)
    return out


def blocks_of(counts: list[Counts]) -> list[Counts]:
    """Consecutive pages merged until a block has at least BLOCK pairs on -y (the last block may be short)."""
    out: list[Counts] = []
    pending: list[Counts] = []
    for c in counts:
        pending.append(c)
        if sum(p.on_y for p in pending) >= BLOCK:
            out.append(merged(pending))
            pending = []
    if pending:
        out.append(merged(pending))
    return out


def merged(counts: list[Counts]) -> Counts:
    return Counts(f"{counts[0].name}..{counts[-1].name}", sum(c.pairs for c in counts), sum(c.on_y for c in counts), sum(c.y_qo for c in counts), sum(c.qo for c in counts))


def table(counts: list[Counts], label: str) -> str:
    lines = [f"\n{label}: pairs, pairs on -y, -y -> qo-, qo- share, ratio", f"  {'unit':14} {'pairs':>6} {'on y':>5} {'y qo':>5} {'base':>6} {'ratio':>6}"]
    for c in counts:
        lines.append(f"  {c.name:14} {c.pairs:6} {c.on_y:5} {c.y_qo:5} {c.base:6.3f} {c.ratio:6.2f}")
    return "\n".join(lines)


def f66r_blocks(setting: sources.Sources) -> str:
    """f66r by its paper blocks (his reading): the same counts per block, n given; a word on it needs pairs it does not have."""
    by_locus = {line[0].locus: line for line in sources.f66r.lines(setting.transcription, alphabet=setting.alphabet) if line}
    blocks = sources.f66r.blocks(by="paper")
    lines = [[[tuple("".join(unit[0]) for unit in word.units) for word in by_locus[locus] if word.units] for locus in block.lines if locus in by_locus] for block in blocks]
    names = [block.word.word.written for block in blocks]
    return table(counts_of(lines, names), f"f66r, paper blocks ({setting.transcription}; block = the column's word)")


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
