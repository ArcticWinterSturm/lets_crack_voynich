"""
A small wheel of f57v for one word: the discs at their turns, the beaks, the thread, the pieces the word copies in red
and arrows from every piece to the word (RemoteFox 8 Nov 2026: "chci script co bude kreslit maly kola a na nich
cervene zvyraznovat ty operace ... natoceni prstence, zobacky, nit, nejaky sipky co se kde opisuje. ne cely radky,
ale treba slovo konkretni, jak se vlastne opisuje, jak je kolo nastaveny a tak").

Input   a setting (Setting, the TOML body of a ```kolo``` block, keys in Czech as in the registers of the project):
          slovo        the word, an EVA spelling read by the canon (box.wheel.envelope.decompose_spellings);
          seskupeni    the grouping of the discs (box.wheel.disc), "12|34" when left out;
          natoceni     one turn per turning disc in degrees clockwise (box.wheel.thread: delta = the middle of a place
                       of the row minus 308.55; -24 aims the beak at 171 q4), [0] when left out, or "auto";
          zobacek      instead of natoceni, where the beak of every turning disc points, as places of the row
                       ("170 q4" or ["170 q4", "k q2"]): each disc turned so that its beak stands on the middle of
                       the place (thread.turn_of); only while the row stands (12|34, 12|3|4);
          rezy         the cuts allowed: "wlr" (whole, left, right; default), "wlri", "all" (thread.VARIANTS);
          dva_kusy     kinds of two pieces of one item at one position of the thread (thread.SAME_ITEM), none by default;
          kusy         optional, the pieces the word must take, each "letters = r<ring> <item> <cut>" as
                       Composition.describe writes them ("qok = r1 qokar left"); without it the solver's first
                       solution with the fewest positions is drawn;
          slovo        may hold more words separated by spaces (drawn on one wheel, the thread may stay across them);
          barvy        optional, a colour per word (COLOURS names or matplotlib colours), red for all by default;
          barvy_kusu   optional, a colour per piece ("letters = r<ring> <item> <cut>" = colour), over its word's;
          lokus        optional, where the word stands (only written into the title);
          popisek      optional, the caption under the picture on the page.
        Nothing about the thread is typed in: the solver (readers.advance) finds the fewest positions of the thread
        that spell the word at the turns, with the pieces under each and the arc of the thread that holds them.
Picture left the wheel from above: the four rings, the centre and dairal as the arcs of their glyphs at the turns of
        their discs (the scale of radii as on the scan), the zero line (beak) of every turned disc and its drawn
        place dashed, the turn as an arrow, the thread as a line from the centre (the arc that holds the pieces
        shaded), the copied glyphs in red. Right, one strip per position of the thread: the glyphs of every ring
        within WINDOW degrees of the thread, as they stand after the turn, the items as boxes, the thread as a
        vertical line, the copied glyphs red. Below them the word cut into its pieces, an arrow from every piece on
        the strip to its letters, under each piece where it comes from and what the cut is.
Words   (RemoteFox 8 Nov 2026: "nastavit pro me presny uhel je tezky, nastavit zobacek na pismeno easy") a setting
        is said the way a person makes it, by glyphs and not by degrees (Beak, pointed_text): the beak of every
        turned disc on a place of the row and the glyph of r1 above it (on the disc that carries the row, its
        start on a glyph of r1), the thread over a place of the row and a glyph of every ring; off the middle of a
        glyph in quarters of the step to its neighbour, on its edge, or between two (thread.point_at). The degrees
        stay only in brackets in the legend.

Run from the repo root (a picture alone; the page draws its pictures by scripts/tools/loupani_obalky.py):
  PYTHONPATH=scripts ~/voynich_venv/bin/python3 scripts/figures/thread_word_figure.py <block.toml> <out.png>
"""

from __future__ import annotations

import io
import re
import sys
import math
import tomllib
import argparse
from pathlib import Path
from dataclasses import field
from dataclasses import replace
from dataclasses import dataclass

import matplotlib

matplotlib.use("Agg")

from PIL import Image
from matplotlib import pyplot
from matplotlib.patches import Wedge
from matplotlib.patches import Rectangle
from matplotlib.patches import FancyArrowPatch
from matplotlib.patches import ConnectionPatch

from box.wheel import thread
from box.wheel import readers
from box.wheel import envelope
from box.sources import wheel as data
from box.wheel.disc import disc_rings

