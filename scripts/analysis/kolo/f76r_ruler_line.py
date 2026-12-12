"""
Where the ruler (or the thread) of the wheel of f57v has to stand to spell the words qokeey qokey qokeed okedy, the
line RemoteFox picked (26 Oct 2026; f76r.3, hand 2), and how far the ruler and the discs move from one word to the next.
A description, no verdict: the test against a shuffled wheel comes later (how it should look: the end of the run).

Question  Which positions of one ruler line (theta and theta + 180 across every ring) cut out pieces that spell
          the word: the whole item or the half before or after the line, at most MOST pieces of different items?
          And do neighbouring words come from near positions (a small move of the ruler, a small turn of a disc)?
Data      the line through box.sources (f76r is not among the pages he has read: ZL, the source in the banner),
          every reading of a word in the canon; the wheel and the arc of every unit: box.sources.wheel.glyphs
          (scripts/f57v_glyph_angles.py), the discs and the pieces: box.wheel.
Discs     12|34 in detail (rings 1 and 2 with dairal stand, rings 3 and 4 with the centre turn as one disc); every
          layout of box.wheel.LAYOUTS in the summary. The turns are absolute against the reference disc, so stacked
          and independent discs give the same placements; the steps differ only for three discs and more.
Step      box.wheel.step_between: |change of theta| + sum over discs of |change of their turn|, the smallest over all
          placements of both words; a disc a word draws nothing from stands wherever the step needs it.
Picture   data/f57v_ruler.png: the scan with the transliteration (images/teorie/f57v_kolo_sken_s_prepisem.jpg) with
          the ruler of two placements drawn over it; where the inner disc is turned, the line over rings 3, 4 and
          the centre is drawn at theta - turn, where it falls on the disc as the scan shows it.
Changes   30 Oct 2026 (battery, phase 3a): run(sources) for the battery, the line from the battery's setting
          (transcription and alphabet); the battery draws no picture, main() does.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/f76r_ruler_line.py > f76r_ruler_line_run.txt
"""

from __future__ import annotations

import math
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont
from box import wheel
from box import result
from box import sources
from box.sources import paths
from box.wheel import compose
from box.sources.wheel import INK_BANDS

COST = "light"
PAGE = "f76r"
LOCUS = "f76r.3"
WORDS = ("qokeey", "qokey", "qokeed", "okedy")
LAYOUT = "12|34"
MOST = 2
MORE = 3
SHOWN = 12
CLOSEST = 5
CLICK = sources.wheel.CLICK
OVERLAID = paths.ROOT / "images" / "teorie" / "f57v_kolo_sken_s_prepisem.jpg"
PICTURE = paths.DATA / "f57v_ruler.png"
OUTER = 1340
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
COLOURS = ("#e6007e", "#00a651")
PALETTE = 256


def main() -> None:
    state, found, _, _ = placed(sources.using())
    drawn(state, found)


def run(setting: sources.Sources) -> result.Result:
    """The battery: per word the placements of at most two pieces, per pair of neighbours the smallest step."""
    state, found, words, banner = placed(setting)
    discs = len(state.groups)
    numbers = [result.Number(f"placements {word.written}", len(found[word.written]), "", f"postavení pravítka pro `{word.written}` (nejvýš {MOST} kusy)") for word in words]
    steps = []
    for a, b in zip(words, words[1:]):
        totals = [compose.step_between(x, y, discs)[0] for x in found[a.written] for y in found[b.written]]
        smallest = min(totals) if totals else float("nan")
        steps.append(f"`{a.written}` → `{b.written}` {result.czech(smallest)}°")
        numbers.append(result.Number(f"step {a.written} {b.written}", smallest, "°", f"nejmenší krok `{a.written}` → `{b.written}`"))
    counts = " / ".join(str(len(found[word.written])) for word in words)
    return result.Result(
        name="f76r_ruler_line",
        title="Pravítko kola na řádku f76r.3",
        question="Kde musí stát pravítko kola f57v, aby vyřízlo slova `qokeey qokey qokeed okedy` (f76r.3), a jak daleko se pohne mezi sousedními slovy?",
        sentence=f"Postavení pravítka (rozložení disků {LAYOUT}, nejvýš {MOST} kusy různých položek) na slova {', '.join(f'`{w}`' for w in WORDS)}: {counts}; nejmenší kroky mezi sousedy: {'; '.join(steps)} (cvaknutí řady {result.czech(CLICK)}°).",
        numbers=tuple(numbers),
        null="žádná; test proti zamíchanému kolu je popsaný ve výpisu, nepočítá se",
        check=result.Check(None, "žádná, popis jednoho řádku."),
        verdict=result.DESCRIPTION,
        reads="všechna čtení slov řádku f76r.3 v abecedě kola, oblouky jednotek kola box.sources.wheel",
        banner=banner,
    )


