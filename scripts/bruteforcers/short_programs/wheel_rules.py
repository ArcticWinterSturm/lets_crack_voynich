"""
Rules of the wheel's state as operations of VM2 (brief 4 Nov 2026, worked out by RemoteFox with the f66r agent): what
moves the turn of the turning disc while the scribe writes, as registers and instructions of one VM2 program over a
short program's code book (steps.Composer.codebook). The same program reads a page back (Viterbi, core.sections) and
writes a plant (core.forward): one implementation of every rule, no second model of the wheel. Every rule is off by
default; all off, the program is reading.compiled() over one family of settings, bit for bit (tests).

Family  the settings of steps.settings() that aim one beak (geometry_vm.aim) at the 68 places of the row: four families
        (12|34 beak v r4:1, v r3:30, vo r3:20; 123|4 beak v r4:1), 68 each; the register T is the place the beak aims at,
        so a turn is T + k mod 68 and a quarter is T + 17 (the beak on the same sign one quarter on). The drawn position
        (setting 0, 1234) is in no family. A section (paragraph) chooses its family and its start freely, as today.

Rules (who said what: RemoteFox = his words; agent = an axis the agent added):
  column   f66r, the sign of the column beside a line (box.sources.f66r, f66r_column.lines):
             aim   RemoteFox 4 Nov: "chci prostě opisovat kam míří který zobáček ... prostě to vidím opticky": at the
                   line the beak is aimed at the sign: T = place of the sign + 17 z, the quarter z the scribe's choice
                   (f only in quarters 1, 2, p only in 3, 4: the row). `o` is the drawn position by itself (place 0).
                   A line whose sign is off the row (sh, air) or has none keeps the turn.
             step  agent (H3, kolo_pouziti_2026-11-04.md, 5): `o` = back to `o` (a quarter of the scribe's choice),
                   any other sign one fixed step of its own (column_steps, per place of the row).
  turn     RemoteFox 3-4 Nov: "po kvadrantech se skáče i v průběhu textu", "otáčení po kvadrantech": the disc turned
           by turn_step places (17 = a quarter) after every word (`word`) or at every new line (`line`). A doubled
           word under a quarter turn is two different letters (his "anti-písmena"); the reading needs no rule for it.
  autokey  RemoteFox 4 Nov: "otoč kolo po každém znaku co zapíšeš ... znak by mi řekl o kolik mám otočit": after every
           letter the disc turns by moves[key]: key = `piece` (what was written: his words), `letter` (the plain
           letter: agent, the README's unlisted 4^17), `disc3` / `disc4` (agent, his "třetí disk není disk abecedy ale
           operací": what stands on ring 3 / 4 under the letter's thread at this turn). The table is the search's.
  aim      RemoteFox 4 Nov: "otoč kolo po každém znaku co zapíšeš", "chci prostě opisovat kam míří který zobáček ...
           opticky" (item 7 of the wheel thread's plan, brief 6 Nov): after every piece the beak is aimed at the sign
           just written, on the row: no table, no counting, the turn is the text's. `pick` which unit is that sign
           (agent): `last` the piece's last unit, `lastrow` its last unit that stands on the row; a bench [X] is its
           gallows X; a unit off the row (a, i, n, ch, sh, q, 171') keeps the turn. `way` which of the sign's copies
           on the row (agent: the row holds every sign four times, f and p twice): `ahead` the first one turning
           forward from the beak, `back` turning backward, `near` the nearer of the two (ahead on a tie), `same` the
           one in the beak's quarter (else `near`). aim_targets() is the one table, the VM's AIM and any coverage.
           `place` (the wheel agent, 6 Nov: his "opisuju, kam míří zobáček, opticky" read literally): the beak is
           aimed where the piece just copied lies on the wheel, the cell where the thread met it on the output ring
           at this turn, seen from the row (the place of the row nearest to it; piece_places()). On a static ring
           (1 in 12|34, 1 and 3 in 123|4) that is an absolute aim, on the turning disc a turn by the piece's
           distance from the beak.
           `random` (agent, the null of the seam): after every piece a turn drawn once per cell of the book among the
           family's live turns, as much turning as the aim and blind to the sign written.
           `table` (item 9, brief 6 Nov: "napasovat tvar švu"; RemoteFox 20 Oct: the seam table is the wheel's table of
           transitions a program with a state has to repeat): the beak is aimed by a table, one entry per unit a piece
           can end on (table_keys: every unit, the a family's a, i, n and ch, sh, q, 171' alike), the entry one of
           the 68 places of the row or KEEP (the turn stays). The table is the search's (seam_shape.py).
           `plain.q1` .. `plain.q4`, `plain.same` (RemoteFox 10 Nov 2026: "co když prostě nastavíš něco (budu říkat
           zobáček ...) na písmeno co chceš zašifrovat. ala zobáček na 3 nastavíš na "o" ve 2"; the wheel agent, 13 Nov:
           the disc then stays there for the letter after it): after every letter written the beak is aimed at the sign
           of that plain letter on the row, its copy in quarter 1 .. 4 or in the quarter the beak stands in (`same`).
           The piece of a letter is what its thread meets with the disc where the letter before left it, so it depends
           on two letters and a doubled letter always writes the same piece. plain_places() is the one table.
  q        RemoteFox 28 Oct (I242): "q = skok na qokar"; his 2-4 letters a word, so `qok` is no letter. q_prefix: the
           prefix of a word that is not letters (`q`, `qo`, `qok` = qo + a gallows when there is one; agent's axis);
           q_aim: at such a word the beak is aimed under `qokar` (r1, 222 deg): one of the row's places under it
           (52, 53, 54 = l d r of quarter 4), the scribe's choice (agent: "aim" is the f66r reading of a jump). The
           prefix alone (q_aim off) is the control of the jump: the same letters removed, the turn untouched.
  sign_ops RemoteFox 4 Nov: "pokud začneš na 2 a dostaneš se nějakou sadou operací na 171 na 4, tak ti to třeba říká
           otoč kolem ... nebo vyber jiný kvadrant": where the program's hit is a numbered sign of program0.OP_SIGNS
           (v, 169v, 170, 171, 172; the book never writes them), the sign is an operation on the turn (OPS: none,
           next / prev / opposite quarter, one place on / back) and the letter is taken again under the new turn, at
           most RETRIES times. One operation per sign: 6^5 assignments (the search's).
Roles   (round_trip_prefix.py; RemoteFox 21 Nov 2026: "podle me je nejak dany ze prstenec 1 nejak dela predpony") a
        Bound with roles = 2 holds two books side by side, the choice of a cell its role: 0 writes the first letter of
        a word, 1 every letter after it (word_grammar.py's A and B, without Z). The program keeps the role in a state
        register W (0 at every word's start, 1 after its first letter), so a cell is letter x 2 + W and nothing about
        the role is left to the reader; every rule of the state runs over it unchanged. roles = 3 (round_trip_prefix's
        rest `next`, the agent's axis): 0 the first letter, 1 the second, 2 every letter after it (W stops at 2).
Modes   `read` chooses the start of a section and the place under qokar; `write` is given both (holes START, input
        qz per word); `given` is given the start alone and chooses the place under qokar: the reader who holds the
        key of every section (read_given, given_reader) of a text whose jumps he sees as q but whose place under
        qokar the scribe chose. `free` (free_program_text) chooses the turn anew at every letter, whatever the rules:
        what the book can write at all, the bound of what any rule of the state reads of a text (round_trip_prefix's
        envelope).
Not here: the plain text's unit as a syllable (axis C) is the straightener's and the plant's, not the machine's: the
machine reads 17 classes of the row whatever they stand for. Walks of the input quarter (steps.Walk) beside a rule:
not yet (one register T); the input stays on its quarter (q1..q4) or the scribe's (`any`).

Benches: a program whose last step is steps' `bench2`, or a book of instructions.py given to bind (`sign_bench`), writes
a bench `[X]` where the turn T says so, so under a rule that moves T by what was written the bench at the start of a
word follows the word before (I330, bench_sieve.py). eva() gives the word as the manuscript writes it (cth).

Slips: a word not read hides its letters; the default `slip exact` runs its hidden letters through the letter block, so
a rule that moves the turn by letter moves it there too.

Run from data/: the module has no main; wheel_rules_probe.py runs the control and the manuscript.
"""