AUTO = "auto"
KEYS = {"slovo", "seskupeni", "natoceni", "zobacek", "rezy", "dva_kusy", "kusy", "barvy", "barvy_kusu", "lokus", "popisek", "jmeno"}
WINDOW = 13.0
DPI = 100
WIDTH = 11.5
ROW_HEIGHT = 0.36
WORD_HEIGHT = 1.45
MIN_HEIGHT = 5.0
COLUMNS = (1.0, 1.55)
MARGIN = 0.01
WSPACE = 0.12
MIN_SLOT = 2.6
EDGE = 0.45
PALETTE = 64
LABEL_SIZE = 7.5
SPAN = 30.0
PLUS = 1.7
GAP = 3.0
ROW_STEP = 2.6
WORD_ROW_HEIGHT = 1.25
LIMIT = 1480
THREAD_LABEL = 105
TITLE_WIDTH = 150
LEGEND_WIDTH = 72
LEGEND_LINE = 11.0
RED = "#d0021b"
INK = "#222222"
GREY = "#b5b5b5"
THREAD = "#d0021b"
DISC_TINTS = ("#f4f1ea", "#e3eef9", "#e6f3e3", "#f8e9e1")
DISC_EDGES = ("#8a7f6a", "#2f6db5", "#3a8a35", "#b5582f")
RING_NAMES = {1: "r1", 2: "řada", 3: "r3", 4: "r4", data.CENTRE_RING: "střed", data.OUTSIDE_RING: "dairal"}
RING_ORDER = (data.OUTSIDE_RING, 1, 2, 3, 4, data.CENTRE_RING)
CUT_NAMES = {
    thread.WHOLE: "celá",
    thread.LEFT: "levá část",
    thread.RIGHT: "pravá část",
    thread.SIGN: "jeden znak",
    thread.INNER: "vnitřek",
}
COLOURS = {"červená": RED, "modrá": "#1f5fd1", "zelená": "#1e8a3c", "oranžová": "#e07b00", "fialová": "#8a2bb5"}
NUMBERED = re.compile(r"@(\d+);")
SIGN_NAMES = {"1171": "171'"}
CENTRE_RADIUS = 505


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    parser.add_argument("block", type=Path, help="TOML file with the body of a kolo block")
    parser.add_argument("out", type=Path, help="the PNG to write")
    args = parser.parse_args()

    setting = Setting.parse(tomllib.loads(args.block.read_text(encoding="utf-8")))
    solution = solve(setting)
    print(solution.describe())
    draw(solution, args.out)
    print(f"wrote {args.out}")


@dataclass(frozen=True)
class Setting:
    """The setting of one picture (the module, Input); turns None = computed from the pieces (natoceni = "auto")."""

    words: tuple[str, ...]
    grouping: str = "12|34"
    turns: tuple[float, ...] | None = (0.0,)
    cuts: str = "wlr"
    same: frozenset[str] = thread.CLEAN
    pieces: tuple[tuple[str, str], ...] = ()
    colours: tuple[str, ...] = (RED,)
    piece_colours: tuple[tuple[tuple[str, str], str], ...] = ()
    locus: str = ""
    caption: str = ""
    name: str = ""

    @classmethod
    def parse(cls, block: dict) -> Setting:
        unknown = set(block) - KEYS
        if unknown:
            raise ValueError(f"kolo block: unknown keys {sorted(unknown)} (known: {sorted(KEYS)})")
        if "slovo" not in block:
            raise ValueError("kolo block: the word (slovo) is missing")

        words = tuple(block["slovo"].split())
        grouping = block.get("seskupeni", "12|34")
        turning = len(disc_rings(grouping)) - 1
        turns = turns_of_block(block, grouping)
        if turns is not None and len(turns) != turning:
            raise ValueError(f"kolo block {block['slovo']}: {grouping} has {turning} turning discs, {len(turns)} given")
        if turns is None and len(words) != 1:
            raise ValueError(f"kolo block {block['slovo']}: natoceni = \"{AUTO}\" works for one word only")
        cuts = block.get("rezy", "wlr")
        if cuts not in thread.VARIANTS:
            raise ValueError(f"kolo block {block['slovo']}: rezy {cuts!r} not in {sorted(thread.VARIANTS)}")
        same = frozenset(block.get("dva_kusy", []))
        if not same <= set(thread.SAME_ITEM):
            raise ValueError(f"kolo block {block['slovo']}: dva_kusy {sorted(same)} not within {thread.SAME_ITEM}")

        return cls(
            words=words,
            grouping=grouping,
            turns=turns,
            cuts=cuts,
            same=same,
            pieces=tuple(parse_piece(piece) for piece in block.get("kusy", [])),
            colours=tuple(COLOURS.get(colour, colour) for colour in block.get("barvy", [RED])),
            piece_colours=tuple((parse_piece(piece), COLOURS.get(colour, colour)) for piece, colour in block.get("barvy_kusu", {}).items()),
            locus=block.get("lokus", ""),
            caption=block.get("popisek", ""),
            name=block.get("jmeno", ""),
        )

    @property
    def text(self) -> str:
        return " ".join(self.words)

    def colour_of(self, word: int) -> str:
        return self.colours[word % len(self.colours)]

    def colour_of_piece(self, piece: Piece) -> str:
        return dict(self.piece_colours).get((piece.letters, piece.spot.label()), self.colour_of(piece.word))

    def turn_of(self, ring: int) -> float:
        disc = thread.ring_disc(self.grouping)[ring]
        return 0.0 if disc == 0 else self.turns[disc - 1]


