"""
Are the beaks teleports: do the starts of words come from the items right after the three beaks of ring 1?

Question  RemoteFox (26 Oct 2026): "the beaks may be teleports: you enter a beak and come out at the beak by qo, or
          take ok from okeey, or da from daram". The items after the three beaks of ring 1 (308.2: `saly soeos`;
          332.4 `vs`: `ar okees o d`; 195.5: `r okeey daram qokar`) begin with sa so ar ok da qo, the book's common
          starts (not ot, 9 %; but `ot` lies on the rays after the beaks on other rings: ring 3 `otey` at 316.6,
          ring 4 `otodal` at 202.7 right under `okeey`).
Measure   as word_start_likelihood: a pointer landing uniformly on an item of the source, P(start | source) with
          smoothing ALPHA per start type of the hand, bits = mean log2 P per word. Sources: (i) ring 1 whole; (ii)
          the stretch U3 of ring 1; (iii-a) the first K items of 2 or more units after each beak on ring 1; (iii-b)
          the items of rings 1, 3, 4 of 2 or more units lying inside the arc of WIDTH degrees after each beak. q as
          a sign (dropped) and as a piece (kept). value = bits(source) - bits(ring 1).
Null      (iii-a) three windows of K consecutive items at random places of ring 1; (iii-b) three arcs of WIDTH at
          random starts over rings 1, 3, 4 (DRAWS draws each): z of the source's bits against them.
Control   none of its own (the plant of word_start_likelihood stands for the measure); the rows can give "holds"
          or "weak", never "no".
Prediction (written before the run) (iii-a) above ring 1 by 0.2 to 0.5 bits per word (the windows hold ok, da,
          qo, sa, so and drop ring 1's rare starts), but inside the random windows of ring 1 that hold `ok` (|z| < 2);
          (iii-b) near (iii-a), `ot` added; U3 under ring 1.
Changes   30 Oct 2026 (battery, phase 3a): every row and its null from their own stream (box.control streams="row";
          before, one stream through the rows in their order).

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/word_start_beaks.py > word_start_beaks_run.txt
"""

from __future__ import annotations

import sys
import random
import argparse
import statistics

from box import result
from box import control
from box import sources
from box.sources import wheel

from analysis.kolo import word_start_ring as wsr
from analysis.kolo import word_start_likelihood as wsl

COST = "heavy"
SEED = 2610
DRAWS = 200
K = 3
WIDTH = 30.0
RINGS = (1, 3, 4)
HOLDS = "z >= 3"
RULE = control.Rule(
    holds=HOLDS,
    checks=(),
    power=None,
    show=("bits 1", "bits U3", "bits beaks 1", "bits beaks 134", "value", "null mean", "null sd", "excess", "z"),
    prediction=__doc__.split("Prediction (written before the run) ")[1].split("\nChanges")[0],
    changes=__doc__.split("Changes   ")[1].split("\n\nRun from")[0],
)


def main() -> None:
    args = parse_args()
    measure_all(sources.using(), args.draws)


def run(setting: sources.Sources) -> result.Result:
    """The battery: the whole run; q as a sign, both windows, per hand as numbers."""
    control_run, verdict, banner = measure_all(setting, DRAWS)
    numbers = []
    for hand in wsr.HANDS:
        for label, window in (("ring 1", "beaks on ring 1"), ("rings 134", "beaks on rings 1, 3, 4")):
            row = f"q as a sign, {window} | hand {hand}"
            numbers += [
                result.Number(f"value {label} {hand}", result.row_value(control_run, row, "value"), "bitu", f"zisk oken za zobáčky ({label}) proti prstenci 1, ruka {hand}"),
                result.Number(f"z {label} {hand}", result.row_value(control_run, row, "z"), "", f"z oken za zobáčky ({label}), ruka {hand}"),
            ]
    zs = [row.values["z"] for row in control_run.rows if row.kind == "manuscript"]
    numbers.append(result.Number("max z", max(zs), "", "nejvyšší z ze všech řádků"))
    ring1 = " / ".join(result.czech(result.row_value(control_run, f"q as a sign, beaks on ring 1 | hand {hand}", "z")) for hand in wsr.HANDS)
    arcs = " / ".join(result.czech(result.row_value(control_run, f"q as a sign, beaks on rings 1, 3, 4 | hand {hand}", "z")) for hand in wsr.HANDS)
    return result.Result(
        name="word_start_beaks",
        title="Zobáčky jako teleporty: začátky slov za zobáčky",
        question="Berou se začátky slov z položek hned za třemi zobáčky prstence 1 víc než z náhodných míst kola?",
        sentence=f"Začátky slov z oken za zobáčky {'nepopisují slova líp než' if max(zs) < 3 else 'aspoň v jednom řádku popisují slova líp než'} náhodná okna téže velikosti: na prstenci 1 z {ring1}, v oblouku přes prstence 1, 3, 4 z {arcs} (ruce 1 / 2 / 3; `q` jako značka), nejvýš z {result.czech(max(zs))} ze všech {len(zs)} řádků.",
        numbers=tuple(numbers),
        null=f"tři okna po {K} položkách na náhodných místech prstence 1, tři oblouky po {WIDTH:.0f}° přes prstence 1, 3, 4 ({DRAWS} losů)",
        check=result.Check(None, "vlastní zasazený text nemá (míru kontroluje word_start_likelihood); řádky dají jen platí nebo slabé, nikdy ne."),
        verdict=result.from_control(verdict.word),
        reads="jednotky abecedy kola, text odstavců po rukou; kolo f57v jeho čtením",
        banner=banner,
    )


