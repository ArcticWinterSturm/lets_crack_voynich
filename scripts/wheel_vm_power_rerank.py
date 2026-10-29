"""
Floor 1 of wheel_vm reranked by the reading: does a trigram of Latin over the decoded text put the program that READS
first, where the excess put a twin that does not (data/wheel_vm_power_try_run.txt, seed 0: A the twin direction -1 ->
1 by 1 bit of 4950, reading 0.069 where the true program would read 0.356; B the twin thread -> ruler by 371 bits,
0.209 against 0.535)? The proposal: predavky/patro1_razeni_cteni_2026-10-27.md (Fable, 27 Oct 2026).

Question  The excess (wheel_vm.ReadBack: the page's log2 likelihood ratio minus the same search on random words) sees
          the structural half of a program (it explains the cipher's pieces); its reading half rests on a unigram
          and bigram over the 17 classes, which a reflected alphabet, a moved origin or a freer view (ruler = the
          ray or the other side) pass almost unchanged. Stage 2: the TOP programs by excess, decoded at the start
          and B per line their search found, the decoded text scored by a trigram of Latin over the 17 classes
          (geo_readback.LatinModel.log2_trigram, the same held-out text as the search), against the same program
          decoding pages of random words.
Measure   calibration (before any program): the draw's plain text with a share p of its letters replaced by a random
          class; value = mean log2 P per letter under the trigram; null = the same letters shuffled (SHUFFLES);
          z per p. Says what reading share the scorer can see at all.
          per program (the TOP by excess; the true program added beside when outside, it cannot win then): decoded
          on the cipher page at its found start and B; stream = the decoded letters, a slipped word breaks it;
          value = mean log2 P per letter; null = the same program at the same settings decoding NULL_PAGES pages of
          random words of the same lengths (wheel_vm.random_words_page); z = (value - null mean) / null sd.
          per draw: the new order is by z; the new winner's letters back (geo_readback.letters_back) and chance (the
          plain text moved by MOVE words) as in wheel_vm_power; reads = >= READ_SHARE and >= OVER_CHANCE x chance;
          the true program's rank by z (TOP + 1 when the sieve left it out). The ceiling (the true program at the
          drawn settings) scored the same way: does the scorer see a reading the search could reach?
Null      the shuffles (calibration) and the random-words pages (programs); the order by excess is the old order.
Control   the calibration row at p = 0.3 and the ceiling rows of draws whose ceiling reads must have z >= 3; below
          that the scorer does not see a 0.3 reading and the new order means nothing.
Starts    found: the start and B per line of the excess search, as the checkpoints hold them (this mode). The start
          is not rechosen: where the search found the wrong start for the true program (A of seed 0, true back 0.21
          against the ceiling 0.36) this mode cannot read it; rechoosing the start (17 starts x the line search) is
          the next step, at TOP / N of the sieve's cost per draw.
Prediction (written before the run) 27 Oct, from the try of seed 0 and the proposal: calibration z at p 0.3 between
          3 and 6 (a rough estimate: about 1 bit per letter of trigram gain over 17 classes, 2500 letters, about p^3
          of the trigrams whole), at p 0.2 about 2, at p 0.5 and over under 1; the ceiling rows z >= 3 in all three
          draws (ceilings 0.36, 0.53, 0.50). A: the true program above the direction twin by z, but at its found
          start it reads 0.21: reads new 0. B: the true program (thread) above the ruler twin by z and reads 0.38:
          reads new 1. C: unchanged, reads 1. So reads 2/3 under the new order against 1/3 under the excess; the
          start remains the open half (A).
Inputs    the checkpoints or try printouts of wheel_vm_power (as wheel_vm_power_merge: a draw redrawn from its seed
          and checked by its fingerprint; the shards' script sha256 is printed, the fingerprint decides).
Merges    the plain text into the 17 classes of the row; nothing on the cipher side.

Run from data/ (local, one process):
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/wheel_vm_power_rerank.py try/try_wheel-vm-power_20261026T22524*.txt try/try_wheel-vm-power_20261026T225250*.txt > wheel_vm_power_rerank_run.txt
"""

from __future__ import annotations

import sys
import math
import time
import random
import argparse
import numpy as np
import wheel_vm as vm
from box.plaintext import latin17
from box.wheel import readback
import wheel_vm_power as power
import wheel_vm_power_merge as merge
from box import control
from box import sources
from pathlib import Path
from dataclasses import dataclass

