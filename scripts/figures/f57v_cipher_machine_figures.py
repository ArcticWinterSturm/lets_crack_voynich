"""
English overview illustrations for remotefox/remotefox_f57v_cipher_machine.md:
the anatomy of the f57v wheel and its 17-sign row, the bottom-left corner sketch
and Latin-script words on f66r, a three-step walkthrough of line f66r.54 in the
wheel-and-strip style of thread_word_figure.py, and a comparison of the three
working input/output hypotheses.

Run from the repository root:
  PYTHONPATH=scripts ~/voynich_venv/bin/python3 scripts/figures/f57v_cipher_machine_figures.py
"""

from __future__ import annotations

import io
import sys
import math
import argparse
import matplotlib
from PIL import Image
from pathlib import Path
from PIL import ImageOps
from PIL import ImageDraw
from PIL import ImageFont
from matplotlib import pyplot
from PIL import ImageEnhance
from dataclasses import dataclass
from matplotlib.patches import Wedge
from matplotlib.patches import Circle
from matplotlib.patches import Rectangle
from matplotlib.patches import FancyBboxPatch
from matplotlib.patches import FancyArrowPatch
from matplotlib.patches import ConnectionPatch

matplotlib.use("Agg")

SCRIPTS_DIR = Path(__file__).resolve().parents[1]
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from box.wheel import thread
from box.sources import wheel as data
from box.wheel.disc import disc_rings
from figures import thread_word_figure as tw

REPO_ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = REPO_ROOT / "images" / "teorie"
F57V_SCAN = REPO_ROOT / "data" / "scans" / "f57v.jpg"
F66R_SCAN = REPO_ROOT / "data" / "scans" / "f66r.jpg"

FONT_REGULAR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

INK = "#222222"
MUTED = "#5c574f"
GREY = "#b8b3aa"
PAPER = "#fbf8f1"
CARD_BG = "#ffffff"
CARD_BORDER = "#d6cfc2"
RED = "#c9182b"
BLUE = "#1f5fd1"
GREEN = "#1e8449"
VIOLET = "#7b2cbf"
AMBER = "#c96a00"
TEAL = "#0f766e"

RING_NAMES_EN = {
    1: "r1",
    2: "row",
    3: "r3",
    4: "r4",
    data.CENTRE_RING: "center",
    data.OUTSIDE_RING: "dairal",
}

CUT_NAMES_EN = {
    tw.thread.WHOLE: "whole item",
    tw.thread.LEFT: "left of thread",
    tw.thread.RIGHT: "right of thread",
    tw.thread.SIGN: "single sign",
    tw.thread.INNER: "interior",
}

UNWRITTEN_PLACES = {5, 10, 13, 14, 17}
ODD_STARTERS = {1, 3, 7, 9, 11, 15}
ROW_LABELS = (
    (1, "o", "starter"),
    (2, "l", "ender"),
    (3, "d", "line start"),
    (4, "r", "ender"),
    (5, "v", "wheel-only"),
    (6, "x", "rare mark"),
    (7, "k", "para start"),
    (8, "m", "ender"),
    (9, "f / p", "Q1-2 f, Q3-4 p"),
    (10, "169v", "wheel-only"),
    (11, "t", "para start"),
    (12, "s?", "rotated-2"),
    (13, "170", "wheel-only"),
    (14, "171", "wheel-only"),
    (15, "y", "line / end"),
    (16, "e", "arc / bench"),
    (17, "172", "wheel-only"),
)


def main() -> None:
    """Generate all six English guide figures into images/teorie/."""
    parser = argparse.ArgumentParser(description="Generate English overview figures for the f57v cipher machine guide.")
    parser.add_argument("--out-dir", type=Path, default=OUT_DIR, help="output directory for PNG pictures")
    args = parser.parse_args()
    args.out_dir.mkdir(parents=True, exist_ok=True)

    paths = [
        draw_anatomy_figure(args.out_dir / "f57v_guide_anatomy.png"),
        draw_f66r_corner_figure(args.out_dir / "f57v_guide_f66r_corner.png"),
        draw_step1_set_figure(args.out_dir / "f57v_guide_step1_set.png"),
        draw_step2_cut_figure(args.out_dir / "f57v_guide_step2_cut.png"),
        draw_step3_line_figure(args.out_dir / "f57v_guide_step3_line.png"),
        draw_io_models_figure(args.out_dir / "f57v_guide_io_models.png"),
    ]
    for path in paths:
        print(f"wrote {path.relative_to(REPO_ROOT)}")


def draw_anatomy_figure(out: Path) -> Path:
    """Draw the top-down physical anatomy of f57v beside the 17-sign row with scan crops."""
    figure = pyplot.figure(figsize=(13.2, 7.6), dpi=130, facecolor=PAPER)
    grid = figure.add_gridspec(
        1, 2, width_ratios=(1.05, 1.32), left=0.02, right=0.985, top=0.90, bottom=0.04, wspace=0.06
    )
    wheel_ax = figure.add_subplot(grid[0, 0], facecolor=PAPER)
    right_ax = figure.add_subplot(grid[0, 1], facecolor=PAPER)

    figure.suptitle(
        "The f57v Wheel as a Physical Aid: Four Concentric Rings, Four Quadrants, and a 17-Sign Scale",
        fontsize=13.5,
        fontweight="bold",
        color=INK,
        x=0.02,
        ha="left",
        y=0.965,
    )
    figure.text(
        0.02,
        0.925,
        "Left: layout at the drawn zero position (0° at top, start line at 308.5°).   Right: one quadrant of Ring 2 cut from the scan, highlighting the 5 signs absent from book text.",
        fontsize=9.3,
        color=MUTED,
    )

    draw_anatomy_wheel(wheel_ax)
    draw_row_anatomy_panel(right_ax)
    return save_figure(figure, out, colors=128)


