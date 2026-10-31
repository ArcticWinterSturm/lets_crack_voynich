"""
Is the start of every word taken from ring 1?

Question  RemoteFox (26 Oct 2026, through the controller): the start of a word (its first half) always comes from
          ring 1, the rest from elsewhere. It would explain `qo` (the only q of the wheel is `qokar` on ring 1), the
          density of `ok` (ring 1: 5 of its items of 3 or more glyphs begin with `ok`, ring 3 one, ring 4 none) and
          three `qo...` in a row (f76r.3) if the pointer on ring 1 stood still or moved little between words; the
          chain broke after `-d`, so the end of a word may move the pointer.
Measure   (1) for every word of a hand (canon readings with every alternative; words of fewer than 2 units out): its
          start = its first two units; does it read as the first two units of an item of ring 1, of ring 3, of ring
          4 (items of 2 or more units, every reading)? share(ring) = the share of words whose start is an item start
          of that ring; value = share(ring 1) - share(rings 3 and 4 together). Two readings of q: as a sign (the q
          dropped before the start is taken) and as a piece (the q kept: only `qokar` can then match a qo- word).
          (2) for consecutive words of a line whose starts are both item starts of ring 1 (q dropped): the distance
          in items of ring 1, clockwise, from the first word's item to the second's (the smallest over the items
          that match); by the last unit of the first word: the share of pairs at distance 0 (the same item) and the
          mean distance.
Null      (1) the item starts dealt between the rings at random, the counts held (DRAWS deals): z; beside, the
          "starts" taken from inside the items at a random offset (every ring, the counts held): are the starts of
          words the starts of items, or any two units of them. (2) the words of every line dealt inside the line.
Control   plant: hand 2 with PLANT_SHARE of its words given the start of a random item of ring 1 (the rest of the
          word kept); value must be above the dealt rings with z >= 3.
Prediction (written before the run) the plant as the control says. (1) ring 1 above rings 3 and 4 in every hand
          (z >= 3): ring 1 carries `ok`, `ot`, `da`, `sa`, `so` starts, the book's commonest; but the beside row
          (starts from inside the items) will show the same, so it is ring 1's letters, not its item starts. q as a
          piece: shares near 0 (only qokar). (2) the distance does not depend on the last unit of the word before
          (|z| < 2 for every last unit); the share at distance 0 at its null.
Changes   30 Oct 2026 (battery, phase 3a): the text from the battery's setting (transcription and alphabet), every row,
          its null, the plant and the distances of (2) from their own stream (box.control streams="row"; before,
          one stream through the rows in their order).

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/word_start_ring.py > word_start_ring_run.txt
"""

from __future__ import annotations

import sys
import random
import argparse
import itertools
import statistics
from collections import Counter
from collections import defaultdict

from box import result
from box import control
from box import sources
from box.sources import wheel

COST = "light"
SEED = 2610
DRAWS = 200
HANDS = ("1", "2", "3")
RINGS = (1, 3, 4)
START = 2
MOST_READINGS = 64
PLANT_SHARE = 0.3
LAST_GROUPS = {"y": ("y",), "d": ("d",), "l": ("l",), "o": ("o",), "a family": ("aiin", "ain", "ar", "al", "air", "am", "an"), "r / s": ("r", "s")}
HOLDS = "z >= 3"
RULE = control.Rule(
    holds=HOLDS,
    checks=(control.Check("plant above the dealt rings", "plant", HOLDS, "every"),),
    power=control.Power(effect="excess", sd="null sd", reference="plant", share=0.25),
    show=("share 1", "share 34", "value", "n", "null mean", "null sd", "excess", "z"),
    prediction=__doc__.split("Prediction (written before the run) ")[1].split("\nChanges")[0],
    changes=__doc__.split("Changes   ")[1].split("\n\nRun from")[0],
)

Starts = dict[int, frozenset[str]]


def main() -> None:
    measure_all(sources.using(), parse_args().draws)