from __future__ import annotations

import random
import functools
from dataclasses import dataclass

import numpy as np

from vm2 import asm
from vm2 import core
from vm2 import lattices
from vm2 import program0 as p0
from box import control
from box.wheel import angle_rings
from box.control import plant as control_plant
from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import reading as rd

FAMILY = st.PLACES
QUARTER = st.QUARTER
FAMILIES = tuple(range(4))
COLUMNS = ("aim", "step")
TURNS = ("word", "line")
AUTOKEYS = ("piece", "letter", "disc3", "disc4")
AIM_PICKS = ("last", "lastrow")
AIM_WAYS = ("ahead", "back", "near", "same")
AIMS = tuple(f"{pick}.{way}" for pick in AIM_PICKS for way in AIM_WAYS)
AIM_RANDOM = "random"
AIM_PLACE = "place"
AIM_TABLE = "table"
AIM_PLAINS = ("plain.q1", "plain.q2", "plain.q3", "plain.q4", "plain.same")
KEEP = FAMILY
AIM_RANDOM_SEED = 7007
Q_PREFIXES = ("q", "qo", "qok")
OPS = ("none", "next", "prev", "opposite", "plus1", "minus1")
OP_TURN = (0, QUARTER, 3 * QUARTER, 2 * QUARTER, 1, FAMILY - 1)
RETRIES = 2
KICK = 3
MODES = ("read", "write", "given")
ROLES = 2
ROLE_COUNTS = (ROLES, 3)
P_CODE = 17
NO_SIGN = 18
COLUMN_CODES = 19
GALLOWS = ("k", "t", "p", "f")
QOKAR = "qokar"
GAP_KEY = "-"
DEAD_TRIES = 40


class DeadTurn(ValueError):
    """The rules turned the disc where the program writes no letter: a word takes none (the draw is redrawn)."""


@dataclass(frozen=True)
class Rules:
    """The switches (module); the default is every rule off."""

    column: str | None = None
    column_steps: tuple[int, ...] = ()
    turn: str | None = None
    turn_step: int = QUARTER
    autokey: str | None = None
    moves: tuple[int, ...] = ()
    aim: str | None = None
    aim_table: tuple[int, ...] = ()
    q_prefix: str | None = None
    q_aim: bool = False
    sign_ops: tuple[int, ...] = ()

    def __post_init__(self) -> None:
        if self.column not in (None, *COLUMNS):
            raise ValueError(f"column is None or one of {COLUMNS}, not {self.column!r}")
        if (
            (self.column == "step") != bool(self.column_steps)
            or self.column_steps
            and len(self.column_steps) != QUARTER
        ):
            raise ValueError("column `step` takes a step per place of the row (17), no other column takes steps")
        if self.turn not in (None, *TURNS):
            raise ValueError(f"turn is None or one of {TURNS}, not {self.turn!r}")
        if not 0 < self.turn_step < FAMILY:
            raise ValueError(f"turn_step is 1..{FAMILY - 1}, not {self.turn_step}")
        if self.autokey not in (None, *AUTOKEYS):
            raise ValueError(f"autokey is None or one of {AUTOKEYS}, not {self.autokey!r}")
        if bool(self.autokey) != bool(self.moves) or any(not 0 <= m < FAMILY for m in self.moves):
            raise ValueError("an autokey takes its moves (0..67 per key), no moves without an autokey")
        if self.aim not in (None, AIM_RANDOM, AIM_PLACE, AIM_TABLE, *AIMS, *AIM_PLAINS):
            raise ValueError(
                f"aim is None, {AIM_RANDOM}, {AIM_PLACE}, {AIM_TABLE} or one of {AIMS + AIM_PLAINS}, not {self.aim!r}"
            )
        if (self.aim == AIM_TABLE) != bool(self.aim_table) or any(not 0 <= v <= KEEP for v in self.aim_table):
            raise ValueError(f"aim `table` takes its table (0..{KEEP} per key, {KEEP} keeps the turn), no other aim")
        if self.aim and self.autokey:
            raise ValueError("aim and an autokey both turn the disc after the letter: one of them")
        if self.q_prefix not in (None, *Q_PREFIXES):
            raise ValueError(f"q_prefix is None or one of {Q_PREFIXES}, not {self.q_prefix!r}")
        if self.q_aim and not self.q_prefix:
            raise ValueError("q_aim needs a q_prefix (the word that jumps)")
        if self.sign_ops and (
            len(self.sign_ops) != len(p0.OP_SIGNS) or any(not 0 <= o < len(OPS) for o in self.sign_ops)
        ):
            raise ValueError(f"sign_ops: one of {len(OPS)} operations per sign of {p0.OP_SIGNS}")

    @property
    def off(self) -> bool:
        return self == Rules()

    @property
    def name(self) -> str:
        """A compact name (rules_named reads it back): `off`, or parts joined by `,`."""
        parts = []
        if self.column:
            parts.append(
                f"col:{self.column}" + (":" + ".".join(map(str, self.column_steps)) if self.column_steps else "")
            )
        if self.turn:
            parts.append(f"turn:{self.turn}:{self.turn_step}")
        if self.autokey:
            parts.append(f"key:{self.autokey}:{'.'.join(map(str, self.moves))}")
        if self.aim:
            parts.append(f"aim:{self.aim}" + (":" + ".".join(map(str, self.aim_table)) if self.aim_table else ""))
        if self.q_prefix:
            parts.append(f"q:{self.q_prefix}" + ("@" if self.q_aim else ""))
        if self.sign_ops:
            parts.append("ops:" + "".join(map(str, self.sign_ops)))
        return ",".join(parts) or "off"

    @property
    def needs_column(self) -> bool:
        return self.column is not None


