"""
Is an inscription of the centre of f57v a named jump, its ray pointing at the target on the wheel, and do words that
begin with the target of a jump behave like the words with q?

The controller's reading of RemoteFox's rays (TODO T121, RemoteFox 28 Oct 2026: "this surely into the todo to
verify"; the table in remotefox/remotefox_analyza_kola.md, "Čáry ze středu skrz nápisy"): `ocfhor okear` (4 -> 2)
points at `qokar` (ring 1, 222.3-231.45 degrees), `aralarar` (2 -> 4) at `sh` (ring 1, place 17, 55.4-58.45),
`arkaldy` (1 -> 3) at `soeos` (ring 1, place 2, 323.5-330.75), `okeely` (3 -> 1) at `dkals` (ring 1, place 27,
133.35-141.9) or `oty` / `pchchy` beside it. `q` stands on the wheel in `qokar` only and q-words act as "jump to
qokar" (I235, I238). Prediction of the hypothesis: words that begin with another target (`sh`, maybe `soe`, `dkal`)
behave like q-words.

Groups   by the start of a word's canonical reading (the first of word.readings(), wheel letters): q = q; sh = s e e
         (EVA `sh`, the bench of s / r / d / y read s e e first); so = s o (`soeos`; `soe` itself has 7 words in hands
         1-3, `dkal` none, so the agent widened them to the target's first two units); dk = d k (`dkals`); ot = o t
         (`oty`); pch = p e e (`pchchy`; EVA `pch`, and `cph` whose bench reads p e e first); other = the rest.
         The EVA prefix counts are printed beside.
Words    box.sources.pages(hands=h), hands 1, 2, 3: his reading where he read the page (f49v), ZL elsewhere, through
         the canon with all alternatives; paragraph lines; a word with ? breaks the line (no pair across it). f66r
         (hand 5) beside: the text lines in the order of his paper blocks (box.sources.f66r.blocks(by="paper")).
Pairs    two neighbouring words of one line. The seam class of a pair = the last EVA sign of its first word (y n r l
         s d m o, other).

1 Repeats (descriptive, a null per row, no plant)
  same   P(next word in G | word in G); ident = P(next word written the same | word in G).
  Nulls  (a) free: the next words dealt among all pairs of the hand (the controller's rough null, no page);
         (b) page: dealt among the pairs of the same page (the wheel set per page);
         (c) seam: dealt among the pairs of the same page and seam class (the trigger held, I90 / D18).
         NULL_DRAWS draws each; ratio = real / null mean, z = (real - null mean) / null sd.
2 Where the pieces come from (box.wheel through icount_instruction.Fit, as bench_switch.py placed words: discs 12|34,
  a thread, 1-2 pieces of one line, fewest pieces only; nothing new)
  own    (descriptive) of the words of G that place, the share with a placement holding a piece of the target item,
         and the ring 1 items that give the word's first piece (for q: qokar by construction; for sh: item 17 or
         `sher` / `shkeal` / `dshdy` / a bench built from s and e e elsewhere).
  jump   (the test; a jump moves the state of the wheel, so the word after a G word should stand near the target):
         for the next word of every pair, f = the share of its placements with a disc 0 arc (rings 1, 2, dairal: the
         disc that stands, so the angle is absolute) that lie within W = 45 degrees of the target item's middle
         (half a quarter each side; f66r line 5 lies in 183-269 degrees around qokar, 225); words without a disc 0
         placement are out. Measure: the mean f over the pairs whose first word is in G.
  Null   the next words' f dealt among the pairs of the same page and seam class (code of 1(c)): it holds the page
         (the wheel set per page, which a jump would also pull), the trigger and the seam (the next word's first
         unit goes with the previous word's end); NULL_DRAWS draws; z = (real - null mean) / null sd. A row beside:
         the same with next words of G itself out (a q after a q stands at qokar by spelling; this row shows whether
         the pull is more than repetition).
3 Trigger (descriptive): P(word in G | seam class of the word before) per class and its lift over P(G); I(G; seam
  class) in bits against the G labels dealt among the words of the same page (z); the Pearson r of the lifts of sh
  (and the others) against those of q over the classes with >= 50 words before.

Control (box.control, registered before anything is measured; for 2 jump, one registration per group): plants in
the hand's shape (its pages, lines, words per line; Latin letters of geo_readback.PLANT_TEXT, a letter a word)
written by wave 2's machine (geo_readback2.Wheel.written as bench_switch.py: verbose, the ring 4 glyph on the line in
front, the whole item of ring 1 or 3 under a thread, geometry T34, the beak one place a word, beak and origin drawn
per page, the output alternating 1-3 or 3-1 by the word's order in its line).
  plant      in a share of words equal to G's share in the hand the scribe jumps (the anchor of 2aq, geo_readback2.
             jump_target, with the target item for qokar): the beak turns clockwise to the first state from which the
             line picks the target item on ring 1 and the word is that item (no letter consumed); the beak goes on
             from there one place a word.
  plant neg  the same base text and the same words (the same target item at the same places), the beak not moved.
  4 % local slips and F 0.1 foreign units (box.control.plant.scribe) after. Checks: plant median z >= 3; plant neg
  z >= 3 in at most 0.1 of its texts. Power 0.5 x the median excess of the plant at 0.8. A failed check: under
  resolution, no word (the groups too rare for the plant to pass are so).

What is merged: nothing beyond the canon (all alternatives, `sh` with y); `p` / `f` apart; the a family one unit;
`r` and `s` apart (rs_hook not run: the groups do not stand on r / s except sh's bench letter, which takes all four).

Changes   30 Oct 2026 (battery, phase 3a): the hands from the battery's setting (transcription and alphabet); f66r
          beside stays his paper reading (the paper blocks of box.sources.f66r pair with his loci); the nulls of 1 and 3 from a
          stream per hand and part, every row of 2 from its own stream (box.control streams="row"; before, one numpy
          stream through the hands and one stream per run through its rows in order).

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/jump_map.py > jump_map_run.txt
"""

