"""
The wheel the programs of the brute-force families ran on (Wheel: four rings with their items and arcs, the
primitive moves and emits; Program, cut_turn). Taken verbatim from wheel_programs.py (archived) in phase 1b of the
refactor; box.sources.wheel.programs_wheel builds it over rings(reading).
"""

from __future__ import annotations

from box.sources import ring_table
from lines import GLYPHS
from dataclasses import dataclass


@dataclass(frozen=True)
class Program:
    start: int
    path1: tuple[str, ...]
    emit1: str
    path2: tuple[str, ...] | None = None
    emit2: str | None = None
    join: str = "cat"

    def __str__(self) -> str:
        a = f"k{self.start} {' '.join(self.path1) or '·'} {self.emit1}"
        if self.path2 is None:
            return a
        return a + (" + " if self.join == "cat" else " | ") + f"{' '.join(self.path2) or '·'} {self.emit2}"


class Wheel:
    """The four rings with their items and arcs, and the primitive moves and emits."""

    def __init__(self, rings: dict[int, list[tuple[str, float, float]]]):
        self.rings = {r: [(t, s, e) for t, s, e in rings[r]] for r in (1, 2, 3, 4)}
        self.mid = {r: [ring_table.middle(s, e) for _, s, e in self.rings[r]] for r in self.rings}
        self.glyphs = {r: [([t] if any(ch.isdigit() for ch in t) else GLYPHS.findall(t)) for t, _, _ in self.rings[r]] for r in self.rings}
        self.text_index = {}
        for r in self.rings:
            for i, (t, _, _) in enumerate(self.rings[r]):
                self.text_index.setdefault(t, []).append((r, i))

    def at_angle(self, ring: int, angle: float) -> int | None:
        for i, (_, s, e) in enumerate(self.rings[ring]):
            if (angle - s) % 360 <= (e - s) % 360:
                return i
        return None

    def nearest(self, ring: int, angle: float) -> int:
        return min(range(len(self.rings[ring])), key=lambda i: min((angle - self.mid[ring][i]) % 360, (self.mid[ring][i] - angle) % 360))

    def move(self, pos: tuple[int, int], name: str, turn) -> tuple[int, int] | None:
        """One move from (ring, item); a turn applies when crossing a cut between rings. `turn` is the number of
        clicks of the inner wheel (rings 3 and 4) against the outer (the one cut between 2 and 3), or a dict
        {(outer ring, inner ring): clicks} for a device cut in more places (RemoteFox, 14 Oct: the cut between
        2 and 3 is sure, a second one may be between 1 and 2 or between 3 and 4)."""
        r, i = pos
        a = self.mid[r][i]
        if name == "below":
            if r == 4:
                return None
            target = r + 1
            a = (a - cut_turn(turn, r) * ring_table.CLICK) % 360
            j = self.at_angle(target, a)
            return (target, j) if j is not None else None
        if name == "above":
            if r == 1:
                return None
            target = r - 1
            a = (a + cut_turn(turn, target) * ring_table.CLICK) % 360
            j = self.at_angle(target, a)
            return (target, j) if j is not None else None
        if name == "opposite":
            return (r, self.nearest(r, (a + 180) % 360))
        if name == "quarter":
            return (r, self.nearest(r, (a + 90) % 360))
        if name == "facing":
            q = int(a // 90)
            return (r, self.nearest(r, (q * 90 + (90 - (a - q * 90))) % 360))
        if name == "next":
            return (r, (i + 1) % len(self.rings[r]))
        if name == "prev":
            return (r, (i - 1) % len(self.rings[r]))
        if name == "twin":
            others = [(rr, ii) for rr, ii in self.text_index.get(self.rings[r][i][0], []) if rr != r]
            return others[0] if others else None
        raise ValueError(name)

    def emit(self, pos: tuple[int, int], name: str, turn) -> str | None:
        r, i = pos
        g = self.glyphs[r][i]
        if name == "whole":
            return "".join(g)
        if name == "half1":
            return "".join(g[:max(1, len(g) // 2)]) if len(g) >= 2 else None
        if name == "half2":
            return "".join(g[max(1, len(g) // 2):]) if len(g) >= 2 else None
        if name == "sign":
            return g[0] if len(g) == 1 else None
        if name in ("first2", "first3", "last2", "last3"):
            n = int(name[-1])
            if len(g) <= n:
                return None
            return "".join(g[:n]) if name.startswith("first") else "".join(g[-n:])
        if name in ("proj_above", "proj_below"):
            target = r - 1 if name == "proj_above" else r + 1
            if target not in self.rings:
                return None
            _, s, e = self.rings[r][i]
            shift = cut_turn(turn, target) * ring_table.CLICK if target < r else -cut_turn(turn, r) * ring_table.CLICK
            s, e = (s + shift) % 360, (e + shift) % 360
            out = []
            for j, (t, s2, e2) in enumerate(self.rings[target]):
                gl = self.glyphs[target][j]
                span = (e2 - s2) % 360
                for k, glyph in enumerate(gl):
                    a = (s2 + span * (k + 0.5) / len(gl)) % 360
                    if (a - s) % 360 <= (e - s) % 360:
                        out.append((a, glyph))
            return "".join(glyph for _, glyph in sorted(out, key=lambda x: (x[0] - s) % 360)) or None
        raise ValueError(name)

    def run(self, program: Program, start_item: int, turn) -> str | None:
        piece = self.branch(program.start, start_item, program.path1, program.emit1, turn)
        if piece is None and program.join != "or":
            return None
        if piece is None:
            return self.branch(program.start, start_item, program.path2, program.emit2, turn)
        if program.path2 is None:
            return piece
        second = self.branch(program.start, start_item, program.path2, program.emit2, turn)
        if program.join == "or":
            return piece or second
        return piece + second if second else None

    def branch(self, start: int, item: int, path: tuple[str, ...], emit: str, turn) -> str | None:
        pos: tuple[int, int] | None = (start, item)
        for name in path:
            pos = self.move(pos, name, turn)
            if pos is None:
                return None
        return self.emit(pos, emit, turn)

    def table(self, program: Program) -> tuple[tuple[tuple[int, str | None], ...], ...]:
        """For every turn (0 to 16), for every start item, the piece; the identity of the program."""
        n = len(self.rings[program.start])
        return tuple(tuple((i, self.run(program, i, turn)) for i in range(n)) for turn in range(ring_table.TURNS))


def cut_turn(turn, outer: int) -> int:
    """The clicks at the cut between ring `outer` and ring outer + 1: an int turn sits at the cut 2/3 only."""
    if isinstance(turn, dict):
        return turn.get((outer, outer + 1), 0)
    return turn if outer == 2 else 0
