"""
Do the beaks of ring 1 cut the wheel into output sections: does every section of the book draw its pieces from one?

Question  Ring 1 carries three `v`: at 308.2 degrees (the start, `v saly soeos`), at 332.4 (`vs ar okees ... karody`)
          and at 195.5 (`v r okeey daram qokar okal okal d o l shkeal dydas o k sher saiin`); `qokar` after the third
          is the only `q` on the whole wheel and stands at the start of the row's fourth quarter. RemoteFox (26 Oct
          2026): "maybe the beaks separate output sections ... that is why so unusually much qo comes out there".
          Does every section of the book (herbal A, herbal B, astro, baths, pharma, recipes) read as pieces of one
          stretch of the wheel between two beaks more than of the others?
Measure   for a section and a stretch: the share of word tokens (canon readings with every alternative; a leading q
          dropped, q taken as a sign, not a piece; words under MIN_UNITS units out) that read as 1 or 2 pieces of
          the stretch. A piece is a run of MIN_RUN or more units of an item of rings 1, 3, 4 (the whole item or a
          part of it) lying inside the stretch's arc, in every reading of its units; one-unit items (`o`, `l`, `r`,
          `d` ...) are not pieces. With --pieces whole a piece is a whole item (every reading of its units; one-unit
          items in), so a word is one item or two items one after the other: rarer and more specific (U3 holds
          `okeey`, `okal`, `qokar`: the baths' qokeey x78, qokal x102, qokar x45). value = the section's share minus
          the share of the other sections together at
          the same arc (what the arc offers to every section cancels); beside, the share and the share per 100
          degrees of the stretch.
Null      (a) the same arc width at every shift of STEP degrees round the wheel: the value at each, z and rank of
          the real stretch among them; (b) the words dealt between the sections at the real stretch (DEALS deals,
          the sizes held): z deal of the share.
Control   plant: herbal B with PLANT_SHARE of its tokens replaced by random words of 1 or 2 pieces of U3, against the
          other sections; at U3 it must be first among the shifts with z >= 3, at U1 and U2 inside them (z < 2).
Beside    the qo- words of the baths at U3 (the body after the q) against the other words, each against the shifts.
Changes   after a look (data/beak_window_words_look1_run.txt, 26 Oct 22:00 UTC): with one-unit items as pieces and
          words of 2 units in, every stretch composed 0.50 to 0.66 of every section (`ol` = `o` + `l` everywhere)
          and the plant stood at z 1.9, rank 5 of 72: no power. Pieces now need MIN_RUN units and words MIN_UNITS
          (3); the q words beside are measured against the shifts too. Second look (beak_window_words_look2_run.txt,
          22:01 UTC): arcs of one width differ in what they offer (sd of the share over the shifts 0.09 to 0.11 at
          U3's width), so the plant at +0.09 over its base stood at z 1.7, rank 3: no power for 15 % of the tokens.
          The value is now the section's share minus the other sections' share at the same arc, which cancels the
          arc's richness and is the question as asked (one section more than the others). Nothing else. Whole items
          (--pieces whole, the controller's yes after the third look): a separate registration and printout
          (beak_window_items_run.txt), the same rule, prediction written before it ran: the plant passes (whole
          items are rare, so 15 % of the tokens made of them stand out), the baths first at U3 among the sections
          with z between 1.5 and 3 (not a verdict), carried by the qo- words, herbal B next; nothing at U1, U2.
          30 Oct 2026 (battery, phase 3a): the text from the battery's setting (transcription and alphabet); the
          plant and the deals of null (b) from their own streams (box.control streams="row"; before, one stream
          through the rows in their order). The battery runs the pieces as runs (the first registration).
Prediction (written before the run) the plant as the control says; RemoteFox: the baths draw from U3. Mine: the
          shares follow the width of the stretch and the letters of the row, which every stretch offers, so no
          section stands out at any stretch under null (a); if one does, it is the baths at U3 by the qo- words, and
          (b) will say whether it is more than the baths' vocabulary being different.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/beak_window_words.py > beak_window_words_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/beak_window_words.py --pieces whole > beak_window_items_run.txt
"""

from __future__ import annotations

import sys
import random
import argparse
import itertools
import statistics
from dataclasses import dataclass

