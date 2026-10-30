"""
Brute force over PROCEDURES on the wheel of f57v (RemoteFox, 14 Oct 2026, 3 a.m.: "najdu písmeno na kruhu 2, najdu
protiklad na kruhu 4, vyberu půlku slova z kruhu 3 a přidám druhou půlku slova z kruhu 1 ... VŠECHNO"). A procedure
is a small program over the wheel; every program up to a given length is enumerated, programs that give the same
table are merged, and each table is a device for the wheel breaker (lamac_hruba.py).

Geometry   rings 1 (outermost) to 4 (innermost) from f57v_prstence.tsv, every item with its arc; the inner wheel
           (rings 3 and 4) turns against the outer (1 and 2) by TURN clicks of a row place; a move crossing the
           seam between 2 and 3 applies the turn.
Start      the letter sits on ring START as an item (the key is letter <-> item, free): 1, 2, 3 or 4.
Moves      below (inward, by angle), above (outward), opposite (+180 degrees), quarter (+90), facing (mirror inside
           the quarter), next, prev (neighbouring item of the ring), twin (the same text on another ring).
Emits      whole (the item's text), half1, half2 (its halves), sign (only when the item is a single sign),
           first2, first3, last2, last3 (the first or last glyphs of a longer item: RemoteFox, "1 až 3 písmena
           voynichu"), proj_above / proj_below (the stretch of the neighbouring ring's text over this item's arc).
Program    START, path 1 (0 to 2 moves), emit 1, and optionally path 2 (0 to 2 moves from the start) and emit 2,
           joined "cat" (the written piece is emit 1 + emit 2) or "or" (emit 1 where it exists, else emit 2:
           RemoteFox, 14 Oct: the scribe writes from ring 3 or from ring 1; the decoder need not know the rule).
Table      for every start item and every turn, the piece written. Programs with the same table are one.

The tables file is 676 MB: it lives OUTSIDE the synced tree (VOYNICH_TABLES=~/voynich_tables/wheel_programs_tables.jsonl
on the Pi and the notebook; /root/voynich/data on staging), else Syncthing would copy it to every device.
Run from data/ to count the programs and tables:
PYTHONPATH=../scripts python ../scripts/wheel_programs.py > wheel_programs_run.txt
"""

from __future__ import annotations

import os
import sys
import json
import itertools
from pathlib import Path
from dataclasses import dataclass

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lamac_kolo as kolo  # noqa: E402
from lines import GLYPHS  # noqa: E402

MOVES = ("below", "above", "opposite", "quarter", "facing", "next", "prev", "twin")
EMITS = ("whole", "half1", "half2", "sign", "first2", "first3", "last2", "last3", "proj_above", "proj_below")
OUTER = {1, 2}
MAX_PATH = 2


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
        self.mid = {r: [kolo.middle(s, e) for _, s, e in self.rings[r]] for r in self.rings}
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
            a = (a - cut_turn(turn, r) * kolo.CLICK) % 360
            j = self.at_angle(target, a)
            return (target, j) if j is not None else None
        if name == "above":
            if r == 1:
                return None
            target = r - 1
            a = (a + cut_turn(turn, target) * kolo.CLICK) % 360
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
            shift = cut_turn(turn, target) * kolo.CLICK if target < r else -cut_turn(turn, r) * kolo.CLICK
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
        return tuple(tuple((i, self.run(program, i, turn)) for i in range(n)) for turn in range(kolo.TURNS))


def cut_turn(turn, outer: int) -> int:
    """The clicks at the cut between ring `outer` and ring outer + 1: an int turn sits at the cut 2/3 only."""
    if isinstance(turn, dict):
        return turn.get((outer, outer + 1), 0)
    return turn if outer == 2 else 0


def programs(max_path: int = MAX_PATH, second: bool = True):
    paths = [()] + [p for n in range(1, max_path + 1) for p in itertools.product(MOVES, repeat=n)]
    for start in (1, 2, 3, 4):
        for path1 in paths:
            for emit1 in EMITS:
                yield Program(start, path1, emit1)
                if second:
                    for path2 in paths:
                        for emit2 in EMITS:
                            if (path2, emit2) <= (path1, emit1):
                                continue
                            yield Program(start, path1, emit1, path2, emit2)