def run(setting: sources.Sources) -> result.Result:
    """The battery: (1) per hand with q as a sign (the verdict) and as a piece, the plant; (2) stays in the printout."""
    control_run, verdict, banner = measure_all(setting, DRAWS)
    numbers = []
    for label, short in (("q as a sign", "sign"), ("q as a piece", "piece")):
        for hand in HANDS:
            row = f"(1) {label} | hand {hand}"
            words = "`q` jako značka" if short == "sign" else "`q` jako kus"
            numbers += [
                result.Number(f"value {short} {hand}", result.row_value(control_run, row, "value"), "", f"prstenec 1 minus 3+4, {words}, ruka {hand}"),
                result.Number(f"z {short} {hand}", result.row_value(control_run, row, "z"), "", f"z, {words}, ruka {hand}"),
            ]
    inside = " / ".join(result.czech(result.row_value(control_run, f"(1) q as a sign, starts from inside the items | hand {h}", "value")) for h in HANDS)
    values = " / ".join(result.czech(result.row_value(control_run, f"(1) q as a sign | hand {h}", "value")) for h in HANDS)
    zs = " / ".join(result.czech(result.row_value(control_run, f"(1) q as a sign | hand {h}", "z")) for h in HANDS)
    plant_z = result.row_value(control_run, "plant", "z")
    passed = result.control_passed(verdict)
    return result.Result(
        name="word_start_ring",
        title="Začátek slova z prstence 1?",
        question="Bere se začátek každého slova (první dvě jednotky) z položky prstence 1?",
        sentence=f"Podíl slov, jejichž začátek je začátkem položky prstence 1, minus totéž pro prstence 3 a 4: {values} (ruce 1 / 2 / 3, `q` jako značka; z {zs} proti prstencům rozdaným náhodně); se začátky braných zevnitř položek {inside}.",
        numbers=tuple(numbers),
        null=f"položky rozdané mezi prstence 1, 3, 4 při stejných počtech ({DRAWS} losů)",
        check=result.Check(passed, f"ruka 2 s 30 % slov se začátkem položky prstence 1 má vyjít se z ≥ 3 (z {result.czech(plant_z)})" + (", prošla." if passed else ", neprošla."), (result.Number("plant z", plant_z, "", "z zasazeného textu"),), bounds=result.control_bounds(control_run)),
        verdict=result.from_control(verdict.word),
        reads="jednotky abecedy kola se všemi čteními (prvních 64 čtení začátku), text odstavců po rukou; kolo f57v jeho čtením",
        banner=banner,
    )


def measure_all(setting: sources.Sources, draws: int) -> tuple[control.Control, control.Verdict, str]:
    hands = {hand: setting.pages(hands=hand) for hand in HANDS}
    run = control.Control("word_start_ring", RULE, measure, SEED, None, __file__, alphabet=setting.alphabet, streams="row")
    banner = sources.banner(*(text.provenance for text in hands.values()))
    print(run.header(banner))
    items = {ring: [item for item in wheel.glyphs(ring) if len(item.units) >= START] for ring in RINGS}
    starts = {ring: item_starts(items[ring], 0) for ring in RINGS}
    print(describe(hands, items, starts))

    words = {hand: [word_units(word) for word in text.words() if len(word.units) >= START + 1 or (len(word.units) == START and word.units[0][0] != ("q",))] for hand, text in hands.items()}
    plant = [head(word, True) for word in plant_words(words["2"], items[1], run.stream("plant"))]
    row = run.candidate("plant", "hand 2, 30 % starts of ring 1", (plant, starts))
    null_rng = run.stream("dealt", row.name)
    run.null(row, ((plant, dealt_starts(items, null_rng)) for _ in range(draws)), "value")
    for hand, found in words.items():
        for label, drop in (("q as a sign", True), ("q as a piece", False)):
            heads = [head(word, drop) for word in found]
            row = run.manuscript(f"(1) {label} | hand {hand}", (heads, starts))
            null_rng = run.stream("dealt", row.name)
            run.null(row, ((heads, dealt_starts(items, null_rng)) for _ in range(draws)), "value")
            row = run.manuscript(f"(1) {label}, starts from inside the items | hand {hand}", (heads, starts), verdict=False)
            null_rng = run.stream("inside", row.name)
            run.null(row, ((heads, inside_starts(items, null_rng)) for _ in range(draws)), "value")
        print(f"  hand {hand} (1) measured", file=sys.stderr, flush=True)

    verdict = run.verdict()
    print(run.report(verdict))
    for hand, text in hands.items():
        print(distances(text, items[1], run.stream("distances", hand), draws, hand))
        print(f"  hand {hand} (2) measured", file=sys.stderr, flush=True)
    print(for_the_eyes(words["2"], starts))
    return run, verdict, banner