from __future__ import annotations

import sys
import math
import time
import random
import argparse
import numpy as np
from box.plaintext import latin17
from box.wheel import machine_spaces
from box.wheel import icount

from box import report
from box import result
from box import control
from box import sources
from box.control import streams
from collections import Counter
from dataclasses import dataclass
from box.control.plant import scribe

COST = "heavy"
SEED = 2851
HANDS = ("1", "2", "3")
GROUPS = {
    "q": (("q",), 39, "q"),
    "sh": (("s", "e", "e"), 17, "sh"),
    "so": (("s", "o"), 2, "so"),
    "dk": (("d", "k"), 27, "dk"),
    "ot": (("o", "t"), 28, "ot"),
    "pch": (("p", "e", "e"), 29, "pch"),
}
SEAM = ("y", "n", "r", "l", "s", "d", "m", "o")
WINDOW = 45.0
NULL_DRAWS = 1000
REPLICATES = 4
SLIPS = 0.04
FOREIGN = 0.1
MAX_READINGS = 1500
MIN_CLASS = 50
F66R_LINE5 = "f66r.54"
SHOW = ("pairs", "real", "null mean", "sd", "excess", "z")

PREDICTION = """\
The hypothesis (the controller's reading of his rays, 28 Oct): an inscription = a named jump, the ray points at the
  target; q-words = jump to qokar; words beginning with another target behave like q-words.
Mine (the agent's, before any number of this script; seen: I235, I238, I241, the controller's rough numbers (q-q
  identical 7.9 % vs 2.1 %, q after -y 26.5 % / -d 20 %), the counts of the groups (soe 7 words, dkal 0 in hands
  1-3) and wave 2's ring 1 cells; no probe number of the manuscript):
  1 repeats: q identical above the page null (ratio > 2), most of it left under the seam null; sh same-group above
    page, weaker than q.
  2 jump: q's next word nearer qokar than the null in hands 2 and 3 only weakly (z 1-3), sh under 3 everywhere;
    so, dk, ot, pch under 3 or under resolution (dk too rare for a plant). The plant passes for q and sh, fails
    for dk.
  3 trigger: q strongly by the seam class (after y), sh weaker and with another profile (r of the lifts with q < 0.5).
Rules (fixed before the run): 2 jump holds z >= 3; checks: plant median z >= 3, plant neg z >= 3 in at most 0.1;
  power 0.5 x the median excess of the plant, at 0.8. A failed check: under resolution, no word. The row without
  next words of G and f66r are beside, no verdict. Parts 1 and 3 are descriptive (nulls, no plant, no verdict)."""


@dataclass(frozen=True)
class Tok:
    """A word: its written form (for identity), every reading in wheel letters, the canonical one, its seam class."""

    written: str
    readings: tuple[tuple[str, ...], ...]
    canon: tuple[str, ...]
    seam: str


Text = list[tuple[str, list[list[Tok | None]]]]


