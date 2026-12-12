"""
Where does the page colour live when the word is cut by its frame (lamac_ramstav), and is the colour of the core an
echo of the front frame (the page picks the frame, the core follows it) or does the page change the core itself?

page_colour_slots found the colour in both parts of the units2 split (first two units, last two, the rest): the
hands' core colour 0.076 to 0.131 against 0.019 left by a page setting planted in the frame only, but that plant's
core did not depend on its start, while the manuscript's core does. The review of voynich-24: units2 puts the k of
okeedy into the frame and half of the empty cores come from the split; cut the word as lamac_ramstav does.
RemoteFox, 6 Oct 2026: "an outer wheel set by pages".

Splits   ramstav (the main one): lamac_ramstav.core_span (imported unchanged; --core he, --no-high erun): the core
         from the first to the last high unit (k t p f) with the runs of e next to it, without a high unit the first
         run of e; the front frame what stands before it, the back frame what stands after; no high unit and no e:
         the whole word is the front frame. In the units of the text a bench with s, r or d is three units, so the
         bench is not a core bearer of its own (lamac_ramstav --sh-core no); its e join an e run.
         units2 (the side one): cipher_units_slots.slots(word, "units2"), as step 4 and page_colour_slots.
Measure  word_order_operations.page_colour (imported unchanged) on the text with every word replaced by one of its
         parts; the null of the place of page_colour_slots (the same number of units at random places of the word):
         frame exc = frame - rnd frame, core exc = core - rnd core.
Page null   (K4') the hand's words dealt across the hand, NULL_DRAWS draws; the null passes when its mean lies
         within 3 standard deviations of the draws around 0, per hand and part; the result is printed as the excess
         over the null mean and its z.
Location controls (ramstav)  Latin from every latin_* text of data/period, base cipher of word_order_operations on the
         lines and pages of hand 2; a page setting in PLANT_SHARE of the words with a core: one plain letter a page
         (by frequency), "frame plant" its unit (a letter whose unit is neither high nor e) in front of the word,
         "core plant" its unit (a letter whose unit is high or e) after the first unit of the core; plain base none.
Echo     in every hand the cores dealt anew among the words of the same front frame (ramstav) / the same start
         (units2) across the whole hand; pages, lines and front frames stay. Variant "core": only the core moves;
         "core+back": core and back frame move together. Only words with a core take part. P(core | front) stays,
         every tie of the core to the page that does not go through the front frame goes. So the colour of the core
         STAYS when it is an echo of a coloured front frame and FALLS to the echo's level when the page sets the core
         itself. Retained share = core colour after (mean of ECHO_DRAWS draws) / before.
Echo controls (per split)  the core made dependent on the front frame: in DEPENDENCE of the words with a core one
         core unit (ramstav: the first high unit of the core; units2: the first core unit) replaced by a unit fixed
         per front frame (a random table per text; ramstav a high unit), so that MI front-core is near the hands'.
         "frame + dependent core": the page unit in front, then the dependence -> must keep the core colour;
         "core plant": the dependence first, then the page unit in the core -> must lose it.
What is merged   nothing.
Reading  box.sources under the battery's transcription and alphabet (his readings where he made them, ZL elsewhere,
         by default), box.language.word_order.manuscript_hands (MDL reading per type, first 10 000 tokens a hand).
         Draws: one random stream per unit (a hand and split, a Latin text; box.control.streams).

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/stranka/page_colour_core_echo.py [--transcription zl] [--alphabet rs_hook] > page_colour_core_echo_run.txt
In the battery: run(sources) (scripts/analysis/run_all.py).
"""

from __future__ import annotations

import sys
import math
import time
import random
import argparse
import numpy as np
import cipher_units as cu
import core_vocabulary as cv
import cipher_units_slots as cus
from box import result
from box import sources
from pathlib import Path
from collections import Counter
from box.control import streams
from box.language import word_order
from box.language import reading_units
from analysis.stranka import page_colour_slots as pcs

