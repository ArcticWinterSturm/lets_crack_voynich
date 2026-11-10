"""
vm2.outer: a program whose step takes no letter, read over the manuscript. What the VM says such a program writes is
what box.wheel.cut cuts off the wheel at the same standing of the thread and the same turn of the inner disc; a
branch of the program may ask the wheel; a word the program does not write is marked and the reading starts again
behind it. The words are line 5 of f66r (f66r.54, I290): the thread through d of quarter 4.
"""

import sys
from pathlib import Path

import pytest
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

from vm2 import asm
from vm2 import core
from vm2 import outer
from vm2 import views
from vm2 import lattices
from vm2 import segments
from box.wheel import cut
from box.wheel import geometry_vm

PLACE = 53
LINE = "f66r.54"
EXAMPLE = Path(__file__).resolve().parents[2] / "scripts" / "vm2" / "examples" / "two_pieces.vm2"
ONE_VIEW = """
program one_view
reg K state 3
reg P hole 68
reg T hole 896
reg A hole 64
reg B hole 64
reg q aux
letter:
  ADD q, ZERO, P, #2, 0
  BR K == #1, second
  BR K >= #2, dead
  READ A, ZERO, q
  MOV K, #1
  BR ZERO == #0, done
second:
  MOV K, #2
  READ B, T, q
  BR ZERO == #0, done
dead:
  FAIL
done:
word:
  BR K != #2, bad
  MOV K, #0
  BR ZERO == #0, end
bad:
  FAIL
end:
"""
ASKS_THE_WHEEL = """
program asks_the_wheel
reg K state 3
reg P hole 68
reg T hole 896
reg A hole 64
reg WITH hole 64
reg WITHOUT hole 64
reg q aux
reg at aux
reg sign aux
letter:
  ADD q, ZERO, P, #2, 0
  BR K == #1, second
  BR K >= #2, dead
  READ A, ZERO, q
  MOV K, #1
  BR ZERO == #0, done
second:
  MOV K, #2
  ADD at, q, T, #136, 0
  TAB sign, THROUGH4, at
  BR sign >= #2, leave_out
  READ WITH, T, q
  BR ZERO == #0, done
leave_out:
  READ WITHOUT, T, q
  BR ZERO == #0, done
dead:
  FAIL
done:
word:
  BR K != #2, bad
  MOV K, #0
  BR ZERO == #0, end
bad:
  FAIL
end:
"""


@pytest.fixture(scope="module")
def wheel():
    tables = geometry_vm.build_tables("12|34")
    world, tabs = views.geometry_world(tables, pieces=outer.EVERY_PIECE)
    return tables, world, tabs


@pytest.fixture(scope="module")
def line():
    lay = segments.layout(["f66r"], segments.Spec("line"))
    keep = [k for k in range(len(lay.words)) if lay.lines[lay.line[k]] == LINE]
    return [lay.words[k] for k in keep]


def text_of(count: int, holes: list[int]) -> core.Text:
    begins = np.zeros(count, dtype=bool)
    begins[0] = True
    return core.Text(np.zeros(count, dtype=np.int32), begins, np.array([holes], dtype=np.int32))


def cut_texts(ring: int, angle: float, kind: str, under: str) -> set[str]:
    """The pieces of one kind box.wheel.cut cuts off a ring at a drawn angle, a piece that is the whole item among them."""
    (crossing,) = cut.cross(ring, angle % 360, cut.SIGN)
    if crossing.item is None:
        return set()
    signs = [one.text for one in crossing.atoms]
    return {"".join(signs[: way.before]) if kind == "before" else "".join(signs[way.after :]) for way in cut.split(crossing, cut.Rule(cut.SIGN, under))} - {""}


def test_the_line_is_the_one_of_the_demonstration(line):
    assert [word.written for word in line] == ["qokeeody", "qokeody", "qokeody", "qokar", "sheky", "qokeeody", "okedy", "kodary"]


def test_a_step_without_a_letter_may_not_read_the_letter(wheel):
    _, world, _ = wheel
    with pytest.raises(asm.AsmError, match="letter"):
        outer.machine(ONE_VIEW.replace("ADD q, ZERO, P, #2, 0", "ADD q, letter, P, #2, 0"), world)


@pytest.mark.parametrize("first, under_first", (("r1.before.with", cut.BEFORE), ("r1.before.without", cut.AFTER)))
@pytest.mark.parametrize("second, under_second", (("r4.after.with", cut.AFTER), ("r4.after.without", cut.BEFORE)))
def test_the_vm_writes_a_word_exactly_where_cut_cuts_its_two_pieces(wheel, line, first, under_first, second, under_second):
    """
    Every turn of the inner disc of 12|34, the thread through d of quarter 4: the program "a piece of ring 1 before
    the thread, then a piece of ring 4 after it" writes qokeeody, qokeody or qokar under exactly the turns where
    box.wheel.cut cuts those two pieces (the sign under the thread with the piece or not, as the view says).
    """
    tables, world, tabs = wheel
    ids = world.ids()
    m = outer.machine(ONE_VIEW, world, tabs)
    row = geometry_vm.wheel_items()[geometry_vm.POINTER_RING]
    thread = geometry_vm.point_of(row[PLACE], 0.5)
    turns = tables.arrays["ring4_turn"]
    outside = cut_texts(1, thread, "before", under_first)

    for written in ("qokeeody", "qokeody", "qokar"):
        word = next(one for one in line if one.written == written)
        built = outer.lattice([lattices.chains_of(word)], world)
        by_vm, by_cut = set(), set()
        for turn in range(len(turns)):
            holes = [PLACE, turn, ids[first], ids[second]]
            if (core.sections(m, built.lattice, text_of(1, holes), "best").way != outer.NO_PATH).all():
                by_vm.add(turn)
            inside = cut_texts(4, thread - float(turns[turn]), "after", under_second)
            if any(a + b == written for a in outside for b in inside):
                by_cut.add(turn)
        assert by_vm == by_cut, written
        if written != "qokar" and first == "r1.before.without":
            assert by_vm, f"{written} is written at some turn"


