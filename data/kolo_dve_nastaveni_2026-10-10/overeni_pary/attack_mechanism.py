"""
Where do the five agreeing columns of the held-out score come from, and how firmly do they stand?

1. each agreeing column: the two leaf words, the ring3 words they are taken for, the two turns, how the row sign was read;
2. the reading rule changed a little (tolerance of the fallback, likeness threshold, quarter of the row, copy on ring4);
3. the measured angles shaken by a small error;
4. the wheel cut in equal cells (bucket geometry).
"""

from __future__ import annotations

import copy
import random
import core

PITCH = 360 / 68


class Loose(core.Wheel):
    """
    The same procedure with its fixed parameters opened.
    """

    def __init__(self, tolerance: float = core.HALF_PITCH, threshold: float = core.THRESHOLD, quarter: int = 0, copy_at: int = 0, strict: bool = False, **rings) -> None:
        super().__init__(**rings)
        self.tolerance = tolerance
        self.threshold = threshold
        self.quarter = quarter
        self.copy_at = copy_at
        self.strict = strict

    def inner_place(self, sign: str) -> float | None:
        sign = self.sign_fold(sign)
        found = [item["middle"] for item in self.ring4 if item["text"] == sign]
        if not found:
            return None
        return found[min(self.copy_at, len(found) - 1)] if self.copy_at >= 0 else found[-1]

    def outer_place(self, sign: str) -> float | None:
        sign = self.sign_fold(sign)
        for cell in self.row[17 * self.quarter : 17 * self.quarter + 17]:
            if self.sign_fold(cell["sign"]) == sign:
                return cell["middle"]
        return None

    def best_word(self, word: str) -> dict | None:
        if word not in self._best:
            best, top = None, 0.0
            for item in self.words:
                score = core.likeness(word, item["text"])
                if score > top + 1e-12:
                    best, top = item, score
            enough = top > self.threshold + 1e-12 if self.strict else top >= self.threshold - 1e-12
            self._best[word] = best if enough else None
        return self._best[word]

    def cell_at(self, angle: float) -> str | None:
        angle %= 360
        for cell in self.row:
            if (angle - cell["start"]) % 360 <= (cell["end"] - cell["start"]) % 360:
                return self.sign_fold(cell["sign"])
        nearest = min(self.row, key=lambda cell: core.distance(cell["middle"], angle))
        if core.distance(nearest["middle"], angle) <= self.tolerance:
            return self.sign_fold(nearest["sign"])
        return None


def how_read(wheel: core.Wheel, angle: float) -> str:
    angle %= 360
    for cell in wheel.row:
        if (angle - cell["start"]) % 360 <= (cell["end"] - cell["start"]) % 360:
            edge = min((angle - cell["start"]) % 360, (cell["end"] - angle) % 360)
            return f"inside the cell {cell['sign']} of quarter {cell['quarter'] + 1} ({cell['start']} to {cell['end']}), {edge:.1f} from its edge"
    nearest = min(wheel.row, key=lambda cell: core.distance(cell["middle"], angle))
    away = core.distance(nearest["middle"], angle)
    return f"OUTSIDE every cell; fallback to {nearest['sign']} of quarter {nearest['quarter'] + 1} ({nearest['start']} to {nearest['end']}), {away:.2f} from its middle, {core.HALF_PITCH - away:.2f} inside the tolerance"