def draw_anatomy_wheel(axes) -> None:
    """Draw the four concentric bands, quadrant spokes, beaks, and key landmarks of f57v."""
    axes.set_aspect("equal")
    axes.axis("off")
    limit = 1720
    axes.set_xlim(-limit, limit)
    axes.set_ylim(-limit, limit)

    band_styles = (
        (1, "#e8f0fe", BLUE),
        (2, "#fef3c7", AMBER),
        (3, "#e6f4ea", GREEN),
        (4, "#f3e8ff", VIOLET),
    )
    for ring, fill, edge in band_styles:
        inner, outer = data.INK_BANDS[ring]
        axes.add_patch(
            Wedge(
                (0, 0),
                outer + 14,
                0,
                360,
                width=outer - inner + 28,
                facecolor=fill,
                edgecolor=edge,
                linewidth=0.7,
                alpha=0.85,
            )
        )
    axes.add_patch(Circle((0, 0), tw.CENTRE_RADIUS - 15, facecolor="#f5efe4", edgecolor="#b8afa0", linewidth=0.8))

    ring_palette = {
        1: "#2952a3",
        2: "#9a5b00",
        3: "#1f6f43",
        4: "#6b2fb3",
        data.CENTRE_RING: "#6e6559",
        data.OUTSIDE_RING: INK,
    }
    for ring in tw.RING_ORDER:
        for item in thread.glyph_items(ring):
            is_unwritten = any(part in item.text for part in ("v", "169", "170", "171", "172"))
            for glyph in item.glyphs:
                radius = (glyph.inner + glyph.outer) / 2
                colour = RED if is_unwritten and ring == 2 else ring_palette[ring]
                width = 4.2 if (is_unwritten and ring == 2) else 2.6
                tw.arc_line(axes, radius, glyph.start, glyph.end, colour, width, gap=0.14)

    quadrant_starts = [data.row()[q * 17].start for q in range(4)]
    quadrant_names = ("Q1 (place 9 = f)", "Q2 (place 9 = f)", "Q3 (place 9 = p)", "Q4 (place 9 = p)")
    quadrant_angles = (344.0, 88.0, 178.0, 264.0)
    for idx, angle in enumerate(quadrant_starts):
        is_zero = idx == 0
        inner_r = 490 if not is_zero else 470
        outer_r = 1245 if not is_zero else 1330
        p0, p1 = tw.point(inner_r, angle), tw.point(outer_r, angle)
        axes.plot(
            [p0[0], p1[0]],
            [p0[1], p1[1]],
            color=RED if is_zero else "#7f786d",
            linewidth=2.0 if is_zero else 1.0,
            linestyle="-" if is_zero else "--",
        )
        qx, qy = tw.point(925, quadrant_angles[idx])
        axes.text(
            qx,
            qy,
            quadrant_names[idx],
            fontsize=7.4,
            fontweight="bold",
            color="#6b4000",
            ha="center",
            va="center",
            bbox={"boxstyle": "round,pad=0.15", "facecolor": "#fffbeb", "edgecolor": "#e2c878", "alpha": 0.94},
        )

    for ring in (1, 3, 4):
        tip = thread.beak_tip(ring)
        outer = data.INK_BANDS[ring][1]
        tw.triangle(axes, outer, tip, 2.2, 42, RED)

    zx0, zy0 = tw.point(1335, quadrant_starts[0])
    axes.annotate(
        "Zero / start line (308.5°)\nall three v-beaks align",
        xy=(zx0, zy0),
        xytext=(-1660, 1170),
        fontsize=7.9,
        fontweight="bold",
        color=RED,
        ha="left",
        va="center",
        bbox={"boxstyle": "round,pad=0.18", "facecolor": "#fff0f2", "edgecolor": "#f3b6bf"},
        arrowprops={"arrowstyle": "->", "color": RED, "lw": 1.2},
    )

    dx, dy = tw.point(1320, 330.0)
    axes.text(
        dx + 130,
        dy + 230,
        "dairal (outside marker)",
        fontsize=7.9,
        fontweight="bold",
        color=INK,
        ha="center",
        va="bottom",
        bbox={"boxstyle": "round,pad=0.18", "facecolor": "white", "edgecolor": CARD_BORDER},
    )

    qokar = next(item for item in thread.glyph_items(1) if item.text == "qokar")
    q_mid = (qokar.glyphs[0].start + qokar.glyphs[-1].end) / 2
    qx0, qy0 = tw.point(1170, q_mid)
    qx1, qy1 = tw.point(1470, q_mid - 6)
    axes.annotate(
        "qokar (222°)\nonly 'q' on the wheel",
        xy=(qx0, qy0),
        xytext=(qx1, qy1),
        fontsize=8.0,
        fontweight="bold",
        color=BLUE,
        ha="right",
        va="top",
        bbox={"boxstyle": "round,pad=0.2", "facecolor": "#eef4ff", "edgecolor": "#adc6ff"},
        arrowprops={"arrowstyle": "->", "color": BLUE, "lw": 1.2},
    )

    ote = next(item for item in thread.glyph_items(4) if item.text == "oteeody")
    o_mid = (ote.glyphs[0].start + ote.glyphs[-1].end) / 2
    ox0, oy0 = tw.point(540, o_mid)
    axes.annotate(
        "sheky · oteeody\n(r4 words in Q4)",
        xy=(ox0, oy0),
        xytext=(-430, 120),
        fontsize=7.6,
        fontweight="bold",
        color=VIOLET,
        ha="center",
        va="center",
        bbox={"boxstyle": "round,pad=0.18", "facecolor": "#f7f0ff", "edgecolor": "#d2b4fc"},
        arrowprops={"arrowstyle": "->", "color": VIOLET, "lw": 1.1},
    )

    axes.text(
        0,
        -95,
        "Center\n4 figures at sector edges\n+ 8 radial / figure labels",
        fontsize=7.8,
        color=INK,
        ha="center",
        va="center",
        bbox={"boxstyle": "round,pad=0.22", "facecolor": "white", "edgecolor": CARD_BORDER, "alpha": 0.92},
    )

    ring_badges = (
        (1, "r1: outer words + mark pairs (36)", BLUE, 22.0),
        (2, "row (r2): 17 signs × 4 = 68", AMBER, 34.0),
        (3, "r3: inner words + rules (26)", GREEN, 198.0),
        (4, "r4: 31 marks + 5 words (36)", VIOLET, 156.0),
    )
    for ring, text, colour, angle in ring_badges:
        radius = (data.INK_BANDS[ring][0] + data.INK_BANDS[ring][1]) / 2
        bx, by = tw.point(radius, angle)
        axes.text(
            bx,
            by,
            text,
            fontsize=7.3,
            fontweight="bold",
            color=colour,
            ha="center",
            va="center",
            bbox={
                "boxstyle": "round,pad=0.15",
                "facecolor": "white",
                "edgecolor": colour,
                "linewidth": 0.8,
                "alpha": 0.94,
            },
        )