TOP = 10
NULL_PAGES = 12
NULL_SEED = 100
SHUFFLES = 100
SHARES = (0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.7, 1.0)
CALIBRATION_SHARE = 0.3
HOLDS = "reads new >= 1"
RULE = control.Rule(
    holds=HOLDS,
    checks=(
        control.Check(
            "the scorer sees a 0.3 reading",
            f"calibration p {CALIBRATION_SHARE:.1f}",
            "z >= 3",
            "every",
        ),
        control.Check(
            "the scorer sees the ceiling", "ceiling reads", "z >= 3", "every"
        ),
    ),
    power=None,
    show=(
        "value",
        "letters",
        "slips",
        "null mean",
        "null sd",
        "z",
        "true rank",
        "true rank new",
        "winner is true",
        "winner is true new",
        "twin",
        "twin new",
        "winner back",
        "winner back new",
        "chance new",
        "reads",
        "reads new",
        "winner z",
        "true z",
        "ceiling",
        "ceiling z",
        "start right",
        "programs scored",
    ),
    prediction=__doc__.split("Prediction (written before the run) ")[1].split(
        "\nInputs"
    )[0],
    changes=(
        "27 Oct, after the first look (data/wheel_vm_power_rerank_run.txt, control failed): the trigram over the bigram\n"
        "  Viterbi decode does not carry, nor does any score of one page's decoded stream that wheel_vm_power_rerank_probe.py\n"
        "  tried (trigram, trigram gain over the bigram, both after a flat decode, a Latin lexicon): f66r carries 525-746\n"
        "  plain letters, the perfect reading gives z 1.7-3.0 for the letter scores against the decode null, and the lexicon\n"
        "  sees the ceiling (z 4.0-10.4) but puts the twins above the true program (Latin words the decoder makes wherever a\n"
        "  program explains the pieces; A's twin 32 words, none in the plain). Do not run this on the 160 jobs as it is."
    ),
)


@dataclass(frozen=True)
class Reading:
    """A program decoding one page at one setting: what the trigram scores."""

    lm: latin17.LatinModel
    machine: vm.Machine
    axes: dict
    origin: int
    beaks: tuple[int, ...]

    def decode(self) -> list:
        return power.decode(self.machine, self.axes, self.origin, self.beaks)


@dataclass(frozen=True)
class Scored:
    """One draw after stage 2: the programs scored, their z, the old and the new winner read back."""

    draw: power.Draw
    ranked: list[vm.Ranked]
    pool: list[int]
    z: dict[int, float]
    reads_of: dict[int, list]
    ceiling_back: float
    ceiling_chance: float
    ceiling_z: float

    @property
    def old_winner(self) -> int:
        return self.pool[0]

    @property
    def new_order(self) -> list[int]:
        return sorted(
            self.pool,
            key=lambda i: -self.z[i] if not math.isnan(self.z[i]) else math.inf,
        )

    @property
    def new_winner(self) -> int:
        return self.new_order[0]


def main() -> None:
    args = parse_args()
    started = time.time()
    draws, skipped, first = merge.load(args.inputs)
    base = readback.Page.of_f66r()
    run = control.Control(
        "wheel_vm_power_rerank", RULE, measure_draw, seed=0, script=__file__
    )
    print(run.header(sources.banner(*base.provenance)))
    script_sha = control.run.file_sha(Path(power.__file__))
    same = first["script sha256"] == script_sha
    print(
        f"\ninputs: {len(draws)} complete draws from {len(args.inputs)} inputs; the shards ran wheel_vm_power.py {first['script sha256'][:12]}"
        + (
            " (this one)"
            if same
            else f", this one is {script_sha[:12]}: every draw is redrawn and checked by its fingerprint"
        )
    )
    for line in skipped:
        print(f"  left out: {line}")
    if not draws:
        raise ValueError("no complete draw")

    world = readback.World.build()
    redrawn = {
        key: redraw(world, base, key[0], key[1], shards)
        for key, shards in sorted(draws.items())
    }
    print(
        f"top {args.top} by excess scored a draw; {args.null_pages} pages of random words a program; {args.shuffles} shuffles a calibration row; trigram over {world.lm.letters} letters of {world.lm.texts} Latin texts"
    )

    print(
        "\nCALIBRATION: the plain text of every draw with a share p of its letters replaced by a random class; value = mean log2 P per letter under the trigram, z against the letters shuffled"
    )
    for (phase, seed), (draw, _) in redrawn.items():
        said = []
        for p in SHARES:
            stream = corrupted(draw.plain, p, run.rng)
            row = run.candidate(
                f"calibration p {p:.1f}",
                f"{phase} {seed}",
                (world.lm, stream),
                measure_stream,
            )
            run.null(
                row,
                ((world.lm, shuffled(stream, run.rng)) for _ in range(args.shuffles)),
                "value",
                measure_stream,
            )
            said.append(
                f"p {p:.1f}: {row.values['value']:.3f} z {row.values['z']:5.1f}"
            )
        print(
            f"  phase {phase} seed {seed} ({len(draw.plain)} letters): "
            + "; ".join(said)
        )

    rows, beside = [], []
    for (phase, seed), (draw, ranked) in redrawn.items():
        at = time.time()
        scored = score_draw(
            world, draw, ranked, run, args.top, args.null_pages, phase, seed
        )
        row = run.manuscript(f"phase {phase} seed {seed:02d}", scored)
        rows.append({"phase": phase, "seed": seed} | row.values)
        beside += ["", f"seed {seed}", *describe_draw(scored, args.top)]
        print(
            f"  phase {phase} seed {seed}: old winner {scored.old_winner} new {scored.new_winner}, reads {row.values['reads']} -> {row.values['reads new']}, {time.time() - at:.0f} s",
            file=sys.stderr,
            flush=True,
        )

    print(
        "\nDRAWS: programs by excess (rank, excess) and by the trigram (z against the program on random-words pages), letters back of each at its found settings"
    )
    print("\n".join(beside))
    print("\n" + "\n".join(summary(rows)))
    print(run.report())
    print(f"{time.time() - started:.0f} s")