def mechanism(blocks: list[dict]) -> None:
    wheel = core.Wheel()
    print("== the agreeing columns one by one")
    for block in blocks:
        lines = block["lines"]
        turns = core.turns_of(wheel, [line["sign"] for line in lines])
        for first in range(len(lines)):
            for second in range(first + 1, len(lines)):
                if turns[first] is None or turns[second] is None or not lines[first]["columns"] or not lines[second]["columns"]:
                    continue
                gap = core.distance(turns[first], turns[second])
                print(f"  pair {lines[first]['locus']}/{lines[second]['locus']}: turns {turns[first]:.1f} and {turns[second]:.1f}, apart {gap:.1f} degrees")
                for at, (one, other) in enumerate(zip(lines[first]["columns"], lines[second]["columns"]), 1):
                    a, b = wheel.best_word(one), wheel.best_word(other)
                    if a is None or b is None:
                        continue
                    sign_a, sign_b = wheel.cell_at(a["middle"] + turns[first]), wheel.cell_at(b["middle"] + turns[second])
                    if sign_a is None or sign_a != sign_b:
                        continue
                    print(f"    column {at}: {one} as {a['text']} ({core.likeness(one, a['text']):.2f}) / {other} as {b['text']} ({core.likeness(other, b['text']):.2f}) -> {sign_a}; {'SAME ring word' if a['index'] == b['index'] else 'different ring words'}")
                    print(f"        {lines[first]['locus']}: {(a['middle'] + turns[first]) % 360:.1f} {how_read(wheel, a['middle'] + turns[first])}")
                    print(f"        {lines[second]['locus']}: {(b['middle'] + turns[second]) % 360:.1f} {how_read(wheel, b['middle'] + turns[second])}")


def line_of(result: dict) -> str:
    return f"pairs {result['pairs']}, columns {result['columns']}, agree {result['agree']}, expected {result['expected']:.2f}, excess {result['excess']:.2f}"


def shares(wheel: core.Wheel, blocks: list[dict], draws: int = 1000, seed: int = 9) -> str:
    real = core.score_blocks(wheel, blocks)
    rng = random.Random(seed)
    high = 0
    for _ in range(draws):
        dealt = copy.deepcopy(blocks)
        for block in dealt:
            for line in block["lines"]:
                rng.shuffle(line["columns"])
        high += core.score_blocks(wheel, dealt)["excess"] >= real["excess"] - 1e-9
    return f"{line_of(real)}; columns dealt {high / draws:.3f}"


def rules(blocks: list[dict], design: list[dict]) -> None:
    print("== the fallback of step 5 (nearest middle within the tolerance) changed; held-out | design")
    for tolerance in (0.0, 1.0, 1.5, 2.0, 2.5, 2.55, 2.6, 2.65, 2.7, 3.0, 4.0, 99.0):
        wheel = Loose(tolerance=tolerance)
        print(f"  tolerance {tolerance:5.2f}: {shares(wheel, blocks)} | design {line_of(core.score_blocks(Loose(tolerance=tolerance), design))}")
    print("== the likeness threshold of step 4 changed; held-out | design")
    for threshold, strict in ((0.5, False), (0.55, False), (0.6, False), (0.6, True), (0.65, False), (0.7, False), (0.75, False)):
        wheel = Loose(threshold=threshold, strict=strict)
        print(f"  likeness {'>' if strict else '>='} {threshold:.2f}: {shares(wheel, blocks)} | design {line_of(core.score_blocks(Loose(threshold=threshold, strict=strict), design))}")
    print("== the quarter of the row in which the next sign is found (step 2); held-out | design")
    for quarter in range(4):
        wheel = Loose(quarter=quarter)
        print(f"  quarter {quarter + 1}: {shares(wheel, blocks)} | design {line_of(core.score_blocks(Loose(quarter=quarter), design))}")
    print("== the copy of the line sign on ring4 (step 2); held-out | design")
    for copy_at, name in ((0, "first"), (1, "second (or last)"), (-1, "last")):
        wheel = Loose(copy_at=copy_at)
        print(f"  {name}: {shares(wheel, blocks)} | design {line_of(core.score_blocks(Loose(copy_at=copy_at), design))}")