def draw_row_anatomy_panel(axes) -> None:
    """Draw the 17 places of Ring 2 with actual upright scan tiles and role badges."""
    axes.axis("off")
    axes.set_xlim(0, 17.4)
    axes.set_ylim(0, 10.2)

    axes.text(
        0.1,
        9.75,
        "Ring 2 — The 17-Sign Row (repeated 4× around the circle = 68 places)",
        fontsize=11.0,
        fontweight="bold",
        color=INK,
    )
    axes.text(
        0.1,
        9.28,
        "Upright crops from Quadrant 1 of f57v. Five places (crimson) never appear in ordinary book words.",
        fontsize=8.5,
        color=MUTED,
    )

    tiles = crop_row_tiles()
    for idx, (place, label, role) in enumerate(ROW_LABELS):
        col = idx % 9
        row_idx = idx // 9
        x0 = 0.15 + col * 1.90
        y0 = 5.95 if row_idx == 0 else 2.65

        if place in UNWRITTEN_PLACES:
            border, badge_bg, text_col = RED, "#fde8eb", RED
        elif place in ODD_STARTERS:
            border, badge_bg, text_col = TEAL, "#e6f7f5", TEAL
        else:
            border, badge_bg, text_col = "#4b6584", "#edf2f7", "#2c3e50"

        axes.add_patch(
            FancyBboxPatch(
                (x0, y0),
                1.72,
                2.75,
                boxstyle="round,pad=0.04,rounding_size=0.10",
                facecolor="white",
                edgecolor=border,
                linewidth=1.6 if place in UNWRITTEN_PLACES else 1.0,
            )
        )
        axes.add_patch(Rectangle((x0, y0 + 2.30), 1.72, 0.45, facecolor=badge_bg, edgecolor="none"))
        axes.text(
            x0 + 0.86,
            y0 + 2.52,
            f"#{place}  {label}",
            fontsize=8.4,
            fontweight="bold",
            color=text_col,
            ha="center",
            va="center",
            family="DejaVu Sans Mono",
        )

        tile_ax = axes.inset_axes([x0 / 17.4 + 0.006, (y0 + 0.62) / 10.2, 1.52 / 17.4, 1.58 / 10.2])
        tile_ax.imshow(tiles[idx])
        tile_ax.axis("off")

        axes.text(
            x0 + 0.86,
            y0 + 0.30,
            role,
            fontsize=7.1,
            fontweight="bold" if place in UNWRITTEN_PLACES else "normal",
            color=text_col,
            ha="center",
            va="center",
        )

    legend_box = FancyBboxPatch(
        (0.15, 0.20),
        16.95,
        2.05,
        boxstyle="round,pad=0.08,rounding_size=0.14",
        facecolor="#fffdf8",
        edgecolor=CARD_BORDER,
        linewidth=1.0,
    )
    axes.add_patch(legend_box)
    bullets = [
        (
            RED,
            "5 wheel-only places (#5 v, #10 169v, #13 170, #14 171, #17 172):",
            "0× in ordinary manuscript words — natural slots for plaintext input or disc pointers.",
        ),
        (
            TEAL,
            "Odd places (#1 o, #3 d, #7 k, #9 f/p, #11 t, #15 y):",
            "signs that open words, lines, labels (o = 63% in Baths) and paragraphs (p/f/t/k).",
        ),
        (
            "#2c3e50",
            "Why repeated 4× and read by signs, not degrees:",
            "hand-drawn quarters vary in angular width, so aiming beak v at a sign works in every quadrant.",
        ),
    ]
    for b_idx, (colour, head, tail) in enumerate(bullets):
        yy = 1.82 - b_idx * 0.58
        axes.text(0.40, yy, "●", fontsize=9.0, color=colour, ha="left", va="center")
        axes.text(0.75, yy, head, fontsize=8.1, fontweight="bold", color=colour, ha="left", va="center")
        axes.text(0.75, yy - 0.23, tail, fontsize=7.8, color=INK, ha="left", va="center")


def crop_row_tiles() -> list[Image.Image]:
    """Cut the 17 places of Quadrant 1 from data/scans/f57v.jpg and rotate each upright."""
    scan = Image.open(F57V_SCAN).convert("RGB")
    cx, cy = 1728.0, 1459.0
    tiles = []
    for item in data.row()[:17]:
        mid = (item.start + ((item.end - item.start) % 360) / 2) % 360
        radius = 925.0
        px = cx + radius * math.sin(math.radians(mid))
        py = cy - radius * math.cos(math.radians(mid))
        patch = scan.crop((int(px - 115), int(py - 115), int(px + 115), int(py + 115)))
        rotated = patch.rotate(mid, resample=Image.BICUBIC, expand=False)
        cropped = rotated.crop((67, 67, 163, 163))
        tiles.append(ImageEnhance.Contrast(cropped).enhance(1.14))
    return tiles


def draw_f66r_corner_figure(out: Path) -> Path:
    """Draw the bottom-left corner assembly sketch of f66r and 6x zoom of the three Latin words in English."""
    scan = Image.open(F66R_SCAN).convert("RGB")
    corner_box = (20, 3130, 825, 3595)
    scale = 2.15
    raw_corner = scan.crop(corner_box)
    corner = raw_corner.resize((int(raw_corner.width * scale), int(raw_corner.height * scale)), Image.LANCZOS)

    word_boxes = ((55, 3285, 150, 3350), (120, 3320, 270, 3365), (95, 3360, 200, 3435))
    word_captions = (
        '1st word: "u en"? (or den / jen)',
        '2nd word: "mue"? ("changes", or mus)',
        '3rd word: "clef"? ("key" in Old French)',
    )
    zooms = []
    for box in word_boxes:
        tile = scan.crop(box)
        big = tile.resize((tile.width * 5, tile.height * 5), Image.LANCZOS)
        zooms.append(ImageEnhance.Contrast(ImageOps.autocontrast(big, cutoff=1)).enhance(1.38))

    pad = 26
    zoom_gap = 52
    header_h = 84
    zoom_row_h = max(z.height for z in zooms) + 68
    total_zooms_w = sum(max(z.width, 410) for z in zooms) + zoom_gap * (len(zooms) - 1)
    width = max(corner.width, total_zooms_w) + 2 * pad
    height = header_h + corner.height + zoom_row_h + 3 * pad
    sheet = Image.new("RGB", (width, height), (251, 248, 241))
    draw = ImageDraw.Draw(sheet)

    title_font = ImageFont.truetype(FONT_BOLD, 28)
    sub_font = ImageFont.truetype(FONT_REGULAR, 20)
    label_font = ImageFont.truetype(FONT_BOLD, 22)
    small_font = ImageFont.truetype(FONT_REGULAR, 19)

    draw.text(
        (pad, 18),
        "Bottom-Left Corner of Folio f66r (Opposite Half of the f57v Sheet)",
        fill=(34, 34, 34),
        font=title_font,
    )
    draw.text(
        (pad, 54),
        "Exploded sketch of two unequal discs above an oblique cylindrical base, a reclining figure, and three faint Latin-script words under an arrow.",
        fill=(92, 87, 79),
        font=sub_font,
    )

    top_y = header_h
    sheet.paste(corner, (pad, top_y))

    def to_px(scan_x: float, scan_y: float) -> tuple[int, int]:
        return int(pad + (scan_x - corner_box[0]) * scale), int(top_y + (scan_y - corner_box[1]) * scale)

    callouts = (
        ((355, 3198), (385, 3150), "Voynich line: otcheo,daiin  chty  ykees,chem", (31, 95, 209)),
        ((146, 3260), (205, 3240), "Downward v-arrow", (201, 24, 43)),
        ((165, 3338), (275, 3292), "Three Latin-script words", (123, 44, 191)),
        ((318, 3370), (435, 3340), "Larger disc (1.00×)", (201, 24, 43)),
        ((242, 3418), (345, 3468), "Smaller disc (0.74×)", (201, 24, 43)),
        ((155, 3505), (260, 3554), "Cylindrical block / vessel (1.09×, oblique)", (15, 118, 110)),
        ((535, 3495), (610, 3548), "Reclining figure", (92, 87, 79)),
    )
    for target, label_pos, text, colour in callouts:
        tx, ty = to_px(*target)
        lx, ly = to_px(*label_pos)
        draw.line((lx, ly + 12, tx, ty), fill=(255, 255, 255), width=5)
        draw.line((lx, ly + 12, tx, ty), fill=colour, width=3)
        draw.ellipse((tx - 5, ty - 5, tx + 5, ty + 5), fill=colour, outline=(255, 255, 255))
        draw.text((lx + 4, ly), text, fill=colour, font=label_font, stroke_width=4, stroke_fill=(255, 255, 255))

    zoom_top = top_y + corner.height + pad + 8
    draw.text(
        (pad, zoom_top - 4),
        "5× contrast-enhanced crops of the three Latin-script words (each ~20 scan points tall):",
        fill=(34, 34, 34),
        font=label_font,
    )
    cursor_x = pad
    for caption, zoom in zip(word_captions, zooms):
        box_y = zoom_top + 32
        draw.text((cursor_x, box_y), caption, fill=(55, 50, 44), font=small_font)
        sheet.paste(zoom, (cursor_x, box_y + 28))
        draw.rectangle(
            (cursor_x - 1, box_y + 27, cursor_x + zoom.width, box_y + 28 + zoom.height),
            outline=(185, 177, 164),
            width=2,
        )
        cursor_x += max(zoom.width, 410) + zoom_gap

    resized = sheet.resize((int(sheet.width * 0.72), int(sheet.height * 0.72)), Image.LANCZOS)
    resized.quantize(colors=128).save(out, optimize=True)
    return out