def turns_of_block(block: dict, grouping: str) -> tuple[float, ...] | None:
    """The turns a block gives: natoceni in degrees, or zobacek as places of the row the beaks stand on; None = auto."""
    if "zobacek" not in block:
        given = block.get("natoceni", [0.0] * (len(disc_rings(grouping)) - 1))
        return None if given == AUTO else tuple(float(turn) for turn in given)
    if "natoceni" in block:
        raise ValueError(f"kolo block {block['slovo']}: natoceni and zobacek both given, one of them")
    if thread.ring_disc(grouping)[data.ROW_RING] != 0:
        raise ValueError(f"kolo block {block['slovo']}: zobacek aims at the row, which turns itself in {grouping}; use natoceni")

    named = block["zobacek"]
    return tuple(thread.turn_of(thread.row_place_named(name)) for name in ([named] if isinstance(named, str) else named))


def parse_piece(text: str) -> tuple[str, str]:
    """'qok = r1 qokar left' -> ('qok', 'r1 qokar left') (the letters as envelope.render writes them, Spot.label)."""
    letters, sep, label = text.partition("=")
    if not sep:
        raise ValueError(f"kolo block: piece {text!r} is not 'letters = r<ring> <item> <cut>'")
    return letters.strip(), " ".join(label.split())


@dataclass(frozen=True)
class Piece:
    """One piece: the word it belongs to, its letters, the spot it is cut from, the position of the thread it is under."""

    word: int
    letters: str
    spot: thread.Spot
    position: int


@dataclass(frozen=True)
class Solution:
    """
    The setting with its turns (computed ones filled in), the words as spelled, the pieces in order, the arc of the
    thread at every position, the number of solutions with as few positions and the pieces of the others.
    """

    setting: Setting
    spelled: tuple[str, ...]
    pieces: tuple[Piece, ...]
    threads: tuple[thread.Arc, ...]
    alternatives: int = 1
    others: tuple[str, ...] = field(default=())

    def describe(self) -> str:
        lines = [f"{self.setting.text}: {len(self.threads)} position(s) of the thread at {self.setting.grouping} {list(self.setting.turns)}, {self.alternatives} solution(s) with as few"]
        lines += [f"  {beak.legend()}" for beak in beaks(self.setting)]
        for k, arc in enumerate(self.threads):
            pieces = " + ".join(f"{p.letters}({p.spot.label()})" for p in self.pieces if p.position == k)
            lines.append(f"  thread {k + 1}: {arc[0]:.2f}..{arc[1]:.2f} deg, {thread_text(self.setting, arc_middle(arc))}: {pieces}")
        lines += [f"  other: {other}" for other in self.others]
        return "\n".join(lines)


def solve(setting: Setting) -> Solution:
    """
    The fewest positions of the thread that spell the words in order at the setting's turns (readers.advance; the
    thread may stay across a word boundary), restricted to the setting's pieces when it names them; the first
    solution is drawn, the others are listed. Turns "auto" are computed first (turns_for).
    """
    if setting.turns is None:
        setting = replace(setting, turns=turns_for(setting))
    wanted = set(setting.pieces)

    def only(variant: envelope.Variant, start: int, end: int, spot: thread.Spot) -> bool:
        return (envelope.render(variant.letters[start:end]), spot.label()) in wanted

    variants = [envelope.decompose_spellings((word,), rings=thread.RINGS) for word in setting.words]
    states = readers.start_states()
    for k, word in enumerate(setting.words):
        states = readers.advance(states, variants[k], setting.grouping, setting.turns, thread.VARIANTS[setting.cuts], word=k, keep_path=True, only=only if wanted else None, same=setting.same)
        if not states.states:
            raise ValueError(f"{word} ({setting.text}) cannot be spelled at {setting.grouping} {list(setting.turns)} with cuts {setting.cuts} and pieces {setting.pieces or 'any'}")

    solutions = [solution_of(setting, variants, state.path) for state in states.states]
    others = tuple(" + ".join(f"{p.letters}({p.spot.label()})" for p in other.pieces) for other in solutions[1:])
    return replace(solutions[0], alternatives=len(solutions), others=others)


def turns_for(setting: Setting) -> tuple[float, ...]:
    """
    Turns at which the word's composition with the fewest pieces (the setting's pieces, when it names them) lies
    under one thread: the thread through the middle of the common interval of the first disc it uses, every other
    disc turned so that the middle of its common interval (Composition.discs) lies under it; a disc the word does
    not use stays.
    """
    wanted = set(setting.pieces)
    found = []
    for variant in envelope.decompose_spellings(setting.words, rings=thread.RINGS):
        for composition in thread.compositions(variant, thread.VARIANTS[setting.cuts], groupings=(setting.grouping,), same=setting.same):
            named = {(envelope.render(variant.letters[a:b]), spot.label()) for (a, b), spot in zip(zip(composition.bounds, composition.bounds[1:]), composition.spots)}
            discs = composition.discs(setting.grouping)
            if discs is None or (wanted and named != wanted):
                continue
            found.append((composition.size, discs))
    if not found:
        raise ValueError(f"{setting.text}: no composition under one thread at {setting.grouping} with pieces {setting.pieces or 'any'}")

    _, discs = min(found, key=lambda entry: entry[0])
    theta = arc_middle(next(arc for arc in discs if arc is not None))
    return tuple(0.0 if arc is None else round(thread.signed(theta - arc_middle(arc)), 2) for arc in discs[1:])