def redraw(
    world: readback.World, base: readback.Page, phase: str, seed: int, shards: list[dict]
) -> tuple[power.Draw, list[vm.Ranked]]:
    """
    The draw of the shards redrawn from its seed and their ranks put together.

    Raises:
        ValueError: The draw redrawn is not the one the shards searched.
    """
    n = shards[0]["programs"]
    draw = power.draw_one(
        phase, n, base, world, random.Random(power.draw_seed(phase, seed))
    )
    if draw.fingerprint() != shards[0]["fingerprint"]:
        raise ValueError(
            f"phase {phase} seed {seed}: the redrawn draw differs from the shards' (another wheel_vm, geo_readback or wheel_vm_power draw?)"
        )
    return draw, power.as_ranked(
        {k: v for s in shards for k, v in s["ranked"].items()}, n
    )


def measure_stream(data, rng) -> dict[str, float]:
    """Mean log2 P per letter of one stream of classes under the trigram; data = (LatinModel, stream)."""
    lm, stream = data
    return {
        "value": lm.log2_trigram(stream) / len(stream) if stream else float("nan"),
        "letters": len(stream),
        "slips": 0,
    }


def measure_reading(data: Reading, rng) -> dict[str, float]:
    """Mean log2 P per letter of what a program decodes (a slipped word breaks the stream), the letters and the slips."""
    read = data.decode()
    parts = segments(read)
    letters = sum(len(part) for part in parts)
    total = sum(data.lm.log2_trigram(part) for part in parts)
    return {
        "value": total / letters if letters else float("nan"),
        "letters": letters,
        "slips": sum(word is None for word in read),
    }


def segments(read: list) -> list[list[int]]:
    """The decoded letters as runs of classes; a slipped word (None) breaks a run."""
    out: list[list[int]] = []
    current: list[int] = []
    for word in read:
        if word is None:
            if current:
                out.append(current)
            current = []
            continue

        current += [word] if isinstance(word, int) else list(word)
    if current:
        out.append(current)
    return out


def corrupted(plain: list[int], share: float, rng: random.Random) -> list[int]:
    """The plain text with a share of its letters replaced by a random class (which may be the same)."""
    return [rng.randrange(vm.NPLACE) if rng.random() < share else c for c in plain]


def shuffled(stream: list[int], rng: random.Random) -> list[int]:
    return rng.sample(stream, len(stream))