def draw_step1_set_figure(out: Path) -> Path:
    """Step 1 walkthrough: aim the inner disc's v-beak at 170 q4 (-30 deg), aligning oteeody under qokar."""
    setting = tw.Setting.parse({"slovo": "qokeeody", "lokus": "f66r.54", "natoceni": [-30]})
    solution = tw.solve(setting)

    figure = pyplot.figure(figsize=(12.2, 6.2), dpi=115, facecolor="white")
    grid = figure.add_gridspec(
        3,
        2,
        width_ratios=(1.0, 1.52),
        height_ratios=(1.25, 1.25, 0.95),
        left=0.015,
        right=0.985,
        top=0.89,
        bottom=0.03,
        wspace=0.11,
        hspace=0.36,
    )
    wheel_ax = figure.add_subplot(grid[:, 0])
    beak_strip_ax = figure.add_subplot(grid[0, 1])
    ray_strip_ax = figure.add_subplot(grid[1, 1])
    note_ax = figure.add_subplot(grid[2, 1])

    figure.suptitle(
        "Step 1 — Set the Inner Disc by Signs, Not Degrees: Aim Beak v (r3) at Sign 170 of Quadrant 4 (−30°)",
        fontsize=11.5,
        fontweight="bold",
        color=INK,
        x=0.015,
        ha="left",
        y=0.965,
    )
    figure.text(
        0.015,
        0.922,
        "Outer disc (r1 + 17-sign row, beige) stays fixed. Inner disc (r3 + r4 + center, blue) turns clockwise until r3's v-beak points at 170 q4.",
        fontsize=8.8,
        color=MUTED,
    )

    beak_angle = (thread.beak_tip(3) - 30.0) % 360
    ray_angle = tw.arc_middle(solution.threads[0])
    draw_english_wheel(
        wheel_ax, setting, None, preview_angles=((beak_angle, BLUE, "beak ▲"), (ray_angle, RED, "reading ray"))
    )

    draw_alignment_window(
        beak_strip_ax,
        setting,
        centre=beak_angle,
        accent=BLUE,
        heading="A. Where the operator sets the disc — beak ▲ of r3 aimed between 169v and t (by 170 q4):",
        highlight_items={(3, "v"), (2, "@170;")},
    )
    draw_alignment_window(
        ray_strip_ax,
        setting,
        centre=ray_angle,
        accent=RED,
        heading="B. Resulting alignment at ray d q4 — r4 'sheky · oteeody' now sits directly under r1 'qokar':",
        highlight_items={(1, "qokar"), (4, "oteeody"), (4, "sheky")},
    )

    note_ax.axis("off")
    note_ax.set_xlim(0, 10)
    note_ax.set_ylim(0, 2.2)
    note_ax.add_patch(
        FancyBboxPatch(
            (0.05, 0.12),
            9.85,
            1.92,
            boxstyle="round,pad=0.08,rounding_size=0.14",
            facecolor="#f8fafd",
            edgecolor="#adc6ff",
            linewidth=1.2,
        )
    )
    note_ax.text(
        0.30, 1.58, "Why a scribe sets by signs instead of angles:", fontsize=9.1, fontweight="bold", color=BLUE
    )
    note_ax.text(
        0.30,
        1.05,
        "• Hand-drawn parchment quarters vary in angular width, so nobody measures −30° with a protractor.",
        fontsize=8.1,
        color=INK,
    )
    note_ax.text(
        0.30,
        0.52,
        "• Aiming the bare v-beak of r3 at Ring 2's Q4 marks automatically locks r4 'oteeody' right beneath r1 'qokar'.",
        fontsize=8.1,
        color=INK,
    )
    return save_figure(figure, out, colors=96)


def draw_step2_cut_figure(out: Path) -> Path:
    """Step 2 walkthrough: cut qokeeody = qok (r1 qokar, left) + eeody (r4 oteeody, right) along thread d q4."""
    setting = tw.Setting.parse({"slovo": "qokeeody", "lokus": "f66r.54, word 1", "natoceni": [-30]})
    solution = tw.solve(setting)
    return draw_english_thread_figure(
        solution,
        out,
        heading="Step 2 — Place the Thread at d of Quadrant 4 and Cut Across Two Discs: qokeeody (f66r.54, word 1)",
        subtitle="Left of the red thread on outer r1 gives the carrier head 'qok' (from qokar); right of the same thread on inner r4 gives 'eeody' (from oteeody).",
    )


def draw_step3_line_figure(out: Path) -> Path:
    """Step 3 walkthrough: qokeeody + qokeody + qokar on one thread, the -eody/-edy o-skip, and where -30 deg stops."""
    setting = tw.Setting.parse(
        {
            "slovo": "qokeeody qokeody qokar",
            "lokus": "f66r.54, words 1–4",
            "natoceni": [-30],
            "barvy": ["#c9182b", "#1f5fd1", "#1e8449"],
            "kusy": [
                "qok = r1 qokar left",
                "eeody = r4 oteeody right",
                "qok = r1 qokar left",
                "eody = r4 oteeody right",
                "qokar = r1 qokar whole",
            ],
        }
    )
    solution = tw.solve(setting)
    return draw_english_thread_figure(
        solution,
        out,
        heading="Step 3 — Four Neighbouring Words on the Same Ray (Babble), Skipping 'o' (−eody ↔ −edy), and the Break",
        subtitle="Words 1–4 of f66r.54 all sit on thread d q4: qokeeody (red) includes the 'e' under the thread, qokeody×2 (blue) omits it, and qokar (green) copies r1 whole.",
        footer_note=(
            "Local −eody ↔ −edy knob & limit (I296, I417, I425):  Dropping 'o' inside r4 oteeody on this exact ray produces qokeedy / qokedy (as in the Baths, 1 : 1,906 without o).  "
            "Word 5 'sheky' sits right beside oteeody on r4, but words 7–8 ('okedy · kodary') and line 6 require a new disc/thread position."
        ),
    )