def shaken(blocks: list[dict], draws: int = 2000) -> None:
    print("== measured angles shaken: every row cell and every item of ring3 and ring4 moved by its own error (normal, sd in degrees)")
    for spread in (0.05, 0.1, 0.2, 0.3, 0.5, 0.75, 1.0):
        rng = random.Random(int(spread * 1000))
        counts, excesses = [], []
        for _ in range(draws):
            row = []
            for cell in core.PACK["row"]:
                move = rng.gauss(0, spread)
                row.append({**cell, "start": cell["start"] + move, "middle": cell["middle"] + move, "end": cell["end"] + move})
            ring3 = [{**item, "middle": item["middle"] + rng.gauss(0, spread)} for item in core.PACK["ring3"]]
            ring4 = [{**item, "middle": item["middle"] + rng.gauss(0, spread)} for item in core.PACK["ring4"]]
            result = core.score_blocks(core.Wheel(ring3=ring3, ring4=ring4, row=row), blocks)
            counts.append(result["agree"])
            excesses.append(result["excess"])
        spread_of = {value: counts.count(value) / draws for value in sorted(set(counts))}
        print(f"  sd {spread:4.2f}: agree 5 or more in {sum(count >= 5 for count in counts) / draws:.3f}, excess 3.27 or more in {sum(excess >= 3.27 - 1e-9 for excess in excesses) / draws:.3f}, mean agree {sum(counts) / draws:.2f}, mean excess {sum(excesses) / draws:.2f}; agree: " + " ".join(f"{value}:{part:.2f}" for value, part in spread_of.items()))
    print("== the centre of the inner wheel moved against the outer one is not modelled; a common shift of all inner items changes nothing, it is a turn")


def bucket_wheel() -> core.Wheel:
    """
    Equal cells counted from the start bar, the bar itself one cell: ring3 32, ring4 36; the row 68 cells without a bar.
    """
    row = [{**cell, "start": at * PITCH, "middle": (at + 0.5) * PITCH, "end": (at + 1) * PITCH} for at, cell in enumerate(core.PACK["row"])]
    rings = {}
    for name in ("ring3", "ring4"):
        items = core.PACK[name]
        width = 360 / (len(items) + 1)
        rings[name] = [{**item, "start": (at + 1) * width, "middle": (at + 1.5) * width, "end": (at + 2) * width} for at, item in enumerate(items)]
    return core.Wheel(ring3=rings["ring3"], ring4=rings["ring4"], row=row)


def quarters() -> None:
    print("== the quarters of the row as measured")
    starts = core.PACK["row_quarter_starts"]
    print("  start of each quarter:", starts, "width:", [round((starts[(at + 1) % 4] - starts[at]) % 360, 1) for at in range(4)])
    for place in (0, 8, 11, 16):
        middles = [core.PACK["row"][quarter * 17 + place]["middle"] for quarter in range(4)]
        print(f"  place {place} ({core.PACK['row'][place]['sign']}): middles {middles}, steps {[round((middles[(at + 1) % 4] - middles[at]) % 360, 1) for at in range(4)]}")
    steps = []
    for place in range(17):
        middles = [core.PACK["row"][quarter * 17 + place]["middle"] for quarter in range(4)]
        steps.append([(middles[(at + 1) % 4] - middles[at]) % 360 for at in range(4)])
    print("  step from a sign to the same sign of the next quarter, lowest and highest over the 17 places:", [f"{min(step[at] for step in steps):.1f}-{max(step[at] for step in steps):.1f}" for at in range(4)])
    widths = [(cell["end"] - cell["start"]) % 360 for cell in core.PACK["row"]]
    covered = sum(widths)
    print(f"  the 68 cells cover {covered:.1f} of 360 degrees; with the fallback of 2.65 the readable part is {readable(core.HALF_PITCH):.1f} degrees, without it {readable(0):.1f}")


def readable(tolerance: float) -> float:
    wheel = Loose(tolerance=tolerance)
    return sum(wheel.cell_at(step / 10) is not None for step in range(3600)) / 10


if __name__ == "__main__":
    held = core.project_only_blocks()
    design = core.transcript_blocks(core.DESIGN)
    quarters()
    mechanism(held)
    mechanism(design)
    rules(held, design)
    shaken(held)
    print("== bucket geometry (equal cells)")
    print("  held-out:", shares(bucket_wheel(), held))
    print("  design:  ", shares(bucket_wheel(), design))
