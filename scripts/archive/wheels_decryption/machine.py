"""
The wheel of f57v as a machine to be turned from code, like the page in tools/f57v_kolo turned by hand.

A line goes from the centre of the wheel at one angle (0 degrees at the top, clockwise). Every one of the five
wheels has its symbols in the order they stand round it, and read() gives the symbol that stands on the line.
rotate(steps) turns a wheel by whole symbols: one step moves the symbol on the line away and puts its
neighbour there, so a step is one symbol, not a fixed angle (the symbols are not evenly spaced).

  wheel1  outer ring, 54 items            data/f57v_prstence.tsv, ring 1
  wheel2  the row of seventeen, 68 items  ring 2
  wheel3  31 items                        ring 3
  wheel4  35 items                        ring 4
  wheel5  centre, the eight inscriptions  scripts/f57v_drawing.py (ALONG with their span, RAYS at their angle)

Directions: a positive number turns the wheel to the right (clockwise), so the symbol counter-clockwise of the
line comes onto it; a negative number turns it to the left. The line starts where the word `dairal` stands
outside the wheel (317 degrees, scripts/f57v_turntable.py). Where the line falls in a gap between symbols, the
nearest symbol counts as the one on it.

Run with scripts on the path: PYTHONPATH=scripts uv run python -c "from wheels_decryption import DecryptionMachine"
"""

from __future__ import annotations

import csv
from pathlib import Path
from f57v_drawing import ALONG
from f57v_drawing import RAYS

RINGS_TABLE = Path(__file__).resolve().parents[2] / "data" / "f57v_prstence.tsv"
DAIRAL = 317.0


def norm(angle: float) -> float:
    return angle % 360


def distance(angle: float, start: float, end: float) -> float:
    """How far an angle lies from a symbol spanning start to end clockwise; zero inside it."""
    if norm(angle - start) <= norm(end - start):
        return 0.0
    return min(norm(start - angle), norm(angle - end))


class Wheel:
    def __init__(self, name: str, symbols: list[tuple[str, float, float]], machine: DecryptionMachine):
        self.name = name
        self.symbols = sorted(symbols, key=lambda symbol: symbol[1])
        self.machine = machine
        self.turned = 0

    def rotate(self, steps: int) -> None:
        self.turned += steps

    def under_line(self) -> int:
        """Index of the symbol on the line with the wheel unturned."""
        angle = self.machine.angle
        return min(range(len(self.symbols)), key=lambda i: distance(angle, self.symbols[i][1], self.symbols[i][2]))

    def read(self) -> str:
        return self.symbols[(self.under_line() - self.turned) % len(self.symbols)][0]

    def __len__(self) -> int:
        return len(self.symbols)

    def __repr__(self) -> str:
        return f"<{self.name}: {self.read()!r}, turned {self.turned}>"


class DecryptionMachine:
    def __init__(self) -> None:
        self.angle = DAIRAL
        rings: dict[int, list[tuple[str, float, float]]] = {1: [], 2: [], 3: [], 4: []}
        with RINGS_TABLE.open(encoding="utf-8") as table:
            for row in csv.DictReader(table, delimiter="\t"):
                rings[int(row["prstenec"])].append((row["text"], float(row["uhel_zacatku"]), float(row["uhel_konce"])))
        centre = [(label, start, end) for label, start, end, _ in ALONG] + [(label, angle, angle) for label, angle, *_ in RAYS]
        self.wheel1 = Wheel("wheel1", rings[1], self)
        self.wheel2 = Wheel("wheel2", rings[2], self)
        self.wheel3 = Wheel("wheel3", rings[3], self)
        self.wheel4 = Wheel("wheel4", rings[4], self)
        self.wheel5 = Wheel("wheel5", centre, self)
        self.wheels = (self.wheel1, self.wheel2, self.wheel3, self.wheel4, self.wheel5)

    def set_angle(self, angle: float) -> None:
        self.angle = norm(angle)

    def read(self) -> tuple[str, ...]:
        """What every wheel has on the line, from the outer ring to the centre."""
        return tuple(wheel.read() for wheel in self.wheels)

    def reset(self) -> None:
        self.angle = DAIRAL
        for wheel in self.wheels:
            wheel.turned = 0

    def __repr__(self) -> str:
        return f"<DecryptionMachine at {self.angle:g} degrees: {' | '.join(self.read())}>"