def distinct(wheel: Wheel, max_path: int = MAX_PATH, second: bool = True, min_items: int = 8) -> dict[tuple, Program]:
    """Programs merged by their table. Single branches first (start, path, emit), merged by table; then every pair
    of distinct single branches with the same start is a two-branch program (pieces concatenated), merged again.
    Tables that write pieces for fewer than `min_items` start items at turn 0, or fewer than 4 different pieces,
    are dropped."""
    singles: dict[int, dict[tuple, Program]] = {1: {}, 2: {}, 3: {}, 4: {}}
    for prog in programs(max_path, second=False):
        tab = wheel.table(prog)
        key = tuple(tuple(p for _, p in row) for row in tab)
        if all(p is None for p in key[0]):
            continue
        singles[prog.start].setdefault(key, prog)
    seen: dict[tuple, Program] = {}

    def keep(key: tuple, prog: Program) -> None:
        pieces0 = [p for p in key[0] if p]
        if len(pieces0) < min_items or len(set(pieces0)) < 4:
            return
        seen.setdefault(key, prog)

    for start, table in singles.items():
        items = list(table.items())
        for key, prog in items:
            keep(key, prog)
        if not second:
            continue
        for a in range(len(items)):
            key_a, prog_a = items[a]
            for b in range(a + 1, len(items)):
                key_b, prog_b = items[b]
                key = tuple(tuple((x + y) if x and y else None for x, y in zip(row_a, row_b)) for row_a, row_b in zip(key_a, key_b))
                keep(key, Program(start, prog_a.path1, prog_a.emit1, prog_b.path1, prog_b.emit1))
                key = tuple(tuple(x if x else y for x, y in zip(row_a, row_b)) for row_a, row_b in zip(key_a, key_b))
                keep(key, Program(start, prog_a.path1, prog_a.emit1, prog_b.path1, prog_b.emit1, "or"))
    return seen


TABLES_FILE = Path(os.environ.get("VOYNICH_TABLES", "wheel_programs_tables.jsonl"))


def write_tables(wheel: Wheel, path: Path = TABLES_FILE) -> int:
    """Every distinct table as one JSON line, single branches first: the shards of lamac_hruba.py read their share
    of the lines instead of building all tables in memory."""
    tables = distinct(wheel)
    order = sorted(tables, key=lambda k: (tables[k].path2 is not None, str(tables[k])))
    with path.open("w") as f:
        for key in order:
            prog = tables[key]
            f.write(json.dumps({"program": str(prog), "start": prog.start, "path1": prog.path1, "emit1": prog.emit1, "path2": prog.path2, "emit2": prog.emit2, "join": prog.join, "table": key}, ensure_ascii=False) + "\n")
    return len(order)


def read_tables(path: Path = TABLES_FILE, shard: int = 0, shards: int = 1):
    """(Program, key) for every `shards`-th line from `shard` on."""
    with path.open() as f:
        for i, line in enumerate(f):
            if i % shards != shard:
                continue
            d = json.loads(line)
            prog = Program(d["start"], tuple(d["path1"]), d["emit1"], tuple(d["path2"]) if d["path2"] is not None else None, d["emit2"], d.get("join", "cat"))
            yield prog, tuple(tuple(row) for row in d["table"])


def count_lines(path: Path = TABLES_FILE) -> int:
    with path.open() as f:
        return sum(1 for _ in f)


def main() -> None:
    wheel = Wheel(kolo.load_rings())
    total = sum(1 for _ in programs())
    print(f"programů do délky {MAX_PATH} + druhá cesta: {total}", flush=True)
    n = write_tables(wheel)
    print(f"různých tabulek (aspoň 8 položek s kusem, aspoň 4 různé kusy): {n}, zapsáno do {TABLES_FILE}; jednoduchých cest: {len(distinct(wheel, second=False))}", flush=True)
    tables = dict((k, p) for p, k in read_tables())
    for key, prog in list(tables.items())[:40]:
        pieces = [p for p in key[0] if p]
        print(f"   {prog}: {len(pieces)} kusů, {len(set(pieces))} různých, např. {' '.join(sorted(set(pieces))[:8])}")


if __name__ == "__main__":
    main()
