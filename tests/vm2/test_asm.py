"""
vm2.asm: the text form round trip, and what the compiler refuses (backward jumps, writes to holes and inputs, a letter
block that does not read the wheel exactly once, puts outside the word block, a letter in an event block, a state
over the budget), the choices of a block and the sizes it prints.
"""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

from vm2 import asm

TOY = """
program toy
reg P state 4
reg H hole 3
reg t aux
input len 1
table NEXT 1 2 3 0
letter:
  ADD t, P, letter, #1, 4
  BR t == #3, out
  READ H, P, t
  TAB P, NEXT, P
  BR ZERO == #0, end
out:
  FAIL
end:
word:
  CHOOSE t, 3
  PUT t
  ADD P, P, len, #1, 4
"""


def test_text_round_trip():
    program = asm.parse(TOY)
    again = asm.parse(program.text())
    assert again.text() == program.text()
    compiled = asm.compile_program(again)
    assert compiled.S == 4
    assert compiled.holes == ["H"]
    assert compiled.nch("word") == 3
    assert compiled.puts


def test_letter_table_key_is_the_holes_it_reads():
    compiled = asm.compile_program(asm.parse(TOY))
    assert compiled.key("letter", [2]) == (2,)
    assert compiled.key("word", [2]) == ()


@pytest.mark.parametrize(
    "change, message",
    [
        (
            ("  ADD t, P, letter, #1, 4\n  BR t == #3, out", "top:\n  ADD t, P, letter, #1, 4\n  BR t == #3, top"),
            "jumps back",
        ),
        (("  TAB P, NEXT, P", "  TAB H, NEXT, P"), "cannot write"),
        (("  ADD P, P, len, #1, 4", "  MOV len, #1"), "cannot write"),
        (("  READ H, P, t\n", ""), "reads the wheel 0 times"),
        (("  TAB P, NEXT, P", "  READ H, P, t"), "reads the wheel 2 times"),
        (("  ADD t, P, letter, #1, 4", "  PUT P"), "PUT only in the word block"),
        (("word:", "word0:"), "event block has no letter|PUT only"),
        (("  TAB P, NEXT, P", "  TAB P, NOPE, P"), "unknown table"),
    ],
)
def test_refused(change, message):
    with pytest.raises(asm.AsmError, match=message):
        asm.compile_program(asm.parse(TOY.replace(*change)))


def test_event_block_cannot_read_the_letter():
    with pytest.raises(asm.AsmError, match="event block has no letter"):
        asm.compile_program(asm.parse(TOY + "line:\n  MOV t, letter\n"))


def test_more_than_three_puts_refused():
    with pytest.raises(asm.AsmError, match="more than 3"):
        asm.compile_program(asm.parse(TOY.replace("  PUT t\n", "  PUT t\n  PUT t\n  PUT t\n  PUT t\n")))


def test_budget_refuses_and_says_the_size():
    big = TOY.replace("reg P state 4", "reg P state 68\nreg R state 40")
    with pytest.raises(asm.AsmError, match=r"2720 states over the budget of 1285 \(letter table 554,880 B"):
        asm.compile_program(asm.parse(big))
    compiled = asm.compile_program(asm.parse(big), budget=4000)
    assert compiled.sizes()["letter table bytes"] == 2720 * 17 * 12
    assert "letter 554,880 B" in compiled.describe()