def measure(data, rng) -> dict[str, float]:
    """share of words whose start is an item start of ring 1, of rings 3 and 4, and the difference; data = (heads, starts)."""
    heads, starts = data
    share = {ring: sum(any(h in starts[ring] for h in hs) for hs in heads) / len(heads) for ring in RINGS}
    share_34 = sum(any(h in starts[3] or h in starts[4] for h in hs) for hs in heads) / len(heads)
    return {"share 1": share[1], "share 34": share_34, "share 3": share[3], "share 4": share[4], "value": share[1] - share_34, "n": len(heads)}


def head(word: tuple[tuple[str, ...], ...], drop: bool) -> frozenset[str]:
    """The readings of the word's first START units, the leading q dropped when it is a sign."""
    units = word[1:] if drop and word[0] == ("q",) else word
    return frozenset("".join(parts) for parts in itertools.islice(itertools.product(*units[:START]), MOST_READINGS))


def word_units(word: sources.Word) -> tuple[tuple[str, ...], ...]:
    """Every unit of the word as the strings it reads as."""
    return tuple(tuple(dict.fromkeys("".join(alternative) for alternative in unit)) for unit in word.units)


def item_starts(items: list[wheel.GlyphItem], offset: int) -> frozenset[str]:
    """The readings of the START units of every item from `offset` (0 = the item's start)."""
    out: set[str] = set()
    for item in items:
        units = item.units[offset : offset + START]
        if len(units) == START:
            out.update(unit_readings(units))
    return frozenset(out)


def unit_readings(units: tuple[wheel.Unit, ...]) -> list[str]:
    choices = [["".join(alternative) for alternative in unit.readings] for unit in units]
    return ["".join(parts) for parts in itertools.islice(itertools.product(*choices), MOST_READINGS)]


def dealt_starts(items: dict[int, list[wheel.GlyphItem]], rng: random.Random) -> Starts:
    """The items dealt between the rings at random, the counts held; their starts per ring."""
    pool = [item for ring in RINGS for item in items[ring]]
    rng.shuffle(pool)
    out: Starts = {}
    at = 0
    for ring in RINGS:
        out[ring] = item_starts(pool[at : at + len(items[ring])], 0)
        at += len(items[ring])
    return out


def inside_starts(items: dict[int, list[wheel.GlyphItem]], rng: random.Random) -> Starts:
    """Every item's "start" taken at a random offset inside it (1 or more units in), the rings kept."""
    out: Starts = {}
    for ring in RINGS:
        found: set[str] = set()
        for item in items[ring]:
            offsets = range(1, len(item.units) - START + 1)
            if offsets:
                found.update(unit_readings(item.units[rng.choice(offsets) :][:START]))
        out[ring] = frozenset(found)
    return out


def plant_words(words: list[tuple[tuple[str, ...], ...]], ring1: list[wheel.GlyphItem], rng: random.Random) -> list[tuple[tuple[str, ...], ...]]:
    """PLANT_SHARE of the words given the first START units of a random item of ring 1 (q kept as it was)."""
    out = list(words)
    for index in rng.sample(range(len(out)), round(PLANT_SHARE * len(out))):
        item = rng.choice(ring1)
        start = tuple(tuple("".join(alternative) for alternative in unit.readings) for unit in item.units[:START])
        word = out[index]
        out[index] = (word[0], *start, *word[START + 1 :]) if word[0] == ("q",) else (*start, *word[START:])
    return out