def rules_named(name: str) -> Rules:
    """The rules of a name of Rules.name."""
    if name == "off":
        return Rules()
    out: dict = {}
    for part in name.split(","):
        kind, _, rest = part.partition(":")
        if kind == "col":
            column, _, steps = rest.partition(":")
            out |= {"column": column, "column_steps": tuple(int(x) for x in steps.split(".")) if steps else ()}
        elif kind == "turn":
            clock, step = rest.split(":")
            out |= {"turn": clock, "turn_step": int(step)}
        elif kind == "key":
            key, moves = rest.split(":")
            out |= {"autokey": key, "moves": tuple(int(x) for x in moves.split("."))}
        elif kind == "aim":
            aim, _, table = rest.partition(":")
            out |= {"aim": aim, "aim_table": tuple(int(x) for x in table.split(".")) if table else ()}
        elif kind == "q":
            out |= {"q_prefix": rest.rstrip("@"), "q_aim": rest.endswith("@")}
        elif kind == "ops":
            out |= {"sign_ops": tuple(int(x) for x in rest)}
        else:
            raise ValueError(f"no rule {kind!r} in {name!r}")
    return Rules(**out)


def family_slice(family: int) -> slice:
    """The settings of steps.settings() of one family (module), in the order of their target place 0..67."""
    return slice(1 + FAMILY * family, 1 + FAMILY * (family + 1))


@functools.cache
def qokar_places() -> tuple[int, ...]:
    """The places of the row (0..67) under `qokar` on ring 1 (rings 1 and 2 turn together in every layout of steps)."""
    rings = st.Wheel().rings
    item = rings[1].texts.index(QOKAR)
    under = np.unique(rings[st.ROW_RING].item[np.flatnonzero(rings[1].item == item)])
    return tuple(int(p) for p in under if p >= 0)


@functools.cache
def numbered_texts() -> tuple[str, ...]:
    """The numbered signs of program0.OP_SIGNS as the wheel names them (v, @169;v, @170;, @171;, @172;)."""
    row = st.Wheel().row
    return tuple(row[place] for _, place in p0.OP_SIGNS)


@functools.cache
def ring_keys(ring: int) -> tuple[str, ...]:
    """The keys of an operations disc: the texts of the ring's items, and GAP_KEY where the thread meets no item."""
    return tuple(sorted(set(st.Wheel().rings[ring].texts))) + (GAP_KEY,)


@dataclass
class Bound:
    """
    A short program's code book per family, trimmed ([68, 17, choices]), with the tables the rules read per cell:
    the numbered sign hit (0 none, k+1 the k-th of OP_SIGNS), the key of the autokey per kind.
    """

    program: str
    books: list[np.ndarray]
    quarters: int
    choices: int
    opcell: list[np.ndarray]
    keys: dict[str, tuple[tuple, list[np.ndarray]]]
    pieces: tuple[tuple[str, ...], ...] = ()
    places: list[np.ndarray] | None = None
    roles: int = 0

    def key_names(self, kind: str) -> tuple:
        return tuple(range(QUARTER)) if kind == "letter" else self.keys[kind][0]

    def alive(self, family: int) -> np.ndarray:
        """Per target place: the setting writes something."""
        return (self.books[family] >= 0).any((1, 2))


def bind(
    composer: st.Composer,
    universe: rd.Universe,
    program: st.Program,
    gap: str = "letter",
    book: np.ndarray | None = None,
) -> Bound:
    """
    The program's book cut into families, and the cell tables of the rules (module). book: the program's book under an
    operation without a state of instructions.py (instructions.book_of: a sign or a bench as an instruction) in place
    of its own, so that an instruction and a rule of the state run in one program; the rule of the gap is then the
    operation's.
    """
    wheel = composer.wheel
    wheel.require_one_point("wheel_rules")
    full = composer.codebook(program, gap) if book is None else book
    quarters = program.choices
    numbered = {(text,): k + 1 for k, text in enumerate(numbered_texts())}
    opcode = np.array([numbered.get(p, 0) for p in universe.pieces] + [0], dtype=np.int64)
    books, opcell = [], []
    for family in FAMILIES:
        book = rd.trimmed(np.ascontiguousarray(full[family_slice(family)]), quarters)
        books.append(book)
        opcell.append(opcode[book].reshape(-1))
    choices = books[0].shape[2]
    pieces = sorted({universe.pieces[x] for b in books for x in np.unique(b).tolist() if x >= 0})
    piece_key = {universe.pieces.index(p): k for k, p in enumerate(pieces)}
    keys = {"piece": (tuple(pieces), [np.array([piece_key.get(x, 0) for x in b.reshape(-1).tolist()]) for b in books])}
    for ring in (3, 4):
        names = ring_keys(ring)
        index = {n: k for k, n in enumerate(names)}
        disc = finish_disc(composer, program.input if program.input in st.COST else "any", ring)
        per = []
        for family in FAMILIES:
            hit = disc[family_slice(family)]
            cuts = choices // quarters
            q = np.arange(choices) // cuts if quarters > 1 else np.zeros(choices, dtype=np.int64)
            texts = hit[:, :, q]
            per.append(np.array([index[t] for t in texts.reshape(-1).tolist()], dtype=np.int64))
        keys[f"disc{ring}"] = (names, per)
    places = piece_places(composer, program)
    return Bound(program.name, books, quarters, choices, opcell, keys, tuple(universe.pieces), places)


