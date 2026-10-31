"""
One setting of the page, or two knobs: does a page that shifts its number of e also shift its number of i?

Asked after I219 (the number of e is set by the page everywhere in the word) and I220 (the number of i in the a family
goes by the page in hands 2 and 3); RemoteFox wants it first. One hidden state of the page behind both predicts that
the page's shift in e and its shift in i go together across the pages (positive r by the prediction; a negative r is
one state as well, with the knobs turned opposite ways, so the rule is two-sided). Two knobs predict r ~ 0.

Words    box.sources.pages(hands=h) for hands 1, 2, 3, as e_state_mark / i_state_mark: his reading where he read the
         page (f49v in hand 1), ZL elsewhere; paragraph text; the main written form of every word; words with ? out.
Values   i: i_state_mark.tokens_of (number of i in ain / aiin / aiiin | the word with the run of i blanked). e:
         e_state_mark (number of e | skeleton, I219's A) over the words OUTSIDE the a family, so that no word gives
         both values (a page preferring the whole word chaiin over chain and aiin would move both at once); the same
         with every word printed beside.
Shift    every token's value minus the mean of its key in the hand, over the tokens I219 / I220 measure (keys with
         >= 2 values and >= 2 pages in the hand); the page's shift = the mean over its tokens. Pages with >= MIN_E
         e tokens and >= MIN_I i tokens.
Measure  Pearson r over the pages between the e shift and the i shift, both centred inside every hand, so the pooled
         unit "hands 2+3" never correlates the levels of the hands.
Null     the i shifts permuted among the pages of every hand (the e shifts stay), NULL_DRAWS draws; excess = r - null
         mean, z = excess / null sd.
Control  box.control, free flow, on the manuscript itself: in each hand the e values and the i values dealt inside every
         key (nothing of the page left), then planted, then 4 % scribal slips (bench_shape_page.slips) on both.
         "one state s": every page draws one rank q in [0, 1) and prefers the e value and the i value at that rank
         among the hand's distinct values; the minority page plant of I219 / I220 (bench_shape_page.page_plant,
         minority: share s of the tokens whose key has the value and where it is not the key's dominant one) with
         these coupled preferences. "two states s": the same with one rank for e and another for i. "0 dealt".
         Shares 0.2 and 0.4 (the page plants of I219 / I220). REPLICATES texts per unit.
What is merged   nothing beyond e_state_mark and i_state_mark (e capped at 4, s / r / d inside sh one letter).
Changes   30 Oct 2026 (battery, phase 3a): the text from the battery's setting (transcription; the written EVA form,
          so the alphabet profile does not reach it), every row and every plant from its own stream (box.control
          streams="row"; before, one stream through the rows in their order).

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/stranka/e_i_one_knob.py > e_i_one_knob_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/stranka/e_i_one_knob.py --calibrate   (plants on dealt hands only)
"""

from __future__ import annotations

import sys
import math
import time
import random
import argparse
import numpy as np
from box.control import streams
from box.language.i_tokens import FAMILY
from box.language.i_tokens import tokens_of
from box.language import e_words
from box.language import e_state
from box.control import page_value

from box import result
from box import control
from box import sources
from collections import Counter
from dataclasses import replace

COST = "light"
ALPHABET_AWARE = False
SEED = 2640
HANDS = ("1", "2", "3")
UNITS = {"hands 2+3": ("2", "3"), "hand 2": ("2",), "hand 3": ("3",), "hand 1": ("1",)}
MIN_E = 10
MIN_I = 5
NULL_DRAWS = 2000
REPLICATES = 4
SHARES = (0.2, 0.4)
SHOW = ("pages", "r", "null mean", "sd", "excess", "z")
PREDICTION = """\
Controller (26 Oct): one state of the page predicts a positive correlation, two knobs ~0.
Mine (the agent's, before the run; none of these correlations seen): two knobs, |z| under 3 in hands 2+3; e is the
  pen's material at the high sign and in the frame, i is the length of a stroke run inside one unit of the wheel, and I
  see no reason for one setting to move both. Weakly held.
Calibration before the run (plants on the dealt hands, no manuscript number): CALIBRATION
Rules (fixed before the run): holds |z| >= 3; K1 "one state 0.4" median |z| >= 3; K2 "0 dealt" and "two states 0.4"
  |z| >= 3 in at most 0.1 of their texts; power 0.5 x the median excess of "one state 0.4" at 0.8. "one state 0.2" is
  printed, not a check. A failed check: under resolution, no word.
Decision (fixed before the run): "one setting" when hands 2+3 holds (the sign of r says whether the knobs turn the same
  way); "two knobs" when hands 2+3 is "no"; otherwise undecided. Hands 2 and 3 alone and hand 1 are reported, they do
  not decide."""


