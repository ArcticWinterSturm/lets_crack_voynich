"""
Program 0 of the brief (RemoteFox 1 Nov 2026, README.md beside this file, "Program 0") with the switches of layer 4,
every one off by default: off, the program is examples/program0.vm2 instruction for instruction.

  "Vem písmeno na řádku 2. Najdi to samé písmeno na řádku 2 v dalším kvadrantu ... Najeď nad něj nití / pravítkem.
  Opíš co je pod / nad ním. Pokud je to písmeno piktogram ala 169v, děje se nějaké speciální věci. Pokud je to
  zobáček, děje se nad tím. Pokud je to 170, jsem si jistý, že se něco slučuje nebo rozděluje. Pokud je to 172, tak
  kurva fakt nevím :D"

State Q (the quarter of the last letter, 4); holes ORIGIN (17, where the alphabet starts on the row), V (the output
view: ring and piece), SIDE (0 the thread, 1 across the centre, the ruler), T (the rotation: an index of the ring's
table of layer 1, 0 = as drawn; ring 1 turns with ring 2, so it is always read at 0).

Off, the program is PROGRAM0, the text of examples/program0.vm2 (a test keeps them equal; the pool carries .py, not
.vm2). Switches (Options; who said what: RemoteFox = his words, doplněk = the agent's, an axis):
  gap      what the scribe does where the line meets a gap (28 % of the lines on rings 1, 3, 4 at the drawing):
           A chain of steps joined by + (bench+next: the bench, then the next quarter), tried in turn:
           fail     the path does not exist (Program 0 as he said it)
           next     doplněk: the same sign in the following quarter that meets an item (a homophone; RemoteFox:
                    "skok na další kvadrant povolený")
           bench    RemoteFox (the bench as the exception): "Jen když to nejde ... opíšeš znak z dalšího kruhu a
                    zapíšeš ho do lavice": the sign the line passes through on ring BRING (a hole), in a bench `[X]`;
                    only a gallows stands in a bench, else no path (his question "lavice se používá jen pro pár
                    písmen. Proč?" answered by the wheel: only k t f p can be benched)
           shift    RemoteFox's variant 5 ("lavice ti říká, kam posunout zobáček ... posunul jsem zobáček na t") as
                    doplněk: the beak moves on by the row place of the gallows X (k +6, f/p +8, t +10, the scribe's
                    choice), writes `[X]` and the item there; the move stays (state OFF) until the next one
  ops      RemoteFox's "znaky jako operace": the sign of the row a letter lands on carries an operation besides its
           letter, one hole per sign (v, 169v, 170, 171, 172; OPS), his variants the default filling (HIS_OPS):
           v "vem nad tím" = above (ring 1), 169v "doprava nahoru" = above_right, 170 "sluč / rozděl" = joined
           (or cut), 171 "vem zprava ..., pak skoč naproti" = opposite, 172 unknown = none
  hit      the beak hit on the output ring ("Pokud je to zobáček, děje se nad tím"): an item `v`, `vs`, `vo` under
           the line is replaced by what stands outward of it (r4 -> r3, r3 -> r1; on r1 no path), doplněk
  errors   the scribe's local error as CHOOSE: the pointer slips one sign of the row for one letter (place +1 or
           -1), read in the twin view `.err`, which the lattice weighs by Errors.slip (layer 4, voynich: "chyby jen
           lokální")
  jump     RemoteFox 2 Nov: "operace na skok na další / předchozí / protější kvadrant": where Q moves at every
           letter, next (+1, as he said Program 0), prev (+3), opposite (+2); the `next` of gap stays the following
           quarter
  piece    hole: V says the piece (whole / before / after the line); choose: the scribe chooses the piece of V's
           ring for every letter (CHOOSE 3), the lattice weighs it by the human cost (cut dear, whole cheap)
  point    where inside the letter's sign of the row the pointer goes (RemoteFox 7 Nov 2026 through Fable: "souhlasím,
           že to není žádná nepřesnost", the point carries text; 1 Nov: "defaultně bych šel na střed znaku"): middle
           (the tables' one point, Program 0 as before); choose (the scribe's choice at every letter, CHOOSE among
           ROW_POINTS: start, middle, end of the sign's arc); word (a state PT chosen at the start of every word and
           kept through it); section (a state PT chosen at the start of a section). The world then needs layer 1's
           tables with ROW_POINTS (world(options) builds them): q = 2 x (point x 68 + place) + side
"""