COST = "heavy"
SEED = 2611
SIZE = word_order.SIZE
DEPENDENCE = {"ramstav": 1.0, "units2": 1.0}
PLANT_SHARE = pcs.PLANT_SHARE
ECHO_DRAWS = 4
NULL_DRAWS = 20
MI_DRAWS = 20
RANDOM_SPLITS = pcs.RANDOM_SPLITS
HIGH = frozenset("ktpf")
SPLITS = ("ramstav", "units2")
VARIANTS = ("core", "core+back")
PARTS = ("whole", "front", "core", "back", "frame", "frame exc", "core exc")
ECHO_PARTS = ("core", "core exc", "front")
PERIOD = Path("period")
PREDICTION = """\
Prediction (written before the run; page_colour_slots' numbers and the review's predictions known, nothing of the
ramstav split or of the deal):
  location, ramstav   (the review) against units2 the core excess rises and the front frame's colour falls, the back
                      frame (dy, ey, aiin) stays coloured; mine: core exc > 0 in all hands, frame exc <= 0 in hands
                      2 and 3; the frame plant frame exc > 0 > core exc, the core plant the opposite, the base none.
  K4' page null       passes in every hand and part (the old fixed band failed on one draw).
  echo, ramstav       (the review) the core colour falls partly, not to 0; mine: retained 0.3 to 0.7 in variant core,
                      core+back a little lower. units2 the same direction.
  echo controls       frame + dependent core retained >= 0.7; core plant <= 0.3; both variants, both splits.
Checks (pass rules, fixed before the run):
  K1r frame plant (ramstav): median frame exc > 0 > median core exc.  K2r core plant: median core exc > 0 > median
      frame exc.  K3r base: median whole, frame and core colour <= 0.03.
  K4' page null: the null mean within 3 standard deviations of the draws around 0, every hand and part (ramstav,
      units2). (page_colour_slots' K4, the fixed band +-0.01, stays as it was: failed at 0.014.)
  K5 frame + dependent core: median retained >= 0.67, both variants (per split).
  K6 core plant: median retained <= 0.33, both variants (per split).
  K8 dependence: the controls' median MI front-core within 0.5 to 2 times the hands' mean (per split).
Verdict rules (fixed before the run, only on passed checks of the split):
  location (ramstav): frame when frame exc > 0 > core exc in all three hands, core when the opposite, else both.
  echo (variant core): per hand retained >= 0.67 echo of the front frame; <= 0.33 the page sets the core; between:
      mixed, the retained share is the echo's part."""
TOOL_CHANGES = """\
Changes of the tool after a test run:
  1. DEPENDENCE picked on a calibration run (--calibrate: MI front-core of the hands and of the controls on every 5th
     Latin text, no colour measured) among 0 / 0.25 / 0.5 / 0.75 / 1, per split the one nearest the hands' mean
     (ramstav 0.185, units2 0.237): the MI of frame + dependent core / core plant at 1.0 is 0.171 / 0.189 (ramstav)
     and 0.146 / 0.121 (units2; 0.08 to 0.12 below 1.0). The MI rises little: one unit of a core is replaced."""


def run(setting: sources.Sources) -> result.Result:
    """The battery: the whole run; location of the colour (ramstav) and the echo's retained share per hand, the checks."""
    found = analyse(setting)
    checks = {key: value for key, value in found["checks"].items() if "units2" not in key}
    passed = all(checks.values())
    retained = found["retained"]
    numbers = []
    for h in cu.HANDS:
        numbers += [
            result.Number(f"frame exc {h}", found["frame"][h], "", f"přebytek barvy rámu nad nulou stránky, ruka {h}"),
            result.Number(f"core exc {h}", found["core"][h], "", f"přebytek barvy jádra nad nulou stránky, ruka {h}"),
            result.Number(f"retained {h}", retained[h], "", f"barva jádra, která zůstane po přeházení jader se stejným předním rámem, ruka {h}"),
        ]
    if all(retained[h] <= 0.33 for h in cu.HANDS):
        verdict, said = result.HOLDS, "stránka mění jádro mimo cestu přes rám"
    elif all(retained[h] >= 0.67 for h in cu.HANDS):
        verdict, said = result.NO, "barva jádra je ozvěna předního rámu"
    else:
        verdict, said = result.PARTLY, "barva jádra je zčásti ozvěna předního rámu"
    said_hands = lambda values: " / ".join(result.czech(values[h]) for h in cu.HANDS)  # noqa: E731
    return result.Result(
        name="page_colour_core_echo",
        title="Barva jádra: ozvěna rámu, nebo stránka",
        question="Mění stránka jádro slova i mimo cestu přes přední rám (barva jádra není jen ozvěna rámu)?",
        sentence=f"Dělení ramstav: přebytek barvy rámu ruce 1 / 2 / 3 {said_hands(found['frame'])}, jádra {said_hands(found['core'])}; po přeházení jader mezi slovy se stejným předním rámem zůstane z barvy jádra {said_hands(retained)}: {said}.",
        numbers=tuple(numbers),
        null="slova přeházená přes ruku (20 losů) pro barvu; jádra přeházená mezi slovy se stejným předním rámem (4 losy) pro ozvěnu",
        check=result.Check(passed, "zasazené nastavení v rámu / v jádru latiny se musí ukázat ve své části, rám se závislým jádrem barvu jádra podržet, nastavení jádra ji ztratit: " + ", ".join(f"{k} {'prošla' if v else 'neprošla'}" for k, v in checks.items()) + ".", bounds=tuple(found_bound for found_bound in found["bounds"] if "units2" not in found_bound.name)),
        verdict=verdict if passed else result.CHECK_FAILED,
        facts=("I201",),
        reads="jedno čtení typu slova (MDL), prvních 10 000 tokenů ruky",
        banner=found["banner"],
    )