from box import result
from box import control
from box import sources
from box.sources import wheel

COST = "light"
SEED = 2610
STEP = 5.0
RINGS = (1, 3, 4)
BEAK_RING = 1
BEAK = "v"
MIN_UNITS = 3
MIN_RUN = 2
MOST_READINGS = 256
PLANT_SHARE = 0.15
PLANT_STRETCH = "U3"
DEALS = 200
SHOW_WORDS = 12
HOLDS = "z >= 3"
SECTIONS = {
    "herbal A": {"hands": "1", "pictures": "H"},
    "herbal B": {"hands": "2", "pictures": "H"},
    "astro": {"hands": "24", "pictures": "AC"},
    "baths": {"hands": "2", "pictures": "B"},
    "pharma": {"hands": "1", "pictures": "P"},
    "recipes": {"hands": "3", "pictures": "S"},
}
def rule(mode: str) -> control.Rule:
    """The rule of the run; the prediction of the whole-item run is the one written in Changes."""
    prediction = __doc__.split("Prediction (written before the run) ")[1].split("\n\nRun from")[0]
    if mode == "whole":
        prediction = "whole items: " + __doc__.split("prediction written before it ran: ")[1].split("\n\nRun from")[0]
    return control.Rule(
    holds=HOLDS,
    checks=(
        control.Check("plant above the shifts at its stretch", f"plant | {PLANT_STRETCH}", HOLDS, "every"),
        control.Check("plant's stretch first", f"plant | {PLANT_STRETCH}", "rank <= 1", "every"),
        control.Check("plant inside the shifts elsewhere", tuple(f"plant | {name}" for name in ("U1", "U2", "U3") if name != PLANT_STRETCH), "z < 2", "every"),
    ),
    power=control.Power(effect="excess", sd="null sd", reference=f"plant | {PLANT_STRETCH}", share=0.25),
    show=("share", "value", "null mean", "null sd", "excess", "z", "rank", "z deal"),
    prediction=prediction,
    changes=__doc__.split("Changes   ")[1].split("\n\nRun from")[0],
    )


@dataclass(frozen=True)
class Stretch:
    name: str
    start: float
    width: float
    text: str


def main() -> None:
    args = parse_args()
    measure_all(sources.using(), args.pieces, args.step)


def run(setting: sources.Sources) -> result.Result:
    """The battery: pieces as runs (the first registration); per section and stretch the value, z and z deal."""
    global PIECES
    PIECES = "runs"
    control_run, verdict, banner = measure_all(setting, "runs", STEP)
    numbers = []
    for name in SECTIONS:
        for stretch in ("U1", "U2", "U3"):
            row = f"{name} | {stretch}"
            numbers += [
                result.Number(f"value {name} {stretch}", result.row_value(control_run, row, "value"), "", f"podíl složených slov minus ostatní sekce, {name}, {stretch}"),
                result.Number(f"z {name} {stretch}", result.row_value(control_run, row, "z"), "", f"z proti posunům, {name}, {stretch}"),
                result.Number(f"z deal {name} {stretch}", result.row_value(control_run, row, "z deal"), "", f"z proti slovům rozdaným mezi sekce, {name}, {stretch}"),
            ]
    at_u3 = ", ".join(f"{name} {result.czech(result.row_value(control_run, f'{name} | U3', 'z'))}" for name in SECTIONS)
    best = max(((name, stretch) for name in SECTIONS for stretch in ("U1", "U2", "U3")), key=lambda key: result.row_value(control_run, f"{key[0]} | {key[1]}", "z"))
    best_z = result.row_value(control_run, f"{best[0]} | {best[1]}", "z")
    plant_z = result.row_value(control_run, f"plant | {PLANT_STRETCH}", "z")
    plant_rank = result.row_value(control_run, f"plant | {PLANT_STRETCH}", "rank")
    passed = result.control_passed(verdict)
    return result.Result(
        name="beak_window_words",
        title="Dělí zobáčky prstence 1 kolo na výstupní úseky sekcí knihy?",
        question="Bere každá sekce knihy kusy slov hlavně z jednoho úseku kola mezi dvěma zobáčky (`v`) prstence 1?",
        sentence=f"Na úseku U3 (od 195,5°, s `qokar`) z sekcí proti posunům oblouku: {at_u3}; nejvýš {best[0]} na {best[1]} se z {result.czech(best_z)} (kusy = běhy ≥ 2 jednotek položky).",
        numbers=tuple(numbers),
        null=f"tentýž oblouk posunutý po {result.czech(STEP)}° dokola (z a pořadí); vedle slova rozdaná mezi sekce ({DEALS} losů)",
        check=result.Check(passed, f"bylinář B s 15 % slov z kusů U3 má být na U3 první mezi posuny se z ≥ 3 a na U1, U2 pod z 2 (z {result.czech(plant_z)}, pořadí {result.czech(plant_rank)})" + (", prošla." if passed else ", neprošla."), (result.Number("plant z", plant_z, "", "z zasazeného textu na U3"), result.Number("plant rank", plant_rank, "", "pořadí zasazeného textu mezi posuny")), bounds=result.control_bounds(control_run)),
        verdict=result.from_control(verdict.word),
        facts=("I231",),
        reads="jednotky abecedy kola se všemi čteními (q na začátku vynechané), slova ≥ 3 jednotek, sekce knihy podle rukou a obrázků; kolo f57v jeho čtením",
        banner=banner,
    )