def draw_english_thread_figure(
    solution: tw.Solution,
    out: Path,
    heading: str,
    subtitle: str,
    footer_note: str = "",
) -> Path:
    """Render an English equivalent of thread_word_figure.draw with optional bottom callout banner."""
    setting = solution.setting
    count = len(solution.threads)
    strip_heights = [
        tw.ROW_HEIGHT * len(english_strip_rows(setting, tw.arc_middle(arc))) + 0.48 for arc in solution.threads
    ]
    rows = english_word_rows(solution, tw.word_panel_width() / (tw.SPAN + 0.8))
    word_height = tw.WORD_HEIGHT + tw.WORD_ROW_HEIGHT * (len(rows) - 1)
    extra_footer = 0.72 if footer_note else 0.0
    height = max(5.5, sum(strip_heights) + word_height + extra_footer + 0.85 + 0.25 * count)

    figure = pyplot.figure(figsize=(12.2, height), dpi=115, facecolor="white")
    n_rows = count + 1 + (1 if footer_note else 0)
    ratios = [*strip_heights, word_height, *([extra_footer] if footer_note else [])]
    grid = figure.add_gridspec(
        n_rows,
        2,
        width_ratios=(1.0, 1.55),
        height_ratios=ratios,
        left=0.015,
        right=0.985,
        top=1.0 - 0.62 / height,
        bottom=0.03,
        wspace=0.11,
        hspace=0.34,
    )
    wheel_span = grid[: count + 1, 0] if footer_note else grid[:, 0]
    wheel_ax = figure.add_subplot(wheel_span)
    strips = [figure.add_subplot(grid[k, 1]) for k in range(count)]
    word_ax = figure.add_subplot(grid[count, 1])

    figure.suptitle(heading, fontsize=11.3, fontweight="bold", color=INK, x=0.015, ha="left", y=1.0 - 0.14 / height)
    figure.text(0.015, 1.0 - 0.43 / height, subtitle, fontsize=8.6, color=MUTED)

    draw_english_wheel(wheel_ax, setting, solution)
    anchors = [draw_english_strip(strips[k], setting, solution, k) for k in range(count)]
    draw_english_words(word_ax, solution, rows, anchors, strips)

    if footer_note:
        foot_ax = figure.add_subplot(grid[count + 1, :])
        foot_ax.axis("off")
        foot_ax.set_xlim(0, 10)
        foot_ax.set_ylim(0, 1)
        foot_ax.add_patch(
            FancyBboxPatch(
                (0.02, 0.08),
                9.96,
                0.84,
                boxstyle="round,pad=0.04,rounding_size=0.10",
                facecolor="#fff8eb",
                edgecolor="#e4b96e",
                linewidth=1.0,
            )
        )
        foot_ax.text(0.14, 0.50, footer_note, fontsize=8.0, color=INK, ha="left", va="center", wrap=True)

    return save_figure(figure, out, colors=96)


def draw_english_wheel(
    axes,
    setting: tw.Setting,
    solution: tw.Solution | None,
    preview_angles: tuple[tuple[float, str, str], ...] = (),
) -> None:
    """Draw the top-down rotated wheel with English ring badges, thread wedge, and beak legend."""
    axes.set_aspect("equal")
    axes.axis("off")
    axes.set_xlim(-tw.LIMIT, tw.LIMIT)
    axes.set_ylim(-tw.LIMIT, tw.LIMIT)

    for disc, rings in enumerate(disc_rings(setting.grouping)):
        for ring in rings:
            if ring in data.INK_BANDS:
                inner, outer = data.INK_BANDS[ring]
                axes.add_patch(
                    Wedge(
                        (0, 0),
                        outer + 6,
                        0,
                        360,
                        width=outer - inner + 12,
                        facecolor=tw.DISC_TINTS[disc % 4],
                        edgecolor="none",
                    )
                )
            if ring == data.CENTRE_RING:
                axes.add_patch(
                    Wedge((0, 0), tw.CENTRE_RADIUS, 0, 360, facecolor=tw.DISC_TINTS[disc % 4], edgecolor="none")
                )

    copied = tw.copied_glyphs(solution) if solution is not None else {}
    for ring in tw.RING_ORDER:
        turn = setting.turn_of(ring)
        for item in thread.glyph_items(ring):
            for k, glyph in enumerate(item.glyphs):
                colour = copied.get((ring, item.place, k))
                radius = (glyph.inner + glyph.outer) / 2
                tw.arc_line(
                    axes,
                    radius,
                    glyph.start + turn,
                    glyph.end + turn,
                    colour or tw.GREY,
                    5.5 if colour else 2.2,
                    gap=0.12,
                )

    found = tw.beaks(setting)
    legend: list[tuple[str, str]] = []
    for disc, rings in enumerate(disc_rings(setting.grouping)):
        if disc:
            colour = tw.draw_turn(axes, setting, disc, rings)
            for line in english_beak_legend(found[disc - 1]):
                legend.append((line, colour))
    legend.append(("dashed: beak at drawn zero; thin line: disc start", INK))
    for k, (text, colour) in enumerate(legend):
        axes.annotate(
            text,
            (0.0, 0.01),
            xycoords="axes fraction",
            xytext=(0, tw.LEGEND_LINE * (len(legend) - 1 - k)),
            textcoords="offset points",
            fontsize=7.8,
            color=colour,
            ha="left",
            va="bottom",
        )

    if solution is not None:
        for k, arc in enumerate(solution.threads):
            middle = tw.arc_middle(arc)
            axes.add_patch(Wedge((0, 0), 1215, 90 - arc[1], 90 - arc[0], facecolor=RED, alpha=0.18, edgecolor="none"))
            x, y = tw.point(1250, middle)
            axes.plot([0, x], [0, y], color=RED, linewidth=1.4)
            label = f"thread {k + 1}" if len(solution.threads) > 1 else "thread"
            tx, ty = tw.point(1310, middle)
            axes.text(tx, ty, label, color=RED, fontsize=8.8, ha="center", va="center", fontweight="bold")

    for angle, colour, label in preview_angles:
        x, y = tw.point(1240, angle)
        axes.plot([0, x], [0, y], color=colour, linewidth=1.3, linestyle=":")
        tx, ty = tw.point(1335, angle)
        axes.text(tx, ty, label, color=colour, fontsize=8.3, ha="center", va="center", fontweight="bold")

    for ring in (1, 2, 3, 4):
        x, y = tw.point((data.INK_BANDS[ring][0] + data.INK_BANDS[ring][1]) / 2, 0)
        axes.text(
            x,
            y,
            RING_NAMES_EN[ring],
            fontsize=7.2,
            ha="center",
            va="center",
            color=INK,
            bbox={"boxstyle": "round,pad=0.12", "facecolor": "white", "edgecolor": "none", "alpha": 0.85},
        )


