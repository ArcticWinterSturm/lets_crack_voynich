"""
Shared data and tools of the cracker 'pary' (mark groups as written settings or rewrite rules).

Reads only ../pack.json. Nothing is merged: glyphs are EVA glyphs as the pack gives them
(ckh cth cph cfh, ch, sh and a run of i are single glyphs; 169v 169 170 171 172 195 r? are single signs).

Leaf reading: the transcript of RemoteFox for the six blocks it has (lines f66r.50 to f66r.62, his
columns kept), the reading of the project for everything else. Line f66r.63 (sign y), which the
project hangs under 'saly' and the transcript leaves out, stands as a block of its own named '(63)'.
"""

from __future__ import annotations

import re
import json
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
PACK = json.loads((HERE.parent / "pack.json").read_text())
GLYPH = re.compile(r"169v|169|170|171|172|195|r\?|c[ktpf]h|ch|sh|i+|.")
DESIGN = ("rary", "qor")
HELD_TRANSCRIPT = ("sals", "dary", "ykeol", "saly")
ROW = PACK["row"]
RINGS = {1: PACK["ring1"], 3: PACK["ring3"], 4: PACK["ring4"]}
ROW_PITCH = 360 / 68
_LCS: dict = {}


def glyphs(text: str) -> tuple[str, ...]:
    return tuple(GLYPH.findall(text))


def canon(sign: str) -> str:
    """
    One name for signs that the wheel and the leaf write differently: 169 of the leaf is 169v of the row, p stands where f stood.
    """
    return {"169": "169v", "p": "f"}.get(sign, sign)


def leaf() -> list[dict]:
    """
    Blocks of the leaf: {word, source, lines: [{sign, locus, cols, words}]}; cols are glyph tuples, one per column.
    """
    blocks: list[dict] = []
    loci = iter(f"f66r.{number}" for number in range(50, 63))
    for block in PACK["leaf_remotefox"]:
        lines = [{"sign": line["sign"], "locus": next(loci), "cols": [sum((glyphs(word) for word in column), ()) for column in line["columns"]], "words": [word for column in line["columns"] for word in column]} for line in block["lines"]]
        blocks.append({"word": block["column_word"], "source": "transcript", "lines": lines})

    known = {block["word"] for block in blocks}
    for block in PACK["leaf_project"]:
        lines = [{"sign": line["sign"], "locus": line["locus"], "cols": [glyphs(word) for word in line["words"]], "words": list(line["words"])} for line in block["lines"]]
        if block["column_word"] in known:
            extra = [line for line in lines if line["locus"] == "f66r.63"]
            if extra:
                blocks.append({"word": "(63)", "source": "project", "lines": extra})
            continue

        blocks.append({"word": block["column_word"], "source": "project", "lines": lines})
    return blocks


def project_leaf() -> list[dict]:
    """
    All fifteen blocks as the project reads them, every word a column of its own.
    """
    return [{"word": block["column_word"], "source": "project", "lines": [{"sign": line["sign"], "locus": line["locus"], "cols": [glyphs(word) for word in line["words"]], "words": list(line["words"])} for line in block["lines"]]} for block in PACK["leaf_project"]]


def split(blocks: list[dict]) -> tuple[list[dict], list[dict], list[dict]]:
    """
    Design blocks, held-out blocks of the transcript, held-out blocks that only the project reads.
    """
    design = [block for block in blocks if block["word"] in DESIGN]
    held = [block for block in blocks if block["word"] in HELD_TRANSCRIPT]
    rest = [block for block in blocks if block["word"] not in DESIGN and block["word"] not in HELD_TRANSCRIPT]
    return design, held, rest


def line_pairs(blocks: list[dict]) -> list[tuple[dict, dict, dict]]:
    """
    Every pair of written lines inside one block: (block, earlier line, later line).
    """
    pairs = []
    for block in blocks:
        written = [line for line in block["lines"] if line["cols"]]
        pairs += [(block, written[first], written[second]) for first in range(len(written)) for second in range(first + 1, len(written))]
    return pairs