from __future__ import annotations

from pathlib import Path
from dataclasses import field
from dataclasses import dataclass

import numpy as np

from vm2 import asm
from vm2 import core
from vm2 import views
from vm2 import lattices
from box.wheel import geometry_vm

EXAMPLE = Path(__file__).resolve().parent / "examples" / "program0.vm2"
PROGRAM0 = """; Program 0 of the brief (RemoteFox 1 Nov), the plain skeleton without the glyph operations: the letter's place on
; row 2, the same letter in the next quarter, the thread (or the ruler's other side) over it, the item crossed on
; the output ring copied whole. Views from layer 1 (vm2.views.geometry_world: r1/r3/r4 x whole/before/after, and
; .joined where a run of neighbouring marks reads as one word).
program program0
reg Q state 4          ; the quarter the last letter was found in
reg ORIGIN hole 17     ; where the alphabet starts in a quarter of the row
reg V hole 18          ; the output view (ring and piece, layer 1's 18 views)
reg SIDE hole 2        ; 0 the thread's side, 1 across the centre (the ruler)
reg T hole 896         ; the rotation (an index of the ring's table, 0 = as drawn)
reg pl aux
reg at aux
reg q aux
letter:
  ADD pl, ORIGIN, letter, #1, 17
  ADD Q, Q, ONE, #1, 4
  ADD at, pl, Q, #17, 68
  ADD q, SIDE, at, #2, 0
  READ V, T, q
"""
GAPS = ("fail", "next", "bench", "shift")
BENCH_SIGNS = ("any", "gallows")
PIECE_MODES = ("hole", "choose")
POINT_MODES = ("middle", "choose", "word", "section")
ROW_POINTS = (0.0, 0.5, 1.0)
OPS = ("none", "above", "below", "opposite", "right", "above_right", "joined", "cut")
OP_SIGNS = (("v", 4), ("169v", 9), ("170", 12), ("171", 13), ("172", 16))
HIS_OPS = {"v": "above", "169v": "above_right", "170": "joined", "171": "opposite", "172": "none"}
ROTATIONS = 896
PLACES = 68
QUARTER = 17
ROW = 136
RINGS = (1, 3, 4)
BEAKS = ("v", "vs", "vo")
JUMPS = {"next": 1, "prev": 3, "opposite": 2}


