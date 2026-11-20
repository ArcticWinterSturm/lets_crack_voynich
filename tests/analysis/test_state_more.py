"""state_more: the turns of a rule of several terms, the stretches that start anew, the pieces and the groups of the second family."""

from __future__ import annotations

import json

import pytest

from analysis.slovo import state_more as more
from analysis.slovo import state_sweep as sweep
from analysis.slovo import move_reader as one_disc


def word(signs: tuple[str, ...], page: str = "f1r", paragraph: int = 0, symbols: tuple[int, ...] = (0,)) -> sweep.Word:
    units = one_disc.units_of(signs)
    return sweep.Word(symbols, tuple(units), "".join(part for unit in units for part in unit), page, paragraph)


LINES = [
    [word(("o", "k", "e", "d", "y")), word(("q", "o", "k", "e", "e", "d", "y")), word(("o", "k", "e", "d", "y")), word(("ch", "o", "l"))],
    [word(("d", "a", "i", "i", "n")), word(("o", "t", "a", "l"))],
    [word(("o", "r"), paragraph=1), word(("a", "r"), paragraph=1)],
]
PAIRS = [[word(("o", "k", "e", "d", "y"), symbols=(0, 1)), word(("o", "t", "a", "l"), symbols=(0, 1)), word(("o", "r"), symbols=(0, 1))]]


def test_one_term_is_the_rule_of_the_first_sweep():
    for rule in ("one.sum.line.5", "e.last.page.3", "last_place.last.line.7", sweep.NO_RULE):
        assert more.turns_of(LINES, rule).tolist() == sweep.turns_of(LINES, rule).tolist()


def test_two_terms_add_up():
    both = more.turns_of(LINES, "one.sum.line.5+e.last.line.3")
    summed = (sweep.turns_of(LINES, "one.sum.line.5") + sweep.turns_of(LINES, "e.last.line.3")) % more.PLACES

    assert both.tolist() == summed.tolist()
    with pytest.raises(ValueError):
        more.turns_of(LINES, "one.sum.line.5+e.last.3")


def test_a_term_turns_only_its_symbol_of_a_unit():
    assert more.turns_of(PAIRS, "one.sum.line.5@a").tolist() == [[0, 0, 5, 0, 10, 0]]
    assert more.turns_of(PAIRS, "one.sum.line.5@a+one.sum.line.2@b").tolist() == [[0, 0, 5, 2, 10, 4]]


def test_the_count_starts_anew_by_the_paragraph_and_from_a_word_with_q():
    assert more.turns_of(LINES, "one.sum.paragraph.1").tolist() == [[0, 1, 2, 3], [4, 5, 0, 0], [0, 1, 0, 0]]
    assert more.turns_of(LINES, "one.sum.q.1").tolist() == [[0, 0, 1, 2], [3, 4, 0, 0], [5, 6, 0, 0]]
    assert more.turns_of(LINES, "one.sum.bench.1").tolist() == [[0, 1, 2, 0], [1, 2, 0, 0], [3, 4, 0, 0]]


def test_the_family_has_its_four_kinds_and_no_rule():
    everything = more.pieces()
    keys = {piece.key for piece in everything}

    assert len(keys) == len(everything)
    assert {"front,ending 0 none", "core 16 none", "front,ending 16 one.sum.line.5@a+one.sum.line.11@b", "core 0 one.sum.page.3+last_place.last.page.7"} <= keys
    assert {"front 16 e.sum.q.4", "core 0 same.last.paragraph.16", "core 9:vowels none", "front 1:u none"} <= keys
    assert "front,ending 0 one.sum.line.5@b" in keys and "core 0:vowels none" not in keys


def test_the_marks_come_last_and_leave_the_older_pieces_where_they_were():
    everything = more.pieces()
    keys = [piece.key for piece in everything]
    first = next(at for at, piece in enumerate(everything) if piece.scheme in more.MARKED)

    assert all(piece.scheme in more.MARKED + (sweep.PIECE,) for piece in everything[first:])
    assert {"piece 0 none", "piece 16 one.sum.line.3", "piece 0 q.last.page.7"} <= set(keys)
    assert first == 45608
    assert {"start 0 none", "start,end 16 none", "start 16 q.last.page.3", "start,end 0 q.sum.line.5@a+q.sum.line.11@b", "start,end 16 one.sum.page.4@b", "high 0 e.sum.line.2", "high,end 16 q.last.line.1@a"} <= set(keys)


def test_a_leading_q_and_a_final_dy_are_no_part_of_a_symbol():
    plain = one_disc.units_of(("o", "k", "e", "e", "y"))[0]
    marked = one_disc.units_of(("q", "o", "k", "e", "e", "d", "y"))[0]

    assert one_disc.symbols_of(marked, "start") == one_disc.symbols_of(plain, "start") == [("start", "ok")]
    assert one_disc.symbols_of(marked, "start,end") == [("start", "ok"), ("end", "ee")]
    assert one_disc.symbols_of(plain, "start,end") == [("start", "ok"), ("end", "eey")]
    assert one_disc.symbols_of(one_disc.units_of(("ch", "o", "l"))[0], "start,end") == [("start", "ch"), ("end", "ol")]
    assert one_disc.symbols_of(marked, "high,end") == [("high", "k"), ("end", "ee")]
    assert one_disc.symbols_of(plain, "high") == [("high", "k")]


def test_the_pieces_of_a_group_differ_only_in_their_numbers():
    assert more.group_of("front,ending 16 one.sum.line.5@a+one.sum.line.11@b") == "front,ending 16 one.sum.line.*@a+one.sum.line.*@b"
    assert more.group_of("core 0 one.sum.page.3+last_place.last.page.7") == "core 0 one.sum.page.*+last_place.last.page.*"
    assert more.group_of("core 9:vowels none") == "core *:vowels none"
    assert more.group_of("core 0 none") == "core 0 none"


def test_the_summary_finds_the_member_that_stands_out(tmp_path):
    found = {"core 0 none": {"text": -4.0, "planted": -4.9, "back": 0.97, "symbols": 100, "seconds": 3}}
    for times in range(1, more.PLACES):
        found[f"core 0 e.sum.q.{times}"] = {"text": -3.5 if times == 4 else -4.0 - times / 1000, "planted": -4.9, "back": 0.97, "symbols": 100, "seconds": 3}
    record = {"registration": "r", "format": more.FORMAT, "part": 0, "parts": 1, "pieces": found, "finished": True}
    path = tmp_path / "state_more_0000.json"
    path.write_text(json.dumps(record))

    out = more.describe_summary([path]).split("\n")

    assert "core 0 e.sum.q.4" in out[4]
    assert any("core 0 e.sum.q.4" in line and "+0.5000" in line for line in out)