def solution_of(setting: Setting, variants: list[tuple[envelope.Variant, ...]], path: tuple) -> Solution:
    pieces = []
    spelled = {}
    for (word, number, start, end, spot), _new in path:
        letters = variants[word][number].letters
        spelled[word] = envelope.render(letters)
        position = sum(new for _, new in path[: len(pieces) + 1]) - 1
        pieces.append(Piece(word, envelope.render(letters[start:end]), spot, position))

    threads = tuple(position["theta"] for position in readers.positions(path, setting.grouping, setting.turns))
    return Solution(setting, tuple(spelled[k] for k in sorted(spelled)), tuple(pieces), threads)


def draw(solution: Solution, out: Path) -> None:
    """The picture of the module (Picture) into a PNG."""
    setting = solution.setting
    count = len(solution.threads)
    strip_heights = [ROW_HEIGHT * len(strip_rows(setting, arc_middle(arc))) + 0.45 for arc in solution.threads]
    rows = word_rows(solution, word_panel_width() / (SPAN + 0.8))
    word_height = WORD_HEIGHT + WORD_ROW_HEIGHT * (len(rows) - 1)
    height = max(MIN_HEIGHT, sum(strip_heights) + word_height + 0.55 + 0.3 * count)
    figure = pyplot.figure(figsize=(WIDTH, height), dpi=DPI)
    grid = figure.add_gridspec(count + 1, 2, width_ratios=COLUMNS, height_ratios=[*strip_heights, word_height], left=MARGIN, right=1 - MARGIN, top=1 - 0.5 / height, bottom=0.02, wspace=WSPACE, hspace=0.32)
    wheel_axes = figure.add_subplot(grid[:, 0])
    strips = [figure.add_subplot(grid[k, 1]) for k in range(count)]
    word_axes = figure.add_subplot(grid[count, 1])

    heading = title(setting, solution)
    figure.suptitle(heading, fontsize=min(11.0, 11.0 * TITLE_WIDTH / len(heading)), x=0.01, ha="left", y=1 - 0.12 / height)
    draw_wheel(wheel_axes, setting, solution)
    anchors = [draw_strip(strips[k], setting, solution, k) for k in range(count)]
    draw_word(word_axes, solution, rows, anchors, strips)

    buffer = io.BytesIO()
    figure.savefig(buffer, dpi=DPI, format="png")
    pyplot.close(figure)
    out.parent.mkdir(parents=True, exist_ok=True)
    Image.open(buffer).convert("RGB").quantize(colors=PALETTE).save(out, optimize=True)


def word_panel_width() -> float:
    """The width of the word panel in points, from the grid of draw (two columns COLUMNS apart by WSPACE)."""
    inner = WIDTH * (1 - 2 * MARGIN) / (1 + WSPACE / 2)
    return inner * COLUMNS[1] / sum(COLUMNS) * 72


def title(setting: Setting, solution: Solution) -> str:
    where = f" ({setting.locus})" if setting.locus else ""
    found = beaks(setting)
    noun = "zobáček" if len(found) == 1 else "zobáčky"
    positions = len(solution.threads)
    threads = "poloha" if positions == 1 else "polohy" if positions < 5 else "poloh"
    return f"{setting.text}{where}   ·   disky {setting.grouping}, {noun}: {'; '.join(beak.title() for beak in found)}   ·   {positions} {threads} niti"


@dataclass(frozen=True)
class Beak:
    """
    The beak of a turned disc (the triangle on its line of the start) the way a person sets it: the disc's rings, its
    turn, where the beak points (a place of the row; on the disc that carries the row, its start on a glyph of r1)
    and the glyph of r1 above the beak (None when it points at r1 itself).
    """

    rings: tuple[int, ...]
    turn: float
    aims: thread.Pointed
    above: thread.Pointed | None

    @property
    def names(self) -> str:
        return ", ".join(RING_NAMES[ring] for ring in self.rings if ring in RING_NAMES)

    def title(self) -> str:
        if self.above is None:
            return f"začátek řady {pointed_text(self.aims, 'na r1 ')}"
        return f"{self.names} {pointed_text(self.aims, 'na ')}"

    def legend(self) -> str:
        if self.above is None:
            return f"▲ {self.names}: začátek řady (o q1) {pointed_text(self.aims, 'na r1 ')}   ({degrees(self.turn)})"
        return f"▲ {self.names}: zobáček {pointed_text(self.aims, 'na ')}, nad ním r1 {pointed_text(self.above)}   ({degrees(self.turn)})"

    def short(self) -> str:
        """For the label of a strip: the glyph it points at, ≈ when off its middle."""
        near = "" if self.aims.centred else "≈"
        prefix = "r1 " if self.above is None else ""
        return f"▲{prefix}{near}{glyph_name(self.aims.ring, self.aims.place, self.aims.glyph, item=False)}"


