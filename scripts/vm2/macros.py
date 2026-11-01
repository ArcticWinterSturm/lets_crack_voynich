"""
The opcodes of the first wheel machine (wheel_vm.c) as macros of VM2's eight instructions (vm1_rozbor.md, part 6,
"Dnešní opcody jako makra"), and the pointer's clock.

Every macro writes into a Block through a Legacy context: the program's header (sense, the dynamic registers, the
glyph-operation table, the views) and the register names after aliasing (a cursor register the old program does
not make dynamic is a constant: R is the hole RING, G and C are ZERO). A macro that would write such a register is
refused here, as the old interpreter refused it at run time (error -13).
"""

from __future__ import annotations

from dataclasses import field
from dataclasses import dataclass

from vm2 import asm

NPOS = 68
NPLACE = 17
XOPS = ("none", "jmpq", "view", "beak", "shift", "graph")


class Unsupported(asm.AsmError):
    """An old program the translation does not carry (none of wave 1 or the bounded space is one)."""


@dataclass
class Legacy:
    sense: int
    nR: int
    nG: int
    nC: int
    opkind: list[int]
    oparg: list[int]
    view_disc: list[int]
    ringview: list[int]
    gring: list[int]
    markkind: int
    alias: dict[str, str] = field(default_factory=dict)

    def r(self, name: str) -> str:
        return self.alias.get(name, name)

    def w(self, name: str) -> str:
        if name in self.alias:
            raise Unsupported(f"the program writes {name}, which it does not make dynamic (old error -13)")
        return name


def place(b: asm.Block, x: Legacy) -> str:
    """pl = (ORIGIN + ORIGINL + DIR x letter) mod 17: the letter's place on the row."""
    t, pl = b.aux("t"), b.aux("pl")
    b.add(t, "ORIGIN", "ORIGINL", 1, 0)
    b.add(pl, t, "letter", "DIR", NPLACE)
    return pl


def find(b: asm.Block, x: Legacy, ring4: bool, depth: int = 0) -> None:
    """
    `find [ring4]`: the ray Q of the letter's place (first copy on ring 4; else the quarter the graph's node names, or
    the first position clockwise from the beak), then the glyph operation of the place; `shift` recurses to depth 3.
    """
    if depth == 0:
        b.mov(b.aux("OVR"), -1)
    pl = place(b, x)
    Q, P = b.aux("Q"), "P"
    bad, after = b.fresh("bad"), b.fresh("found")
    if ring4:
        j = b.aux("j")
        b.tab(j, "FIND4", pl)
        b.br(j, "<", 0, bad)
        b.add(Q, P, j, 1, 0)
    else:
        if x.nG > 1:
            qq, plain = b.aux("qq"), b.fresh("plain")
            b.tab(qq, "QUART", x.r("G"))
            b.br(qq, "<", 0, plain)
            b.add(Q, pl, qq, NPLACE, 0)
            b.jump(after)
            b.label(plain)
        t = b.aux("t")
        b.add(t, pl, P, -1, NPLACE)
        b.add(Q, P, t, 1, 0)
    b.label(after)
    kinds = {k for k in x.opkind if k}
    if kinds:
        opk, arg, end = b.aux("opk"), b.aux("arg"), b.fresh("ops")
        b.tab(opk, "OPKIND", pl)
        for kind in sorted(kinds):
            name = XOPS[kind]
            if name == "shift" and depth >= 3:
                continue
            other = b.fresh("op")
            b.br(opk, "!=", kind, other)
            if name == "jmpq":
                b.tab(arg, "OPARG", pl)
                b.add(Q, Q, arg, NPLACE, 0)
            elif name == "view":
                b.tab("OVR", "OPARG", pl)
            elif name == "beak":
                b.mov(Q, P)
            elif name == "shift":
                b.tab(arg, "OPARG", pl)
                b.add(x.w("P"), P, arg, x.sense, NPOS)
                find(b, x, ring4, depth + 1)
            elif name == "graph":
                graph_step(b, x)
            b.jump(end)
            b.label(other)
        b.label(end)
    if ring4:
        done = b.fresh("done")
        b.jump(done)
        b.label(bad)
        b.fail()
        b.label(done)