def main() -> None:
    args = parse_args()
    analyse(sources.using(args.transcription, args.alphabet), args.stride, args.calibrate)


def analyse(setting: sources.Sources, stride: int = 1, calibrating: bool = False) -> dict:
    """The whole run as the printout shows it; returns the location (ramstav), the echo (ramstav, core) and the checks."""
    started = time.time()
    print(__doc__.split("\n\n")[0].strip())
    print(f"\nreading: box.sources, {setting.describe()}, paragraph text, MDL reading per type; hands 1, 2, 3, first", SIZE, "tokens each\n")
    print(PREDICTION)
    print(TOOL_CHANGES)

    hands = word_order.manuscript_hands(setting)
    banner = sources.banner(setting.pages(hands="123", layers=cu.STACK))
    print(banner)
    pooled = cv.Lines("hands 1-3", [line for h in hands.values() for line in h.lines], [p for h in hands.values() for p in h.pages])
    seam = cv.SeamTable.of(pooled)
    units = [u for u, _ in Counter(u for w in pooled.tokens() for u in w).most_common(30)]
    book = word_order.BookWords.of(pooled, streams.rng(SEED, "book"))
    shape = hands["hand 2"]
    hand_mi = {s: {name: front_core_mi(text, s, streams.rng(SEED, "mi", s, name)) for name, text in hands.items()} for s in SPLITS}
    for s in SPLITS:
        print(f"MI front-core ({s}, excess normed by the smaller entropy, words with a core): " + "  ".join(f"{n} {v:.3f}" for n, v in hand_mi[s].items()))
    paths = sorted(PERIOD.glob("latin_*.txt"))[::stride]
    if calibrating:
        calibrate(paths[::5], seam, units, book, shape, hand_mi, streams.rng(SEED, "calibrate"))
        return {}

    print("\n" + "=" * 110 + "\nMANUSCRIPT: the ramstav split")
    print_split_shape(hands)
    location, k4, null_means = {}, True, []
    for s in SPLITS:
        print(f"\n  page colour of the parts, split {s}; the null: the words dealt across the hand ({NULL_DRAWS} draws)")
        print(f"  {'text':10}" + "".join(f"{p:>10}" for p in PARTS))
        for name, text in hands.items():
            rng = streams.rng(SEED, "location", s, name)
            real = parts(text, s, rng)
            draws = [parts(word_order.shuffled_across(text, rng), s, rng) for _ in range(NULL_DRAWS)]
            mean = {p: float(np.mean([d[p] for d in draws])) for p in PARTS}
            sd = {p: float(np.std([d[p] for d in draws], ddof=1)) for p in PARTS}
            ok = all(abs(mean[p]) <= 3 * sd[p] for p in PARTS if math.isfinite(mean[p]))
            k4 &= ok
            null_means += [abs(mean[p]) / sd[p] if sd[p] else 0.0 if mean[p] == 0 else math.inf for p in PARTS if math.isfinite(mean[p])]
            location[(s, name)] = {p: real[p] - mean[p] for p in PARTS}
            print(f"  {name:10}" + "".join(f"{real[p]:>10.3f}" for p in PARTS) + "   real")
            print(f"  {'':10}" + "".join(f"{mean[p]:>+10.4f}" for p in PARTS) + f"   null mean  (K4' {'pass' if ok else 'FAIL'})")
            print(f"  {'':10}" + "".join(f"{sd[p]:>10.4f}" for p in PARTS) + "   null sd")
            print(f"  {'':10}" + "".join(f"{(real[p] - mean[p]) / (sd[p] or 1e-9):>+10.1f}" for p in PARTS) + "   z of the excess over the null")
    print(f"  [{time.time() - started:.0f} s]")

    print("\n" + "=" * 110 + "\nEXAMPLES (ramstav): front frames, cores and back frames whose share in a line the page explains best (R2 page - null)")
    for name, text in hands.items():
        print_examples(name, text, streams.rng(SEED, "examples", name))

    print("\n" + "=" * 110 + "\nECHO OF THE FRONT FRAME in the manuscript (cores dealt among the words of the same front frame / start)")
    echoes = {}
    for s in SPLITS:
        print(f"\n  split {s}")
        for name, text in hands.items():
            echoes[(s, name)] = echo(text, s, streams.rng(SEED, "echo", s, name))
        print_echo({name: echoes[(s, name)] for name in hands})
    print(f"  [{time.time() - started:.0f} s]")

    print("\n" + "=" * 110 + f"\nLATIN: {len(paths)} texts, plant share {PLANT_SHARE}, dependence {DEPENDENCE}")
    placed: dict[str, list[dict]] = {c: [] for c in ("0 base", "frame plant", "core plant")}
    controls_echo: dict[tuple[str, str], list[dict]] = {}
    mis: dict[tuple[str, str], list[float]] = {}
    for k, path in enumerate(paths, 1):
        rng = streams.rng(SEED, path.stem)
        base, cipher, frequencies = base_text(path, seam, units, book, shape, rng)
        placed["0 base"].append(parts(base, "ramstav", rng))
        placed["frame plant"].append(parts(plant(base, "ramstav", "frame", cipher, frequencies, rng), "ramstav", rng))
        placed["core plant"].append(parts(plant(base, "ramstav", "core", cipher, frequencies, rng), "ramstav", rng))
        for s in SPLITS:
            for candidate, text in echo_controls(base, s, cipher, frequencies, units, DEPENDENCE[s], rng).items():
                controls_echo.setdefault((s, candidate), []).append(echo(text, s, rng))
                mis.setdefault((s, candidate), []).append(front_core_mi(text, s, rng))
        print(f"  {k}/{len(paths)} {path.stem}  [{time.time() - started:.0f} s]", file=sys.stderr, flush=True)
    print("\n  location, split ramstav: median [min max] over the texts")
    print(f"  {'candidate':14}" + "".join(f"{p:>22}" for p in PARTS))
    for candidate, rows in placed.items():
        print(f"  {candidate:14}" + "".join(f"{word_order.cell([r[p] for r in rows]):>22}" for p in PARTS))
    print("\n  echo controls: median [min max] over the texts")
    for (s, candidate), rows in controls_echo.items():
        print(f"\n  {s}, {candidate}   MI front-core {word_order.cell(mis[(s, candidate)])}")
        for v, key in [("before", p) for p in ECHO_PARTS] + [(v, p) for v in VARIANTS for p in (*ECHO_PARTS, "retained")]:
            print(f"    {v + ' ' + key:22} {word_order.cell([r[v][key] for r in rows])}")
    print(f"  [{time.time() - started:.0f} s]")

    print("\n" + "=" * 110 + "\nCHECKS AND VERDICT")
    med = lambda c, p: float(np.median([r[p] for r in placed[c]]))  # noqa: E731
    k1 = med("frame plant", "frame exc") > 0 > med("frame plant", "core exc")
    k2 = med("core plant", "core exc") > 0 > med("core plant", "frame exc")
    k3 = all(med("0 base", p) <= 0.03 for p in ("whole", "frame", "core"))
    print(f"  K1r frame plant: frame exc {med('frame plant', 'frame exc'):+.4f}, core exc {med('frame plant', 'core exc'):+.4f}  -> {verdict_word(k1)}")
    print(f"  K2r core plant: core exc {med('core plant', 'core exc'):+.4f}, frame exc {med('core plant', 'frame exc'):+.4f}  -> {verdict_word(k2)}")
    print(f"  K3r base: whole {med('0 base', 'whole'):+.4f}, frame {med('0 base', 'frame'):+.4f}, core {med('0 base', 'core'):+.4f}  -> {verdict_word(k3)}")
    print(f"  K4' page null, every hand and part of both splits  -> {verdict_word(k4)}")
    frame = {h: location[("ramstav", f"hand {h}")]["frame exc"] for h in cu.HANDS}
    core = {h: location[("ramstav", f"hand {h}")]["core exc"] for h in cu.HANDS}
    where = "frame" if all(frame[h] > 0 > core[h] for h in cu.HANDS) else "core" if all(core[h] > 0 > frame[h] for h in cu.HANDS) else "both"
    print("  location (ramstav, excess over the page null): " + "  ".join(f"hand {h} frame exc {frame[h]:+.4f} core exc {core[h]:+.4f}" for h in cu.HANDS) + f"  -> {where}{'' if k1 and k2 and k3 and k4 else '  (checks failed: no verdict)'}")
    checks = {"K1r": k1, "K2r": k2, "K3r": k3, "K4'": k4}
    texts = lambda c, p: [r[p] for r in placed[c]]  # noqa: E731
    bounds = [
        result.bound("K1r frame", texts("frame plant", "frame exc"), "> 0", label="K1r zasazení do rámu, přebytek rámu"),
        result.bound("K1r core", texts("frame plant", "core exc"), "< 0", label="K1r zasazení do rámu, přebytek jádra"),
        result.bound("K2r core", texts("core plant", "core exc"), "> 0", label="K2r zasazení do jádra, přebytek jádra"),
        result.bound("K2r frame", texts("core plant", "frame exc"), "< 0", label="K2r zasazení do jádra, přebytek rámu"),
        *(result.bound(f"K3r {p}", texts("0 base", p), "<= 0.03", label=f"K3r latina bez nastavení, barva {p}") for p in ("whole", "frame", "core")),
        result.bound("K4'", null_means, "<= 3", label="K4' |průměr nuly| v sd nuly, nejhorší ruka a část", summary="every", sigma=1 / math.sqrt(NULL_DRAWS)),
    ]
    for s in SPLITS:
        retained = lambda c, v: float(np.median([r[v]["retained"] for r in controls_echo[(s, c)]]))  # noqa: E731
        k5 = all(retained("frame + dependent core", v) >= 0.67 for v in VARIANTS)
        k6 = all(retained("core plant", v) <= 0.33 for v in VARIANTS)
        mean_mi = float(np.mean(list(hand_mi[s].values())))
        k8 = all(0.5 * mean_mi <= np.median(mis[(s, c)]) <= 2 * mean_mi for c in ("frame + dependent core", "core plant"))
        checks.update({f"K5 {s}": k5, f"K6 {s}": k6, f"K8 {s}": k8})
        kept = lambda c, v: [r[v]["retained"] for r in controls_echo[(s, c)]]  # noqa: E731
        bounds += [result.bound(f"K5 {s} {v}", kept("frame + dependent core", v), ">= 0.67", label=f"K5 rám se závislým jádrem podrží barvu ({s}, {v})") for v in VARIANTS]
        bounds += [result.bound(f"K6 {s} {v}", kept("core plant", v), "<= 0.33", label=f"K6 nastavení jádra barvu ztratí ({s}, {v})") for v in VARIANTS]
        for c in ("frame + dependent core", "core plant"):
            ratios = [m / mean_mi for m in mis[(s, c)]]
            bounds += [result.bound(f"K8 {s} {c} low", ratios, ">= 0.5", label=f"K8 MI rámu a jádra / rukou ({s}, {c})"), result.bound(f"K8 {s} {c} high", ratios, "<= 2", label=f"K8 MI rámu a jádra / rukou ({s}, {c})")]
        print(f"\n  {s}: K5 frame + dependent core keeps ({' / '.join(f'{retained("frame + dependent core", v):.3f}' for v in VARIANTS)})  -> {verdict_word(k5)};  K6 core plant loses ({' / '.join(f'{retained("core plant", v):.3f}' for v in VARIANTS)})  -> {verdict_word(k6)};  K8 dependence (hands {mean_mi:.3f})  -> {verdict_word(k8)}")
        for name in hands:
            share = echoes[(s, name)]["core"]["retained"]
            verdict = "echo of the front frame" if share >= 0.67 else "the page sets the core" if share <= 0.33 else f"mixed (echo part {share:.2f})"
            print(f"  {s} {name}: retained {share:.3f} (core+back {echoes[(s, name)]['core+back']['retained']:.3f})  -> {verdict}{'' if k5 and k6 and k8 and k4 else '  (checks failed: no verdict)'}")
    print(f"\n[done in {time.time() - started:.0f} s]")
    retained_core = {h: echoes[("ramstav", f"hand {h}")]["core"]["retained"] for h in cu.HANDS}
    return {"checks": checks, "bounds": tuple(bounds), "frame": frame, "core": core, "retained": retained_core, "banner": banner}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--transcription", choices=sources.TRANSCRIPTIONS, default="remotefox")
    parser.add_argument("--alphabet", default="canon", help="an alphabet profile name (box.sources.alphabet.named)")
    parser.add_argument("--stride", type=int, default=1, help="every k-th Latin text only (a quick test)")
    parser.add_argument("--calibrate", action="store_true", help="MI front-core of the controls per dependence, no colour")
    return parser.parse_args()