@dataclass(frozen=True)
class Options:
    """The switches of layer 4 (see the module); the default is Program 0 as he said it."""

    gap: str = "fail"
    ops: bool = False
    hit: bool = False
    errors: bool = False
    piece: str = "hole"
    bench_signs: str = "any"
    jump: str = "next"
    point: str = "middle"

    def __post_init__(self) -> None:
        chain = self.chain
        if self.jump not in JUMPS:
            raise ValueError(f"jump is one of {tuple(JUMPS)}, not {self.jump!r}")
        if self.gap != "fail" and (not chain or any(step not in GAPS[1:] for step in chain) or len(set(chain)) < len(chain)):
            raise ValueError(f"gap is fail or a chain of {GAPS[1:]} joined by +, not {self.gap!r}")
        if "shift" in chain[:-1]:
            raise ValueError("shift chooses the scribe's move and reads: it is the last step of the chain")
        if self.piece not in PIECE_MODES:
            raise ValueError(f"piece is one of {PIECE_MODES}, not {self.piece!r}")
        if self.bench_signs not in BENCH_SIGNS:
            raise ValueError(f"bench_signs is one of {BENCH_SIGNS}, not {self.bench_signs!r}")
        if self.point not in POINT_MODES:
            raise ValueError(f"point is one of {POINT_MODES}, not {self.point!r}")

    @property
    def chain(self) -> tuple[str, ...]:
        return () if self.gap == "fail" else tuple(self.gap.split("+"))

    @property
    def plain(self) -> bool:
        return self == Options()

    def describe(self) -> dict:
        out = {"gap": self.gap, "ops": self.ops, "hit": self.hit, "errors": self.errors, "piece": self.piece}
        if "bench" in self.chain:
            out["bench_signs"] = self.bench_signs
        if self.jump != "next":
            out["jump"] = self.jump
        if self.point != "middle":
            out["point"] = self.point
        return out

    def worldly(self) -> dict:
        """What the world must carry for these switches (views.geometry_world)."""
        return {
            "neighbours": self.ops,
            "bench": self.bench_signs if "bench" in self.chain else False,
            "shift": "shift" in self.chain,
            "twins": self.errors,
        }


def world(options: Options = Options(), tables: geometry_vm.Tables | None = None) -> tuple[core.World, dict]:
    """The world of layer 1 (12|34, as drawn; with ROW_POINTS when the point is not the middle) with the views the switches need."""
    tables = tables or layer_one(options)
    return views.geometry_world(tables, **options.worldly())


def layer_one(options: Options = Options()) -> geometry_vm.Tables:
    """Layer 1's tables for the switches: 12|34, the row points as an axis unless the point is the middle."""
    if options.point == "middle":
        return geometry_vm.build_tables("12|34")
    return geometry_vm.build_tables("12|34", row_points=ROW_POINTS)


def program(world_: core.World, tabs: dict, options: Options = Options(), tables: geometry_vm.Tables | None = None) -> asm.Program:
    """
    Program 0 with the switches on this world (its views by name, its TAB fields).

    Raises:
        ValueError: A world without the views the switches need.
    """
    if options.plain:
        return asm.parse(PROGRAM0)
    return Builder(world_, tabs, options, tables).build()