def placed(setting: sources.Sources) -> tuple[wheel.Wheel, dict[str, list[compose.Placement]], list[sources.Word], str]:
    """The line's words, the placements of every word with at most MOST pieces and the printout of the steps."""
    line = next(found for found in setting.page(PAGE).lines() if found[0].locus == LOCUS)
    words = [word for word in line if word.written in WORDS]
    glyphs = sources.wheel.glyph_rings()
    banner = sources.banner(line[0], *[item for found in glyphs.values() for item in found])
    print(banner)
    print(f"{LOCUS} (hand {line[0].hand}, reading {line[0].source.reading}): " + " ".join(f"[{word.written}]" if word in words else word.written for word in line))

    state = wheel.Wheel(LAYOUT)
    ruler_pieces = wheel.pieces(state)
    thread_pieces = wheel.pieces(state, (wheel.FRONT,))
    print(f"\n{state.describe()}; {len(ruler_pieces)} pieces a ruler can cut out, {len(thread_pieces)} a thread")
    found = {}
    more = {}
    for word in words:
        readings = word.readings()
        found[word.written] = wheel.placements(readings, ruler_pieces, MOST)
        more[word.written] = wheel.placements(readings, ruler_pieces, MORE)
        threads = wheel.placements(readings, thread_pieces, MOST)
        print(f"\n## {word.written}: readings {', '.join(''.join(reading) for reading in readings)}")
        print(f"ruler, at most {MOST} pieces: {len(found[word.written])} placements; at most {MORE}: {len(more[word.written])}; thread, at most {MOST}: {len(threads)}")
        for placement in found[word.written][:SHOWN]:
            print("  " + placement.describe())
        if len(found[word.written]) > SHOWN:
            print(f"  ... {len(found[word.written]) - SHOWN} more")
        if not found[word.written]:
            print(f"  none of {MOST} pieces; of {MORE}:")
            for placement in more[word.written][:SHOWN]:
                print("  " + placement.describe())

    print_steps(words, found, more, len(state.groups))
    print_layouts(words)
    print_null()
    return state, found, words, banner


def print_steps(words: list[sources.Word], found: dict[str, list[compose.Placement]], more: dict[str, list[compose.Placement]], discs: int) -> None:
    print(f"\n## Steps between neighbouring words (layout {LAYOUT}; a click of the row is {CLICK:.2f} degrees)")
    for first, second in zip(words, words[1:]):
        steps = sorted(((compose.step_between(a, b, discs), a, b) for a in found[first.written] for b in found[second.written]), key=lambda step: step[0])
        pieces = MOST
        if not steps:
            pieces = MORE
            steps = sorted(((compose.step_between(a, b, discs), a, b) for a in more[first.written] for b in more[second.written]), key=lambda step: step[0])
            print(f"{first.written} -> {second.written}: one of the words has no placement of {MOST} pieces; with at most {MORE}:")
        within = sum(total <= CLICK for (total, _, _), _, _ in steps)
        print(f"{first.written} -> {second.written}: {len(steps)} pairs of placements of at most {pieces} pieces, {within} within one click; the closest:")
        for (total, theta, turns), a, b in steps[:CLOSEST]:
            print(f"  step {total:6.2f}: ruler {theta:+7.2f}, inner disc {turns[1]:+7.2f}")
            print(f"     {a.describe()}")
            print(f"  -> {b.describe()}")