def beaks(setting: Setting) -> list[Beak]:
    """The beak of every turned disc of the setting (Beak), in the order of the discs."""
    found = []
    row_turn = setting.turn_of(data.ROW_RING)
    for disc, rings in enumerate(disc_rings(setting.grouping)[1:], 1):
        turn = setting.turns[disc - 1]
        tip = thread.ROW_ZERO + turn
        if data.ROW_RING in rings:
            found.append(Beak(rings, turn, thread.point_at(1, tip), None))
            continue
        found.append(Beak(rings, turn, thread.point_at(data.ROW_RING, tip - row_turn), thread.point_at(1, tip)))
    return found


def thread_text(setting: Setting, angle: float, items: bool = True) -> str:
    """
    What the thread at an angle goes over: a place of the row and a glyph of every other ring, as they stand turned;
    without the names of the items on a strip, which shows them right under it.
    """
    return "přes: " + " · ".join(f"{RING_NAMES[ring]} {pointed_text(thread.point_at(ring, angle - setting.turn_of(ring)), items=items)}" for ring in (2, 1, 3, 4))


def pointed_text(pointed: thread.Pointed, on: str = "", items: bool = True) -> str:
    """
    Where a beak or the thread falls on a ring in words (thread.Pointed), `on` before it ("na "): on a glyph, a quarter
    of the step off it towards its neighbour, on its edge, or between two glyphs (nearer one at a quarter); the
    items of the glyphs named unless `items` is False.
    """
    ring = pointed.ring
    here, there = (pointed.place, pointed.glyph), pointed.neighbour
    shared = items and ring != data.ROW_RING and here[0] == there[0] and len(thread.glyph_item(ring, here[0]).glyphs) > 1
    item = f" ({sign_text(thread.glyph_item(ring, here[0]).text)})" if shared else ""

    def name(key: tuple[int, int]) -> str:
        return glyph_name(ring, *key, item=items and not shared)

    if pointed.centred:
        return f"{on}{name(here)}{item}"
    if pointed.within is None:
        first, second = (there, here) if pointed.quarters < 0 else (here, there)
        nearer = f", blíž {name(here)}" if abs(pointed.quarters) == 1 else ""
        return f"mezi {name(first)} a {name(second)}{item}{nearer}"
    if pointed.within == here and abs(pointed.quarters) == 1:
        return f"{on}{name(here)}{item}, čtvrt místa k {name(there)}"
    edge, other = (here, there) if pointed.within == here else (there, here)
    return f"{on}{name(edge)}{item} u kraje k {name(other)}"


def glyph_name(ring: int, place: int, glyph: int, item: bool = True) -> str:
    """A glyph as a person finds it: a place of the row with its quarter; on another ring the glyph and its item."""
    if ring == data.ROW_RING:
        return thread.row_place(place)
    found = thread.glyph_item(ring, place)
    sign = f"„{sign_text(found.glyphs[glyph].text)}“"
    return f"{sign} ({sign_text(found.text)})" if item and len(found.glyphs) > 1 else sign


def degrees(turn: float) -> str:
    return f"{turn:+g}°".replace("-", "−").replace(".", ",")


def draw_wheel(axes, setting: Setting, solution: Solution) -> None:
    """The wheel from above (the module, Picture, left)."""
    axes.set_aspect("equal")
    axes.axis("off")
    axes.set_xlim(-LIMIT, LIMIT)
    axes.set_ylim(-LIMIT, LIMIT)

    for disc, rings in enumerate(disc_rings(setting.grouping)):
        for ring in rings:
            if ring in data.INK_BANDS:
                inner, outer = data.INK_BANDS[ring]
                axes.add_patch(Wedge((0, 0), outer + 6, 0, 360, width=outer - inner + 12, facecolor=DISC_TINTS[disc % 4], edgecolor="none"))
            if ring == data.CENTRE_RING:
                axes.add_patch(Wedge((0, 0), CENTRE_RADIUS, 0, 360, facecolor=DISC_TINTS[disc % 4], edgecolor="none"))

    copied = copied_glyphs(solution)
    for ring in RING_ORDER:
        turn = setting.turn_of(ring)
        for item in thread.glyph_items(ring):
            for k, glyph in enumerate(item.glyphs):
                colour = copied.get((ring, item.place, k))
                radius = (glyph.inner + glyph.outer) / 2
                arc_line(axes, radius, glyph.start + turn, glyph.end + turn, colour or GREY, 5.5 if colour else 2.2, gap=0.12)

    found = beaks(setting)
    legend = []
    for disc, rings in enumerate(disc_rings(setting.grouping)):
        if disc:
            colour = draw_turn(axes, setting, disc, rings)
            legend += [(line, colour) for line in wrapped(found[disc - 1].legend())]
    legend.append(("čárkovaně: zobáček v kreslené poloze", INK))
    for k, (text, colour) in enumerate(legend):
        axes.annotate(text, (0.0, 0.01), xycoords="axes fraction", xytext=(0, LEGEND_LINE * (len(legend) - 1 - k)), textcoords="offset points", fontsize=8, color=colour, ha="left", va="bottom")

    for k, arc in enumerate(solution.threads):
        middle = arc_middle(arc)
        axes.add_patch(Wedge((0, 0), 1215, 90 - arc[1], 90 - arc[0], facecolor=THREAD, alpha=0.18, edgecolor="none"))
        x, y = point(1250, middle)
        axes.plot([0, x], [0, y], color=THREAD, linewidth=1.4)
        label = f"nit {k + 1}" if len(solution.threads) > 1 else "nit"
        tx, ty = point(1290, middle)
        axes.text(tx, ty, label, color=THREAD, fontsize=9, ha="center", va="center", fontweight="bold")

    for ring in (1, 2, 3, 4):
        x, y = point((data.INK_BANDS[ring][0] + data.INK_BANDS[ring][1]) / 2, 0)
        axes.text(x, y, RING_NAMES[ring], fontsize=7, ha="center", va="center", color=INK, bbox={"boxstyle": "round,pad=0.12", "facecolor": "white", "edgecolor": "none", "alpha": 0.8})