def verdict_word(ok: bool) -> str:
    return "pass" if ok else "FAIL"


def kind(unit: str) -> str:
    return "high" if unit in HIGH else "e" if unit == "e" else "other"


def split_of(w: cu.Units, split: str) -> tuple[cu.Units, cu.Units, cu.Units]:
    """(front frame, core, back frame) of a word."""
    if split == "units2":
        return cus.slots(cus.Word(w, ()), "units2")[0]
    span = reading_units.core_span([kind(u) for u in w], "he", False, "erun")
    if span is None:
        return w, (), ()
    lo, hi = span
    return w[:lo], w[lo:hi], w[hi:]


def front_core_mi(text: word_order.Written, split: str, rng: random.Random) -> float:
    pairs = [(f, c) for line in text.lines for w in line for f, c, _ in [split_of(w, split)] if c]
    return cus.excess_mi(pairs, MI_DRAWS, np.random.default_rng(rng.randrange(2**32))).value


def parts(text: word_order.Written, split: str, rng: random.Random) -> dict[str, float]:
    cut = {w: split_of(w, split) for line in text.lines for w in line}
    out = {"whole": word_order.page_colour(text, rng)}
    out["front"] = word_order.page_colour(pcs.mapped(text, lambda w: cut[w][0]), rng)
    out["core"] = word_order.page_colour(pcs.mapped(text, lambda w: cut[w][1]), rng)
    out["back"] = word_order.page_colour(pcs.mapped(text, lambda w: cut[w][2]), rng)
    out["frame"] = word_order.page_colour(pcs.mapped(text, lambda w: cut[w][0] + cut[w][2]), rng)
    rnd_frame = rnd_core = 0.0
    for _ in range(RANDOM_SPLITS):
        f, c = pcs.random_split(text, cut, rng)
        rnd_frame += word_order.page_colour(f, rng) / RANDOM_SPLITS
        rnd_core += word_order.page_colour(c, rng) / RANDOM_SPLITS
    out["frame exc"] = out["frame"] - rnd_frame
    out["core exc"] = out["core"] - rnd_core
    return out