def distances(text: sources.Text, ring1: list[wheel.GlyphItem], rng: random.Random, draws: int, hand: str) -> str:
    """(2) consecutive words of a line both starting as ring 1 items: the distance in items, by the last unit before."""
    by_item = {k: item_starts([item], 0) for k, item in enumerate(ring1)}
    lines = []
    for line in text.lines():
        units = [word_units(word) for word in line if len(word.units) >= START]
        lines.append([(word, [k for k, starts in by_item.items() if head(word, True) & starts]) for word in units])

    def pairs(found: list[list[tuple]]) -> dict[str, list[int]]:
        out: dict[str, list[int]] = defaultdict(list)
        for line in found:
            for (a, ka), (b, kb) in zip(line, line[1:]):
                if not ka or not kb:
                    continue

                last = "".join(a[-1][0:1])
                group = next((name for name, units in LAST_GROUPS.items() if last in units), "other")
                out[group].append(min((j - i) % len(ring1) for i in ka for j in kb))
        return out

    real = pairs(lines)
    dealt = [pairs([rng.sample(line, len(line)) for line in lines]) for _ in range(draws)]
    lines_out = [f"\n(2) hand {hand}: consecutive words both starting as ring 1 items, the distance in items of ring 1 by the last unit of the word before ({len(ring1)} items of ring 1 of >= {START} units)"]
    lines_out.append(f"  {'last unit':10} {'pairs':>6} {'same item':>10} {'null':>7} {'z':>6}   {'mean dist':>9} {'null':>7} {'z':>6}")
    for group in (*LAST_GROUPS, "other"):
        xs = real.get(group, [])
        if len(xs) < 20:
            lines_out.append(f"  {group:10} {len(xs):6}   under 20 pairs")
            continue

        same = sum(x == 0 for x in xs) / len(xs)
        mean = statistics.fmean(xs)
        same_null = [sum(x == 0 for x in d.get(group, [])) / len(d[group]) for d in dealt if d.get(group)]
        mean_null = [statistics.fmean(d[group]) for d in dealt if d.get(group)]
        lines_out.append(f"  {group:10} {len(xs):6} {same:10.3f} {statistics.fmean(same_null):7.3f} {z_of(same, same_null):6.2f}   {mean:9.2f} {statistics.fmean(mean_null):7.2f} {z_of(mean, mean_null):6.2f}")
    return "\n".join(lines_out)


def z_of(x: float, null: list[float]) -> float:
    sd = statistics.stdev(null) if len(null) > 1 else float("nan")
    return (x - statistics.fmean(null)) / sd if sd else float("nan")


def describe(hands: dict[str, sources.Text], items: dict[int, list[wheel.GlyphItem]], starts: Starts) -> str:
    lines = [f"start = the first {START} units; items of >= {START} units: " + ", ".join(f"ring {ring} {len(items[ring])} items, {len(starts[ring])} readings of starts" for ring in RINGS)]
    for ring in RINGS:
        lines.append(f"  ring {ring} item starts: " + " ".join(sorted({"".join(unit.eva for unit in item.units[:START]) for item in items[ring]})))
    for hand, text in hands.items():
        lines.append(f"  hand {hand}: {len(text.words())} words")
    lines.append(f"plant: hand 2 with {PLANT_SHARE:.0%} of its words given the start of a random item of ring 1; seed {SEED}")
    return "\n".join(lines)


def for_the_eyes(words: list[tuple[tuple[str, ...], ...]], starts: Starts) -> str:
    """Hand 2: the commonest word starts (q dropped) and which rings offer them as item starts."""
    counts = Counter(sorted(head(word, True))[0] for word in words)
    lines = ["\nfor the eyes, hand 2: the commonest starts of words (first reading), and the rings whose items begin so"]
    for start, n in counts.most_common(15):
        rings = " ".join(str(ring) for ring in RINGS if start in starts[ring]) or "-"
        lines.append(f"  {start:8} x{n:<5} rings {rings}")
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