def test_line_5_at_one_standing_of_the_wheel_the_sign_under_the_thread_taken_or_left_out(wheel, line):
    """
    The example program at the turns where the thread lies on the first e of ee in oteeody (ring 4): qok + eeody
    with that e taken, qok + eody with it left out, so the three first words are written without moving anything;
    qokar and sheky are not two such pieces, the reading breaks on each and starts again, and writes the second
    qokeeody.
    """
    tables, world, tabs = wheel
    ids = world.ids()
    m = outer.machine(EXAMPLE.read_text(), world, tabs)
    items = tables.meta["rings"]["4"]["items"]
    turns = [turn for turn in range(len(tables.arrays["ring4_turn"])) if (found := tables.lookup(4, (turn,), PLACE, 0))["item"] >= 0 and items[found["item"]]["text"] == "oteeody" and (found["first"], found["last"]) == (2, 3)]
    built = outer.lattice([lattices.chains_of(word) for word in line], world)
    row = [item.text for item in geometry_vm.wheel_items()[geometry_vm.POINTER_RING]]

    assert turns and row[PLACE] == "d"
    for turn in turns:
        holes = [PLACE, turn, ids["r1.before.without"], ids["r4.after.with"], ids["r4.after.without"]]
        reads = outer.read(m, built, text_of(len(line), holes))

        assert [one.word for one in reads] == list(range(len(line)))
        assert [one.written for one in reads] == [True, True, True, False, False, True, False, False]
        assert [[piece.text for piece in one.pieces] for one in reads if one.written] == [["qok", "eeody"], ["qok", "eody"], ["qok", "eody"], ["qok", "eeody"]]
        assert [piece.view for piece in reads[0].pieces] == ["r1.before.without", "r4.after.with"]
        assert [piece.view for piece in reads[1].pieces] == ["r1.before.without", "r4.after.without"]
        assert all(piece.place == PLACE and piece.side == 0 for one in reads for piece in one.pieces)
        assert reads[0].pieces[1].rho == turn and reads[0].pieces[0].rho == 0
        assert reads[5].before == {"K": 0}, "the reading starts again behind a word it could not write"
        shown = outer.describe(reads, [word.written for word in line], [LINE], row)
        assert "qokeeody = qok(r1.before.without r2:53 d) + eeody(r4.after.with r2:53 d" in shown and "~qokar" in shown
        assert [one.start for one in reads] == [0, 0, 0, 0, 1, 2, 2, 3]
        assert outer.longest_run(reads) == 3
        assert "~qokar   //   ~sheky   //   qokeeody = " in shown
        assert shown.endswith("written 4 of 8 words; longest run without a break 3; 1 written only after a new start")

        held = outer.read(m, built, text_of(len(line), holes), restart=False)
        assert [one.written for one in held] == [True, True, True, False, False, False, False, False]
        assert [one.start for one in held] == [0, 0, 0, 0, None, None, None, None]
        assert outer.longest_run(held) == 3
        assert outer.describe(held, [word.written for word in line], [LINE], row).splitlines()[0].endswith("~qokar   -sheky   -qokeeody   -okedy   -kodary")


def test_a_branch_of_the_program_may_ask_the_wheel(wheel, line):
    """
    A made-up rule to try a branch on the wheel, not a claim: the sign under the thread on ring 4 is left out when it
    is the third sign of its item or a later one (TAB on THROUGH4), else it goes with the piece. The VM follows the
    branch the tables say at every turn.
    """
    tables, world, tabs = wheel
    ids = world.ids()
    m = outer.machine(ASKS_THE_WHEEL, world, tabs)
    assert "THROUGH4" in m.compiled.program.tables

    word = next(one for one in line if one.written == "qokeody")
    built = outer.lattice([lattices.chains_of(word)], world)
    wrote = {}
    for turn in range(len(tables.arrays["ring4_turn"])):
        holes = [PLACE, turn, ids["r1.before.without"], ids["r4.after.with"], ids["r4.after.without"]]
        (read,) = outer.read(m, built, text_of(1, holes))
        if read.written:
            wrote[turn] = read.pieces[1].view

    assert wrote
    for turn, view in wrote.items():
        through = tables.lookup(4, (turn,), PLACE, 0)["through"]
        assert view == ("r4.after.without" if through >= 2 else "r4.after.with")
    assert "r4.after.without" in wrote.values(), "eody of oteeody with the first e of ee under the thread left out"


def test_the_holes_of_the_command_line_are_numbers_or_views(wheel):
    _, world, tabs = wheel
    m = outer.machine(EXAMPLE.read_text(), world, tabs)
    ids = world.ids()

    assert outer.holes_of(m, world, "P=53,T=228,A=r1.before.without,B=r4.after.with,C=r4.after.without") == [53, 228, ids["r1.before.without"], ids["r4.after.with"], ids["r4.after.without"]]
    assert outer.view_holes(m) == {"A", "B", "C"}
    for wrong in ("P=53", "P=53,T=0,A=r9.whole,B=0,C=0", "P=53,T=0,A=0,B=0,C=0,X=1"):
        with pytest.raises(ValueError):
            outer.holes_of(m, world, wrong)