def echo_parts(text: word_order.Written, split: str, rng: random.Random) -> dict[str, float]:
    cut = {w: split_of(w, split) for line in text.lines for w in line}
    core = word_order.page_colour(pcs.mapped(text, lambda w: cut[w][1]), rng)
    rnd = sum(word_order.page_colour(pcs.random_split(text, cut, rng)[1], rng) for _ in range(RANDOM_SPLITS)) / RANDOM_SPLITS
    return {"core": core, "core exc": core - rnd, "front": word_order.page_colour(pcs.mapped(text, lambda w: cut[w][0]), rng)}


def dealt_within_front(text: word_order.Written, split: str, variant: str, rng: random.Random) -> word_order.Written:
    """The cores (or core + back frame) of the words with a core dealt anew among the words of the same front frame."""
    groups: dict[cu.Units, list[tuple[int, int]]] = {}
    for i, line in enumerate(text.lines):
        for j, w in enumerate(line):
            f, c, _ = split_of(w, split)
            if c:
                groups.setdefault(f, []).append((i, j))
    lines = [list(line) for line in text.lines]
    for f, places in groups.items():
        cut = [split_of(text.lines[i][j], split) for i, j in places]
        moved = [c if variant == "core" else c + b for _, c, b in cut]
        order = rng.sample(range(len(places)), len(places))
        for (i, j), (_, _, b), k in zip(places, cut, order):
            lines[i][j] = f + moved[k] + (b if variant == "core" else ())
    return word_order.Written(text.name, lines, text.pages, text.paragraphs)