def family_free_words(text) -> list[e_words.Word]:
    out = []
    for page in text:
        for p, paragraph in enumerate(page.paragraphs):
            for k, line in enumerate(paragraph):
                for n, w in enumerate(line):
                    if "?" in w.written or FAMILY.search(w.written):
                        continue
                    out.append(e_words.Word(page.name, k == 0, (page.name, p, k), n, 0 < n < len(line) - 1, e_words.parse(w.written)))
    return out


def page_shifts(tokens: list[e_state.Token], minimum: int) -> dict[str, float]:
    """The mean shift of every page from its tokens' key means, over the keys I219 / I220 keep."""
    by_key: dict[object, list[e_state.Token]] = {}
    for t in tokens:
        by_key.setdefault(t.key, []).append(t)
    shifts: dict[str, list[float]] = {}
    for ts in by_key.values():
        if len({t.value for t in ts}) < 2 or len({t.page for t in ts}) < 2:
            continue
        mean = sum(t.value for t in ts) / len(ts)
        for t in ts:
            shifts.setdefault(t.page, []).append(t.value - mean)
    return {page: sum(xs) / len(xs) for page, xs in shifts.items() if len(xs) >= minimum}


def paired(hands: list[tuple[list, list]]) -> list[tuple[np.ndarray, np.ndarray]]:
    out = []
    for e_tokens, i_tokens in hands:
        e, i = page_shifts(e_tokens, MIN_E), page_shifts(i_tokens, MIN_I)
        pages = sorted(set(e) & set(i))
        x = np.array([e[p] for p in pages])
        y = np.array([i[p] for p in pages])
        out.append((x - x.mean(), y - y.mean()))
    return out


def correlation(blocks: list[tuple[np.ndarray, np.ndarray]]) -> float:
    x = np.concatenate([b[0] for b in blocks])
    y = np.concatenate([b[1] for b in blocks])
    if len(x) < 3 or x.std() == 0 or y.std() == 0:
        return math.nan
    return float(np.corrcoef(x, y)[0, 1])


def measure(hands: list[tuple[list, list]], rng: random.Random) -> dict:
    """Pearson r of the pages' e and i shifts against the i shifts permuted among the pages of every hand."""
    blocks = paired(hands)
    real = correlation(blocks)
    nrng = np.random.default_rng(rng.randrange(2**32))
    nulls = [correlation([(x, nrng.permutation(y)) for x, y in blocks]) for _ in range(NULL_DRAWS)]
    mean, sd = float(np.nanmean(nulls)), float(np.nanstd(nulls, ddof=1))
    return {"pages": sum(len(x) for x, _ in blocks), "r": real, "null mean": mean, "sd": sd, "excess": real - mean, "z": (real - mean) / sd if sd else math.nan}


def ranked_plant(tokens: list[e_state.Token], share: float, rank: dict[str, float], rng: random.Random) -> list[e_state.Token]:
    """bench_shape_page.page_plant(minority=True) with the page's preferred value at its rank among the hand's distinct values."""
    pool = sorted({t.value for t in tokens})
    allowed = page_value.options(tokens)
    dominant = {key: Counter(tokens[i].value for i in idx).most_common(1)[0][0] for key, idx in page_value.groups_of(tokens).items()}
    out = []
    for t in tokens:
        want = pool[min(int(rank[t.page] * len(pool)), len(pool) - 1)]
        take = want in allowed[t.key] and want != dominant[t.key]
        out.append(replace(t, value=want) if take and rng.random() < share else t)
    return out