def seam_class(last: str) -> str:
    return last if last in SEAM else "other"


def group_of(canon: tuple[str, ...]) -> str:
    for name, (prefix, _, _) in GROUPS.items():
        if canon[: len(prefix)] == prefix:
            return name
    return "other"


def tok_of(word) -> Tok | None:
    if "?" in word.written:
        return None
    readings = word.readings()
    if not readings or len(readings) > MAX_READINGS:
        return None
    return Tok(word.written, tuple(readings), tuple(readings[0]), seam_class(word.written[-1]))


def manuscript_text(text) -> Text:
    return [(page.name, [[tok_of(w) for w in line] for paragraph in page.paragraphs for line in paragraph]) for page in text]


def f66r_text() -> Text:
    page = list(sources.page("f66r"))[0]
    by_locus = {line[0].locus: line for paragraph in page.paragraphs for line in paragraph if line}
    lines = [[tok_of(w) for w in by_locus[locus]] for block in sources.f66r.blocks(by="paper") for locus in block.lines if locus in by_locus]
    return [("f66r", lines)]


def unit_tok(units: tuple[str, ...]) -> Tok | None:
    if not units:
        return None
    return Tok(".".join(units), (units,), units, seam_class(units[-1][-1]))


def target_arc(place: int) -> tuple[float, float, float]:
    item = sources.wheel.items(1)[place]
    lo, hi = item.start, item.end
    if hi < lo:
        hi += 360
    return lo % 360, hi % 360, ((lo + hi) / 2) % 360


def distance(arc: tuple[float, float], angle: float) -> float:
    """Degrees from an angle to an arc [lo, hi] (0 inside)."""
    lo, hi = arc
    width = (hi - lo) % 360 if hi - lo < 360 else 360
    off = (angle - lo) % 360
    if off <= width:
        return 0.0
    return min(off - width, 360 - off)


class Placer:
    """Placements of words on the wheel (icount_instruction.Fit) and what a line of them gives the measures."""

    def __init__(self) -> None:
        self.fit = icount.Fit()
        self._arcs: dict = {}
        self._own: dict = {}

    def arcs(self, tok: Tok) -> tuple[tuple[float, float], ...]:
        if tok.readings not in self._arcs:
            self._arcs[tok.readings] = tuple(a for p in self.fit.placed(tok.readings) if (a := p.arc(0)) is not None)
        return self._arcs[tok.readings]

    def share_near(self, tok: Tok, angle: float) -> float:
        arcs = self.arcs(tok)
        if not arcs:
            return math.nan
        return sum(distance(a, angle) <= WINDOW for a in arcs) / len(arcs)

    def own(self, tok: Tok, place: int) -> tuple[bool, tuple[str, ...]] | None:
        """(a placement holds a piece of the target item, the ring 1 items of the first pieces) or None when the word does not place."""
        key = (tok.readings, place)
        if key not in self._own:
            found = self.fit.placed(tok.readings)
            if not found:
                self._own[key] = None
            else:
                hit = any(piece.ring == 1 and piece.place == place for p in found for piece in p.pieces)
                firsts = tuple(sorted({f"r{p.pieces[0].ring} {p.pieces[0].text}" for p in found}))
                self._own[key] = (hit, firsts)
        return self._own[key]


@dataclass
class Pairs:
    """Every pair of neighbouring words of a text as arrays."""

    page: np.ndarray
    seam: np.ndarray
    first: np.ndarray
    second: np.ndarray
    first_word: np.ndarray
    second_word: np.ndarray
    toks: list[tuple[Tok, Tok]]

    @classmethod
    def of(cls, text: Text) -> Pairs:
        rows = []
        for page, lines in text:
            for line in lines:
                for a, b in zip(line, line[1:]):
                    if a is not None and b is not None:
                        rows.append((page, a, b))
        pages = icount.codes([r[0] for r in rows]) if rows else np.zeros(0, dtype=np.int64)
        seams = icount.codes([(r[0], r[1].seam) for r in rows]) if rows else np.zeros(0, dtype=np.int64)
        words = {}
        fw = np.array([words.setdefault(r[1].written, len(words)) for r in rows], dtype=np.int64)
        sw = np.array([words.setdefault(r[2].written, len(words)) for r in rows], dtype=np.int64)
        return cls(
            pages,
            seams,
            np.array([group_of(r[1].canon) for r in rows]),
            np.array([group_of(r[2].canon) for r in rows]),
            fw,
            sw,
            [(r[1], r[2]) for r in rows],
        )