def echo(text: word_order.Written, split: str, rng: random.Random) -> dict[str, dict[str, float]]:
    before = echo_parts(text, split, rng)
    out = {"before": before}
    for variant in VARIANTS:
        draws = [echo_parts(dealt_within_front(text, split, variant, rng), split, rng) for _ in range(ECHO_DRAWS)]
        row = {p: float(np.mean([d[p] for d in draws])) for p in ECHO_PARTS}
        row["sd core"] = float(np.std([d["core"] for d in draws], ddof=1))
        row["retained"] = row["core"] / before["core"] if before["core"] > 0 else math.nan
        out[variant] = row
    return out


def base_text(path: Path, seam, units, book, shape, rng: random.Random) -> tuple[word_order.Written, word_order.Cipher, Counter]:
    words = [w.lower() for w in cus.read_words(path, cv.READ_LIMIT)]
    cipher = word_order.Cipher.of([tuple(w) for w in words], seam, units, rng)
    base = word_order.build("0 base", words, [], {"text": cipher}, shape, seam, units, book, rng)
    return base, cipher, Counter(c for w in words[:SIZE] for c in w)


def plant(base: word_order.Written, split: str, mode: str, cipher: word_order.Cipher, frequencies: Counter, rng: random.Random) -> word_order.Written:
    """A page setting in PLANT_SHARE of the words with a core: in front of the word (frame) or inside the core (core)."""
    if split == "units2":
        return pcs.planted(base, mode, cipher, frequencies, PLANT_SHARE, rng)

    wanted = (lambda u: kind(u) == "other") if mode == "frame" else (lambda u: kind(u) != "other")
    letters = [c for c in sorted(frequencies) if wanted(cipher.substitution[c])]
    if not letters:
        return base
    weights = [frequencies[c] for c in letters]
    unit_of = {page: cipher.substitution[rng.choices(letters, weights)[0]] for page in sorted(set(base.pages))}
    lines = []
    for line, page in zip(base.lines, base.pages):
        out = []
        for w in line:
            f, c, b = split_of(w, split)
            if c and rng.random() < PLANT_SHARE:
                w = (unit_of[page],) + w if mode == "frame" else f + c[:1] + (unit_of[page],) + c[1:] + b
            out.append(w)
        lines.append(out)
    return word_order.Written(f"{mode} plant", lines, base.pages, base.paragraphs)