def draw_alignment_window(
    axes,
    setting: tw.Setting,
    centre: float,
    accent: str,
    heading: str,
    highlight_items: set[tuple[int, str]],
) -> None:
    """Draw a zoomed ±13 deg horizontal strip around `centre` highlighting selected aligned items."""
    rows = english_strip_rows(setting, centre)
    axes.set_xlim(-tw.WINDOW, tw.WINDOW)
    axes.set_ylim(-0.65, len(rows) - 0.35)
    axes.invert_yaxis()
    axes.set_yticks(range(len(rows)))
    axes.set_yticklabels([label for label, _ in rows], fontsize=8.6)
    axes.set_xticks([])
    for side in ("top", "right", "bottom"):
        axes.spines[side].set_visible(False)

    axes.add_patch(Rectangle((-0.65, -0.65), 1.30, len(rows) + 0.3, facecolor=accent, alpha=0.12, edgecolor="none"))
    axes.axvline(0, color=accent, linewidth=1.4)
    axes.text(-tw.WINDOW, -0.60, heading, color=accent, fontsize=8.2, fontweight="bold", va="bottom")

    for y, (_, entries) in enumerate(rows):
        for item, turn, offset in entries:
            lo = thread.signed(item.glyphs[0].start + turn - centre)
            width = (item.glyphs[-1].end - item.glyphs[0].start) % 360
            is_hit = (item.ring, item.text) in highlight_items
            fill = (
                "#fff0f3"
                if (is_hit and accent == RED)
                else ("#eaf2ff" if is_hit else ("#eef2fa" if item.kind == "word" else "#f9ecec"))
            )
            edge = accent if is_hit else "#9aa6bd"
            axes.add_patch(
                Rectangle(
                    (lo, y + offset - 0.32),
                    width,
                    0.64,
                    facecolor=fill,
                    edgecolor=edge,
                    linewidth=1.4 if is_hit else 0.6,
                )
            )
            for k, glyph in enumerate(item.glyphs):
                x = tw.letter_x(item, k, turn, centre)
                if not -tw.WINDOW + tw.EDGE < x < tw.WINDOW - tw.EDGE:
                    continue
                axes.text(
                    x,
                    y + offset,
                    tw.sign_text(glyph.text),
                    fontsize=10.5 if is_hit else 9.2,
                    ha="center",
                    va="center",
                    color=accent if is_hit else INK,
                    fontweight="bold" if is_hit else "normal",
                    family="DejaVu Sans Mono",
                )


def draw_english_strip(
    axes, setting: tw.Setting, solution: tw.Solution, position: int
) -> list[tuple[tw.Piece, float, float]]:
    """Draw one horizontal ±13 deg strip around a thread position with English labels."""
    arc = solution.threads[position]
    centre = tw.arc_middle(arc)
    rows = english_strip_rows(setting, centre)
    axes.set_xlim(-tw.WINDOW, tw.WINDOW)
    axes.set_ylim(-0.6, len(rows) - 0.4)
    axes.invert_yaxis()
    axes.set_yticks(range(len(rows)))
    axes.set_yticklabels([label for label, _ in rows], fontsize=8.8)
    axes.set_xticks([])
    for side in ("top", "right", "bottom"):
        axes.spines[side].set_visible(False)

    low, high = thread.signed(arc[0] - centre), thread.signed(arc[1] - centre)
    axes.add_patch(Rectangle((low, -0.6), high - low, len(rows) + 0.2, facecolor=RED, alpha=0.13, edgecolor="none"))
    axes.axvline(0, color=RED, linewidth=1.3)
    name = f"thread {position + 1}" if len(solution.threads) > 1 else "thread"
    label = f"{name} {english_thread_text(setting, centre)}"
    axes.text(
        -tw.WINDOW,
        -0.55,
        label,
        color=RED,
        fontsize=min(8.1, 8.1 * 110 / max(1, len(label))),
        va="bottom",
        fontweight="bold",
    )

    copied = tw.copied_glyphs(solution)
    found: list[tuple[tw.Piece, float, float]] = []
    for y, (_, entries) in enumerate(rows):
        for item, turn, offset in entries:
            tw.draw_item(axes, item, turn, centre, y + offset, copied)
    for piece in solution.pieces:
        if piece.position != position:
            continue
        y = next(
            y + offset
            for y, (_, entries) in enumerate(rows)
            for item, _, offset in entries
            if item.ring == piece.spot.ring and item.place == piece.spot.place
        )
        turn = setting.turn_of(piece.spot.ring)
        item = thread.glyph_item(piece.spot.ring, piece.spot.place)
        xs = [tw.letter_x(item, k, turn, centre) for k in range(piece.spot.glyph_start, piece.spot.glyph_end)]
        found.append((piece, sum(xs) / len(xs), y))
    return found


def draw_english_words(
    axes,
    solution: tw.Solution,
    rows: list[list[int]],
    anchors: list[list[tuple[tw.Piece, float, float]]],
    strips: list,
) -> None:
    """Draw the piece-addition boxes and arrows from the zoomed strip into each spelled word."""
    axes.axis("off")
    width = axes.get_window_extent().width * 72 / axes.figure.dpi
    span = tw.SPAN
    for _ in range(4):
        unit = width / (span + 0.8)
        span = max(tw.SPAN, *(sum(english_word_width(solution, k, unit) for k in row) - tw.GAP + 0.5 for row in rows))
    unit = width / (span + 0.8)
    axes.set_xlim(-0.8, span)
    axes.set_ylim(-1.65 - tw.ROW_STEP * (len(rows) - 1), 1.0)
    size = min(16.5, unit * 1.42)

    for r, row in enumerate(rows):
        y, x = -tw.ROW_STEP * r, 0.0
        for k in row:
            pieces = [piece for piece in solution.pieces if piece.word == k]
            for n, piece in enumerate(pieces):
                colour = solution.setting.colour_of_piece(piece)
                letters = len(piece.letters)
                room = english_slot_of(solution, piece, unit)
                middle = x + room / 2
                axes.add_patch(
                    Rectangle(
                        (middle - letters / 2 - 0.12, y - 0.45),
                        letters + 0.24,
                        0.9,
                        facecolor="white",
                        edgecolor=colour,
                        linewidth=1.5,
                    )
                )
                axes.text(
                    middle,
                    y,
                    piece.letters,
                    fontsize=size,
                    ha="center",
                    va="center",
                    color=colour,
                    family="DejaVu Sans Mono",
                    fontweight="bold",
                )
                axes.text(
                    middle,
                    y - 0.62,
                    english_piece_label(piece, len(solution.threads) > 1),
                    fontsize=tw.LABEL_SIZE,
                    ha="center",
                    va="top",
                    color=INK,
                )
                strip, (_, sx, sy) = next(
                    (strips[p], anchor) for p, found in enumerate(anchors) for anchor in found if anchor[0] is piece
                )
                axes.add_artist(
                    ConnectionPatch(
                        xyA=(sx, sy + 0.3),
                        xyB=(middle, y + 0.47),
                        coordsA="data",
                        coordsB="data",
                        axesA=strip,
                        axesB=axes,
                        arrowstyle="-|>",
                        mutation_scale=12,
                        color=colour,
                        linewidth=1.1,
                        alpha=0.85,
                    )
                )
                x += room
                if n < len(pieces) - 1:
                    axes.text(x + tw.PLUS / 2, y, "+", fontsize=size * 0.85, ha="center", va="center", color=INK)
                    x += tw.PLUS
            axes.text(
                x + 0.55,
                y,
                f"= {solution.spelled[k]}",
                fontsize=size * 0.85,
                ha="left",
                va="center",
                color=INK,
                family="DejaVu Sans Mono",
                fontweight="bold",
            )
            x += 2.0 + len(solution.spelled[k]) + tw.GAP