def wrapped(line: str) -> list[str]:
    """A line of the legend longer than LEGEND_WIDTH broken before the glyph of r1 above the beak."""
    head, sep, tail = line.partition(", nad ním ")
    if len(line) <= LEGEND_WIDTH or not sep:
        return [line]
    return [head, f"      nad ním {tail}"]


def draw_turn(axes, setting: Setting, disc: int, rings: tuple[int, ...]) -> str:
    """
    The beak of a turned disc: its drawn zero line dashed, the turned one solid, an arrow between them. Returns the
    colour of the disc (its line of the legend is Beak.legend).
    """
    turn = setting.turns[disc - 1]
    bands = [data.INK_BANDS[ring] for ring in rings if ring in data.INK_BANDS]
    inner = min(band[0] for band in bands) if data.CENTRE_RING not in rings else 0
    outer = max(band[1] for band in bands)
    colour = DISC_EDGES[disc % 4]
    for angle, style in ((thread.ROW_ZERO, "--"), (thread.ROW_ZERO + turn, "-")):
        a, b = point(inner, angle), point(outer + 14, angle)
        axes.plot([a[0], b[0]], [a[1], b[1]], color=colour, linewidth=1.6, linestyle=style)
    tip = point(outer + 14, thread.ROW_ZERO + turn)
    base = (point(outer + 60, thread.ROW_ZERO + turn - 2.0), point(outer + 60, thread.ROW_ZERO + turn + 2.0))
    axes.add_patch(pyplot.Polygon([tip, *base], closed=True, color=colour))
    if abs(turn) > 0.5:
        radius = outer + 34
        head = math.copysign(min(2.5, abs(turn) / 2), turn)
        arc_line(axes, radius, min(thread.ROW_ZERO, thread.ROW_ZERO + turn - head), max(thread.ROW_ZERO, thread.ROW_ZERO + turn - head), colour, 1.3)
        start, end = point(radius, thread.ROW_ZERO + turn - head), point(radius, thread.ROW_ZERO + turn)
        axes.add_patch(FancyArrowPatch(start, end, arrowstyle="-|>", mutation_scale=11, color=colour, linewidth=1.3))
    return colour


def copied_glyphs(solution: Solution) -> dict[tuple[int, int, int], str]:
    """Every copied glyph (ring, item, glyph) to the colour of its word; a later word paints over an earlier one."""
    return {(p.spot.ring, p.spot.place, k): solution.setting.colour_of_piece(p) for p in solution.pieces for k in range(p.spot.glyph_start, p.spot.glyph_end)}