def score_draw(
    world: readback.World,
    draw: power.Draw,
    ranked: list[vm.Ranked],
    run: control.Control,
    top: int,
    null_pages: int,
    phase: str,
    seed: int,
) -> Scored:
    """The TOP programs by excess scored by the trigram (rows beside, with their nulls), the ceiling as a candidate."""
    order = vm.by_excess(ranked)
    pool = order[:top]
    chosen = pool + ([0] if 0 not in pool else [])
    machines = Machines(world, draw.page, null_pages)
    z: dict[int, float] = {}
    reads_of: dict[int, list] = {}
    for i in sorted(chosen, key=lambda i: (views_of(draw.programs[i]), i)):
        axes, r = draw.programs[i], ranked[i]
        reading = Reading(world.lm, machines.text(axes), axes, r.start[0], r.beaks)
        row = run.manuscript(
            f"phase {phase} seed {seed:02d} | program {i} ({'the true program' if i == 0 else power.differences(draw.axes, axes)})",
            reading,
            measure_reading,
            verdict=False,
        )
        run.null(
            row,
            (
                Reading(world.lm, m, axes, r.start[0], r.beaks)
                for m in machines.nulls(axes)
            ),
            "value",
            measure_reading,
        )
        z[i] = float(row.values["z"])
        reads_of[i] = reading.decode()

    ceiling = Reading(
        world.lm,
        machines.text(draw.axes),
        draw.axes,
        draw.setting.origin,
        draw.setting.beaks,
    )
    ceiling_read = ceiling.decode()
    moved = power.moved_plain(draw.taken)
    back, chance = latin17.letters_back(ceiling_read, draw.taken), latin17.letters_back(
        ceiling_read, moved
    )
    row = run.candidate(
        "ceiling reads" if power.reads(back, chance) else "ceiling under the share",
        f"{phase} {seed}",
        ceiling,
        measure_reading,
    )
    run.null(
        row,
        (
            Reading(world.lm, m, draw.axes, draw.setting.origin, draw.setting.beaks)
            for m in machines.nulls(draw.axes)
        ),
        "value",
        measure_reading,
    )
    return Scored(draw, ranked, pool, z, reads_of, back, chance, float(row.values["z"]))


def measure_draw(scored: Scored, rng) -> dict[str, float]:
    """The old order (excess) against the new (z of the trigram): the true program's rank, the winner, its letters back, reads."""
    draw, ranked = scored.draw, scored.ranked
    excess = np.array([r.excess for r in ranked])
    moved = power.moved_plain(draw.taken)
    old, new = scored.old_winner, scored.new_winner
    back_old = latin17.letters_back(scored.reads_of[old], draw.taken)
    back_new = latin17.letters_back(scored.reads_of[new], draw.taken)
    chance_old = latin17.letters_back(scored.reads_of[old], moved)
    chance_new = latin17.letters_back(scored.reads_of[new], moved)
    return {
        "programs scored": len(scored.pool),
        "true rank": int((excess > excess[0]).sum()) + 1,
        "true rank new": (
            scored.new_order.index(0) + 1 if 0 in scored.pool else len(scored.pool) + 1
        ),
        "winner is true": int(old == 0),
        "winner is true new": int(new == 0),
        "twin": int(power.distance(draw.programs[old], draw.axes) == 1),
        "twin new": int(power.distance(draw.programs[new], draw.axes) == 1),
        "winner back": back_old,
        "winner back new": back_new,
        "chance new": chance_new,
        "reads": int(power.reads(back_old, chance_old)),
        "reads new": int(power.reads(back_new, chance_new)),
        "winner z": scored.z[new],
        "true z": scored.z[0],
        "ceiling": scored.ceiling_back,
        "ceiling z": scored.ceiling_z,
        "start right": int(ranked[0].start[0] == draw.setting.origin),
    }


def describe_draw(scored: Scored, top: int) -> list[str]:
    """The scored programs of a draw as a table, the new order, the new winner's reading beside the plain text."""
    draw, ranked = scored.draw, scored.ranked
    by_excess = {i: k + 1 for k, i in enumerate(vm.by_excess(ranked))}
    moved = power.moved_plain(draw.taken)
    out = [
        f"phase {draw.phase}: text {draw.text}; drawn start {draw.setting.origin}; ceiling {scored.ceiling_back:.3f} (chance {scored.ceiling_chance:.3f}) z {scored.ceiling_z:.1f}",
        f"  {'prog':>4} {'rank':>4} {'excess':>8} {'z':>6} {'back':>6} {'chance':>6} {'reads':>5} {'start':>5}  program",
    ]
    for i in sorted(scored.z, key=lambda i: by_excess[i]):
        back, chance = latin17.letters_back(
            scored.reads_of[i], draw.taken
        ), latin17.letters_back(scored.reads_of[i], moved)
        who = (
            "the true program"
            if i == 0
            else power.differences(draw.axes, draw.programs[i])
        )
        outside = " (outside the top, cannot win)" if i not in scored.pool else ""
        out.append(
            f"  {i:4d} {by_excess[i]:4d} {ranked[i].excess:8.1f} {scored.z[i]:6.1f} {back:6.3f} {chance:6.3f} {int(power.reads(back, chance)):5d} {ranked[i].start[0]:5d}  {who}{outside}"
        )
    out.append(
        f"  new order by z: {' '.join(str(i) for i in scored.new_order)}; old winner {scored.old_winner}, new winner {scored.new_winner}"
    )
    out += beside(draw, ranked, scored.new_winner, scored.reads_of[scored.new_winner])
    return out