def graph_step(b: asm.Block, x: Legacy) -> None:
    """G = next[G mod 4]; R = ring[G] where the node names one."""
    g4 = b.aux("g4")
    b.add(g4, x.r("G"), "ZERO", 0, 4)
    b.tab(x.w("G"), "GNEXT", g4)
    if any(r >= 0 for r in x.gring):
        rr, keep = b.aux("rr"), b.fresh("keep")
        b.tab(rr, "GRING", "G")
        b.br(rr, "<", 0, keep)
        b.mov(x.w("R"), rr)
        b.label(keep)


def step(b: asm.Block, x: Legacy, kind: str, k: int, block: str) -> None:
    """`step K | letter | run | length | cipherlast | cipherclass | wordlast`: P moves by sense x m."""
    P = x.w("P")
    if kind == "const":
        b.add(P, "P", "ONE", k * x.sense, NPOS)
        return
    if kind in ("length", "cipherlast", "cipherclass"):
        if block != "word":
            raise Unsupported(f"step {kind} outside the word block reads the old static R_NW / R_CL / R_CC")
        b.add(P, "P", {"length": "len", "cipherlast": "clast", "cipherclass": "cclass"}[kind], x.sense, NPOS)
        return
    if kind == "letter" and block != "letter":
        raise Unsupported("step letter outside the letter block reads the old R_L of the last run")
    t = b.aux("t")
    if kind == "letter":
        b.add(t, "letter", "ONE", 1, 0)
    elif kind == "run":
        b.tab(t, "RUNNING", "P")
    elif kind == "wordlast":
        t = place(b, x)
    b.add(P, "P", t, x.sense, NPOS)


def align(b: asm.Block, x: Legacy) -> None:
    """`align last`: turn on (with the sense) until the beak stands on the last letter's place."""
    pl, t = place(b, x), b.aux("t")
    if x.sense > 0:
        b.add(t, pl, "P", -1, NPLACE)
        b.add(x.w("P"), "P", t, 1, NPOS)
    else:
        b.add(t, "P", pl, -1, NPLACE)
        b.add(x.w("P"), "P", t, -1, NPOS)


def emit(b: asm.Block, x: Legacy, view: int, plus34: bool, glyph: bool) -> None:
    """
    `emit VIEW|R [+34] [glyph]`: the view (the glyph operation's override, the named one, or the current ring's),
    rho by the view's disc (the pointer P, the second disc D2 + D2L, the third D3, or fixed 0), the ray Q (+34 the
    other side) read in that view.
    """
    v, rho, q, dsc = b.aux("v"), b.aux("rho"), b.aux("q"), b.aux("dsc")
    keep, bad, end = b.fresh("keep"), b.fresh("noview"), b.fresh("emitted")
    if view >= 0:
        b.mov(v, view)
    else:
        r4 = b.aux("r4")
        b.add(r4, x.r("R"), "ZERO", 0, 4)
        b.tab(v, "RINGVIEW", r4)
    b.br("OVR", "<", 0, keep)
    b.mov(v, "OVR")
    b.label(keep)
    b.br(v, "<", 0, bad)
    b.br(v, ">=", len(x.view_disc), bad)
    possible = set(x.view_disc)
    done = b.fresh("rho")
    b.tab(dsc, "VIEWDISC", v)
    for disc in (0, 1, 2):
        if disc not in possible:
            continue
        other = b.fresh("disc")
        b.br(dsc, "!=", disc, other)
        if disc == 0:
            b.mov(rho, "P")
        elif disc == 1:
            b.add(rho, "D2", "D2L", 1, NPOS)
        else:
            b.add(rho, "D3", "ZERO", 0, NPOS)
        b.jump(done)
        b.label(other)
    b.mov(rho, 0)
    b.label(done)
    if plus34:
        b.add(q, "Q", "ONE", 34, 0)
    else:
        b.mov(q, "Q")
    b.read(v, rho, q, glyph)
    b.jump(end)
    b.label(bad)
    b.fail()
    b.label(end)


