"""
Independent recount of the cracker family 'baleni' (wheel of f57v as buckets, leaf f66r).

Question: do the lines of one column word of f66r read the same items of ring 4
when each line is set by its own sign (frozen variant 'G4/2 | penult | bench 1'),
and does the wheel-free variant 'ZERO | after_e' agree more than chance?

Measure: agreeing columns over all pairs of lines of all blocks.
Nulls: (a) the groups of every line shuffled among its columns, (b) the signs dealt
anew among the scored lines, (c) the items of ring 4 dealt anew (marks among mark
places, words among word places).

Written from the text of the claim only, before the cracker's code was read.
Nothing is merged except what the procedure states: ch and sh read as the row sign c,
a gallows inside a bench as the plain gallows, p as f.

Run: python3 verify.py [draws]
"""

from __future__ import annotations

import re
import sys
import json
import random
from pathlib import Path
from typing import Callable
from dataclasses import dataclass

PACK = Path(__file__).resolve().parent.parent / "pack.json"

GLYPH = re.compile(r"c[ktpf]h|ch|sh|i+|.")
ROW = ("o", "l", "d", "r", "v", "x", "k", "m", "f", "169v", "t", "r?", "170", "171", "y", "c", "172")
PLACE = {sign: place for place, sign in enumerate(ROW)}
LINE_SIGN_ON_ROW = {"169": "169v", "p": "f"}
GLYPH_ON_ROW = {"ch": "c", "sh": "c", "ckh": "k", "cth": "t", "cph": "f", "cfh": "f", "p": "f"}

DESIGN = ("rary", "qor")
HELDOUT_TRANSCRIPT = ("sals", "dary", "ykeol", "saly")
HELDOUT_PROJECT = ("salf", "qotesy", "ykaly", "saiin", "qokal", "qolsa")

Reader = Callable[[str, str], "str | None"]


def main() -> None:
    draws = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
    pack = json.loads(PACK.read_text())
    cells = ring4_cells(pack)
    transcript = transcript_blocks(pack)
    project = project_blocks(pack)

    design = [transcript[name] for name in DESIGN]
    heldout_transcript = [transcript[name] for name in HELDOUT_TRANSCRIPT]
    heldout_project = [project[name] for name in HELDOUT_PROJECT]
    heldout = heldout_transcript + heldout_project

    print("ring 4 cells:", " ".join(f"{number}:{item}" for number, item in enumerate(cells)))
    print()
    print("column pairs: design", column_pairs(design), "| held-out", column_pairs(heldout),
          "= transcript", column_pairs(heldout_transcript), "+ project", column_pairs(heldout_project))
    print()

    wheel = wheel_reader(cells)
    print("== G4/2 | penult | bench 1 ==")
    print_walk(design + heldout, cells)
    print("design", agreeing_columns(design, wheel), "of", column_pairs(design))
    print("held-out", agreeing_columns(heldout, wheel), "of", column_pairs(heldout),
          "| transcript", agreeing_columns(heldout_transcript, wheel),
          "| project", agreeing_columns(heldout_project, wheel))
    print()

    for label, blocks in (("design", design), ("held-out", heldout)):
        real = agreeing_columns(blocks, wheel)
        rng = random.Random(20261010)
        columns = [agreeing_columns(shuffled_columns(blocks, rng), wheel) for _ in range(draws)]
        signs = [agreeing_columns(dealt_signs(blocks, rng), wheel) for _ in range(draws)]
        wheels = [agreeing_columns(blocks, wheel_reader(dealt_wheel(pack, rng))) for _ in range(draws)]
        print(f"{label}: real {real}, {draws} draws each")
        print_null("(a) columns shuffled", real, columns)
        print_null("(b) signs dealt anew", real, signs)
        print_null("(c) wheel dealt anew", real, wheels)
    print()

    print("== ZERO | after_e ==")
    for name, read in (("raw glyph", after_e_raw), ("read as row sign", after_e_on_row),
                       ("ch~sh k~t p~f merged", after_e_merged)):
        print(f"-- {name}")
        print("design", agreeing_columns(design, read), "of", column_pairs(design))
        print("held-out", agreeing_columns(heldout, read), "of", column_pairs(heldout),
              "| transcript", agreeing_columns(heldout_transcript, read),
              "| project", agreeing_columns(heldout_project, read))
        real = agreeing_columns(heldout, read)
        rng = random.Random(20261010)
        columns = [agreeing_columns(shuffled_columns(heldout, rng), read) for _ in range(draws)]
        print_null("(a) columns shuffled", real, columns)


def ring4_cells(pack: dict) -> list[str]:
    return [item["text"] for item in pack["ring4"]] + ["bar"]


def transcript_blocks(pack: dict) -> dict[str, Block]:
    return {
        block["column_word"]: Block(
            block["column_word"],
            tuple(
                Line(line["sign"], tuple("".join(column) for column in line["columns"]))
                for line in block["lines"]
            ),
        )
        for block in pack["leaf_remotefox"]
    }