def dependent(text: word_order.Written, split: str, units: list[str], share: float, rng: random.Random) -> word_order.Written:
    """In share of the words with a core one core unit replaced by a unit fixed per front frame (a table per text)."""
    table: dict[cu.Units, str] = {}
    pool = [u for u in units if u in HIGH] if split == "ramstav" else units
    lines = []
    for line in text.lines:
        out = []
        for w in line:
            f, c, b = split_of(w, split)
            at = next((i for i, u in enumerate(c) if u in HIGH), None) if split == "ramstav" else 0
            if c and at is not None and rng.random() < share:
                if f not in table:
                    table[f] = rng.choice(pool)
                w = f + c[:at] + (table[f],) + c[at + 1 :] + b
            out.append(w)
        lines.append(out)
    return word_order.Written(text.name, lines, text.pages, text.paragraphs)


def echo_controls(base: word_order.Written, split: str, cipher: word_order.Cipher, frequencies: Counter, units: list[str], dependence: float, rng: random.Random) -> dict[str, word_order.Written]:
    frame = dependent(plant(base, split, "frame", cipher, frequencies, rng), split, units, dependence, rng)
    core = plant(dependent(base, split, units, dependence, rng), split, "core", cipher, frequencies, rng)
    return {"frame + dependent core": frame, "core plant": core}