def mark(b: asm.Block, x: Legacy, driver: str, effect: str) -> None:
    """
    `mark free|p3|c3 none|turn|back|ring`: the count m = 1..3 (the scribe's choice, 1 + P mod 3, 1 + C mod 3), the
    marker put (a + m x i + n, or m units e) and its effect on P or R. Backward the reading matches the put against
    the word's end (the lattice's ways), as the old interpreter matched the count against R_MK.
    """
    m, t, s, written = b.aux("m"), b.aux("t"), b.aux("s"), b.fresh("written")
    if driver == "free":
        c = b.aux("c")
        b.choose(c, 3)
        b.add(m, c, "ONE", 1, 0)
    else:
        b.add(t, "P" if driver == "p3" else x.r("C"), "ZERO", 0, 3)
        b.add(m, t, "ONE", 1, 0)
    if x.markkind == 1:
        b.tab(s, "MARKUNIT", "ZERO")
        b.put(s)
        b.br(m, "<", 2, written)
        b.put(s)
        b.br(m, "<", 3, written)
        b.put(s)
        b.label(written)
    else:
        b.tab(s, "MARKUNIT", m)
        b.put(s)
    if effect == "turn":
        b.add(x.w("P"), "P", m, x.sense, NPOS)
    elif effect == "back":
        b.add(x.w("P"), "P", m, -x.sense, NPOS)
    elif effect == "ring":
        b.tab(x.w("R"), "MARKRING", m)


def reset_cursor(b: asm.Block, x: Legacy) -> None:
    """`reset cursor`: P = D1 + B, R = 0 (dynamic) or RING, G = C = 0."""
    b.add(x.w("P"), "D1", "B", 1, NPOS)
    for name, size in (("R", x.nR), ("G", x.nG), ("C", x.nC)):
        if size > 1:
            b.mov(name, 0)


def colkey(b: asm.Block, x: Legacy) -> None:
    """`colkey`: wave 1's column events of the word: the sign sets the beak, turns it on, sets the alphabet's start."""
    keep = b.fresh("noreset")
    b.br("ev_reset", "<", 0, keep)
    b.mov(x.w("P"), "ev_reset")
    b.label(keep)
    b.add("P", "P", "ev_turn", 1, NPOS)
    b.mov(x.w("ORIGIN"), "ev_origin")


def inc(b: asm.Block, x: Legacy) -> None:
    """`inc`: C = C + 1 mod its size."""
    b.add(x.w("C"), "C", "ONE", 1, x.nC)


def slip_wave1(b: asm.Block, x: Legacy, w1step: str, verbose: bool) -> None:
    """
    Wave 1's slip as the old reading back moved it: by k (`one`), 17 k (`quarter`), the letter's order + 1 (`letter`,
    verbose unit only); otherwise the state stays.
    """
    if w1step == "one":
        b.add("P", "P", "k", x.sense, NPOS)
    elif w1step == "quarter":
        b.add("P", "P", "k", NPLACE * x.sense, NPOS)
    elif w1step == "letter" and verbose:
        t = b.aux("t")
        b.add(t, "letter", "ONE", 1, 0)
        b.add("P", "P", t, x.sense, NPOS)


def tick(b: asm.Block, by: str | int = 1, sense: int = 1, size: int = NPOS, pointer: str = "P") -> None:
    """
    The pointer's clock (RemoteFox 1 Nov: "krokování pravítka a nitě jako program counter ... po řadě 2"): the
    pointer, a state register on the 68 positions of row 2, steps by a constant or by a register's value (e.g. the
    count k of a + k x i + n). Put it in the letter block (a step per letter) or the word block (per word).
    """
    if isinstance(by, int):
        b.add(pointer, pointer, "ONE", by * sense, size)
    else:
        b.add(pointer, pointer, by, sense, size)
