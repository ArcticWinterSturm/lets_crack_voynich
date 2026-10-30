"""
The tests of tests/test_word_link.py that ran archived modules, moved out in phase 1b of the refactor (frozen, not collected).
"""

import lamac_hruba as hruba
from types import SimpleNamespace


def test_read_lines_follow_the_scorers_pieces_and_skip_words_without_a_turn():
    cut = [[["a", "b"], ["c"]], [["d"], ["e", "f"]]]
    turns = [[0, None], [1, 1]]
    sc = SimpleNamespace(out=["x", "", "y", "z", "w"])
    assert hruba.read_lines(cut, turns, sc) == [["x", None], ["y", "zw"]]