def print_layouts(words: list[sources.Word]) -> None:
    print(f"\n## Every layout of the discs: placements of at most {MOST} pieces per word, and the smallest step between neighbours")
    print(f"{'layout':<10}" + "".join(f"{word.written:>9}" for word in words) + "".join(f"{a.written + '>' + b.written:>15}" for a, b in zip(words, words[1:])))
    for layout in wheel.LAYOUTS:
        state = wheel.Wheel(layout)
        available = wheel.pieces(state)
        found = {word.written: wheel.placements(word.readings(), available, MOST) for word in words}
        steps = []
        for a, b in zip(words, words[1:]):
            totals = [compose.step_between(x, y, len(state.groups))[0] for x in found[a.written] for y in found[b.written]]
            steps.append(f"{min(totals):>15.2f}" if totals else f"{'-':>15}")
        print(f"{layout:<10}" + "".join(f"{len(found[word.written]):>9}" for word in words) + "".join(steps))


def print_null() -> None:
    print("""
## The test that comes next (not run here)
Statistic   for a line of words: how many words have a placement of at most two pieces, and the smallest steps
            between neighbours (the sum over the line, and how many within one click).
Zero        the same statistic, the same code, on wheels that keep everything but the alignment of the rings:
            (a) every ring turned by its own random angle (rings of one disc together), many draws;
            (b) the items of every ring shuffled among the places of that ring, their arcs kept (a word longer
                than the arc it lands on squeezed to it, the units by their measured widths);
            and on lines that keep the words but not their order: the same words in random order, and random
            runs of four words of the same hand with the same lengths.
Near        a step within one click of the row (360 / 68 = 5.29 degrees), as a scribe moving the ruler by the
            next sign; reported against the share of random pairs of placements within one click.
Control     a line written with the wheel: words spelled by pieces of the ruler at positions that move by small
            steps, with local slips of the scribe; it has to come out near, the shuffled wheel not.
Also        the 3-piece and thread variants, and every layout of the discs: a count over many variants is a
            search and needs its zero over the same search.""")


def drawn(state: wheel.Wheel, found: dict[str, list[compose.Placement]]) -> None:
    """The scan with the transliteration and the ruler of two placements over it."""
    shown = [("okeey | okey", 202.3, 0.0)]
    mixed = [placement for placement in found[WORDS[1]] if placement.arc(0) and placement.arc(1)]
    if mixed:
        theta = middle(mixed[0].arc(0))
        shown.append((f"{WORDS[1]}: " + " + ".join(piece.describe() for piece in mixed[0].pieces), theta, theta - middle(mixed[0].arc(1))))

    picture = Image.open(OVERLAID).convert("RGB")
    scale = picture.width / (2 * OUTER)
    pen = ImageDraw.Draw(picture)
    font = ImageFont.truetype(FONT, 26)
    middle_point = (picture.width / 2, picture.height / 2)
    inner_edge = INK_BANDS[2][0] * scale - 8
    for (label, theta, turn), colour in zip(shown, COLOURS):
        for angle in (theta, theta + 180):
            pen.line((point(middle_point, inner_edge, angle), point(middle_point, OUTER * scale, angle)), fill=colour, width=5)
            pen.line((middle_point, point(middle_point, inner_edge, angle - turn)), fill=colour, width=5)
        pen.text((20, 20 + 36 * shown.index((label, theta, turn))), f"theta {theta:.1f}, inner disc turned {turn:+.1f}: {label}", fill=colour, font=font)
    picture.quantize(PALETTE).save(PICTURE, optimize=True)
    print(f"\npicture {paths.relative(PICTURE)}: " + "; ".join(f"theta {theta:.2f}, inner disc {turn:+.2f} ({label})" for label, theta, turn in shown))


def point(centre: tuple[float, float], radius: float, angle: float) -> tuple[float, float]:
    return centre[0] + radius * math.sin(math.radians(angle)), centre[1] - radius * math.cos(math.radians(angle))


def middle(arc: tuple[float, float]) -> float:
    return ((arc[0] + arc[1]) / 2) % 360


if __name__ == "__main__":
    main()