def lcs(first: tuple, second: tuple) -> int:
    key = (first, second)
    if key in _LCS:
        return _LCS[key]

    previous = [0] * (len(second) + 1)
    for one in first:
        current = [0]
        for at, other in enumerate(second):
            current.append(previous[at] + 1 if one == other else max(previous[at + 1], current[at]))
        previous = current
    _LCS[key] = previous[-1]
    return previous[-1]


def aligned(first: tuple, second: tuple) -> list[tuple]:
    """
    Edit alignment with unit costs: pairs (glyph of first or None, glyph of second or None). Ties: pair before gap.
    """
    rows, columns = len(first), len(second)
    cost = [[0] * (columns + 1) for _ in range(rows + 1)]
    for row in range(rows + 1):
        cost[row][0] = row
    for column in range(columns + 1):
        cost[0][column] = column
    for row in range(1, rows + 1):
        for column in range(1, columns + 1):
            cost[row][column] = min(cost[row - 1][column - 1] + (first[row - 1] != second[column - 1]), cost[row - 1][column] + 1, cost[row][column - 1] + 1)

    pairs, row, column = [], rows, columns
    while row or column:
        if row and column and cost[row][column] == cost[row - 1][column - 1] + (first[row - 1] != second[column - 1]):
            pairs.append((first[row - 1], second[column - 1]))
            row, column = row - 1, column - 1
        elif row and cost[row][column] == cost[row - 1][column] + 1:
            pairs.append((first[row - 1], None))
            row -= 1
        else:
            pairs.append((None, second[column - 1]))
            column -= 1
    return pairs[::-1]


def excess(matrix: list[list[float]]) -> float:
    """
    Column excess: the sum over the columns two lines share minus what a shuffle of the second line among its places gives on average.
    """
    shared = min(len(matrix), len(matrix[0])) if matrix else 0
    if not shared:
        return 0.0

    diagonal = sum(matrix[at][at] for at in range(shared))
    expected = sum(sum(matrix[at]) for at in range(shared)) / len(matrix[0])
    return diagonal - expected


def shuffled_excess(matrix: list[list[float]], rng: random.Random) -> float:
    """
    The same number with the words of the second line dealt among its places.
    """
    shared = min(len(matrix), len(matrix[0])) if matrix else 0
    if not shared:
        return 0.0

    order = list(range(len(matrix[0])))
    rng.shuffle(order)
    diagonal = sum(matrix[at][order[at]] for at in range(shared))
    expected = sum(sum(matrix[at]) for at in range(shared)) / len(matrix[0])
    return diagonal - expected


def share(real: float, draws: list[float]) -> float:
    """
    Share of null draws that score at least as high as the real leaf (a draw equal to the real score counts).
    """
    return sum(draw >= real - 1e-9 for draw in draws) / len(draws)