def piece_places(composer: st.Composer, program: st.Program) -> list[np.ndarray]:
    """
    Per family [68, 17, quarters] the place of the row nearest to where the letter's thread meets the output ring at
    each turn (the rule aim `place`), -1 where the program writes nothing.
    """
    wheel = composer.wheel
    wheel.require_one_point("wheel_rules")
    pos = composer.position(program.input if program.input in st.COST else "any", program.steps)
    seen = (pos.cell - wheel.shift[pos.setting, st.ROW_RING, pos.ring]) % angle_rings.CELLS
    target = np.argmin(st.circular(wheel.row_cells[None, :] - seen[:, None]), axis=1)
    target[~pos.alive] = -1
    target = target.reshape(len(wheel.settings), st.NP, -1)
    return [np.ascontiguousarray(target[family_slice(family)]) for family in FAMILIES]


def choice_places(bound: Bound, family: int) -> np.ndarray:
    """[68, 17, choices] piece_places spread over the book's choices (a choice's quarter as bind cuts them; roles: one a choice)."""
    if bound.roles:
        return bound.places[family]
    cuts = bound.choices // bound.quarters
    return bound.places[family][:, :, np.arange(bound.choices) // cuts]


@functools.cache
def row_places() -> dict[str, tuple[int, ...]]:
    """Every sign of the row and its places 0..67 (f on place 8 of quarters 1, 2, p of quarters 3, 4)."""
    row = st.Wheel().row
    out: dict[str, list[int]] = {}
    for place in range(FAMILY):
        sign = row[place % QUARTER]
        if place % QUARTER == 8 and place >= 2 * QUARTER:
            sign = "p"
        out.setdefault(sign, []).append(place)
    return {sign: tuple(places) for sign, places in out.items()}


def aim_sign(piece: tuple[str, ...], pick: str) -> str | None:
    """The sign of the row the beak is aimed at after the piece (module, aim), None: the turn stays."""
    places = row_places()
    signs = [u[1:-1] if u.startswith("[") else u for u in piece]
    if pick == "last":
        return signs[-1] if signs and signs[-1] in places else None
    return next((s for s in reversed(signs) if s in places), None)


def aim_target(turn: int, places: tuple[int, ...], way: str) -> int:
    """The copy of a sign (its places) the beak turns to from `turn` (module, aim)."""
    ahead = min(places, key=lambda p: (p - turn) % FAMILY)
    back = min(places, key=lambda p: (turn - p) % FAMILY)
    if way == "ahead":
        return ahead
    if way == "back":
        return back
    if way == "same":
        mine = [p for p in places if p // QUARTER == turn // QUARTER]
        if mine:
            return mine[0]
    return ahead if (ahead - turn) % FAMILY <= (turn - back) % FAMILY else back


@functools.cache
def table_keys(pieces: tuple[tuple[str, ...], ...]) -> tuple[str, ...]:
    """The keys of the aim `table`: every unit a piece of the universe ends on."""
    return tuple(sorted({piece[-1] for piece in pieces}))


@functools.lru_cache(maxsize=64)
def aim_targets(pieces: tuple[tuple[str, ...], ...], aim: str, table: tuple[int, ...] = ()) -> np.ndarray:
    """[pieces, 68] the turn after a piece written at each turn under the rule `aim` (module)."""
    out = np.tile(np.arange(FAMILY, dtype=np.int64), (len(pieces), 1))
    if aim == AIM_TABLE:
        keys = table_keys(pieces)
        if len(table) != len(keys):
            raise ValueError(f"aim table: {len(keys)} keys, {len(table)} entries")
        entry = {key: value for key, value in zip(keys, table)}
        for k, piece in enumerate(pieces):
            if entry[piece[-1]] != KEEP:
                out[k] = entry[piece[-1]]
        return out
    pick, way = aim.split(".")
    places = row_places()
    for k, piece in enumerate(pieces):
        sign = aim_sign(piece, pick)
        if sign is not None:
            out[k] = [aim_target(turn, places[sign], way) for turn in range(FAMILY)]
    return out


def aim_moves(bound: Bound, family: int, aim: str, table: tuple[int, ...] = ()) -> np.ndarray:
    """Per cell of the family's book (turn x letter x choice) the move of the turn under the rule `aim`."""
    book = bound.books[family]
    turn = np.broadcast_to(np.arange(FAMILY)[:, None, None], book.shape)
    if aim == AIM_RANDOM:
        alive = np.flatnonzero(bound.alive(family))
        rng = np.random.default_rng(AIM_RANDOM_SEED + family)
        drawn = alive[rng.integers(len(alive), size=book.shape)] if len(alive) else turn
        target = np.where(book >= 0, drawn, turn)
        return ((target - turn) % FAMILY).reshape(-1)
    if aim == AIM_PLACE:
        target = choice_places(bound, family)
        target = np.where((book >= 0) & (target >= 0), target, turn)
        return ((target - turn) % FAMILY).reshape(-1)
    if aim in AIM_PLAINS:
        target = np.where(book >= 0, plain_places(aim)[:, :, None], turn)
        return ((target - turn) % FAMILY).reshape(-1)
    targets = aim_targets(bound.pieces, aim, table)
    target = np.where(book >= 0, targets[np.maximum(book, 0), turn], turn)
    return ((target - turn) % FAMILY).reshape(-1)


@functools.cache
def plain_places(aim: str) -> np.ndarray:
    """[68, 17] the place of the row the beak is aimed at after a letter written at a turn, under a rule of AIM_PLAINS."""
    where = aim.split(".")[1]
    turn = np.arange(FAMILY, dtype=np.int64)[:, None]
    quarter = turn // QUARTER if where == "same" else np.full_like(turn, int(where[1]) - 1)
    return quarter * QUARTER + np.arange(QUARTER, dtype=np.int64)[None, :]


def finish_disc(composer: st.Composer, inp: str, ring: int) -> np.ndarray:
    """[settings, 17, quarters] the text of the item the letter's thread meets on `ring` (GAP_KEY a gap)."""
    wheel = composer.wheel
    wheel.require_one_point("wheel_rules")
    pos = composer.position(inp, (f"thread{ring}",))
    texts = wheel.rings[ring].texts
    out = np.array(
        [texts[i] if alive and i >= 0 else GAP_KEY for i, alive in zip(pos.item.tolist(), pos.alive.tolist())]
    )
    return out.reshape(len(wheel.settings), st.NP, -1)


def column_code(sign: str | None, place: int | None) -> int:
    """The code of a column sign for the hole COL: its place 0..16, P_CODE for p (place 9 of quarters 3, 4), NO_SIGN."""
    if place is None:
        return NO_SIGN
    return P_CODE if sign == "p" else place


def column_tables() -> tuple[list[int], list[int]]:
    """PLACE[code] (the place of the row) and QOK[code x 4 + quarter] (the quarters where the sign stands)."""
    place = list(range(QUARTER)) + [8, 0]
    ok = []
    for code in range(COLUMN_CODES):
        if code == NO_SIGN:
            ok += [0, 0, 0, 0]
        elif code == 8:
            ok += [1, 1, 0, 0]
        elif code == P_CODE:
            ok += [0, 0, 1, 1]
        else:
            ok += [1, 1, 1, 1]
    return place, ok


def program_text(rules: Rules, choices: int, mode: str, roles: int = 0) -> str:
    """
    The VM2 program of the rules over a family's book (module): mode `read` (the setting, the column's quarter and the
    aim under qokar chosen by the reading), `write` (the same given: holes START and QZ per line, input qz per word)
    or `given` (the start given, the rest chosen; module, Modes). roles: the book's choices are the roles of a word
    (module, Roles), not quarters.

    Raises:
        ValueError: An unknown mode, or roles other than 0 or one of ROLE_COUNTS, or roles with another number of
            choices.
    """
    if mode not in MODES:
        raise ValueError(f"mode is one of {MODES}, not {mode!r}")
    checked_roles(choices, roles)
    started = mode in ("write", "given")
    write = mode == "write"
    cells = QUARTER * choices
    lines = ["program wheel_rules", f"reg T state {FAMILY}"]
    if roles:
        lines.append(f"reg W state {roles}")
    if started:
        lines.append(f"reg START hole {FAMILY}")
    if rules.column:
        lines.append(f"reg COL hole {COLUMN_CODES}")
        if write:
            lines.append("reg QZ hole 4")
    for aux in ("c", "x", "i", "s", "d", "g", "k", "z", "ok"):
        lines.append(f"reg {aux} aux")
    if rules.q_aim:
        lines += ["input qw 1", "input qz 2"] if write else ["input qw 1"]
    lines += ["segment:", "  MOV T, START" if started else f"  CHOOSE T, {FAMILY}"]

    line = []
    if rules.turn == "line":
        line.append(f"  ADD T, T, ONE, #{rules.turn_step}, {FAMILY}")
    if rules.column:
        choose_z = "  MOV z, QZ" if write else "  CHOOSE z, 4"
        line.append(f"  BR COL == #{NO_SIGN}, cdone")
        if rules.column == "aim":
            line += [choose_z, "  ADD i, z, COL, #4, 0", "  TAB ok, QOK, i", "  BR ok != #0, cgo", "  FAIL", "cgo:"]
            line += ["  TAB s, PLACE, COL", f"  ADD T, s, z, #{QUARTER}, {FAMILY}"]
        else:
            line += [
                "  BR COL != #0, cstep",
                choose_z,
                f"  ADD T, ZERO, z, #{QUARTER}, {FAMILY}",
                "  BR ZERO == #0, cdone",
            ]
            line += ["cstep:", "  TAB s, CSTEP, COL", f"  ADD T, T, s, #1, {FAMILY}"]
        line.append("cdone:")
    if line:
        lines += ["line:"] + line

    if rules.q_aim or roles:
        lines.append("word0:")
    if roles:
        lines.append("  MOV W, #0")
    if rules.q_aim:
        lines += ["  BR qw == #0, qdone", "  MOV z, qz" if write else f"  CHOOSE z, {len(qokar_places())}"]
        lines += ["  TAB T, QAIM, z", "qdone:"]

    lines.append("letter:")
    if roles:
        lines += role_cell(roles)
    else:
        lines += [f"  CHOOSE c, {choices}", f"  ADD x, c, letter, #{choices}, 0"]
    if rules.sign_ops:
        for _ in range(RETRIES):
            lines += [f"  ADD i, x, T, #{cells}, 0", "  TAB s, OPC, i", "  BR s == #0, rd", "  TAB d, OPMOVE, s"]
            lines += ["  BR d == #0, rd", f"  ADD T, T, d, #1, {FAMILY}"]
        lines.append("rd:")
    lines.append("  READ ZERO, T, x")
    if rules.autokey == "letter":
        lines += ["  TAB g, MOVE, letter", f"  ADD T, T, g, #1, {FAMILY}"]
    elif rules.autokey:
        lines += [f"  ADD i, x, T, #{cells}, 0", "  TAB k, KEY, i", "  TAB g, MOVE, k", f"  ADD T, T, g, #1, {FAMILY}"]
    elif rules.aim:
        lines += [f"  ADD i, x, T, #{cells}, 0", "  TAB g, AIM, i", f"  ADD T, T, g, #1, {FAMILY}"]
    if rules.turn == "word":
        lines += ["word:", f"  ADD T, T, ONE, #{rules.turn_step}, {FAMILY}"]
    return "\n".join(lines) + "\n"


def checked_roles(choices: int, roles: int) -> None:
    if roles not in (0, *ROLE_COUNTS) or roles and choices != roles:
        raise ValueError(f"roles are 0 or one of {ROLE_COUNTS} (as many as the book's choices), not {roles} over {choices} choices")


def role_cell(roles: int) -> list[str]:
    """The cell x of the letter in its role W, and the role of the next letter (module, Roles)."""
    if roles == ROLES:
        return [f"  ADD x, W, letter, #{roles}, 0", "  MOV W, #1"]
    return [f"  ADD x, W, letter, #{roles}, 0", f"  BR W == #{roles - 1}, wlast", "  ADD W, W, ONE, #1, 0", "wlast:"]


def free_program_text(choices: int, roles: int = 0) -> str:
    """
    The program of mode `free` (module, Modes): the turn and, without roles, the choice chosen anew at every letter;
    no rule of the state, no q (the words are read as Context cuts them).

    Raises:
        ValueError: As program_text for the roles.
    """
    checked_roles(choices, roles)
    lines = ["program wheel_rules_free", "reg t aux", "reg x aux", "reg c aux"]
    if roles:
        lines.append(f"reg W state {roles}")
    lines += ["segment:", "word0:"]
    if roles:
        lines.append("  MOV W, #0")
    lines += ["letter:", f"  CHOOSE t, {FAMILY}"]
    if roles:
        lines += role_cell(roles)
    else:
        lines += [f"  CHOOSE c, {choices}", f"  ADD x, c, letter, #{choices}, 0"]
    lines.append("  READ ZERO, t, x")
    return "\n".join(lines) + "\n"


def free_reader(universe: rd.Universe, bound: Bound, family: int) -> core.Machine:
    """The machine of mode `free` over the family's book: what the book writes under any rule of the state."""
    program = asm.compile_program(asm.parse(free_program_text(bound.choices, bound.roles)), budget=rd.BUDGET)
    return core.Machine(program, universe.world(bound.books[family]))


def compiled(rules: Rules, bound: Bound, family: int, mode: str) -> asm.Compiled:
    """The program of the rules with the tables of the family's cells."""
    program = asm.parse(program_text(rules, bound.choices, mode, bound.roles))
    if rules.column:
        place, ok = column_tables()
        program.table("PLACE", place)
        program.table("QOK", ok)
        if rules.column == "step":
            program.table("CSTEP", list(rules.column_steps) + [rules.column_steps[8], 0])
    if rules.q_aim:
        program.table("QAIM", list(qokar_places()))
    if rules.sign_ops:
        program.table("OPC", bound.opcell[family].tolist())
        program.table("OPMOVE", [0] + [OP_TURN[o] for o in rules.sign_ops])
    if rules.autokey:
        names = bound.key_names(rules.autokey)
        if len(rules.moves) != len(names):
            raise ValueError(f"autokey {rules.autokey}: {len(names)} keys, {len(rules.moves)} moves")
        program.table("MOVE", list(rules.moves))
        if rules.autokey != "letter":
            program.table("KEY", bound.keys[rules.autokey][1][family].tolist())
    if rules.aim:
        program.table("AIM", aim_moves(bound, family, rules.aim, rules.aim_table).tolist())
    return asm.compile_program(program, budget=rd.BUDGET)


def q_prefix_length(chain: lattices.Chain, prefix: str) -> int:
    """How many units of the chain are the prefix (0: the chain does not start with it)."""
    units = [u[0][0] if len(u) == 1 and len(u[0][0]) == 1 else None for u in chain]
    if len(units) < 2 or units[0] != ("q",):
        return 0
    n = 1
    if prefix in ("qo", "qok") and units[1] == ("o",):
        n = 2
        if prefix == "qok" and len(units) > 2 and units[2] is not None and units[2][0] in GALLOWS:
            n = 3
    elif prefix != "q":
        return 0
    return n if n < len(units) else 0


def strip_q(
    sections: list[list[list[lattices.Chain]]], prefix: str | None
) -> tuple[list, list[list[int]], list[list[tuple]]]:
    """
    The words without their q prefix (a word whose every spelling starts with it), per word the flag and the units cut.
    """
    out, flags, cut = [], [], []
    for section in sections:
        row, f, c = [], [], []
        for word in section:
            n = [q_prefix_length(chain, prefix) for chain in word] if prefix else [0]
            if prefix and min(n) > 0:
                row.append([chain[k:] for chain, k in zip(word, n)])
                f.append(1)
                c.append(tuple(u[0][0][0] for u in word[0][: n[0]]))
            else:
                row.append(word)
                f.append(0)
                c.append(())
        out.append(row)
        flags.append(f)
        cut.append(c)
    return out, flags, cut


@dataclass
class Context:
    """A page as the rules read it: the lattice of its words (q prefixes cut under q rules), lines, column codes."""

    universe: rd.Universe
    page: rd.Page
    q_flags: list[list[int]]
    columns: list[int]
    prefix: str | None

    @classmethod
    def of(
        cls,
        universe: rd.Universe,
        sections: list[list[list[lattices.Chain]]],
        lines: list[list[int]],
        columns: list[int] | None = None,
        prefix: str | None = None,
        tolerance: lattices.Errors | None = None,
    ) -> Context:
        words, flags, _ = strip_q(sections, prefix)
        page = rd.page_of(universe, words, lines=lines, tolerance=tolerance)
        n_lines = int(page.text.line_of_word.max()) + 1 if len(page.text.line_of_word) else 1
        columns = list(columns) if columns is not None else [NO_SIGN] * n_lines
        if len(columns) != n_lines:
            raise ValueError(f"{len(columns)} column codes for {n_lines} lines")
        return cls(universe, page, flags, columns, prefix)

    def text(self, compiled_: asm.Compiled) -> core.Text:
        """The core's text with the holes the program reads (COL per line) and the q flag per word."""
        n_lines = len(self.columns)
        holes = np.zeros((n_lines, len(compiled_.holes)), dtype=np.int32)
        if "COL" in compiled_.holes:
            holes[:, compiled_.holes.index("COL")] = self.columns
        w0 = None
        if "qw" in compiled_.program.inputs:
            w0 = np.array([[f, 0] for section in self.q_flags for f in section], dtype=np.int32)
        return core.Text(self.page.text.line_of_word, self.page.text.seg_start, holes, w0)


@dataclass
class Reading:
    """The best reading under the rules: per section its value, family and start; per word its letters and turns."""

    values: list[float]
    families: list[int]
    words: list[list[tuple[int, ...] | None]]
    turns: list[list[list[int] | None]]

    @property
    def value(self) -> float:
        return float(sum(self.values))

    @property
    def words_read(self) -> float:
        total = sum(len(s) for s in self.words)
        return sum(w is not None for s in self.words for w in s) / max(1, total)


def read_family(
    ctx: Context, bound: Bound, rules: Rules, family: int
) -> tuple[list[float], core.Decoded, asm.Compiled]:
    c = compiled(rules, bound, family, "read")
    machine = core.Machine(c, ctx.universe.world(bound.books[family]))
    got = core.sections(machine, ctx.page.built.lattice, ctx.text(c), "best")
    values = [float(got.section_value[first]) for first in ctx.page.first_word]
    return values, got, c


def read(ctx: Context, bound: Bound, rules: Rules, families: tuple[int, ...] = FAMILIES) -> Reading:
    """Every family read; per section the best (a section chooses its family as it chooses its setting)."""
    runs = [(f, *read_family(ctx, bound, rules, f)) for f in families]
    values, fams, words, turns = [], [], [], []
    ends = ctx.page.first_word[1:] + [len(ctx.page.text.seg_start)]
    for k, (first, end) in enumerate(zip(ctx.page.first_word, ends)):
        family, vals, got, c = max(runs, key=lambda run: run[1][k])
        values.append(vals[k])
        fams.append(family)
        row, moved = [], []
        for t in range(first, end):
            letters = got.letters[t]
            if letters is None or got.way[t] == -2:
                row.append(None)
                moved.append(None)
                continue
            row.append(letters)
            moved.append([c.decode_state(step[0])["T"] for step in got.path[t]])
        words.append(row)
        turns.append(moved)
    return Reading(values, fams, words, turns)


def read_from(ctx: Context, machine: core.Machine, start: int) -> tuple[float, list[tuple[int, ...] | None]]:
    """
    The page read back with the turn given, not chosen: every section starts with the beak on place `start` of the
    row. machine: writer() of the rules, the program write() writes with (mode `write`, T = START at a section's
    start), so a text is read by the very program that wrote it; a section per line is a member that starts every
    line anew. The flat value summed over the sections, and per word its letters (None: a slip).

    Raises:
        ValueError: Rules with a column or an aim under qokar: their quarter is the reading's choice (read()).
    """
    return read_given(ctx, machine, [start] * len(ctx.page.first_word))


def read_given(ctx: Context, machine: core.Machine, starts: list[int]) -> tuple[float, list[tuple[int, ...] | None]]:
    """
    As read_from, every section with its own start: section k starts with the beak on place starts[k] of the row (a
    reader who holds the key of every section, round_trip.py). Rules with an aim under qokar are read by
    given_reader(): the start given, the place under qokar of every jump chosen by the reading.

    Raises:
        ValueError: A machine with a column or given the place under qokar (writer() of such rules), or a start for
            other than every section.
    """
    c = machine.compiled
    if set(c.holes) != {"START"} or "qz" in c.program.inputs:
        raise ValueError("read_from reads rules whose only given is the start: no column, no aim under qokar")
    if len(starts) != len(ctx.page.first_word):
        raise ValueError(f"{len(starts)} starts for {len(ctx.page.first_word)} sections")

    text = ctx.text(c)
    section_of_word = np.cumsum(ctx.page.text.seg_start) - 1
    first_of_line = np.unique(ctx.page.text.line_of_word, return_index=True)[1]
    text.holes[:, c.holes.index("START")] = np.asarray(starts)[section_of_word[first_of_line]]
    got = core.sections(machine, ctx.page.built.lattice, text, "best")
    words = [None if got.letters[t] is None or got.way[t] == -2 else got.letters[t] for t in range(len(got.letters))]
    return float(sum(got.section_value[first] for first in ctx.page.first_word)), words


def value(ctx: Context, bound: Bound, rules: Rules, families: tuple[int, ...] = FAMILIES) -> float:
    """The fitness: per section the best family's flat value (bits), summed (no language, reading.FlatModel)."""
    per = [read_family(ctx, bound, rules, f)[0] for f in families]
    return float(np.sum(np.max(np.array(per), axis=0)))


@dataclass
class Written:
    """
    A plant written under the rules: the words (with their q prefix), the plain places, the letters left out, and the
    turn T after every word (a text written piece by piece goes on from it: write() with it as the next start).
    """

    sections: list[list[list[lattices.Chain]]]
    truth: list[list[tuple[int, ...]]]
    left_out: int
    written: int
    starts: list[int]
    turns: tuple[int, ...] = ()


def write(
    universe: rd.Universe,
    bound: Bound,
    family: int,
    rules: Rules,
    shape: list[list[int]],
    lines: list[list[int]],
    plain: list[int],
    starts: list[int],
    rng: random.Random,
    columns: list[int] | None = None,
    q_cut: list[list[tuple]] | None = None,
    errors: float = 0.0,
    foreign: float = 0.0,
    units: pl.UnitsOfPage | None = None,
    machine: core.Machine | None = None,
    jump: tuple[str, ...] | None = None,
) -> Written:
    """
    Plain places written by the same program in mode `write` (core.forward), the manuscript's word lengths in units
    (shape, the q prefix not counted): a letter the program cannot write is left out and moves nothing (as plant.write),
    the column's quarter and the aim under qokar drawn from rng. starts: the turn T at the start of every section.
    errors, foreign: the scribe's local slips and foreign units (box.control.plant.scribe, as plant.write) on what the
    program wrote, never on the q prefix; units: the page's units they are drawn from. machine: writer() of the same
    bound, family and rules, built once where one program writes many texts. jump (rules with q_aim): the prefix the
    scribe writes when a word cannot be written from the turn it starts on: he jumps under qokar and writes it from
    there, and only when that fails too is the letter left out (q_cut then gives the words that jump anyway).

    Raises:
        DeadTurn: A word takes no letter (the rules turned where nothing is written) or too many letters left out.
        ValueError: A jump under rules without an aim under qokar.
    """
    if jump and not rules.q_aim:
        raise ValueError("a jump needs rules with an aim under qokar")
    machine = machine if machine is not None else writer(universe, bound, family, rules)
    c = machine.compiled
    flat_lengths = [n for section in shape for n in section]
    seg = np.array([int(k == 0) for section in shape for k in range(len(section))], dtype=np.uint8)
    keyed = np.array([k * 1000 + line for k, row in enumerate(lines) for line in row], dtype=np.int32)
    _, line_of_word = np.unique(keyed, return_inverse=True)
    n_lines = int(line_of_word.max()) + 1
    first_line = {}
    for t, (s, ln) in enumerate(zip(np.cumsum(seg) - 1, line_of_word)):
        first_line.setdefault(int(ln), int(s))
    holes = np.zeros((n_lines, len(c.holes)), dtype=np.int32)
    holes[:, c.holes.index("START")] = [starts[first_line[ln]] for ln in range(n_lines)]
    if rules.column:
        _, ok = column_tables()
        holes[:, c.holes.index("COL")] = columns
        holes[:, c.holes.index("QZ")] = [
            rng.choice([z for z in range(4) if ok[code * 4 + z]] or [0]) for code in columns
        ]
    flags = [tuple(f) for section in (q_cut or [[()] * len(s) for s in shape]) for f in section]
    places = [rng.randrange(len(qokar_places())) for _ in flags] if rules.q_aim else []
    plain = list(plain)
    left_out = 0
    stuck = (-1, 0)
    while True:
        w0 = None
        if rules.q_aim:
            w0 = np.array([[int(bool(f)), z] for f, z in zip(flags, places)], dtype=np.int32)
        text = core.Text(line_of_word.astype(np.int32), seg, holes, w0)
        try:
            got = core.forward(machine, text, plain, lengths=flat_lengths)
            break
        except core.Unwritable as e:
            if jump and not flags[e.word]:
                flags[e.word] = tuple(jump)
                continue

            stuck = (e.word, stuck[1] + 1) if e.word == stuck[0] else (e.word, 1)
            if e.letter is None or stuck[1] > DEAD_TRIES or left_out >= len(plain) // 2:
                raise DeadTurn(f"the plant cannot be written: {e}") from None
            del plain[e.letter]
            left_out += 1
    names = universe.units
    spec = control.PlantSpec(phi=0.0, errors=errors, foreign=foreign)
    sections, truth, at, t = [], [], 0, 0
    for section in shape:
        row, plains = [], []
        for _ in section:
            word = tuple(names[u] for u in got.words[t])
            if errors or foreign:
                word = control_plant.scribe((), word, units, spec, rng)
            row.append(tuple(flags[t]) + word)
            plains.append(tuple(plain[at : at + got.taken[t]]))
            at += got.taken[t]
            t += 1
        sections.append(row)
        truth.append(plains)
    turns = tuple(c.decode_state(int(state))["T"] for state in got.wstate[:, 3])
    chains = [[[lattices.chain_of_units(w)] for w in row] for row in sections]
    return Written(chains, truth, left_out, at, list(starts), turns)


def writer(universe: rd.Universe, bound: Bound, family: int, rules: Rules) -> core.Machine:
    """The machine write() writes with (the program in mode `write` over the family's book)."""
    return core.Machine(compiled(rules, bound, family, "write"), universe.world(bound.books[family]))


def given_reader(universe: rd.Universe, bound: Bound, family: int, rules: Rules) -> core.Machine:
    """
    The machine read_given() reads with (mode `given`): the program write() writes with, but the place under qokar of
    a jump chosen by the reading; without an aim under qokar it is the writer's program itself.
    """
    return core.Machine(compiled(rules, bound, family, "given"), universe.world(bound.books[family]))


def eva(units: tuple[str, ...]) -> str:
    """A word of the wheel's units as it is written in EVA: a bench `[X]` is cXh, every other unit itself."""
    return "".join(f"c{unit[1]}h" if unit.startswith("[") else unit for unit in units)


def chains_of_written(written: str) -> list[lattices.Chain]:
    """
    A word written in EVA (eva()) read back as the manuscript's words are (lattices.chains_of_spellings, bench units
    too), with a numbered sign the wheel names with a letter after it one unit again: the row's 169v is the unit
    `@169;v`, the envelope spells `@169;` and `v` apart and the word would not read back. No word of the manuscript
    has a numbered sign.
    """
    chains = []
    for chain in lattices.chains_of_spellings((written,), bench_units=True):
        units, at = [], 0
        while at < len(chain):
            sign = chain[at][0][0][0] if len(chain[at]) == 1 and len(chain[at][0][0]) == 1 else None
            after = numbered_with_letter().get(sign)
            if after is not None and at + 1 < len(chain) and ((after,), False) in chain[at + 1]:
                units.append((((sign + after,), False),))
                at += 2
                continue

            units.append(chain[at])
            at += 1
        chains.append(tuple(units))
    return list(dict.fromkeys(chains))


@functools.cache
def numbered_with_letter() -> dict[str, str]:
    """The numbered signs of the row named with a letter after them (`@169;v`): the sign and the letter."""
    return {unit[: unit.index(";") + 1]: unit[unit.index(";") + 1 :] for unit in st.Wheel().row if unit.startswith("@") and not unit.endswith(";")}


def units_written(word: list[lattices.Chain]) -> tuple[str, ...]:
    """The units of a word of Written.sections."""
    return tuple(x for unit in word[0] for x in unit[0][0])


def search_table(
    score,
    start: tuple[int, ...],
    values: int,
    evals: int,
    rng: random.Random,
    entries: tuple[int, ...] | None = None,
) -> tuple[tuple[int, ...], float, int]:
    """
    The search over a rule's table, iterated local search: coordinate ascent (the entries in random order, every value
    of one entry tried, the best kept; again while a sweep improves), then kicks (KICK entries drawn anew from the best,
    ascent again, kept only when better) until `evals` trial tables are spent. Annealing by one entry was tried first
    and measured: after the ascent its every move is a neighbour the ascent already tried, so it stalls (autokey plants
    at 0.65 to 0.75 of the truth's gain). The best table, its score, the ascents done.
    """
    entries = entries if entries is not None else tuple(range(len(start)))
    spent = 0

    def ascend(table: tuple[int, ...], value: float) -> tuple[tuple[int, ...], float]:
        nonlocal spent
        while spent < evals:
            improved = False
            order = list(entries)
            rng.shuffle(order)
            for e in order:
                for v in range(values):
                    if v == table[e] or spent >= evals:
                        continue
                    trial = table[:e] + (v,) + table[e + 1 :]
                    got = score(trial)
                    spent += 1
                    if got > value:
                        table, value, improved = trial, got, True
            if not improved:
                break
        return table, value

    best, best_score = ascend(tuple(start), score(tuple(start)))
    ascents = 1
    while spent < evals:
        kicked = list(best)
        for e in rng.sample(entries, min(KICK, len(entries))):
            kicked[e] = rng.randrange(values)
        kicked = tuple(kicked)
        table, got = ascend(kicked, score(kicked))
        spent += 1
        ascents += 1
        if got > best_score:
            best, best_score = table, got
    return best, best_score, ascents