def measure_all(setting: sources.Sources, pieces: str, step: float) -> tuple[control.Control, control.Verdict, str]:
    stretches = beak_stretches()
    sections = {name: setting.pages(**where) for name, where in SECTIONS.items()}
    run = control.Control(f"beak_window_words {pieces}", rule(pieces), measure, SEED, None, __file__, alphabet=setting.alphabet, streams="row")
    banner = sources.banner(*(text.provenance for text in sections.values()))
    print(run.header(banner))
    print(describe(sections, stretches, pieces, step))

    readings = {name: section_readings(text) for name, text in sections.items()}
    plant_pieces = window_pieces(*[(s.start, s.width) for s in stretches if s.name == PLANT_STRETCH][0])
    readings["plant"] = plant_words(readings["herbal B"], plant_pieces, run.stream("plant"))
    for stretch in stretches:
        flags = flags_at(readings, window_pieces(stretch.start, stretch.width))
        shifted = [flags_at(readings, window_pieces(shift, stretch.width)) for shift in shifts(step) if shift != stretch.start]
        for name in readings:
            base = "herbal B" if name == "plant" else name
            data = (flags[name], rest_of(flags, base), stretch.width)
            row = run.candidate(f"plant | {stretch.name}", "herbal B with U3 words", data) if name == "plant" else run.manuscript(f"{name} | {stretch.name}", data)
            others = [(other[name], rest_of(other, base), stretch.width) for other in shifted]
            run.null(row, others, "value")
            row.values["rank"] = 1 + sum(measure(other, None)["value"] > row.values["value"] for other in others)
        deal_z(run.rows, {name: flags[name] for name in SECTIONS}, stretch.name, run.stream("deal", stretch.name))
        print(f"  {stretch.name} done", file=sys.stderr, flush=True)

    verdict = run.verdict()
    print(run.report(verdict))
    u3 = [s for s in stretches if s.name == "U3"][0]
    at_u3 = window_pieces(u3.start, u3.width)
    print(qo_words(sections["baths"], readings["baths"], at_u3, [window_pieces(shift, u3.width) for shift in shifts(step)]))
    print(for_the_eyes(sections["baths"], readings["baths"], at_u3, "baths at U3"))
    return run, verdict, banner


def measure(data, rng) -> dict[str, float]:
    """The share of composed tokens, minus the other sections' share at the same arc; data = (flags, rest, width)."""
    flags, rest, width = data
    share = sum(flags) / len(flags)
    return {"share": share, "per 100 deg": share / width * 100, "value": share - sum(rest) / len(rest)}


def flags_at(readings: dict[str, list[tuple[str, ...]]], pieces: frozenset[str]) -> dict[str, list[bool]]:
    return {name: [composed(word, pieces) for word in words] for name, words in readings.items()}


def rest_of(flags: dict[str, list[bool]], name: str) -> list[bool]:
    """The flags of every section of the book but `name` (the plant stands in for herbal B)."""
    return [flag for other in SECTIONS if other != name for flag in flags[other]]