class Wheel:
    """
    The wheel as lists of items; 'geometry' is 'angle' (the drawing as measured) or 'bucket' (every ring cut
    in equal cells counted from its start bar, the bar itself one cell: ring1 52, ring3 32, ring4 36, row 68).
    """

    def __init__(self, rings: dict | None = None, row: list | None = None) -> None:
        self.rings = rings or RINGS
        self.row = row or ROW

    def middle(self, name: int | str, at: int, geometry: str) -> float:
        if name == "row":
            return self.row[at]["middle"] if geometry == "angle" else (at + 0.5) * ROW_PITCH

        items = self.rings[name]
        return items[at]["middle"] if geometry == "angle" else (at + 1.5) * 360 / (len(items) + 1)

    def span(self, name: int | str, at: int, geometry: str) -> tuple[float, float]:
        if name == "row":
            return (self.row[at]["start"], self.row[at]["end"]) if geometry == "angle" else (at * ROW_PITCH, (at + 1) * ROW_PITCH)

        items = self.rings[name]
        cell = 360 / (len(items) + 1)
        return (items[at]["start"], items[at]["end"]) if geometry == "angle" else ((at + 1) * cell, (at + 2) * cell)

    def inner_places(self, sign: str, with_ring3: bool = False) -> list[tuple[int, int]]:
        """
        Places (ring, index) where a sign stands alone on the inner wheel.
        """
        sign = canon(sign)
        places = [(4, at) for at, item in enumerate(self.rings[4]) if canon(item["text"]) == sign]
        if with_ring3:
            places += [(3, at) for at, item in enumerate(self.rings[3]) if item["kind"] == "mark" and canon(item["text"]) == sign]
        return places

    def outer_places(self, sign: str, with_ring1: bool = False) -> list[tuple[str | int, int]]:
        sign = canon(sign)
        places: list[tuple[str | int, int]] = [("row", at) for at, cell in enumerate(self.row) if canon(cell["sign"]) == sign]
        if with_ring1:
            places += [(1, at) for at, item in enumerate(self.rings[1]) if item["kind"] == "mark" and canon(item["text"]) == sign]
        return places

    def turn(self, inner: tuple, outer: tuple, geometry: str) -> float:
        """
        Degrees clockwise the inner wheel is turned to stand with the inner place under the outer place.
        """
        return (self.middle(outer[0], outer[1], geometry) - self.middle(inner[0], inner[1], geometry)) % 360

    def row_over(self, angle: float, geometry: str) -> int | None:
        """
        Index of the row cell at an outer angle: the cell that holds the angle, else the nearest middle within half a pitch.
        """
        angle %= 360
        best, distance = None, ROW_PITCH / 2
        for at in range(len(self.row)):
            start, end = self.span("row", at, geometry)
            if (angle - start) % 360 <= (end - start) % 360:
                return at

            away = abs((self.middle("row", at, geometry) - angle + 180) % 360 - 180)
            if away < distance:
                best, distance = at, away
        return best

    def item_at(self, name: int, angle: float, geometry: str) -> int | None:
        """
        Index of the item of a ring whose span holds the angle (ring coordinates).
        """
        angle %= 360
        for at in range(len(self.rings[name])):
            start, end = self.span(name, at, geometry)
            if (angle - start) % 360 <= (end - start) % 360:
                return at
        return None

    def groups(self, name: int) -> list[dict]:
        """
        Mark groups of a ring in its own order: {marks: [index], glyphs, before: index of the word before, after: [indices of words up to the next group]}.
        """
        items = self.rings[name]
        found, at = [], 0
        while at < len(items):
            if items[at]["kind"] != "mark":
                at += 1
                continue

            marks = []
            while at < len(items) and items[at]["kind"] == "mark":
                marks.append(at)
                at += 1
            after = []
            follow = at
            while follow < len(items) and items[follow]["kind"] == "word":
                after.append(follow)
                follow += 1
            if follow == len(items):
                wrap = 0
                while wrap < len(items) and items[wrap]["kind"] == "word":
                    after.append(wrap)
                    wrap += 1
            found.append({"ring": name, "marks": marks, "glyphs": sum((glyphs(items[mark]["text"]) for mark in marks), ()), "signs": [items[mark]["text"] for mark in marks], "before": marks[0] - 1 if marks[0] else None, "after": after})
        return found


def dealt_ring(items: list[dict], rng: random.Random) -> list[dict]:
    """
    A ring with its items dealt anew: words among the word places, marks among the mark places; places (angles, kinds) stay.
    """
    words = [item["text"] for item in items if item["kind"] == "word"]
    marks = [item["text"] for item in items if item["kind"] == "mark"]
    rng.shuffle(words)
    rng.shuffle(marks)
    words, marks = iter(words), iter(marks)
    return [{**item, "text": next(words) if item["kind"] == "word" else next(marks)} for item in items]


def dealt_row(row: list[dict], rng: random.Random) -> list[dict]:
    """
    The row with its seventeen signs dealt anew among the seventeen places, the same in all four quarters (p keeps to the places of f).
    """
    signs = [cell["sign"] for cell in row[:17]]
    order = list(range(17))
    rng.shuffle(order)
    dealt = []
    for cell in row:
        sign = signs[order[cell["place"]]]
        if sign == "f" and cell["quarter"] >= 2:
            sign = "p"
        dealt.append({**cell, "sign": sign})
    return dealt


def dealt_wheel(rng: random.Random, names: tuple = (1, 3, 4, "row")) -> Wheel:
    rings = {name: (dealt_ring(items, rng) if name in names else items) for name, items in RINGS.items()}
    return Wheel(rings, dealt_row(ROW, rng) if "row" in names else ROW)