def draw_strip(axes, setting: Setting, solution: Solution, position: int) -> list[tuple[Piece, float, float]]:
    """
    One position of the thread: every ring within WINDOW degrees of it, as it stands after the turn (the module,
    Picture, right). Returns where every piece of this position stands on the strip (its middle x and its row y).
    """
    arc = solution.threads[position]
    centre = arc_middle(arc)
    rows = strip_rows(setting, centre)
    axes.set_xlim(-WINDOW, WINDOW)
    axes.set_ylim(-0.6, len(rows) - 0.4)
    axes.invert_yaxis()
    axes.set_yticks(range(len(rows)))
    axes.set_yticklabels([label for label, _ in rows], fontsize=9)
    axes.set_xticks([])
    for side in ("top", "right", "bottom"):
        axes.spines[side].set_visible(False)

    low, high = thread.signed(arc[0] - centre), thread.signed(arc[1] - centre)
    axes.add_patch(Rectangle((low, -0.6), high - low, len(rows) + 0.2, facecolor=THREAD, alpha=0.13, edgecolor="none"))
    axes.axvline(0, color=THREAD, linewidth=1.3)
    name = f"nit {position + 1}" if len(solution.threads) > 1 else "nit"
    label = f"{name} {thread_text(setting, centre, items=False)}"
    axes.text(-WINDOW, -0.55, label, color=THREAD, fontsize=min(8.0, 8.0 * THREAD_LABEL / len(label)), va="bottom")

    copied = copied_glyphs(solution)
    found: list[tuple[Piece, float, float]] = []
    for y, (_, entries) in enumerate(rows):
        for item, turn, offset in entries:
            draw_item(axes, item, turn, centre, y + offset, copied)
    for piece in solution.pieces:
        if piece.position != position:
            continue
        y = next(y + offset for y, (_, entries) in enumerate(rows) for item, _, offset in entries if item.ring == piece.spot.ring and item.place == piece.spot.place)
        turn = setting.turn_of(piece.spot.ring)
        item = thread.glyph_item(piece.spot.ring, piece.spot.place)
        xs = [letter_x(item, k, turn, centre) for k in range(piece.spot.glyph_start, piece.spot.glyph_end)]
        found.append((piece, sum(xs) / len(xs), y))
    return found


def strip_rows(setting: Setting, centre: float) -> list[tuple[str, list[tuple[data.GlyphItem, float, float]]]]:
    """
    The rows of a strip: per ring the items that meet the window (item, turn, vertical offset); the centre's
    inscriptions overlap in angle, so each gets a sub-row of its own; a ring with nothing in the window is left out.
    """
    rows = []
    of = thread.ring_disc(setting.grouping)
    found = beaks(setting)
    for ring in RING_ORDER:
        turn = setting.turn_of(ring)
        items = [item for item in thread.glyph_items(ring) if meets_window(item, turn, centre)]
        if not items:
            continue
        label = f"{RING_NAMES[ring]} {found[of[ring] - 1].short()}" if of[ring] else RING_NAMES[ring]
        if ring != data.CENTRE_RING:
            rows.append((label, [(item, turn, 0.0) for item in items]))
            continue
        for item in items:
            rows.append((label, [(item, turn, 0.0)]))
    return rows


def meets_window(item: data.GlyphItem, turn: float, centre: float) -> bool:
    lo = thread.signed(item.glyphs[0].start + turn - centre)
    width = (item.glyphs[-1].end - item.glyphs[0].start) % 360
    return lo < WINDOW and lo + width > -WINDOW


def draw_item(axes, item: data.GlyphItem, turn: float, centre: float, y: float, copied: dict) -> None:
    """
    An item as a box over its arc, its glyphs as letters at their angles (a ray of the centre: spread evenly); a glyph
    of a ring the thread passes through gets a dashed frame, whether it is copied or not.
    """
    lo = thread.signed(item.glyphs[0].start + turn - centre)
    width = (item.glyphs[-1].end - item.glyphs[0].start) % 360
    colour = "#e8eefb" if item.kind == "word" else "#fbe8e8"
    axes.add_patch(Rectangle((lo, y - 0.32), width, 0.64, facecolor=colour, edgecolor="#9aa6bd", linewidth=0.6))
    for k, glyph in enumerate(item.glyphs):
        x = letter_x(item, k, turn, centre)
        if not -WINDOW + EDGE < x < WINDOW - EDGE:
            continue
        colour = copied.get((item.ring, item.place, k))
        axes.text(x, y, sign_text(glyph.text), fontsize=11 if colour else 9.5, ha="center", va="center", color=colour or INK, fontweight="bold" if colour else "normal", family="DejaVu Sans Mono")
        if item.layout != "ray" and glyph_x(glyph, turn, centre) - glyph_width(glyph) / 2 <= 0 <= glyph_x(glyph, turn, centre) + glyph_width(glyph) / 2:
            low = glyph_x(glyph, turn, centre) - glyph_width(glyph) / 2
            axes.add_patch(Rectangle((low, y - 0.27), glyph_width(glyph), 0.54, fill=False, edgecolor=INK, linewidth=0.8, linestyle=(0, (2, 1.5))))


def letter_x(item: data.GlyphItem, k: int, turn: float, centre: float) -> float:
    """Where glyph k of an item is written on a strip: at its angle; along a ray of the centre spread over the item."""
    if item.layout != "ray":
        return glyph_x(item.glyphs[k], turn, centre)
    lo = thread.signed(item.glyphs[0].start + turn - centre)
    width = (item.glyphs[-1].end - item.glyphs[0].start) % 360
    return lo + (k + 0.5) * width / len(item.glyphs)


def glyph_width(glyph: data.Glyph) -> float:
    return (glyph.end - glyph.start) % 360


def glyph_x(glyph: data.Glyph, turn: float, centre: float) -> float:
    return thread.signed(glyph.start + ((glyph.end - glyph.start) % 360) / 2 + turn - centre)


def sign_text(text: str) -> str:
    return NUMBERED.sub(lambda m: SIGN_NAMES.get(m.group(1), m.group(1)), text)