def english_strip_rows(
    setting: tw.Setting, centre: float
) -> list[tuple[str, list[tuple[data.GlyphItem, float, float]]]]:
    """Build strip rows around `centre` with English ring names and beak tags."""
    rows = []
    of = thread.ring_disc(setting.grouping)
    found = tw.beaks(setting)
    for ring in tw.RING_ORDER:
        turn = setting.turn_of(ring)
        items = [item for item in thread.glyph_items(ring) if tw.meets_window(item, turn, centre)]
        if not items:
            continue
        label = f"{RING_NAMES_EN[ring]} {english_beak_short(found[of[ring] - 1])}" if of[ring] else RING_NAMES_EN[ring]
        if ring != data.CENTRE_RING:
            rows.append((label, [(item, turn, 0.0) for item in items]))
            continue
        for item in items:
            rows.append((label, [(item, turn, 0.0)]))
    return rows


def english_beak_short(beak: tw.Beak) -> str:
    """Short English beak tag for a strip row label."""
    near = "" if beak.aims.centred else "≈"
    prefix = "r1 " if beak.above is None else ""
    return f"▲{prefix}{near}{english_glyph_name(beak.aims.ring, beak.aims.place, beak.aims.glyph, item=False)}"


def english_beak_legend(beak: tw.Beak) -> list[str]:
    """Two-line English legend describing where a turned disc's beak points."""
    names = ", ".join(RING_NAMES_EN[ring] for ring in beak.rings if ring in RING_NAMES_EN)
    deg = f"{beak.turn:+g}°".replace("-", "−")
    if beak.ring is None:
        return [f"▲ {names}: start of row (o q1) {english_pointed_text(beak.aims, 'at r1 ')} ({deg})"]
    line1 = f"▲ {names}: beak v of r{beak.ring} {english_pointed_text(beak.aims, 'at ')} ({deg})"
    others = "; ".join(f"v of r{ring} {english_pointed_text(pt, 'at ')}" for ring, pt in beak.others)
    above = f"r1 above: {english_pointed_text(beak.above)}" if beak.above is not None else ""
    tail = ", ".join(part for part in (others, above) if part)
    return [line1, f"      {tail}"] if tail else [line1]


def english_thread_text(setting: tw.Setting, angle: float) -> str:
    """Describe what glyphs the thread crosses on each ring in English."""
    parts = [
        f"{RING_NAMES_EN[ring]} {english_pointed_text(thread.point_at(ring, angle - setting.turn_of(ring)), items=False)}"
        for ring in (2, 1, 3, 4)
    ]
    return "across: " + " · ".join(parts)


def english_pointed_text(pointed: thread.Pointed, on: str = "", items: bool = True) -> str:
    """Render a thread.Pointed position in concise English."""
    ring = pointed.ring
    here, there = (pointed.place, pointed.glyph), pointed.neighbour
    shared = (
        items and ring != data.ROW_RING and here[0] == there[0] and len(thread.glyph_item(ring, here[0]).glyphs) > 1
    )
    item = f" ({tw.sign_text(thread.glyph_item(ring, here[0]).text)})" if shared else ""

    def name(key: tuple[int, int]) -> str:
        return english_glyph_name(ring, *key, item=items and not shared)

    if pointed.centred:
        return f"{on}{name(here)}{item}"
    if pointed.within is None:
        first, second = (there, here) if pointed.quarters < 0 else (here, there)
        nearer = f", nearer {name(here)}" if abs(pointed.quarters) == 1 else ""
        return f"between {name(first)} and {name(second)}{item}{nearer}"
    if pointed.within == here and abs(pointed.quarters) == 1:
        return f"{on}{name(here)}{item}, 1/4 step toward {name(there)}"
    edge, other = (here, there) if pointed.within == here else (there, here)
    return f"{on}{name(edge)}{item} at edge toward {name(other)}"


def english_glyph_name(ring: int, place: int, glyph: int, item: bool = True) -> str:
    """Format a place of the row or a glyph of another ring with English quotes."""
    found = thread.glyph_item(ring, place)
    if ring == data.ROW_RING:
        extra = f" '{tw.sign_text(found.glyphs[glyph].text)}'" if len(found.glyphs) > 1 else ""
        return thread.row_place(place) + extra
    sign = f"'{tw.sign_text(found.glyphs[glyph].text)}'"
    return f"{sign} ({tw.sign_text(found.text)})" if item and len(found.glyphs) > 1 else sign


def english_word_rows(solution: tw.Solution, unit: float) -> list[list[int]]:
    """Pack spelled words into rows using English label widths."""
    rows: list[list[int]] = [[]]
    used = 0.0
    for k in range(len(solution.spelled)):
        width = english_word_width(solution, k, unit)
        if rows[-1] and used + width > tw.SPAN:
            rows.append([])
            used = 0.0
        rows[-1].append(k)
        used += width
    return rows


def english_word_width(solution: tw.Solution, word: int, unit: float) -> float:
    """Compute horizontal span of one word equation in English."""
    pieces = [piece for piece in solution.pieces if piece.word == word]
    return (
        sum(english_slot_of(solution, piece, unit) for piece in pieces)
        + tw.PLUS * (len(pieces) - 1)
        + 2.0
        + len(solution.spelled[word])
        + tw.GAP
    )


def english_slot_of(solution: tw.Solution, piece: tw.Piece, unit: float) -> float:
    """Compute slot width for one piece box and its English caption."""
    label = english_piece_label(piece, len(solution.threads) > 1)
    return max(len(piece.letters), tw.MIN_SLOT, 0.62 * tw.LABEL_SIZE * tw.longest_line(label) / unit)


def english_piece_label(piece: tw.Piece, multi_thread: bool) -> str:
    """Format the two-line English origin label beneath a piece box."""
    label = f"{RING_NAMES_EN[piece.spot.ring]} {tw.sign_text(piece.spot.item)}\n{CUT_NAMES_EN[piece.spot.cut]}"
    return label + f"\nthread {piece.position + 1}" if multi_thread else label


