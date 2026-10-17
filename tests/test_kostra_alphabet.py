import sys
from types import SimpleNamespace
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import kostra_alphabet  # noqa: E402

BASE = kostra_alphabet.BASE


def test_letters_right_counts_only_the_written_letters():
    # item 1 (letter b) writes nothing at the only setting: the word "abc" is written as a and c, parsed as two letters
    table = [("x",) if i != 1 else None for i in range(17)]
    unwound = SimpleNamespace(lines=[[((0,), (2,))]])
    unwinder = SimpleNamespace(device=SimpleNamespace(tables=[table], n_settings=1), sk=SimpleNamespace(turn="vword", step=1), aligned_at=lambda offset, pages: unwound)
    bits = {(a, b): 1.0 for a in [None, *BASE] for b in BASE}
    truth = [[[(0, (0, 1, 2))]]]
    assert kostra_alphabet.letters_right(unwinder, truth, [0], 0, list(BASE), bits) == 1.0


def test_a_null_without_a_value_on_a_hand_does_not_veto():
    real = {"reading": ["x", "fwd"], "train": 3.0, "test": 3.0, "test_A": 3.0}
    assert kostra_alphabet.verdict(real, [{"train": 3.2, "test": 3.2, "test_A": None}, {"train": 3.3, "test": 3.3, "test_A": 3.3}])
    assert not kostra_alphabet.verdict(real, [{"train": 3.2, "test": 3.02, "test_A": None}])