def sign_column(blocks: list[dict]) -> list[str]:
    return [line["sign"] for block in blocks for line in block["lines"]]


def with_signs(blocks: list[dict], signs: list[str]) -> list[dict]:
    """
    The same blocks with another column of signs (in the order of the lines).
    """
    signs = iter(signs)
    return [{**block, "lines": [{**line, "sign": next(signs)} for line in block["lines"]]} for block in blocks]


def dealt_signs(blocks: list[dict], rng: random.Random) -> list[dict]:
    """
    The signs of the whole leaf dealt anew among its lines.
    """
    signs = sign_column(blocks)
    rng.shuffle(signs)
    return with_signs(blocks, signs)


KINDS = ("columns", "signs", "usable", "rings")
KIND_NAMES = {"columns": "(a) columns", "signs": "(b) signs", "usable": "(b2) usable signs", "rings": "(c) rings"}


def dealt_signs_among(blocks: list[dict], usable: set[str], keys: list[float]) -> list[dict]:
    """
    The signs dealt anew only among the lines whose sign the procedure can use (in the order of the keys); the other lines keep theirs.
    """
    signs = sign_column(blocks)
    places = [at for at, sign in enumerate(signs) if sign in usable]
    order = sorted(places, key=lambda at: keys[at])
    dealt = list(signs)
    for place, source in zip(places, order):
        dealt[place] = signs[source]
    return with_signs(blocks, dealt)


def subset(blocks: list[dict], names: set[str]) -> list[dict]:
    return [block for block in blocks if block["word"] in names]


def name_of(variant: tuple) -> str:
    return "/".join("+".join(str(part) for part in piece) if isinstance(piece, tuple) else str(piece) for piece in variant)


def first_at_least(ordered: list[float], value: float) -> int:
    low, high = 0, len(ordered)
    while low < high:
        half = (low + high) // 2
        if ordered[half] < value:
            low = half + 1
        else:
            high = half
    return low


def best_of(result: dict, kind: str, tested: list[tuple]) -> tuple[float, float]:
    """
    Best share of the real leaf over the variants, and the share of null draws whose own best share is as small.
    """
    draws = len(next(iter(result[kind].values())))
    real_best = min(share(result["real"][variant], result[kind][variant]) for variant in tested)
    ordered = {variant: sorted(result[kind][variant]) for variant in tested}
    as_small = 0
    for at in range(draws):
        best = min((draws - first_at_least(ordered[variant], result[kind][variant][at] - 1e-9)) / draws for variant in tested)
        as_small += best <= real_best + 1e-12
    return real_best, as_small / draws


def worst_share(result: dict, variant: tuple) -> float:
    return max(share(result["real"][variant], result[kind][variant]) for kind in KINDS if kind in result and variant not in result.get("skip", {}).get(kind, ()))


def report(result: dict, tested: list[tuple], title: str) -> None:
    kinds = [kind for kind in KINDS if kind in result]
    print(title)
    print(f"  {'variant':34} units   score   " + "   ".join(f"{KIND_NAMES[kind]:21}" for kind in kinds))
    for variant in tested:
        cells = []
        for kind in kinds:
            draws = result[kind][variant]
            cells.append(f"{share(result['real'][variant], draws):5.3f} (mean {sum(draws) / len(draws):6.2f})")
        print(f"  {name_of(variant):34} {result['units'][variant]:5d} {result['real'][variant]:7.2f}   " + "   ".join(cells))
    for kind in kinds:
        best, corrected = best_of(result, kind, tested)
        print(f"  best-of-{len(tested)} under null {KIND_NAMES[kind]}: best real share {best:.4f}, share of draws with a best share as small {corrected:.4f}")


if __name__ == "__main__":
    wheel = Wheel()
    for name in (1, 3, 4):
        print("ring", name)
        for group in wheel.groups(name):
            print("   ", " ".join(group["signs"]), "| before:", RINGS[name][group["before"]]["text"] if group["before"] is not None else "-", "| after:", " ".join(RINGS[name][at]["text"] for at in group["after"]))
    for block in leaf():
        print(block["word"], block["source"], [(line["sign"], line["locus"], len(line["cols"])) for line in block["lines"]])