def draw_io_models_figure(out: Path) -> Path:
    """Draw a visual comparison of the three main input/output hypotheses on f57v."""
    figure, axes = pyplot.subplots(figsize=(12.6, 5.9), dpi=130, facecolor=PAPER)
    figure.subplots_adjust(left=0.012, right=0.988, top=0.96, bottom=0.02)
    axes.set_facecolor(PAPER)
    axes.axis("off")
    axes.set_xlim(0, 30)
    axes.set_ylim(0, 14)

    axes.text(
        0.3,
        13.25,
        "How Does Input Enter and Output Exit? Three Working Mechanical Hypotheses",
        fontsize=13.2,
        fontweight="bold",
        color=INK,
    )
    axes.text(
        0.3,
        12.55,
        "All three treat f57v as an encryption aid (not a meaningless text generator), but place the plaintext lookup, the disc rotation, and the cross-word state differently.",
        fontsize=9.1,
        color=MUTED,
    )

    cards = (
        HypothesisCard(
            x=0.35,
            colour=BLUE,
            tint="#eef4ff",
            title="A. Multi-Disc Ray / Thread Cut",
            tag="Outer head + inner tail along one ray",
            input_box="Plaintext letter selects a sign on Ring 2\n(17-sign row, including v, 169v, 170–172)",
            mechanism_box="Aim turning disc beak(s) ▲ at row sign;\nplace thread / ray across rings (12|34 or 1|2|3|4)",
            output_box="Copy [outer piece] + [inner piece]\ne.g. [qok] (r1) + [eeody] (r4) = qokeeody",
            supports="• Explains 5 wheel-only signs (0× in book)\n• Exact piece match on f66r.54 & mirror families",
            limits="• 1 fixed turn per page/block fails (I296, I424)\n• Requires per-word or 3–4 disc rule (L14, L16)",
        ),
        HypothesisCard(
            x=10.20,
            colour=TEAL,
            tint="#e9f8f6",
            title="B. Carrier Stem + Stem Edit",
            tag='"Wheel gives the stem, message sits in edit"',
            input_box="Plaintext letter encoded as small edits or\nshift from stem across 2–3 words (~4 bits)",
            mechanism_box="Finger rests on a wheel stem (qok-, daiin…)\nand varies prefix (qo-/o-), e-run (0..3), ending",
            output_box="qokeeody · qokeody · qokeody · qokar\n= 4 edits (2, 1, 1, 0) on one carrier → 2 letters",
            supports="• Explains 20% local babble (80× Latin, I213)\n• Fits compact ~759–1,129 core vocabulary (I443)",
            limits="• Pure edit without wheel stem fails (I412, I421)\n• Stateless stem + edit shift fails (I422–I423)",
        ),
        HypothesisCard(
            x=20.05,
            colour=VIOLET,
            tint="#f5edff",
            title="C. Stateful Seam & Ring Switch",
            tag="Previous word's end sets next word's start",
            input_box="Plaintext syllable / letter steps a stateful\n2-pointer or ring-switching wheel clock",
            mechanism_box="Last unit of word t (-y, -in, -al) + page turn\nshifts starting ring/spoke for word t + 1",
            output_box="Erases sentence word order (0.005 bit) while\nleaving +0.27..+0.30 bit seam (-y → q- 1.8×)",
            supports="• Explains line drift e→a, k→t (I95–I96)\n• Explains same label 'otedy' on different objects",
            limits="• Simple 1-step ending shift fails (I438–I439)\n• Fixed 2-vector clock breaks on joins (I472–I475)",
        ),
    )

    for card in cards:
        draw_hypothesis_card(axes, card)

    return save_figure(figure, out, colors=128)


@dataclass(frozen=True)
class HypothesisCard:
    """Layout and copy for one column of the I/O hypotheses comparison figure."""

    x: float
    colour: str
    tint: str
    title: str
    tag: str
    input_box: str
    mechanism_box: str
    output_box: str
    supports: str
    limits: str


def draw_hypothesis_card(axes, card: HypothesisCard) -> None:
    """Render one structured flow card with INPUT -> WHEEL -> OUTPUT boxes and evidence summary."""
    w = 9.55
    x = card.x
    axes.add_patch(
        FancyBboxPatch(
            (x, 0.35),
            w,
            11.70,
            boxstyle="round,pad=0.08,rounding_size=0.22",
            facecolor=CARD_BG,
            edgecolor=card.colour,
            linewidth=1.6,
        )
    )
    axes.add_patch(
        FancyBboxPatch(
            (x + 0.05, 10.75),
            w - 0.10,
            1.25,
            boxstyle="round,pad=0.04,rounding_size=0.18",
            facecolor=card.tint,
            edgecolor="none",
        )
    )
    axes.text(x + 0.35, 11.55, card.title, fontsize=10.4, fontweight="bold", color=card.colour)
    axes.text(x + 0.35, 11.02, card.tag, fontsize=8.2, color=MUTED, style="italic")

    stages = (
        ("1. INPUT", card.input_box, 9.10),
        ("2. WHEEL ACTION", card.mechanism_box, 7.10),
        ("3. CIPHERTEXT OUTPUT", card.output_box, 5.10),
    )
    for idx, (badge, body, top_y) in enumerate(stages):
        axes.add_patch(
            FancyBboxPatch(
                (x + 0.35, top_y),
                w - 0.70,
                1.42,
                boxstyle="round,pad=0.05,rounding_size=0.14",
                facecolor="#faf9f6" if idx != 2 else card.tint,
                edgecolor=CARD_BORDER,
                linewidth=0.9,
            )
        )
        axes.text(x + 0.55, top_y + 1.13, badge, fontsize=7.4, fontweight="bold", color=card.colour)
        axes.text(x + 0.55, top_y + 0.52, body, fontsize=8.0, color=INK, va="center")
        if idx < 2:
            mid_x = x + w / 2
            axes.add_patch(
                FancyArrowPatch(
                    (mid_x, top_y - 0.04),
                    (mid_x, top_y - 0.54),
                    arrowstyle="-|>",
                    mutation_scale=13,
                    color=card.colour,
                    linewidth=1.5,
                )
            )

    axes.add_patch(
        FancyBboxPatch(
            (x + 0.35, 2.72),
            w - 0.70,
            1.88,
            boxstyle="round,pad=0.05,rounding_size=0.14",
            facecolor="#f1fbf4",
            edgecolor="#b7e4c7",
            linewidth=0.9,
        )
    )
    axes.text(x + 0.55, 4.30, "SUPPORTED BY NUMBERS", fontsize=7.4, fontweight="bold", color=GREEN)
    axes.text(x + 0.55, 3.45, card.supports, fontsize=7.9, color=INK, va="center")

    axes.add_patch(
        FancyBboxPatch(
            (x + 0.35, 0.62),
            w - 0.70,
            1.88,
            boxstyle="round,pad=0.05,rounding_size=0.14",
            facecolor="#fff5f5",
            edgecolor="#f5c2c7",
            linewidth=0.9,
        )
    )
    axes.text(x + 0.55, 2.20, "RULED OUT IN SIMPLIFIED FORM", fontsize=7.4, fontweight="bold", color=RED)
    axes.text(x + 0.55, 1.35, card.limits, fontsize=7.9, color=INK, va="center")


def save_figure(figure, out: Path, colors: int = 128) -> Path:
    """Rasterize a matplotlib figure into an optimized quantized PNG under ARTICLE_IMAGE_BYTES."""
    buffer = io.BytesIO()
    figure.savefig(buffer, dpi=figure.dpi, format="png")
    pyplot.close(figure)
    buffer.seek(0)
    Image.open(buffer).convert("RGB").quantize(colors=colors).save(out, optimize=True)
    return out


if __name__ == "__main__":
    main()