@dataclass
class Builder:
    world: core.World
    tabs: dict
    options: Options
    tables: geometry_vm.Tables | None = None
    p: asm.Program = field(init=False)

    def __post_init__(self) -> None:
        self.ids = self.world.ids()
        need = self.options.worldly()
        names = self.world.names
        if need["bench"] and "r3.bench" not in self.ids or need["shift"] and "r3.shift.k" not in self.ids:
            raise ValueError("the world lacks the bench views (program0.world(options) builds them)")
        if need["twins"] and "r3.whole.err" not in self.ids or need["neighbours"] and "r3.right" not in self.ids:
            raise ValueError("the world lacks the twin or neighbour views (program0.world(options) builds them)")
        self.n_views = len(names)
        points = len(ROW_POINTS) if self.options.point != "middle" else 1
        if self.world.view_b[0] != ROW * points:
            raise ValueError(f"the world has {self.world.view_b[0]} cells a rotation, the point {self.options.point} needs {ROW * points} (program0.world(options) builds it)")
        self.row = ROW * points

    def build(self) -> asm.Program:
        o = self.options
        on = [f"{k}={v}" for k, v in o.describe().items() if v not in (False, "fail", "hole")]
        p = self.p = asm.Program(name="program0+" + "+".join(on), profile=lattices.PROFILE)
        p.reg("Q", "state", 4)
        if "shift" in o.chain:
            p.reg("OFF", "state", 4)
        p.reg("ORIGIN", "hole", QUARTER)
        p.reg("V", "hole", self.n_views)
        p.reg("SIDE", "hole", 2)
        p.reg("T", "hole", ROTATIONS)
        if "bench" in o.chain:
            p.reg("BRING", "hole", 3)
        if o.ops:
            for sign, _ in OP_SIGNS:
                p.reg(op_hole(sign), "hole", len(OPS))
        if o.hit:
            p.reg("HITOP", "hole", 2)
        if o.point in ("word", "section"):
            p.reg("PT", "state", len(ROW_POINTS))
            p["word0" if o.point == "word" else "segment"].choose("PT", len(ROW_POINTS))
        self.tables_()
        b = p["letter"]
        if o.point == "choose":
            b.choose(b.aux("pt"), len(ROW_POINTS))
        b.add(b.aux("pl"), "ORIGIN", "letter", 1, QUARTER)
        b.add("Q", "Q", "ONE", JUMPS[o.jump], 4)
        view = "V"
        if o.piece == "choose":
            b.choose(b.aux("pc"), 3)
            b.add(b.aux("vi"), "pc", "V", 3, 0)
            b.tab(b.aux("vp"), "VPIECE", "vi")
            view = "vp"
        self.position(b, "Q")
        done = b.fresh("done")
        if o.chain:
            self.gaps(b, view, done)
        if o.errors:
            self.errors(b, view, done)
        if o.ops:
            self.ops(b, view, done)
        if o.hit:
            self.hit(b, view, done)
        self.read(b, view, "q")
        b.label(done)
        return p

    def tables_(self) -> None:
        p, w = self.p, self.world
        ring_of = [int(name[1]) for name in w.names]
        p.table("RINGOF", ring_of)
        for k in RINGS:
            if f"ITEM{k}" in self.tabs:
                p.table(f"ITEM{k}", self.tabs[f"ITEM{k}"])
        o = self.options

        def view_map(fn) -> list[int]:
            return [self.ids.get(fn(name), -1) for name in w.names]

        if o.piece == "choose":
            out = []
            for name in w.names:
                ring, rest = name.split(".", 1)
                joined = ".joined" if rest.endswith(".joined") else ""
                for piece in views.PIECES:
                    out.append(self.ids.get(f"{ring}.{piece}{joined}", -1))
            p.table("VPIECE", out)
        if o.ops:
            slot = [0] * QUARTER
            for k, (_, place) in enumerate(OP_SIGNS):
                slot[place] = k + 1
            p.table("OPSLOT", slot)
            p.table("V_ABOVE", view_map(lambda n: "r1." + n.split(".", 1)[1]))
            p.table("V_BELOW", view_map(lambda n: "r3." + n.split(".", 1)[1]))
            p.table("V_RIGHT", view_map(lambda n: n.split(".", 1)[0] + ".right"))
            p.table("V_ABOVE_RIGHT", view_map(lambda n: "r1.right"))
            p.table("V_JOINED", view_map(lambda n: n if n.endswith(".joined") else n + ".joined"))
            p.table("V_CUT", view_map(lambda n: n.split(".", 1)[0] + ".before"))
        if o.hit:
            p.table("V_OUTWARD", view_map(lambda n: {"r4": "r3", "r3": "r1"}.get(n[:2], "none") + "." + n.split(".", 1)[1]))
            for k in RINGS:
                if self.tables is not None:
                    items = self.tables.meta["rings"][str(k)]["items"]
                    p.table(f"BEAK{k}", [1 if it["text"] in BEAKS else 0 for it in items])
                else:
                    raise ValueError("the hit switch needs layer 1's tables (the items of the rings)")
        if "bench" in o.chain:
            p.table("BENCHVIEW", [self.ids[f"r{k}.bench"] for k in RINGS])
            cells, offsets = [], []
            for k in RINGS:
                offsets.append(len(cells))
                cells += self.tabs[f"BENCH{k}"].tolist()
            p.table("BENCHCELL", cells)
            p.table("BENCHOFF", offsets)
        if "shift" in o.chain:
            p.table("SHIFTVIEW", [self.ids[f"r{k}.shift.{x}"] for k in RINGS for x, _ in views.SHIFT_PLACES])
            p.table("OFFSET", [0] + [off for _, off in views.SHIFT_PLACES])
            p.table("RINGINDEX", [0, 0, 0, 1, 2])
        if o.errors:
            p.table("TWIN", view_map(lambda n: n + ".err"))

    def position(self, b: asm.Block, quarter: str) -> None:
        """at = pl + 17 x quarter (+ the beak's offset), q = 2 x at + SIDE."""
        if "shift" in self.options.chain:
            b.add(b.aux("at0"), "pl", quarter, QUARTER, PLACES)
            b.tab(b.aux("off"), "OFFSET", "OFF")
            b.add(b.aux("at"), "at0", "off", 1, PLACES)
        else:
            b.add(b.aux("at"), "pl", quarter, QUARTER, PLACES)
        self.q(b, b.aux("q"), "SIDE", "at")

    def q(self, b: asm.Block, out: str, side: str, at: str) -> None:
        """out = 2 x at + side, and the point's block of the pointer's places when the point is chosen."""
        b.add(out, side, at, 2, 0)
        point = {"choose": "pt", "word": "PT", "section": "PT"}.get(self.options.point)
        if point is not None:
            b.add(out, out, point, ROW, 0)

    def rho(self, b: asm.Block, view: str) -> str:
        """The rotation for a view: T, or 0 on ring 1 (it turns with ring 2)."""
        r, rho, keep = b.aux("ring"), b.aux("rho"), b.fresh("rho")
        b.tab(r, "RINGOF", view)
        b.mov(rho, "T")
        b.br(r, "!=", 1, keep)
        b.mov(rho, 0)
        b.label(keep)
        return rho

    def read(self, b: asm.Block, view: str, q: str) -> None:
        if self.options.plain:
            b.read(view, "T", q)
            return
        b.read(view, self.rho(b, view), q)

    def item(self, b: asm.Block, view: str, q: str, out: str) -> None:
        """out = the item the line (rho of view, q) meets on the view's ring, -1 a gap."""
        r, idx, end = b.aux("ring"), b.aux("idx"), b.fresh("item")
        rho = self.rho(b, view)
        b.add(idx, q, rho, self.row, 0)
        for k in RINGS:
            other = b.fresh("ring")
            b.br(r, "!=", k, other)
            b.tab(out, f"ITEM{k}", idx)
            b.jump(end)
            b.label(other)
        b.mov(out, -1)
        b.label(end)

    def gaps(self, b: asm.Block, view: str, done: str) -> None:
        """Where the line meets a gap: the steps of the chain in turn (bench, next, shift), else no path."""
        it, main = b.aux("it"), b.fresh("main")
        self.item(b, view, "q", it)
        b.br(it, ">=", 0, main)
        for step in self.options.chain:
            if step == "bench":
                self.bench(b, done)
            elif step == "next":
                self.next_quarter(b, view, main)
            else:
                self.shifted(b, view, done)
        b.fail()
        b.label(main)

    def next_quarter(self, b: asm.Block, view: str, main: str) -> None:
        """The same sign in the following quarters (a homophone): the first whose line meets an item."""
        it = b.aux("it")
        for _ in range(3):
            b.add("Q", "Q", "ONE", 1, 4)
            self.position(b, "Q")
            self.item(b, view, "q", it)
            b.br(it, ">=", 0, main)
        b.add("Q", "Q", "ONE", 1, 4)
        self.position(b, "Q")

    def bench(self, b: asm.Block, done: str) -> None:
        """The sign under the line on ring BRING in a bench, else on the other output rings in turn."""
        for turn in range(len(RINGS)):
            ri, bv, off, idx, cell, other = b.aux("bri"), b.aux("bv"), b.aux("boff"), b.aux("bidx"), b.aux("bcell"), b.fresh("bench")
            b.add(ri, "BRING", "ONE", turn, len(RINGS))
            b.tab(bv, "BENCHVIEW", ri)
            b.tab(off, "BENCHOFF", ri)
            rho = self.rho(b, bv)
            b.add(idx, "q", rho, self.row, 0)
            b.add(idx, idx, off, 1, 0)
            b.tab(cell, "BENCHCELL", idx)
            b.br(cell, "<", 0, other)
            b.read(bv, rho, "q")
            b.jump(done)
            b.label(other)

    def shifted(self, b: asm.Block, view: str, done: str) -> None:
        """The beak moves on by the place of a gallows the scribe chooses, writes [X] and the item there."""
        x, r, sv, ri = b.aux("x"), b.aux("rg"), b.aux("sv"), b.aux("ri")
        b.choose(x, len(views.SHIFT_PLACES))
        b.tab(r, "RINGOF", view)
        b.tab(ri, "RINGINDEX", r)
        b.add(sv, x, ri, len(views.SHIFT_PLACES), 0)
        b.tab(sv, "SHIFTVIEW", sv)
        self.q(b, b.aux("q0"), "SIDE", "at0")
        b.add("OFF", x, "ONE", 1, 0)
        b.read(sv, self.rho(b, sv), "q0")
        b.jump(done)

    def errors(self, b: asm.Block, view: str, done: str) -> None:
        """CHOOSE e: 0 as written; 1, 2 the pointer one sign of the row further or back, read in the twin view."""
        e, ok, tv, qe = b.aux("e"), b.fresh("ok"), b.aux("tv"), b.aux("qe")
        b.choose(e, 3)
        b.br(e, "==", 0, ok)
        b.tab(tv, "TWIN", view)
        b.br(tv, "<", 0, ok)
        plus = b.fresh("plus")
        b.br(e, "==", 1, plus)
        b.add(b.aux("ae"), "at", "ONE", -1, PLACES)
        self.q(b, qe, "SIDE", "ae")
        b.read(tv, self.rho(b, tv), qe)
        b.jump(done)
        b.label(plus)
        b.add(b.aux("ae"), "at", "ONE", 1, PLACES)
        self.q(b, qe, "SIDE", "ae")
        b.read(tv, self.rho(b, tv), qe)
        b.jump(done)
        b.label(ok)

    def ops(self, b: asm.Block, view: str, done: str) -> None:
        """The operation of the row sign the letter landed on (its hole), as a stroke to another view or side."""
        slot, op, plain = b.aux("slot"), b.aux("op"), b.fresh("noop")
        b.tab(slot, "OPSLOT", "pl")
        b.br(slot, "==", 0, plain)
        b.mov(op, 0)
        for k, (sign, _) in enumerate(OP_SIGNS):
            other = b.fresh("slot")
            b.br(slot, "!=", k + 1, other)
            b.mov(op, op_hole(sign))
            b.label(other)
        tables = {"above": "V_ABOVE", "below": "V_BELOW", "right": "V_RIGHT", "above_right": "V_ABOVE_RIGHT", "joined": "V_JOINED", "cut": "V_CUT"}
        for code, name in enumerate(OPS):
            if name == "none":
                continue
            other = b.fresh("op")
            b.br(op, "!=", code, other)
            if name == "opposite":
                s1, q2 = b.aux("s1"), b.aux("q2")
                b.add(s1, "ONE", "SIDE", -1, 0)
                self.q(b, q2, s1, "at")
                b.read(view, self.rho(b, view), q2)
            else:
                ov = b.aux("ov")
                b.tab(ov, tables[name], view)
                b.br(ov, "<", 0, other)
                b.read(ov, self.rho(b, ov), "q")
            b.jump(done)
            b.label(other)
        b.label(plain)

    def hit(self, b: asm.Block, view: str, done: str) -> None:
        """A beak under the line on the output ring: what stands outward of it (HITOP 1), or the item as it is (0)."""
        it, keep, r = b.aux("hit"), b.fresh("nobeak"), b.aux("hr")
        b.br("HITOP", "==", 0, keep)
        self.item(b, view, "q", it)
        b.br(it, "<", 0, keep)
        b.tab(r, "RINGOF", view)
        beak = b.aux("beak")
        end = b.fresh("beaks")
        for k in RINGS:
            other = b.fresh("bk")
            b.br(r, "!=", k, other)
            b.tab(beak, f"BEAK{k}", it)
            b.jump(end)
            b.label(other)
        b.mov(beak, 0)
        b.label(end)
        b.br(beak, "==", 0, keep)
        ov, go = b.aux("ov"), b.fresh("outward")
        b.tab(ov, "V_OUTWARD", view)
        b.br(ov, ">=", 0, go)
        b.fail()
        b.label(go)
        b.read(ov, self.rho(b, ov), "q")
        b.jump(done)
        b.label(keep)