def measure_all(setting: sources.Sources, draws: int) -> tuple[control.Control, control.Verdict, str]:
    hands = {hand: setting.pages(hands=hand) for hand in wsr.HANDS}
    run = control.Control("word_start_beaks", RULE, measure, SEED, None, __file__, alphabet=setting.alphabet, streams="row")
    banner = sources.banner(*(text.provenance for text in hands.values()))
    print(run.header(banner))
    items = {ring: [item for item in wheel.glyphs(ring) if len(item.units) >= wsr.START] for ring in RINGS}
    beaks = [item.start for item in wheel.rings()[1] if item.text.startswith("v")]
    windows_1 = after_beaks_items(items[1], beaks)
    windows_134 = after_beaks_arcs(items, beaks)
    u3 = [item for item in items[1] if wsl.in_stretch(item, *wsl.STRETCHES["U3"])]
    real = {"1": starts_of(items[1]), "U3": starts_of(u3), "beaks 1": starts_of(windows_1), "beaks 134": starts_of(windows_134)}
    print(describe(hands, items, beaks, windows_1, windows_134))

    words = {hand: [wsr.word_units(word) for word in text.words() if len(word.units) >= wsr.START + 1 or (len(word.units) == wsr.START and word.units[0][0] != ("q",))] for hand, text in hands.items()}
    types = {hand: len({min(wsr.head(word, True)) for word in found}) for hand, found in words.items()}
    for hand, found in words.items():
        for label, drop in (("q as a sign", True), ("q as a piece", False)):
            heads = [wsr.head(word, drop) for word in found]
            row = run.manuscript(f"{label}, beaks on ring 1 | hand {hand}", (heads, real, types[hand], "beaks 1"))
            null_rng = run.stream("random items", row.name)
            run.null(row, ((heads, real | {"beaks 1": starts_of(random_items(items[1], null_rng))}, types[hand], "beaks 1") for _ in range(draws)), "value")
            row = run.manuscript(f"{label}, beaks on rings 1, 3, 4 | hand {hand}", (heads, real, types[hand], "beaks 134"))
            null_rng = run.stream("random arcs", row.name)
            run.null(row, ((heads, real | {"beaks 134": starts_of(random_arcs(items, null_rng))}, types[hand], "beaks 134") for _ in range(draws)), "value")
        print(f"  hand {hand} measured", file=sys.stderr, flush=True)
    verdict = run.verdict()
    print(run.report(verdict))
    return run, verdict, banner


def measure(data, rng) -> dict[str, float]:
    """bits per word of every source and value = bits(the source asked) - bits(ring 1); data = (heads, sources, types, which)."""
    heads, found, types, which = data
    out = {f"bits {name}": statistics.fmean(wsl.log_p(head, starts, types) for head in heads) for name, starts in found.items()}
    out["value"] = out[f"bits {which}"] - out["bits 1"]
    return out


def starts_of(items: list[wheel.GlyphItem]) -> list[frozenset[str]]:
    return [wsr.item_starts([item], 0) for item in items]


def after_beaks_items(ring1: list[wheel.GlyphItem], beaks: list[float]) -> list[wheel.GlyphItem]:
    """The first K items (of 2 or more units) clockwise after each beak."""
    out = []
    for beak in beaks:
        following = sorted(ring1, key=lambda item: (item.start - beak) % 360)
        out += [item for item in following if (item.start - beak) % 360 > 0.5][:K]
    return out


def after_beaks_arcs(items: dict[int, list[wheel.GlyphItem]], beaks: list[float]) -> list[wheel.GlyphItem]:
    """The items of rings 1, 3, 4 lying inside WIDTH degrees after each beak (the beak itself out)."""
    return [item for beak in beaks for ring in RINGS for item in items[ring] if wsl.in_stretch(item, beak + 0.5, beak + WIDTH)]


def random_items(ring1: list[wheel.GlyphItem], rng: random.Random) -> list[wheel.GlyphItem]:
    """Three windows of K consecutive items at random places of ring 1 (cyclic)."""
    ordered = sorted(ring1, key=lambda item: item.start)
    out = []
    for _ in range(3):
        at = rng.randrange(len(ordered))
        out += [ordered[(at + i) % len(ordered)] for i in range(K)]
    return out


def random_arcs(items: dict[int, list[wheel.GlyphItem]], rng: random.Random) -> list[wheel.GlyphItem]:
    """Three arcs of WIDTH at random starts over rings 1, 3, 4."""
    starts = [rng.uniform(0, 360) for _ in range(3)]
    return [item for start in starts for ring in RINGS for item in items[ring] if wsl.in_stretch(item, start, start + WIDTH)]


def describe(hands, items, beaks, windows_1, windows_134) -> str:
    lines = [f"beaks of ring 1 at {', '.join(f'{b:.2f}' for b in beaks)} degrees; K {K} items after each on ring 1; arcs of {WIDTH} degrees after each over rings {RINGS}; smoothing alpha {wsl.ALPHA}"]
    lines.append(f"  beaks on ring 1 ({len(windows_1)} items): " + " ".join(item.text for item in windows_1))
    lines.append(f"  beaks on rings 1, 3, 4 ({len(windows_134)} items): " + " ".join(f"{item.text}({item.ring})" for item in windows_134))
    for hand, text in hands.items():
        lines.append(f"  hand {hand}: {len(text.words())} words")
    return "\n".join(lines)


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