def project_blocks(pack: dict) -> dict[str, Block]:
    return {
        block["column_word"]: Block(
            block["column_word"],
            tuple(Line(line["sign"], tuple(line["words"])) for line in block["lines"]),
        )
        for block in pack["leaf_project"]
    }


def column_pairs(blocks: list[Block]) -> int:
    return sum(
        min(len(first.groups), len(second.groups))
        for block in blocks
        for first, second in line_pairs(block)
    )


def agreeing_columns(blocks: list[Block], read: Reader) -> int:
    return sum(
        1
        for block in blocks
        for first, second in line_pairs(block)
        for one, other in zip(first.groups, second.groups)
        if same_value(read(one, first.sign), read(other, second.sign))
    )


def line_pairs(block: Block) -> list[tuple[Line, Line]]:
    lines = block.lines

    return [(lines[i], lines[j]) for i in range(len(lines)) for j in range(i + 1, len(lines))]


def same_value(one: str | None, other: str | None) -> bool:
    return one is not None and one == other


def wheel_reader(cells: list[str]) -> Reader:
    def read(group: str, line_sign: str) -> str | None:
        cell = ring4_cell(group, line_sign)

        return None if cell is None else cells[cell]

    return read


def ring4_cell(group: str, line_sign: str) -> int | None:
    """
    Steps 2 to 5 of the claim: the cell of ring 4 a group points at under the line's sign.

    Returns:
        The cell number counted clockwise from the first o of ring 4, or None when the
        line cannot be set or the group carries no row sign.
    """
    index = PLACE.get(LINE_SIGN_ON_ROW.get(line_sign, line_sign))
    carried = carried_place(group)

    if index is None or carried is None:
        return None

    row_cells = (carried - index + 34) % 68

    return ((18 * row_cells + 17) // 34) % 36


def carried_place(group: str) -> int | None:
    glyphs = GLYPH.findall(group)

    if len(glyphs) < 2:
        return None

    return PLACE.get(on_row(glyphs[-2]))


def on_row(glyph: str) -> str:
    return GLYPH_ON_ROW.get(glyph, glyph)


def after_e_raw(group: str, line_sign: str) -> str | None:
    glyphs = GLYPH.findall(group)

    if "e" not in glyphs:
        return None

    position = glyphs.index("e")
    while position < len(glyphs) and glyphs[position] == "e":
        position += 1

    return glyphs[position] if position < len(glyphs) else None


def after_e_on_row(group: str, line_sign: str) -> str | None:
    glyph = after_e_raw(group, line_sign)

    if glyph is None or on_row(glyph) not in PLACE:
        return None

    return on_row(glyph)


def after_e_merged(group: str, line_sign: str) -> str | None:
    glyph = after_e_raw(group, line_sign)
    merged = {"sh": "ch", "t": "k", "f": "p", "cth": "ckh", "cfh": "cph"}

    return None if glyph is None else merged.get(glyph, glyph)


def shuffled_columns(blocks: list[Block], rng: random.Random) -> list[Block]:
    return [
        Block(block.name, tuple(Line(line.sign, tuple(rng.sample(line.groups, len(line.groups))))
                                for line in block.lines))
        for block in blocks
    ]


def dealt_signs(blocks: list[Block], rng: random.Random) -> list[Block]:
    signs = [line.sign for block in blocks for line in block.lines]
    rng.shuffle(signs)
    dealt = iter(signs)

    return [
        Block(block.name, tuple(Line(next(dealt), line.groups) for line in block.lines))
        for block in blocks
    ]


def dealt_wheel(pack: dict, rng: random.Random) -> list[str]:
    items = pack["ring4"]
    cells = [item["text"] for item in items]

    for kind in ("mark", "word"):
        places = [number for number, item in enumerate(items) if item["kind"] == kind]
        texts = [cells[number] for number in places]
        rng.shuffle(texts)
        for number, text in zip(places, texts):
            cells[number] = text

    return cells + ["bar"]


def print_walk(blocks: list[Block], cells: list[str]) -> None:
    read = wheel_reader(cells)

    for block in blocks:
        print(f"block {block.name}")
        for line in block.lines:
            walked = [
                f"{group}>{'-' if ring4_cell(group, line.sign) is None else ring4_cell(group, line.sign)}"
                f"={read(group, line.sign) or '-'}"
                for group in line.groups
            ]
            print(f"   {line.sign:>4}: " + "  ".join(walked))
        for first, second in line_pairs(block):
            hits = [
                number + 1
                for number, (one, other) in enumerate(zip(first.groups, second.groups))
                if same_value(read(one, first.sign), read(other, second.sign))
            ]
            print(f"   pair {first.sign}/{second.sign}: agreeing columns {hits}")


def print_null(label: str, real: int, draws: list[int]) -> None:
    mean = sum(draws) / len(draws)
    share = sum(1 for value in draws if value >= real) / len(draws)
    print(f"   {label}: mean {mean:.2f}, share >= real {share:.4f}")


@dataclass(frozen=True)
class Line:
    sign: str
    groups: tuple[str, ...]


@dataclass(frozen=True)
class Block:
    name: str
    lines: tuple[Line, ...]


if __name__ == "__main__":
    main()