def op_hole(sign: str) -> str:
    return "OP_" + sign


def holes(compiled: asm.Compiled, world_: core.World, view: str = "r3.whole", origin: int = 0, side: int = 0, rotation: int = 0, **extra) -> list[int]:
    """The holes in the program's order: the named ones, the operation holes by HIS_OPS, the rest 0."""
    values = {"ORIGIN": origin, "V": world_.ids()[view], "SIDE": side, "T": rotation, "BRING": 1, "HITOP": 1}
    values |= {op_hole(sign): OPS.index(op) for sign, op in HIS_OPS.items()}
    values |= extra
    return [int(values.get(name, 0)) for name in compiled.holes]


def setting_choices(tables: geometry_vm.Tables, anchor: str = "v of the row, quarter 1", ring: int = 3) -> dict[str, list[int]]:
    """
    Layer 4, the first sign of a paragraph as the wheel's setting (RemoteFox 1 Nov: "první znak odstavce je ve
    skutečnosti nastavení kola"; doplněk: "posuň zobáček na X"): per sign X the rotations (choices of the pair of
    layer 1) that aim the anchor at an item of the ring that starts with X, in the ring's order.
    """
    out: dict[str, list[int]] = {}
    for c, choice in enumerate(tables.meta["pairs"][0]["choices"]):
        if choice is None or choice["anchor"]["label"] != anchor or choice["target"]["ring"] != ring:
            continue
        if choice["target"].get("run", -1) != -1:
            continue
        items = tables.meta["rings"][str(ring)]["items"]
        first = items[choice["target"]["place"]]["signs"][0][0]
        out.setdefault(first, []).append(c)
    return out