def beak_stretches() -> list[Stretch]:
    """The stretches of ring 1 from one beak to the next, clockwise, with the text of ring 1 inside each."""
    items = wheel.rings()[BEAK_RING]
    beaks = [i for i, item in enumerate(items) if item.text.startswith(BEAK)]
    if len(beaks) != 3:
        raise ValueError(f"ring {BEAK_RING}: {len(beaks)} items beginning with {BEAK!r}, three expected")

    out = []
    order = sorted(beaks, key=lambda i: (items[i].start - items[beaks[0]].start) % 360)
    for k, i in enumerate(order):
        j = order[(k + 1) % 3]
        width = (items[j].start - items[i].start) % 360
        text = " ".join(item.text for item in items[i:j] if j > i) or " ".join(item.text for item in items[i:] + items[:j])
        out.append(Stretch(f"U{k + 1}", items[i].start, width, text))
    return out


def describe(sections: dict[str, sources.Text], stretches: list[Stretch], mode: str, step: float) -> str:
    pieces = "whole items" if mode == "whole" else f"runs of >= {MIN_RUN} units of an item"
    lines = [f"rings {RINGS}; pieces: {pieces} inside the arc; words of >= {MIN_UNITS} units, a leading q dropped; shifts every {step} degrees"]
    for s in stretches:
        lines.append(f"  {s.name}: from {s.start:.2f} degrees, width {s.width:.2f}, {len(window_pieces(s.start, s.width))} readings of pieces: {s.text}")
    for name, text in sections.items():
        words = text.words()
        pages = sorted({word.page for word in words}, key=page_key)
        lines.append(f"  {name}: {len(pages)} pages ({pages[0]} to {pages[-1]}), {len(words)} tokens, {len(section_readings(text))} of >= {MIN_UNITS} units")
    lines.append(f"plant: herbal B with {PLANT_SHARE:.0%} of its tokens replaced by words of 1 or 2 pieces of {PLANT_STRETCH}; seed {SEED}")
    return "\n".join(lines)


def page_key(page: str) -> tuple[int, str]:
    digits = "".join(itertools.takewhile(str.isdigit, page[1:]))
    return int(digits) if digits else 0, page


def section_readings(text: sources.Text) -> list[tuple[str, ...]]:
    """Every token of >= MIN_UNITS units as the strings it reads as in the wheel's letters, a leading q dropped."""
    out: list[tuple[str, ...]] = []
    for word in text.words():
        if len(word.units) < MIN_UNITS:
            continue

        out.append(tuple(dict.fromkeys(drop_q("".join(reading)) for reading in word.readings())))
    return out


def drop_q(reading: str) -> str:
    return reading[1:] if reading.startswith("q") else reading


def shifts(step: float) -> list[float]:
    return [(i * step) % 360 for i in range(round(360 / step))]


PIECES = "runs"


def window_pieces(lo: float, width: float) -> frozenset[str]:
    """Readings of every piece of RINGS lying inside [lo, lo + width]: runs of >= MIN_RUN units, or whole items (PIECES)."""
    out: set[str] = set()
    for ring in RINGS:
        for item in wheel.glyphs(ring):
            units = item.units
            spans = [(0, len(units))] if PIECES == "whole" else [(i, j) for i in range(len(units)) for j in range(i + MIN_RUN, len(units) + 1)]
            for i, j in spans:
                if inside(units[i].start, units[j - 1].end, lo, width):
                    out.update(unit_readings(units[i:j]))
    return frozenset(out)


def inside(start: float, end: float, lo: float, width: float) -> bool:
    """An arc from start to end (clockwise) lies inside the window from lo of the given width."""
    a = (start - lo) % 360
    b = (end - lo) % 360
    return a <= width and b <= width and a <= b


def unit_readings(units: tuple[wheel.Unit, ...]) -> list[str]:
    """The strings a run of units reads as, every alternative of every unit (capped at MOST_READINGS)."""
    choices = [["".join(alternative) for alternative in unit.readings] for unit in units]
    return ["".join(parts) for parts in itertools.islice(itertools.product(*choices), MOST_READINGS)]


def composed(readings: tuple[str, ...], pieces: frozenset[str]) -> bool:
    """Does any reading of the word read as one piece, or as two pieces one after the other?"""
    return composition(readings, pieces) is not None