def dealt(strata: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """A permutation of the slots inside every stratum."""
    return icount.within(strata, rng)


def repeat_rows(pairs: Pairs, group: str, rng: np.random.Generator) -> dict:
    flag = pairs.first == group
    n = int(flag.sum())
    out = {"pairs": n}
    if n == 0:
        return out
    same = float((pairs.second[flag] == group).mean())
    ident = float((pairs.second_word[flag] == pairs.first_word[flag]).mean())
    out |= {"same": same, "ident": ident}
    free = np.zeros(len(flag), dtype=np.int64)
    for null, strata in (("free", free), ("page", pairs.page), ("seam", pairs.seam)):
        s, i = [], []
        for _ in range(NULL_DRAWS):
            perm = dealt(strata, rng)
            s.append((pairs.second[perm][flag] == group).mean())
            i.append((pairs.second_word[perm][flag] == pairs.first_word[flag]).mean())
        for key, real, draws in (("same", same, s), ("ident", ident, i)):
            mean, sd = float(np.mean(draws)), float(np.std(draws, ddof=1))
            out[f"{key} {null}"] = (mean, real / mean if mean else math.nan, (real - mean) / sd if sd else math.nan)
    return out


@dataclass
class JumpData:
    """For 2 jump: f of every pair's next word, the strata of the null, and which pairs start in G."""

    f: np.ndarray
    strata: np.ndarray
    flag: np.ndarray


def jump_data(pairs: Pairs, placer: Placer, group: str, without_same: bool = False) -> JumpData:
    _, place, _ = GROUPS[group]
    angle = target_arc(place)[2]
    f = np.array([placer.share_near(b, angle) for _, b in pairs.toks], dtype=float)
    if without_same:
        f[pairs.second == group] = math.nan
    keep = ~np.isnan(f)
    return JumpData(f[keep], icount.groups(list(pairs.seam[keep])) if keep.any() else np.zeros(0, dtype=np.int64), (pairs.first == group)[keep])


def measure_jump(data: JumpData, rng: random.Random) -> dict:
    n = int(data.flag.sum())
    head = {"pairs": n}
    if n == 0:
        return head | {"real": math.nan, "null mean": math.nan, "sd": math.nan, "excess": math.nan, "z": math.nan}
    real = float(data.f[data.flag].mean())
    nrng = np.random.default_rng(rng.randrange(2**32))
    nulls = np.array([data.f[dealt(data.strata, nrng)][data.flag].mean() for _ in range(NULL_DRAWS)])
    mean, sd = float(nulls.mean()), float(nulls.std(ddof=1))
    return head | {"real": real, "null mean": mean, "sd": sd, "excess": real - mean, "z": (real - mean) / sd if sd else math.nan}


def jump_rule(group: str) -> control.Rule:
    prefix, place, _ = GROUPS[group]
    item = sources.wheel.items(1)[place]
    lo, hi, mid = target_arc(place)
    return control.Rule(
        holds="z >= 3",
        checks=(
            control.Check("K1", "plant", "z >= 3"),
            control.Check("K2", "plant neg", "z >= 3", "at most 0.1"),
        ),
        power=control.Power(effect="excess", sd="sd", reference="plant", share=0.5),
        show=SHOW,
        prediction=f"(jump {group}) words beginning {'.'.join(prefix)}: the next word within {WINDOW:.0f} degrees of {item.text} (ring 1 place {place}, {lo:.2f}-{hi:.2f}, middle {mid:.1f})\n{PREDICTION}",
        changes=__doc__.split("Changes   ")[1].split("\n\nRun from")[0],
    )


def trigger_rows(pairs: Pairs, rng: np.random.Generator) -> tuple[list[str], dict[str, dict[str, float]]]:
    """P(G | seam class before) per class, lifts, I(G; class) against labels dealt in the page."""
    seam_of = np.array([a.seam for a, _ in pairs.toks])
    classes = [c for c in SEAM + ("other",) if (seam_of == c).sum() >= MIN_CLASS]
    lines, lifts = [], {}
    total = len(seam_of)
    head = "    group  P(G)    " + "  ".join(f"{('-' + c):>13}" for c in classes) + "   I(G;class) bit  null      z"
    lines.append(head)
    lines.append("           n before " + "  ".join(f"{int((seam_of == c).sum()):>13}" for c in classes))
    for group in list(GROUPS) + ["other"]:
        g = pairs.second == group
        if g.sum() == 0:
            continue
        base = float(g.mean())
        cells, lift = [], {}
        for c in classes:
            m = seam_of == c
            p = float(g[m].mean())
            lift[c] = p / base
            cells.append(f"{100 * p:5.1f}% x{p / base:4.2f}")
        real = mutual(g, seam_of)
        draws = [mutual(g[dealt(pairs.page, rng)], seam_of) for _ in range(200)]
        mean, sd = float(np.mean(draws)), float(np.std(draws, ddof=1))
        lifts[group] = lift
        lines.append(f"    {group:5} {100 * base:5.1f}%  " + "  ".join(cells) + f"   {real:.4f}       {mean:.4f}  {(real - mean) / sd if sd else math.nan:+6.1f}  (n {int(g.sum())} of {total})")
    return lines, lifts


def mutual(g: np.ndarray, c: np.ndarray) -> float:
    return icount.plug_in_mi(g.astype(np.int64), icount.codes(list(c)))


VERBOSE = {r: machine_spaces.Batch(unit="verbose", shape="thread", piece="whole", step="none", geometry="T34", output=f"r{r}") for r in (1, 3)}
CORE1 = machine_spaces.Batch(unit="letter", shape="thread", piece="whole", step="none", geometry="T34", output="r1")


def reach(cells, target: tuple[str, ...]) -> list[int | None]:
    """For every beak state the offset from which the line picks the target item on ring 1, else None."""
    out = []
    for s in range(machine_spaces.NPOS):
        out.append(next((o for o in range(machine_spaces.NPLACE) if cells.written(CORE1, 1, s, o)[0] == target), None))
    return out


def write_plant(layout: list[tuple[str, list[int]]], letters: list[int], target: tuple[str, ...], share: float, jump: bool, seed: int, shim: icount.Shim) -> Text:
    """Wave 2's writer over the hand's layout; in a share of words the target item, the beak moved to it (jump) or not."""
    cells = machine_spaces.real_wheel()
    reachable = reach(cells, target)
    rng, srng = random.Random(streams.salted_seed(seed)), random.Random(streams.salted_seed(seed + 1))
    spec = control.PlantSpec(phi=0.0, errors=SLIPS, foreign=FOREIGN)
    at, out = 0, []
    for page, lengths in layout:
        sigma, origin = rng.randrange(machine_spaces.NPOS), rng.randrange(machine_spaces.NPLACE)
        first = rng.choice((1, 3))
        lines = []
        for length in lengths:
            line = []
            for n in range(length):
                if rng.random() < share:
                    if jump:
                        k = next(k for k in range(machine_spaces.NPOS) if reachable[(sigma + k) % machine_spaces.NPOS] is not None)
                        sigma = (sigma + k) % machine_spaces.NPOS
                    units = target
                else:
                    ring = first if n % 2 == 0 else 4 - first
                    place = (origin + letters[at % len(letters)]) % machine_spaces.NPLACE
                    at += 1
                    units, _ = cells.written(VERBOSE[ring], ring, sigma, (place - sigma) % machine_spaces.NPLACE)
                line.append(unit_tok(scribe((), tuple(units), shim, spec, srng)))
                sigma = (sigma + 1) % machine_spaces.NPOS
            lines.append(line)
        out.append((page, lines))
    return out


def layout_of(text: Text) -> list[tuple[str, list[int]]]:
    return [(page, [len(line) for line in lines]) for page, lines in text]


def group_share(pairs: Pairs, group: str) -> float:
    return float((pairs.second == group).mean()) if len(pairs.second) else 0.0


def target_units(group: str) -> tuple[str, ...]:
    """The target item as wave 2's writer spells it on ring 1 (one of the item's readings)."""
    cells = machine_spaces.real_wheel()
    _, place, _ = GROUPS[group]
    found = {cells.written(CORE1, 1, s, o)[0] for s in range(machine_spaces.NPOS) for o in range(machine_spaces.NPLACE)}
    exact = [c for c in found if c in set(item_readings(place))]
    if len(exact) != 1:
        raise ValueError(f"{group}: the target item #{place} is {exact} among wave 2's ring 1 cells")
    return exact[0]


def item_readings(place: int) -> list[tuple[str, ...]]:
    from box import wheel

    state = wheel.Wheel(discs=icount.DISCS)
    return [r for p in wheel.pieces(state, sides=(wheel.FRONT,)) if p.ring == 1 and p.place == place and p.part == "whole" for r in p.readings]


def show_tok(tok: Tok, placer: Placer, angle: float | None = None) -> str:
    found = placer.fit.placed(tok.readings)
    if not found:
        return f"{tok.written} ({'.'.join(tok.canon)}): does not place"
    best = found
    if angle is not None:
        with_arc = [p for p in found if p.arc(0) is not None]
        best = sorted(with_arc, key=lambda p: distance(p.arc(0), angle)) or found
    p = best[0]
    pieces = " + ".join(f"r{x.ring} {x.text}" + ("" if x.part == "whole" else f" {x.part} '{x.eva}'") + f" #{x.place}" for x in p.pieces)
    arc = p.arc(0)
    where = f"theta {arc[0] % 360:.1f}-{arc[1] % 360:.1f}" + (f", {distance(arc, angle):.0f} deg from target" if angle is not None else "") if arc else "inner disc only"
    return f"{tok.written} = {'.'.join(p.reading)}: {pieces} [{where}] ({len(found)} placements)"


def probe() -> None:
    """The power probe: hand 2, q and sh, one replicate, plants only."""
    started = time.time()
    placer = Placer()
    hand = manuscript_text(sources.pages(hands="2"))
    pairs = Pairs.of(hand)
    shim = icount.Shim([t.canon for _, lines in hand for line in lines for t in line if t])
    letters = latin17.LatinModel.letters_of(latin17.PLANT_TEXT, 40_000, skip=2000)
    for group in ("q", "sh", "so"):
        share = group_share(pairs, group)
        target = target_units(group)
        for jump in (True, False):
            text = write_plant(layout_of(hand), letters, target, share, jump, SEED + 5, shim)
            m = measure_jump(jump_data(Pairs.of(text), placer, group), random.Random(streams.salted_seed(1)))
            print(f"  {group:3} share {share:.3f} target {'.'.join(target)} {'plant    ' if jump else 'plant neg'} " + "  ".join(f"{k} {m[k]:.3f}" if isinstance(m[k], float) else f"{k} {m[k]}" for k in SHOW) + f"  [{time.time() - started:.0f} s]", flush=True)


def main() -> None:
    args = parse_args()
    if args.probe:
        probe()
        return
    measure_all(sources.using())


def run(setting: sources.Sources) -> result.Result:
    """The battery: 2 jump per group and hand (z), the verdict per group; parts 1 and 3 stay in the printout."""
    runs, verdicts, banner = measure_all(setting)
    numbers = []
    for group, control_run in runs.items():
        for h in HANDS:
            numbers.append(result.Number(f"jump z {group} {h}", result.row_value(control_run, f"hand {h}", "z"), "", f"z skoku, další slovo u cíle `{group}`, ruka {h}"))
        numbers.append(result.Number(f"plant z {group}", result.row_value(control_run, "plant", "z"), "", f"z zasazeného skoku `{group}` (medián)"))
    passed = {group: not v.failed for group, v in verdicts.items()}
    words = {result.from_control(verdicts[group].word) for group in GROUPS if passed[group]}
    verdict = result.CHECK_FAILED if not words else words.pop() if len(words) == 1 else result.UNDECIDED
    said = "; ".join(f"`{g}` z " + " / ".join(result.czech(result.row_value(runs[g], f"hand {h}", "z")) for h in HANDS) for g in ("q", "sh"))
    under = ", ".join(f"`{g}`" for g in GROUPS if not passed[g])
    return result.Result(
        name="jump_map",
        title="Střed kola jako mapa skoků",
        question="Je nápis středu f57v pojmenovaný skok, jehož paprsek míří na cíl na kole, a chovají se slova začínající cílem skoku (`sh`, `so`, `dk`, `ot`, `pch`) jako slova s `q`?",
        sentence=f"Další slovo po slově skupiny blíž cíli skoku (okno 45°) než nula stránky a švu: {said} (ruce 1 / 2 / 3); pod rozlišením (zasazený skok neprošel): {under or 'žádná'}.",
        numbers=tuple(numbers),
        null=f"podíl dalších slov u cíle rozdaný mezi dvojice téže stránky a třídy švu ({NULL_DRAWS} losů)",
        check=result.Check(any(passed.values()), "zasazený skok (stroj vlny 2) má mít medián z ≥ 3, bez skoku z ≥ 3 nejvýš v 10 % textů; prošla u " + (", ".join(f"`{g}`" for g in GROUPS if passed[g]) or "žádné skupiny") + ".", tuple(n for n in numbers if n.name.startswith("plant z")), bounds=tuple(found for name, registered in runs.items() for found in result.control_bounds(registered, name, grouped=True))),
        verdict=verdict,
        facts=("I243",),
        reads="všechna čtení slov v abecedě kola (první čtení určuje skupinu), text odstavců po rukou; f66r vedle jeho čtením po blocích papíru",
        banner=banner,
    )


def measure_all(setting: sources.Sources) -> tuple[dict[str, control.Control], dict[str, control.Verdict], str]:
    started = time.time()
    raw = {h: setting.pages(hands=h) for h in HANDS}
    runs = {g: control.Control(f"jump_map {g}", jump_rule(g), measure_jump, SEED + 10 * k, None, __file__, alphabet=setting.alphabet, streams="row") for k, g in enumerate(GROUPS)}
    banner = sources.banner(*raw.values())
    first = True
    for run in runs.values():
        print(("" if first else "\n") + run.header(*([banner] if first else [])))
        first = False
    sys.stdout.flush()
    progress = report.Progress(report.job_name(), total=len(HANDS) * (3 + REPLICATES * len(GROUPS) * 2) + 2, part="jump_map")
    placer = Placer()
    hands = {h: manuscript_text(t) for h, t in raw.items()}
    pairs = {h: Pairs.of(hands[h]) for h in HANDS}

    print("\n" + "=" * 110 + "\nTHE TEXT (descriptive): words per group (canonical start; EVA prefix beside)")
    eva = {"q": "q", "sh": "sh", "so": "so", "dk": "dk", "ot": "ot", "pch": "pch"}
    for h in HANDS:
        toks = [t for _, lines in hands[h] for line in lines for t in line if t]
        c = Counter(group_of(t.canon) for t in toks)
        e = {g: sum(t.written.startswith(p) for t in toks) for g, p in eva.items()}
        print(f"  hand {h}: {len(toks)} words, pairs {len(pairs[h].toks)}; " + "  ".join(f"{g} {c[g]} (EVA {e[g]})" for g in GROUPS) + f"  other {c['other']}")
        print(f"          EVA soe {sum(t.written.startswith('soe') for t in toks)}, dkal {sum(t.written.startswith('dkal') for t in toks)}")
    print("  targets on ring 1: " + "; ".join(f"{g} -> {sources.wheel.items(1)[p].text} #{p} {target_arc(p)[0]:.2f}-{target_arc(p)[1]:.2f}" for g, (_, p, _) in GROUPS.items()))

    print("\n" + "=" * 110 + "\n1 REPEATS (descriptive): same = next word in G, ident = next word written the same; null mean / ratio / z")
    for h in HANDS:
        print(f"  hand {h}")
        for group in list(GROUPS) + ["other"]:
            r = repeat_rows(pairs[h], group, streams.np_rng(SEED, "repeats", h, group))
            if r["pairs"] == 0:
                print(f"    {group:5} pairs 0")
                continue
            cells = []
            for key in ("same", "ident"):
                cells.append(f"{key} {100 * r[key]:5.2f}% | " + " | ".join(f"{null} {100 * r[f'{key} {null}'][0]:5.2f}% x{r[f'{key} {null}'][1]:4.2f} z{r[f'{key} {null}'][2]:+6.1f}" for null in ("free", "page", "seam")))
            print(f"    {group:5} pairs {r['pairs']:5}  " + "\n                       ".join(cells))
        progress.advance(1, f"repeats hand {h}")

    print("\n" + "=" * 110 + "\n3 TRIGGER (descriptive): P(G | seam class of the word before) and the lift over P(G)")
    for h in HANDS:
        print(f"  hand {h}")
        lines, lifts = trigger_rows(pairs[h], streams.np_rng(SEED, "trigger", h))
        for line in lines:
            print(line)
        classes = list(lifts["q"])
        for group in lifts:
            if group == "q":
                continue
            r = float(np.corrcoef([lifts["q"][c] for c in classes], [lifts[group][c] for c in classes])[0, 1])
            print(f"    lifts of {group} against q over {len(classes)} classes: r {r:+.2f}")
        progress.advance(1, f"trigger hand {h}")

    print("\n" + "=" * 110 + "\n2 OWN PIECES (descriptive): words of G that place; share with a piece of the target item; first pieces")
    for h in HANDS:
        print(f"  hand {h}")
        toks = [t for _, lines in hands[h] for line in lines for t in line if t]
        for group, (_, place, _) in GROUPS.items():
            mine = [t for t in toks if group_of(t.canon) == group]
            found = [o for t in mine if (o := placer.own(t, place)) is not None]
            if not mine:
                print(f"    {group:5} no words")
                continue
            firsts = Counter(x for _, f in found for x in f)
            hit = sum(o[0] for o in found)
            print(f"    {group:5} words {len(mine)}, placed {len(found)} ({100 * len(found) / len(mine):.0f} %), with a piece of {sources.wheel.items(1)[place].text} {hit} ({100 * hit / max(1, len(found)):.0f} % of placed); first pieces: " + ", ".join(f"{k} {v}" for k, v in firsts.most_common(6)))
        progress.advance(1, f"own hand {h}")

    print("\n" + "=" * 110 + "\n2 JUMP: the manuscript", flush=True)
    for h in HANDS:
        for group in GROUPS:
            runs[group].manuscript(f"hand {h}", jump_data(pairs[h], placer, group))
            runs[group].manuscript(f"hand {h} without next in G", jump_data(pairs[h], placer, group, without_same=True), verdict=False)
        print(f"  hand {h} placed [{time.time() - started:.0f} s]", flush=True)
    f66r = Pairs.of(f66r_text())
    for group in GROUPS:
        runs[group].manuscript("f66r (hand 5, paper blocks)", jump_data(f66r, placer, group), verdict=False)
    progress.advance(1, "f66r")

    letters = latin17.LatinModel.letters_of(latin17.PLANT_TEXT, 40_000, skip=2000)
    targets = {g: target_units(g) for g in GROUPS}
    print("  plant targets (wave 2's ring 1 cells): " + "; ".join(f"{g} {'.'.join(t)}" for g, t in targets.items()))
    for h in HANDS:
        shim = icount.Shim([t.canon for _, lines in hands[h] for line in lines for t in line if t])
        for k in range(REPLICATES):
            prng = random.Random(streams.salted_seed(SEED * 10 + 100 * int(h) + k))
            start = prng.randrange(len(letters))
            rotated = letters[start:] + letters[:start]
            for group in GROUPS:
                share = group_share(pairs[h], group)
                seed = prng.randrange(2**31)
                for name, jump in (("plant", True), ("plant neg", False)):
                    text = write_plant(layout_of(hands[h]), rotated, targets[group], share, jump, seed, shim)
                    runs[group].candidate(name, f"hand {h} #{k} (share {share:.3f})", jump_data(Pairs.of(text), placer, group))
                    progress.advance(1, f"{name} {group} hand {h} #{k}")
        print(f"  plants hand {h} [{time.time() - started:.0f} s]", file=sys.stderr, flush=True)

    verdicts = {}
    for group, run in runs.items():
        verdicts[group] = run.verdict()
        print(run.report(verdicts[group]))

    print("\n" + "=" * 110 + "\nEXAMPLES in the wheel's letters (a bench with its letter; pieces with ring, item #place, theta of disc 0)")
    for h in ("2", "3"):
        for group in ("q", "sh"):
            _, place, _ = GROUPS[group]
            angle = target_arc(place)[2]
            shown = 0
            for a, b in pairs[h].toks[::7]:
                if group_of(a.canon) != group or shown >= 4 or not placer.fit.placed(a.readings) or not placer.arcs(b):
                    continue
                print(f"  hand {h} {group}: {show_tok(a, placer, angle)}")
                print(f"         next: {show_tok(b, placer, angle)}")
                shown += 1
    print(f"  f66r line 5 ({F66R_LINE5}, his reading), every word nearest to qokar's middle:")
    page = list(sources.page("f66r"))[0]
    for paragraph in page.paragraphs:
        for line in paragraph:
            if line and line[0].locus == F66R_LINE5:
                for w in line:
                    t = tok_of(w)
                    print("    " + (show_tok(t, placer, target_arc(39)[2]) if t else f"{w.written}: out"))

    print("\n" + "=" * 110 + "\nDECISION (the rules of the headers; 2 jump only)")
    for group, v in verdicts.items():
        words = "  ".join(f"{u.unit}: {u.word}" for u in v.units)
        print(f"  {group}: {'under resolution (checks failed: ' + ', '.join(v.failed) + ')' if v.failed else v.word}  {words}")
    print(f"  [{time.time() - started:.0f} s]")
    progress.finish()
    return runs, verdicts, banner


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--probe", action="store_true", help="the power probe: hand 2's plants for q, sh, so; no manuscript number, no registration")
    return parser.parse_args()


if __name__ == "__main__":
    main()