def planted(hand: tuple[list, list], candidate: str, rng: random.Random) -> tuple[list, list]:
    e_tokens, i_tokens = page_value.deal(hand[0], rng), page_value.deal(hand[1], rng)
    if candidate != "0 dealt":
        kind, share = candidate.rsplit(" ", 1)
        pages = sorted({t.page for t in e_tokens} | {t.page for t in i_tokens})
        rank_e = {p: rng.random() for p in pages}
        rank_i = rank_e if kind == "one state" else {p: rng.random() for p in pages}
        e_tokens = ranked_plant(e_tokens, float(share), rank_e, rng)
        i_tokens = ranked_plant(i_tokens, float(share), rank_i, rng)
    return page_value.slips(e_tokens, rng), page_value.slips(i_tokens, rng)


CANDIDATES = ("0 dealt", *(f"one state {s}" for s in SHARES), *(f"two states {s}" for s in SHARES))


def rule(calibration: str) -> control.Rule:
    return control.Rule(
        changes=__doc__.split("Changes   ")[1].split("\n\nRun from")[0],
        holds="|z| >= 3",
        checks=(
            control.Check("K1", "one state 0.4", "|z| >= 3"),
            control.Check("K2", ("0 dealt", "two states 0.4"), "|z| >= 3", "at most 0.1"),
        ),
        power=control.Power(effect="excess", sd="sd", reference="one state 0.4", share=0.5),
        show=SHOW,
        prediction=PREDICTION.replace("CALIBRATION", calibration),
    )


CALIBRATION = """median z of 4 texts, hands 2+3 / hand 2 / hand 3 /
  hand 1: one state 0.2 4.3 / 3.2 / 2.9 / 4.2, one state 0.4 6.5 / 4.8 / 4.0 / 6.8, two states 0.4 -0.6 / 0.5 / -0.1 /
  0.8, 0 dealt 0.0 / 0.3 / -0.5 / 0.8 (e_i_one_knob.py --calibrate, seed 2740)."""


def load(setting: sources.Sources) -> tuple[dict, dict, dict]:
    texts = {h: setting.pages(hands=h) for h in HANDS}
    hands = {h: (e_words.tokens_all(family_free_words(t)), tokens_of(t)) for h, t in texts.items()}
    every = {h: (e_words.tokens_all(e_words.words_of(t)), hands[h][1]) for h, t in texts.items()}
    return texts, hands, every


def calibrate(hands: dict) -> None:
    rng = random.Random(streams.salted_seed(SEED + 100))
    print("CALIBRATION: plants on the dealt hands (no manuscript number); median z [min max] over 4 texts")
    for unit, members in UNITS.items():
        cells = []
        for candidate in CANDIDATES:
            zs = [measure([planted(hands[h], candidate, rng) for h in members], rng)["z"] for _ in range(REPLICATES)]
            cells.append(f"{candidate} {np.median(zs):.1f} [{min(zs):.1f} {max(zs):.1f}]")
        print(f"  {unit:10} " + "  ".join(cells))


def main() -> None:
    args = parse_args()
    if args.calibrate:
        calibrate(load(sources.using())[1])
        return

    measure_all(sources.using())


