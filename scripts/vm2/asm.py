"""
VM2's programs: the register file with declared kinds, the eight instructions, the text form, and the compiler
from a program to the bytecode vm2.c runs (README.md beside this file).

A program declares its registers (`reg NAME hole|state|aux [size]`), its inputs (`input NAME k`, IN1..IN7; IN0 is
always `letter`), its tables (`table NAME v v v ...`), its slip (`slip exact|block`) and up to seven blocks of
instructions (page, segment, line, word0, letter, word, slip). The compiler checks what makes the transducer finite
and well defined: forward jumps only, holes and inputs never written, a letter block that reads the wheel exactly
once on every path, puts only in the word block and at most three; then the budget of the state (the product of the
ranges of the state registers) and the size of the tables, printed always.
"""

from __future__ import annotations

import math
from dataclasses import field
from dataclasses import dataclass

import numpy as np

BLOCKS = ("page", "segment", "line", "word0", "letter", "word", "slip")
EVENTS = ("page", "segment", "line", "word0")
OPS = ("END", "MOV", "ADD", "TAB", "BR", "CHOOSE", "FAIL", "READ", "PUT")
CMPS = ("==", "!=", "<", ">=")
KINDS = ("hole", "state", "aux")
NREG = 64
NIN = 8
MAXPUT = 3
F_IMM = 0x10
F_KREG = 0x20
READ_GLYPH = 1
L2_BYTES = 512 * 1024
LETTERS = 17
STEP_BYTES = 12
MOVE_BYTES = 12
DEFAULT_STATE_BUDGET = (L2_BYTES // 2) // (LETTERS * STEP_BYTES)
INS = np.dtype([("op", "u1"), ("d", "u1"), ("a", "u1"), ("b", "u1"), ("k", "<i2"), ("m", "<i2")])
FIXED = ("ZERO", "ONE")


class AsmError(ValueError):
    pass


@dataclass(frozen=True)
class Register:
    name: str
    kind: str
    size: int = 0
    index: int = -1


@dataclass(frozen=True)
class Instr:
    """One instruction with symbolic operands: registers by name, labels by name, immediates as int."""

    op: str
    d: str | None = None
    a: str | None = None
    b: str | int | None = None
    k: str | int = 0
    m: int = 0
    cmp: str = ""
    label: str = ""
    glyph: bool = False

    def text(self) -> str:
        if self.op == "LABEL":
            return f"{self.label}:"
        if self.op == "MOV":
            return f"MOV {self.d}, {operand(self.a)}"
        if self.op == "ADD":
            return f"ADD {self.d}, {self.a}, {self.b}, {operand(self.k)}, {self.m}"
        if self.op == "TAB":
            return f"TAB {self.d}, {self.label}, {self.a}"
        if self.op == "BR":
            return f"BR {self.a} {self.cmp} {operand(self.b)}, {self.label}"
        if self.op == "CHOOSE":
            return f"CHOOSE {self.d}, {self.k}"
        if self.op == "READ":
            return f"READ {self.a}, {self.b}, {self.d}" + (", glyph" if self.glyph else "")
        if self.op == "PUT":
            return f"PUT {operand(self.a)}"
        return self.op


def operand(x: str | int | None) -> str:
    return f"#{x}" if isinstance(x, int) else str(x)


class Block:
    """A block being written: instructions, labels made unique per macro expansion, aux registers on demand."""

    def __init__(self, program: Program, name: str) -> None:
        self.program = program
        self.name = name
        self.code: list[Instr] = []

    def fresh(self, prefix: str) -> str:
        self.program.labels += 1
        return f"{prefix}{self.program.labels}"

    def aux(self, name: str) -> str:
        if name not in self.program.registers:
            self.program.reg(name, "aux")
        return name

    def mov(self, d: str, s: str | int) -> None:
        self.code.append(Instr("MOV", d=d, a=s))

    def add(self, d: str, a: str, b: str, k: str | int = 1, m: int = 0) -> None:
        self.code.append(Instr("ADD", d=d, a=a, b=b, k=k, m=m))

    def tab(self, d: str, table: str, a: str) -> None:
        self.code.append(Instr("TAB", d=d, a=a, label=table))

    def br(self, a: str, cmp: str, b: str | int, label: str) -> None:
        self.code.append(Instr("BR", a=a, b=b, cmp=cmp, label=label))

    def jump(self, label: str) -> None:
        self.br("ZERO", "==", 0, label)

    def choose(self, d: str, n: int) -> None:
        self.code.append(Instr("CHOOSE", d=d, k=n))

    def fail(self) -> None:
        self.code.append(Instr("FAIL"))

    def read(self, v: str, rho: str, q: str, glyph: bool = False) -> None:
        self.code.append(Instr("READ", a=v, b=rho, d=q, glyph=glyph))

    def put(self, s: str | int) -> None:
        self.code.append(Instr("PUT", a=s))

    def label(self, name: str) -> None:
        self.code.append(Instr("LABEL", label=name))


@dataclass
class Program:
    """A program with holes: registers, inputs, tables, the slip and the blocks."""

    name: str = "program"
    registers: dict[str, Register] = field(default_factory=dict)
    inputs: dict[str, int] = field(default_factory=lambda: {"letter": 0})
    tables: dict[str, list[int]] = field(default_factory=dict)
    blocks: dict[str, Block] = field(default_factory=dict)
    slip: str = "exact"
    profile: tuple[str, str] = ("none", "")
    labels: int = 0

    def __post_init__(self) -> None:
        for name in FIXED:
            self.registers[name] = Register(name, "const")
        for b in BLOCKS:
            self.blocks[b] = Block(self, b)

    def reg(self, name: str, kind: str, size: int = 0) -> str:
        if name in self.registers or name in self.inputs:
            raise AsmError(f"register {name!r} declared twice")
        if kind not in KINDS:
            raise AsmError(f"register {name}: kind {kind!r}, one of {KINDS}")
        if kind in ("hole", "state") and size < 1:
            raise AsmError(f"register {name}: a {kind} needs its range (number of values)")
        self.registers[name] = Register(name, kind, size)
        return name

    def input(self, name: str, slot: int) -> str:
        if not 1 <= slot < NIN or name in self.registers or name in self.inputs:
            raise AsmError(
                f"input {name} {slot}: a slot 1..{NIN - 1} and a new name (blocks may name one slot differently)"
            )
        self.inputs[name] = slot
        return name

    def table(self, name: str, values) -> str:
        values = [int(v) for v in values]
        if name in self.tables and self.tables[name] != values:
            raise AsmError(f"table {name} declared twice with other values")
        self.tables[name] = values
        return name

    def __getitem__(self, block: str) -> Block:
        return self.blocks[block]

    def text(self) -> str:
        """The program in its text form (parse() reads it back)."""
        out = [f"program {self.name}"]
        out += [
            f"reg {r.name} {r.kind}" + (f" {r.size}" if r.kind != "aux" else "")
            for r in self.registers.values()
            if r.kind != "const"
        ]
        out += [f"input {name} {slot}" for name, slot in self.inputs.items() if slot]
        out += [f"table {name} " + " ".join(map(str, values)) for name, values in self.tables.items()]
        out.append(f"slip {self.slip}")
        if self.profile[0] != "none":
            out.append(f"profile {self.profile[0]} {self.profile[1]}")
        for name, block in self.blocks.items():
            if block.code:
                out.append(f"{name}:")
                out += [("" if i.op == "LABEL" else "  ") + i.text() for i in block.code]
        return "\n".join(out) + "\n"


def parse(text: str) -> Program:
    """
    The text form into a Program. One instruction or directive a line, `;` starts a comment, `#5` is an immediate;
    inside a block a line `name:` that is not a block name is a label.

    Raises:
        AsmError: An unknown directive, instruction or operand.
    """
    program = Program()
    block: Block | None = None
    for raw in text.splitlines():
        line = raw.split(";", 1)[0].strip()
        if not line:
            continue
        head, _, rest = line.partition(" ")
        if head.endswith(":") and not rest:
            name = head[:-1]
            if name in BLOCKS:
                block = program.blocks[name]
            elif block is None:
                raise AsmError(f"label outside a block: {raw!r}")
            else:
                block.label(name)
            continue
        if head == "program":
            program.name = rest.strip()
        elif head == "reg":
            parts = rest.split()
            program.reg(parts[0], parts[1], int(parts[2]) if len(parts) > 2 else 0)
        elif head == "input":
            name, slot = rest.split()
            program.input(name, int(slot))
        elif head == "table":
            parts = rest.split()
            program.table(parts[0], parts[1:])
        elif head == "profile":
            name, _, sha = rest.strip().partition(" ")
            program.profile = (name, sha.strip())
        elif head == "slip":
            if rest.strip() not in ("exact", "block"):
                raise AsmError(f"slip exact|block, not {rest!r}")
            program.slip = rest.strip()
        elif block is None:
            raise AsmError(f"instruction outside a block: {raw!r}")
        else:
            instruction(block, head, [a.strip() for a in rest.split(",")] if rest.strip() else [])
    return program


def instruction(block: Block, head: str, args: list[str]) -> None:
    def val(x: str) -> str | int:
        return int(x[1:]) if x.startswith("#") else x

    try:
        if head == "MOV":
            block.mov(args[0], val(args[1]))
        elif head == "ADD":
            block.add(args[0], args[1], args[2], val(args[3]), int(args[4]))
        elif head == "TAB":
            block.tab(args[0], args[1], args[2])
        elif head == "BR":
            a, cmp, b = args[0].split()
            block.br(a, cmp, val(b), args[1])
        elif head == "CHOOSE":
            block.choose(args[0], int(args[1]))
        elif head == "FAIL":
            block.fail()
        elif head == "READ":
            block.read(args[0], args[1], args[2], glyph=len(args) > 3 and args[3] == "glyph")
        elif head == "PUT":
            block.put(val(args[0]))
        else:
            raise AsmError(f"unknown instruction {head!r} (MOV ADD TAB BR CHOOSE FAIL READ PUT)")
    except (IndexError, ValueError) as e:
        if isinstance(e, AsmError):
            raise
        raise AsmError(f"{head} {', '.join(args)}: {e}") from e


@dataclass
class Compiled:
    """A program as vm2.c reads it, and what the driver needs to fill its holes and key its tables."""

    program: Program
    code: np.ndarray
    block_off: np.ndarray
    block_nch: np.ndarray
    state_reg: np.ndarray
    state_size: np.ndarray
    hole_reg: np.ndarray
    tab_off: np.ndarray
    tab_data: np.ndarray
    index: dict[str, int]
    holes: list[str]
    states: list[str]
    reads: dict[str, list[int]]
    puts: bool
    S: int
    nl: int
    budget: int

    def empty(self, block: str) -> bool:
        b = BLOCKS.index(block)
        return self.block_off[b + 1] - self.block_off[b] <= 1

    def nch(self, block: str) -> int:
        return int(self.block_nch[BLOCKS.index(block)])

    def table_bytes(self, block: str) -> int:
        return self.S * self.nl * self.nch(block) * (STEP_BYTES if block == "letter" else MOVE_BYTES)

    def sizes(self) -> dict[str, int]:
        out = {
            "states": self.S,
            "budget": self.budget,
            "code bytes": int(self.code.nbytes),
            "table data bytes": int(self.tab_data.nbytes),
        }
        for block in BLOCKS:
            if not self.empty(block):
                out[f"{block} table bytes"] = self.table_bytes(block)
        return out

    def table_total(self) -> int:
        """The bytes of one table of every block that is not empty (one filling of the holes, one input vector)."""
        return sum(v for k, v in self.sizes().items() if k.endswith("table bytes"))

    def over_l2(self) -> bool:
        """The tables of one filling do not fit in L2 (L2_BYTES): the budget covers the letter table only."""
        return self.table_total() > L2_BYTES

    def describe(self) -> str:
        s = self.sizes()
        tables = ", ".join(f"{k.split()[0]} {v:,} B" for k, v in s.items() if k.endswith("table bytes"))
        shape = " x ".join(f"{n} {int(size)}" for n, size in zip(self.states, self.state_size)) or "none"
        out = f"{self.program.name}: {self.S} states ({shape}; budget {self.budget}), tables: {tables}; code {s['code bytes']} B"
        if self.over_l2():
            out += f"; OVER L2: {self.table_total():,} B of tables > {L2_BYTES:,} B"
        return out

    def key(self, block: str, holes) -> tuple[int, ...]:
        """The holes this block reads, the key of its table among the fillings."""
        return tuple(int(holes[h]) for h in self.reads[block])

    def decode_state(self, s: int) -> dict[str, int]:
        out = {}
        for name, size in zip(self.states, self.state_size):
            out[name] = s % int(size)
            s //= int(size)
        return out


def compile_program(program: Program, nl: int = LETTERS, budget: int = DEFAULT_STATE_BUDGET) -> Compiled:
    """
    The bytecode of a program, checked.

    Raises:
        AsmError: A backward jump, a write to a hole or an input, an unknown register, label or table, a letter
            block that does not read exactly once on every path, a put outside the word block or more than three,
            more than 64 registers, a state over the budget (the message says the size of the letter table).
    """
    index = {name: k for k, name in enumerate(FIXED)}
    for name, slot in program.inputs.items():
        index[name] = len(FIXED) + slot
    for k in range(NIN):
        index.setdefault(f"IN{k}", len(FIXED) + k)
    at = len(FIXED) + NIN
    for r in program.registers.values():
        if r.kind != "const":
            index[r.name] = at
            at += 1
    if at > NREG:
        raise AsmError(f"{at} registers, at most {NREG}")

    kind = {name: program.registers[name].kind if name in program.registers else "input" for name in index}
    states = [r.name for r in program.registers.values() if r.kind == "state"]
    holes = [r.name for r in program.registers.values() if r.kind == "hole"]
    S = math.prod(program.registers[n].size for n in states)
    letter_bytes = S * nl * STEP_BYTES
    if S > budget:
        raise AsmError(
            f"{program.name}: {S} states over the budget of {budget} (letter table {letter_bytes:,} B at one choice)"
        )
    if S > 0xFFFE:
        raise AsmError(f"{program.name}: {S} states, a table entry holds at most 65534")

    names = list(program.tables)
    tab_off = np.zeros(len(names) + 1, dtype=np.int32)
    for k, name in enumerate(names):
        tab_off[k + 1] = tab_off[k] + len(program.tables[name])
    tab_data = np.array([v for name in names for v in program.tables[name]] or [0], dtype=np.int32)

    rows: list[tuple] = []
    block_off = [0]
    block_nch = []
    reads: dict[str, list[int]] = {}
    for bname in BLOCKS:
        code = program.blocks[bname].code
        encoded, nch, read_holes = encode_block(bname, code, index, kind, names, holes)
        rows += encoded
        block_off.append(len(rows))
        block_nch.append(nch)
        reads[bname] = read_holes
    puts = any(i.op == "PUT" for i in program.blocks["word"].code)
    compiled = Compiled(
        program=program,
        code=np.array(rows, dtype=INS),
        block_off=np.array(block_off, dtype=np.int32),
        block_nch=np.array(block_nch, dtype=np.int32),
        state_reg=np.array([index[n] for n in states] or [0], dtype=np.int32),
        state_size=np.array([program.registers[n].size for n in states] or [1], dtype=np.int32),
        hole_reg=np.array([index[n] for n in holes] or [0], dtype=np.int32),
        tab_off=tab_off,
        tab_data=tab_data,
        index=index,
        holes=holes,
        states=states,
        reads=reads,
        puts=puts,
        S=S,
        nl=nl,
        budget=budget,
    )
    if not states:
        compiled.state_size = np.array([1], dtype=np.int32)
    return compiled


def encode_block(
    bname: str, code: list[Instr], index: dict[str, int], kind: dict[str, str], tables: list[str], holes: list[str]
) -> tuple[list[tuple], int, list[int]]:
    """One block: the encoded rows (ending in END), its choices, the holes it reads (indices into `holes`)."""
    labels: dict[str, int] = {}
    body = []
    for ins in code:
        if ins.op == "LABEL":
            if ins.label in labels:
                raise AsmError(f"{bname}: label {ins.label} twice")
            labels[ins.label] = len(body)
        else:
            body.append(ins)
    read: set[str] = set()

    def reg(name, role: str) -> int:
        if name not in index:
            raise AsmError(f"{bname}: unknown register {name!r}")
        if role == "w" and kind[name] not in ("state", "aux"):
            raise AsmError(f"{bname}: {name} is a {kind[name]}, the program cannot write it")
        if role == "r":
            read.add(name)
            if name == "letter" and bname in EVENTS:
                raise AsmError(f"{bname}: an event block has no letter")
        return index[name]

    def imm(x: int) -> int:
        if not -32768 <= x <= 32767:
            raise AsmError(f"{bname}: immediate {x} out of int16")
        return x

    rows = []
    nch = 1
    for pc, ins in enumerate(body):
        op = OPS.index(ins.op)
        if ins.op == "MOV":
            if isinstance(ins.a, int):
                rows.append((op | F_IMM, reg(ins.d, "w"), 0, 0, imm(ins.a), 0))
            else:
                rows.append((op, reg(ins.d, "w"), reg(ins.a, "r"), 0, 0, 0))
        elif ins.op == "ADD":
            flags = F_KREG if isinstance(ins.k, str) else 0
            k = reg(ins.k, "r") if isinstance(ins.k, str) else imm(ins.k)
            rows.append((op | flags, reg(ins.d, "w"), reg(ins.a, "r"), reg(ins.b, "r"), k, imm(ins.m)))
        elif ins.op == "TAB":
            if ins.label not in tables:
                raise AsmError(f"{bname}: unknown table {ins.label!r}")
            rows.append((op, reg(ins.d, "w"), reg(ins.a, "r"), 0, tables.index(ins.label), 0))
        elif ins.op == "BR":
            if ins.label not in labels:
                raise AsmError(f"{bname}: unknown label {ins.label!r}")
            if labels[ins.label] <= pc:
                raise AsmError(f"{bname}: BR to {ins.label} jumps back (forward jumps only)")
            flags = F_IMM if isinstance(ins.b, int) else 0
            b = 0 if isinstance(ins.b, int) else reg(ins.b, "r")
            k = imm(ins.b) if isinstance(ins.b, int) else 0
            rows.append((op | flags, CMPS.index(ins.cmp), reg(ins.a, "r"), b, k, labels[ins.label]))
        elif ins.op == "CHOOSE":
            if ins.k < 1:
                raise AsmError(f"{bname}: CHOOSE of {ins.k}")
            nch *= ins.k
            rows.append((op, reg(ins.d, "w"), 0, 0, imm(ins.k), 0))
        elif ins.op == "FAIL":
            rows.append((op, 0, 0, 0, 0, 0))
        elif ins.op == "READ":
            if bname != "letter":
                raise AsmError(f"{bname}: READ only in the letter block")
            rows.append((op, reg(ins.d, "r"), reg(ins.a, "r"), reg(ins.b, "r"), READ_GLYPH if ins.glyph else 0, 0))
        elif ins.op == "PUT":
            if bname != "word":
                raise AsmError(f"{bname}: PUT only in the word block")
            if isinstance(ins.a, int):
                rows.append((op | F_IMM, 0, 0, 0, imm(ins.a), 0))
            else:
                rows.append((op, 0, reg(ins.a, "r"), 0, 0, 0))
        else:
            raise AsmError(f"{bname}: unknown instruction {ins.op}")
    rows.append((0, 0, 0, 0, 0, 0))
    check_paths(bname, rows)
    return rows, nch, [holes.index(name) for name in holes if name in read]


def check_paths(bname: str, rows: list[tuple]) -> None:
    """Every path to END: the letter block reads exactly once, the word block puts at most MAXPUT."""
    memo: dict[int, set[tuple[int, int]]] = {}

    def ends(pc: int) -> set[tuple[int, int]]:
        if pc in memo:
            return memo[pc]
        op = rows[pc][0] & 0x0F
        if OPS[op] == "END":
            out = {(0, 0)}
        elif OPS[op] == "FAIL":
            out = set()
        elif OPS[op] == "BR" and rows[pc][0] & F_IMM and rows[pc][2] == FIXED.index("ZERO"):
            out = ends(rows[pc][5]) if compare(0, CMPS[rows[pc][1]], rows[pc][4]) else ends(pc + 1)
        elif OPS[op] == "BR":
            out = ends(pc + 1) | ends(rows[pc][5])
        else:
            here = (int(OPS[op] == "READ"), int(OPS[op] == "PUT"))
            out = {(r + here[0], p + here[1]) for r, p in ends(pc + 1)}
            out = {(min(r, 2), min(p, MAXPUT + 1)) for r, p in out}
        memo[pc] = out
        return out

    for r, p in ends(0):
        if bname == "letter" and r != 1:
            raise AsmError(f"letter: a path reads the wheel {r} times (exactly once on every path)")
        if p > MAXPUT:
            raise AsmError(f"{bname}: a path puts more than {MAXPUT} symbols")


def compare(a: int, cmp: str, b: int) -> bool:
    """A branch on constants, decided when the program is checked (BR ZERO == #0 is a jump, not a fork)."""
    return {"==": a == b, "!=": a != b, "<": a < b, ">=": a >= b}[cmp]