def word_rows(solution: Solution, unit: float) -> list[list[int]]:
    """The words packed into rows of the word panel, each row at most SPAN units wide (one word per row at least)."""
    rows: list[list[int]] = [[]]
    used = 0.0
    for k, word in enumerate(solution.spelled):
        width = word_width(solution, k, unit)
        if rows[-1] and used + width > SPAN:
            rows.append([])
            used = 0.0
        rows[-1].append(k)
        used += width
    return rows


def word_width(solution: Solution, word: int, unit: float) -> float:
    pieces = [piece for piece in solution.pieces if piece.word == word]
    return sum(slot_of(solution, piece, unit) for piece in pieces) + PLUS * (len(pieces) - 1) + 2.0 + len(solution.spelled[word]) + GAP


def slot_of(solution: Solution, piece: Piece, unit: float) -> float:
    """The room of a piece: its letters, at least enough for the label under it at LABEL_SIZE points."""
    return max(len(piece.letters), MIN_SLOT, 0.62 * LABEL_SIZE * longest_line(label_of(piece, len(solution.threads) > 1)) / unit)


def draw_word(axes, solution: Solution, rows: list[list[int]], anchors: list[list[tuple[Piece, float, float]]], strips: list) -> None:
    """Every word cut into its pieces, row by row, an arrow from every piece on its strip to its letters."""
    axes.axis("off")
    width = axes.get_window_extent().width * 72 / axes.figure.dpi
    span = SPAN
    for _ in range(4):
        unit = width / (span + 0.8)
        span = max(SPAN, *(sum(word_width(solution, k, unit) for k in row) - GAP + 0.5 for row in rows))
    unit = width / (span + 0.8)
    axes.set_xlim(-0.8, span)
    axes.set_ylim(-1.6 - ROW_STEP * (len(rows) - 1), 1.0)
    size = min(17.0, unit * 1.45)

    for r, row in enumerate(rows):
        y, x = -ROW_STEP * r, 0.0
        for k in row:
            pieces = [piece for piece in solution.pieces if piece.word == k]
            for n, piece in enumerate(pieces):
                colour = solution.setting.colour_of_piece(piece)
                letters = len(piece.letters)
                room = slot_of(solution, piece, unit)
                middle = x + room / 2
                axes.add_patch(Rectangle((middle - letters / 2 - 0.1, y - 0.45), letters + 0.2, 0.9, facecolor="white", edgecolor=colour, linewidth=1.4))
                axes.text(middle, y, piece.letters, fontsize=size, ha="center", va="center", color=colour, family="DejaVu Sans Mono", fontweight="bold")
                axes.text(middle, y - 0.62, label_of(piece, len(solution.threads) > 1), fontsize=LABEL_SIZE, ha="center", va="top", color=INK)
                strip, (_, sx, sy) = next((strips[p], anchor) for p, found in enumerate(anchors) for anchor in found if anchor[0] is piece)
                axes.add_artist(ConnectionPatch(xyA=(sx, sy + 0.3), xyB=(middle, y + 0.47), coordsA="data", coordsB="data", axesA=strip, axesB=axes, arrowstyle="-|>", mutation_scale=12, color=colour, linewidth=1.1, alpha=0.85))
                x += room
                if n < len(pieces) - 1:
                    axes.text(x + PLUS / 2, y, "+", fontsize=size * 0.85, ha="center", va="center", color=INK)
                    x += PLUS
            axes.text(x + 0.6, y, f"= {solution.spelled[k]}", fontsize=size * 0.85, ha="left", va="center", color=INK, family="DejaVu Sans Mono")
            x += 2.0 + len(solution.spelled[k]) + GAP


def label_of(piece: Piece, threads: bool) -> str:
    """Where a piece is from: ring and item, the cut, the position of the thread when there are more."""
    label = f"{RING_NAMES[piece.spot.ring]} {sign_text(piece.spot.item)}\n{CUT_NAMES[piece.spot.cut]}"
    return label + f"\nnit {piece.position + 1}" if threads else label


def longest_line(text: str) -> int:
    return max(len(line) for line in text.split("\n"))


def arc_line(axes, radius: float, start: float, end: float, colour: str, width: float, gap: float = 0.0) -> None:
    span = (end - start) % 360
    if span <= 2 * gap:
        return
    steps = max(2, int(span / 0.5))
    angles = [start + gap + (span - 2 * gap) * k / steps for k in range(steps + 1)]
    xs, ys = zip(*(point(radius, angle) for angle in angles))
    axes.plot(xs, ys, color=colour, linewidth=width, solid_capstyle="butt")


def arc_middle(arc: thread.Arc) -> float:
    return (arc[0] + (arc[1] - arc[0]) / 2) % 360


def point(radius: float, angle: float) -> tuple[float, float]:
    """A point of the drawing: angles clockwise from the top, as on the scan."""
    return radius * math.sin(math.radians(angle)), radius * math.cos(math.radians(angle))


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