def run(setting: sources.Sources) -> result.Result:
    """The battery: r and z per unit; the verdict is the registered decision on hands 2+3."""
    control_run, verdict, banner = measure_all(setting)
    numbers = []
    for unit in UNITS:
        numbers += [
            result.Number(f"r {unit}", result.row_value(control_run, unit, "r"), "", f"r posunů `e` a `i` po stránkách, {unit.replace('hands', 'ruce').replace('hand', 'ruka')}"),
            result.Number(f"z {unit}", result.row_value(control_run, unit, "z"), "", f"z, {unit.replace('hands', 'ruce').replace('hand', 'ruka')}"),
            result.Number(f"pages {unit}", result.row_value(control_run, unit, "pages"), "stránek", f"stránek s oběma posuny, {unit.replace('hands', 'ruce').replace('hand', 'ruka')}"),
        ]
    words = {u.unit: u.word for u in verdict.units}
    word = "control failed" if verdict.failed else words["hands 2+3"]
    one_z, dealt_z = result.row_value(control_run, "one state 0.4", "z"), result.row_value(control_run, "0 dealt", "z")
    passed = result.control_passed(verdict)
    rs = " / ".join(result.czech(result.row_value(control_run, u, "r")) for u in UNITS)
    return result.Result(
        name="e_i_one_knob",
        title="Jedno nastavení stránky, nebo dva knoflíky (`e` a `i`)?",
        question="Posouvá stránka (konfigurace kola), která mění počet `e`, zároveň počet `i`?",
        sentence=f"Pearsonovo r posunu počtu `e` a posunu počtu `i` po stránkách: ruce 2+3 / ruka 2 / ruka 3 / ruka 1 {rs} (ruce 2+3 z {result.czech(result.row_value(control_run, 'hands 2+3', 'z'))}); rozhoduje ruce 2+3.",
        numbers=tuple(numbers),
        null=f"posuny `i` zamíchané mezi stránkami ruky ({NULL_DRAWS} losů)",
        check=result.Check(passed, f"zasazený jeden stav 0,4 má vyjít |z| ≥ 3 (medián z {result.czech(one_z)}), rozdané hodnoty a dva stavy 0,4 nanejvýš v desetině textů (medián z rozdaných {result.czech(dealt_z)})" + (", prošla." if passed else ", neprošla."), (result.Number("one state z", one_z, "", "z zasazeného jednoho stavu 0,4"), result.Number("dealt z", dealt_z, "", "z rozdaných hodnot")), bounds=result.control_bounds(control_run)),
        verdict=result.from_control(word),
        facts=("I222",),
        reads="zapsané EVA hlavní podoby slova (počet `e` mimo rodinu `a`, počet `i` v rodině `a`; profil abecedy se neuplatní), text odstavců po rukou, slova s ? vynechaná",
        banner=banner,
    )


def measure_all(setting: sources.Sources) -> tuple[control.Control, control.Verdict, str]:
    started = time.time()
    texts, hands, every = load(setting)
    run = control.Control("e_i_one_knob", rule(CALIBRATION), measure, SEED, None, __file__, alphabet=setting.alphabet, streams="row")
    banner = sources.banner(*texts.values())
    print(run.header(banner))
    print("\n" + "=" * 110 + "\nTHE TOKENS (descriptive, no null)")
    for h in HANDS:
        blocks = paired([hands[h]])
        print(f"  hand {h}: e tokens (words outside the a family) {len(hands[h][0])}, i tokens {len(hands[h][1])}, pages with both shifts {len(blocks[0][0])}")

    for unit, members in UNITS.items():
        run.manuscript(unit, [hands[h] for h in members])
    for unit, members in UNITS.items():
        run.manuscript(f"{unit} e every word", [every[h] for h in members], verdict=False)
    for unit, members in UNITS.items():
        for k in range(REPLICATES):
            for candidate in CANDIDATES:
                plant_rng = run.stream("plant", candidate, unit, k)
                run.candidate(candidate, f"{unit} #{k}", [planted(hands[h], candidate, plant_rng) for h in members])
        print(f"  controls {unit} [{time.time() - started:.0f} s]", file=sys.stderr, flush=True)

    verdict = run.verdict()
    print(run.report(verdict))
    print("\n" + "=" * 110 + "\nDECISION (the rule of the header)")
    for line in decide(verdict, run):
        print("  " + line)
    return run, verdict, banner


def decide(verdict, run: control.Control) -> list[str]:
    words = {u.unit: u.word for u in verdict.units}
    r = {row.name: row.values["r"] for row in run.rows if row.kind == "manuscript"}
    out = [f"{'under resolution (checks failed: ' + ', '.join(verdict.failed) + ')' if verdict.failed else verdict.word}  " + "  ".join(f"{u}: {w} (r {r[u]:+.3f})" for u, w in words.items())]
    if verdict.failed:
        out.append("-> under resolution")
    elif words["hands 2+3"] == "holds":
        out.append(f"-> 'one setting' fits, the knobs turn {'the same way' if r['hands 2+3'] > 0 else 'opposite ways'}")
    elif words["hands 2+3"] == "no":
        out.append("-> 'two knobs' fits")
    else:
        out.append("-> undecided")
    return out


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--calibrate", action="store_true", help="the plants on the dealt hands only, no manuscript number, no registration")
    return parser.parse_args()


if __name__ == "__main__":
    main()