def calibrate(paths: list[Path], seam, units, book, shape, hand_mi, rng: random.Random) -> None:
    print(f"\nCALIBRATION of DEPENDENCE on {len(paths)} Latin texts: median MI front-core of the controls")
    for split in SPLITS:
        print(f"  {split} (hands mean {np.mean(list(hand_mi[split].values())):.3f})")
        for share in (0.0, 0.25, 0.5, 0.75, 1.0):
            mis: dict[str, list[float]] = {}
            for path in paths:
                base, cipher, frequencies = base_text(path, seam, units, book, shape, rng)
                for candidate, text in echo_controls(base, split, cipher, frequencies, units, share, rng).items():
                    mis.setdefault(candidate, []).append(front_core_mi(text, split, rng))
            print(f"    dependence {share:.2f}: " + "  ".join(f"{c} {np.median(v):.3f}" for c, v in mis.items()))


def print_split_shape(hands: dict[str, word_order.Written]) -> None:
    print("  mean units per word in the front frame / core / back frame, share of words with an empty core, the commonest cuts")
    for name, text in hands.items():
        cuts = [split_of(w, "ramstav") for line in text.lines for w in line]
        mean = [np.mean([len(c[k]) for c in cuts]) for k in range(3)]
        common = Counter(cuts).most_common(6)
        shown = "  ".join(f"{cu.show(f)}|{cu.show(c)}|{cu.show(b)}" for (f, c, b), _ in common)
        print(f"  {name:8} {mean[0]:.2f} / {mean[1]:.2f} / {mean[2]:.2f}  empty core {np.mean([not c[1] for c in cuts]):.2f}   {shown}")


def print_examples(name: str, text: word_order.Written, rng: random.Random) -> None:
    rows = [(line[1:-1], page) for line, page in zip(text.lines, text.pages) if len(line) >= word_order.MIN_LINE_WORDS]
    labels = cus.encode([page for _, page in rows])
    nrng = np.random.default_rng(rng.randrange(2**32))
    nulls = [nrng.permutation(labels) for _ in range(word_order.COLOUR_DRAWS)]
    lines_on = Counter(page for _, page in rows)
    print(f"\n  {name}: {len(rows)} lines, {len(lines_on)} pages")
    for k, slot in enumerate(("front", "core", "back")):
        pieces = Counter(split_of(w, "ramstav")[k] for inner, _ in rows for w in inner)
        pieces.pop((), None)
        scored = []
        for piece, _ in pieces.most_common(pcs.EXAMPLE_PIECES):
            x = np.array([sum(split_of(w, "ramstav")[k] == piece for w in inner) / len(inner) for inner, _ in rows])
            excess = word_order.r_squared(labels, x) - float(np.mean([word_order.r_squared(h, x) for h in nulls]))
            by_page: dict[str, list[float]] = {}
            for (_, page), v in zip(rows, x):
                by_page.setdefault(page, []).append(v)
            means = {p: float(np.mean(v)) for p, v in by_page.items() if lines_on[p] >= pcs.MIN_PAGE_LINES}
            high, low = max(means, key=means.get), min(means, key=means.get)
            scored.append((excess, piece, float(x.mean()), high, means[high], low, means[low]))
        scored.sort(reverse=True)
        print(f"    {slot:5} " + "; ".join(f"{cu.show(p)} {e:.3f} (mean {m:.2f}, {hp} {hv:.2f}, {lp} {lv:.2f})" for e, p, m, hp, hv, lp, lv in scored[: pcs.EXAMPLES_SHOWN]))


def print_echo(rows: dict[str, dict[str, dict[str, float]]]) -> None:
    print(f"  {'text':10}{'before: core':>13}{'core exc':>10}{'front':>8}" + "".join(f"{v + ': core':>17}{'sd':>7}{'core exc':>10}{'front':>8}{'retained':>10}" for v in VARIANTS))
    for name, r in rows.items():
        b = r["before"]
        cells = "".join(f"{r[v]['core']:>17.3f}{r[v]['sd core']:>7.3f}{r[v]['core exc']:>10.3f}{r[v]['front']:>8.3f}{r[v]['retained']:>10.3f}" for v in VARIANTS)
        print(f"  {name:10}{b['core']:>13.3f}{b['core exc']:>10.3f}{b['front']:>8.3f}" + cells)


if __name__ == "__main__":
    main()