def beside(
    draw: power.Draw, ranked: list[vm.Ranked], winner: int, read: list
) -> list[str]:
    """The new winner's reading beside the plain text, the first SHOW_LINES lines (as wheel_vm_power's)."""
    who = (
        "the true program"
        if winner == 0
        else f"another program ({power.differences(draw.axes, draw.programs[winner])})"
    )
    out = [
        f"  winner by the trigram {who}; start {ranked[winner].start[0]} (drawn {draw.setting.origin})"
    ]
    at = 0
    for n, line in enumerate(draw.page.lines[: power.SHOW_LINES]):
        words = range(at, at + len(line))
        at += len(line)
        plain = [power.letters(draw.taken[t]) for t in words]
        got = ["~" if read[t] is None else power.letters(read[t]) for t in words]
        width = [max(len(a), len(b)) for a, b in zip(plain, got)]
        out.append(
            f"    line {n + 1:2d}  B {ranked[winner].beaks[n]} / {draw.setting.beaks[n]}"
        )
        out.append("      plain " + " ".join(x.ljust(k) for x, k in zip(plain, width)))
        out.append("      read  " + " ".join(x.ljust(k) for x, k in zip(got, width)))
    return out


def summary(rows: list[dict]) -> list[str]:
    out = [
        "SUMMARY: reads under the old order (excess) and the new (trigram z), Wilson 95 %"
    ]
    for phase in [*power.PHASE_LIST, "all"]:
        mine = [r for r in rows if phase in ("all", r["phase"])]
        if not mine:
            continue
        n = len(mine)
        old, new = sum(r["reads"] for r in mine), sum(r["reads new"] for r in mine)
        lo, hi = merge.wilson(new, n)
        out.append(
            f"  phase {phase}: {n} draws; reads old {old}/{n}, new {new}/{n} [{lo:.2f}, {hi:.2f}]; winner the true program old {sum(r['winner is true'] for r in mine)}, new {sum(r['winner is true new'] for r in mine)}; true rank new median {np.median([r['true rank new'] for r in mine]):.0f}; ceiling z median {np.median([r['ceiling z'] for r in mine]):.1f}"
        )
    return out


def views_of(axes: dict) -> tuple[str, str]:
    return axes["piece"], axes["shape"]


class Machines:
    """
    The cipher page and NULL_PAGES pages of random words as wheel_vm Machines for one set of views at a time (the
    programs come grouped by views; the Machines of the views before are dropped, the Reader is shared).
    """

    def __init__(self, world: readback.World, page: readback.Page, null_pages: int) -> None:
        self.world = world
        self.page = page
        self.null_pages = [
            vm.random_words_page(page, NULL_SEED + k) for k in range(null_pages)
        ]
        self.views: tuple[str, str] | None = None
        self.built: dict[str | int, vm.Machine] = {}
        self.reader: readback.Reader | None = None

    def text(self, axes: dict) -> vm.Machine:
        return self.of(axes, "text", self.page)

    def nulls(self, axes: dict) -> list[vm.Machine]:
        return [self.of(axes, k, page) for k, page in enumerate(self.null_pages)]

    def of(self, axes: dict, key: str | int, page: readback.Page) -> vm.Machine:
        if views_of(axes) != self.views:
            self.views = views_of(axes)
            self.built = {}
        if key not in self.built:
            self.built[key] = vm.Machine(
                self.world,
                page,
                self.world.real,
                "letter",
                vm.human_views(*self.views),
                reader=self.reader,
            )
            self.reader = self.built[key].reader
        return self.built[key]


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument(
        "inputs",
        nargs="+",
        help="checkpoints (.json) or try outputs (.txt) of wheel_vm_power",
    )
    p.add_argument(
        "--top", type=int, default=TOP, help="programs by excess scored a draw"
    )
    p.add_argument(
        "--null-pages",
        type=int,
        default=NULL_PAGES,
        help="pages of random words a program",
    )
    p.add_argument(
        "--shuffles", type=int, default=SHUFFLES, help="shuffles a calibration row"
    )
    return p.parse_args()


if __name__ == "__main__":
    try:
        main()
    except (ValueError, vm.VmError) as e:
        print(f"ERROR: {e}")
        sys.exit(1)