def composition(readings: tuple[str, ...], pieces: frozenset[str]) -> str | None:
    for reading in readings:
        if reading in pieces:
            return reading
        for k in range(1, len(reading)):
            if reading[:k] in pieces and reading[k:] in pieces:
                return f"{reading[:k]} + {reading[k:]}"
    return None


def plant_words(herbal: list[tuple[str, ...]], pieces: frozenset[str], rng: random.Random) -> list[tuple[str, ...]]:
    """The herbal's tokens with PLANT_SHARE of them replaced by a random word of 1 or 2 pieces of the stretch."""
    words = list(herbal)
    pool = sorted(pieces)
    for index in rng.sample(range(len(words)), round(PLANT_SHARE * len(words))):
        words[index] = ("".join(rng.choice(pool) for _ in range(rng.choice((1, 2)))),)
    return words


def deal_z(rows: list[control.Row], flags: dict[str, list[bool]], stretch: str, rng: random.Random) -> None:
    """Null (b): the words dealt between the sections at the real stretch; every section's row gets z deal."""
    names = list(flags)
    sizes = [len(flags[name]) for name in names]
    pooled = [flag for name in names for flag in flags[name]]
    dealt: dict[str, list[float]] = {name: [] for name in names}
    for _ in range(DEALS):
        rng.shuffle(pooled)
        at = 0
        for name, size in zip(names, sizes):
            dealt[name].append(sum(pooled[at : at + size]) / size)
            at += size
    for name in names:
        row = next(r for r in rows if r.name == f"{name} | {stretch}")
        mean = statistics.fmean(dealt[name])
        sd = statistics.stdev(dealt[name])
        row.values["z deal"] = (float(row.values["share"]) - mean) / sd if sd else float("nan")


def qo_words(baths: sources.Text, readings: list[tuple[str, ...]], pieces: frozenset[str], shifted: list[frozenset[str]]) -> str:
    """The baths' q words against the others at U3: the share composed, each against the shifts of U3's width."""
    kept = [word for word in baths.words() if len(word.units) >= MIN_UNITS]
    is_q = [word.written.startswith("q") for word in kept]
    lines = [f"\nqo- words of the baths at U3: {sum(is_q)} of {len(kept)} tokens begin with q (the q dropped before composing)"]
    for label, pick in (("q words", True), ("other words", False)):
        chosen = [word for word, q in zip(readings, is_q) if q == pick]
        real = sum(composed(word, pieces) for word in chosen) / len(chosen)
        over = [sum(composed(word, other) for word in chosen) / len(chosen) for other in shifted]
        z = (real - statistics.fmean(over)) / statistics.stdev(over)
        rank = 1 + sum(x > real for x in over)
        lines.append(f"  {label}: composed {real:.4f} of {len(chosen)}; shifts mean {statistics.fmean(over):.4f} sd {statistics.stdev(over):.4f}, z {z:+.2f}, rank {rank} of {len(over) + 1}")
    return "\n".join(lines)


def for_the_eyes(text: sources.Text, readings: list[tuple[str, ...]], pieces: frozenset[str], label: str) -> str:
    """The most frequent words composed from the stretch, with the pieces that compose them."""
    kept = [word for word in text.words() if len(word.units) >= MIN_UNITS]
    counts: dict[str, int] = {}
    how: dict[str, str] = {}
    for word, reading_set in zip(kept, readings):
        split = composition(reading_set, pieces)
        if split is None:
            continue

        counts[word.written] = counts.get(word.written, 0) + 1
        how[word.written] = split
    lines = [f"\nfor the eyes: {label}, words composed from the stretch, most frequent first ({len(counts)} types)"]
    for written, n in sorted(counts.items(), key=lambda item: (-item[1], item[0]))[:SHOW_WORDS]:
        lines.append(f"  {written:12} x{n:<4} = {how[written]}")
    return "\n".join(lines)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--step", type=float, default=STEP, help="shift of the null windows in degrees")
    parser.add_argument("--pieces", choices=("runs", "whole"), default="runs", help="runs of units of an item, or whole items only")
    args = parser.parse_args()
    global PIECES
    PIECES = args.pieces
    return args


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