PREFIXES = ((), ("q", "o"), ("o",), ("q",), ("d",), ("y",), ("s",))
SUFFIXES = ((), ("y",), ("d", "y"), ("e", "y"), ("o", "l"), ("o", "r"), ("a", "r"), ("a", "l"), ("a", "m"), ("n",), ("l",), ("r",), ("a", "i", "n"))
PREFIX_QUARTER = (0, 1, 2, 3, 0, 1, 2)


def word_step(world_: core.World, tabs: dict) -> asm.Program:
    """
    Layer 4, the word as one step of the reader (RemoteFox 1 Nov 2026: "víme, že slova jsou buckety po třech.
    předpona, prostředek, konec"; doplněk, a hypothesis: prefix = where, core = the letter, ending = how far on).
    The prefix (A4's qo o q d y s or none; WORD0's input, the driver reads it off the word) names the quarter
    (PQ_<k> holes, PREFIX_QUARTER by default); the core is one piece: the letter's sign in that quarter, the line
    turned on by the pointer P (the program counter on row 2, RemoteFox: "krokovalo by se po řadě 2"); the ending
    is the scribe's choice of how far the pointer moves on (WORD: CHOOSE e, PUT its units, P += e; SUFFIXES).
    State P 68 x Q 4.
    """
    p = asm.Program(name="word_step", profile=lattices.PROFILE)
    p.reg("P", "state", PLACES)
    p.reg("Q", "state", 4)
    p.reg("ORIGIN", "hole", QUARTER)
    p.reg("V", "hole", len(world_.names))
    p.reg("SIDE", "hole", 2)
    p.reg("T", "hole", ROTATIONS)
    for k in range(len(PREFIXES)):
        p.reg(f"PQ_{k}", "hole", 4)
    p.input("prefix", 1)
    unit = {u: k for k, u in enumerate(world_.units)}
    flat = [unit[u] for suffix in SUFFIXES for u in suffix]
    p.table("SUFFIX_UNITS", flat or [0])
    starts = np.concatenate([[0], np.cumsum([len(s) for s in SUFFIXES])]).tolist()
    p.table("SUFFIX_AT", starts)
    p.table("RINGOF", [int(name[1]) for name in world_.names])
    w0 = p["word0"]
    end = w0.fresh("prefix")
    for k in range(len(PREFIXES)):
        other = w0.fresh("pq")
        w0.br("prefix", "!=", k, other)
        w0.mov("Q", f"PQ_{k}")
        w0.jump(end)
        w0.label(other)
    w0.label(end)
    b = p["letter"]
    b.add(b.aux("pl"), "ORIGIN", "letter", 1, QUARTER)
    b.add(b.aux("at"), "pl", "Q", QUARTER, PLACES)
    b.add("at", "at", "P", 1, PLACES)
    b.add(b.aux("q"), "SIDE", "at", 2, 0)
    r, rho, keep = b.aux("ring"), b.aux("rho"), b.fresh("rho")
    b.tab(r, "RINGOF", "V")
    b.mov(rho, "T")
    b.br(r, "!=", 1, keep)
    b.mov(rho, 0)
    b.label(keep)
    b.read("V", rho, "q")
    w = p["word"]
    e, at, u = w.aux("e"), w.aux("sat"), w.aux("su")
    w.choose(e, len(SUFFIXES))
    w.tab(at, "SUFFIX_AT", e)
    for k in range(max(len(s) for s in SUFFIXES)):
        stop = w.fresh("put")
        w.tab(u, "SUFFIX_AT", e)
        w.add(u, u, "ONE", k, 0)
        nxt = w.aux("snext")
        w.add(nxt, e, "ONE", 1, 0)
        w.tab(nxt, "SUFFIX_AT", nxt)
        w.br(u, ">=", nxt, stop)
        w.tab(u, "SUFFIX_UNITS", u)
        w.put(u)
        w.label(stop)
    w.add("P", "P", e, 1, PLACES)
    return p


def word_step_holes(compiled: asm.Compiled, world_: core.World, view: str = "r4.whole", origin: int = 0, side: int = 0, rotation: int = 0) -> list[int]:
    values = {"ORIGIN": origin, "V": world_.ids()[view], "SIDE": side, "T": rotation}
    values |= {f"PQ_{k}": q for k, q in enumerate(PREFIX_QUARTER)}
    return [int(values.get(name, 0)) for name in compiled.holes]


def split_word(units: tuple[str, ...]) -> tuple[int, tuple[str, ...], tuple[str, ...]]:
    """A cipher word as (prefix class, core, ending): the longest prefix of PREFIXES that leaves a core, the ending as written."""
    for k in sorted(range(1, len(PREFIXES)), key=lambda k: -len(PREFIXES[k])):
        pre = PREFIXES[k]
        if units[: len(pre)] == pre and len(units) > len(pre):
            return k, units[len(pre) :], ()
    return 0, units, ()


def first_sign_setting(
    first: list[str], choices: dict[str, list[int]], fallback: int = 0
) -> list[int]:
    """Per section the rotation its first sign sets (the first aim at an item starting with it), else fallback."""
    return [choices[x][0] if x in choices and choices[x] else fallback for x in first]
