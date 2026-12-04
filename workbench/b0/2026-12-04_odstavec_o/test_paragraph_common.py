"""The sign of paragraph_common on the words of the question, the kinds of a paragraph, the dealt values."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import paragraph_common as common
from box import sources


def units_of(written: str) -> tuple[str, ...]:
    """The first (canonical) reading of a written word, as Word.readings gives it."""
    return tuple(letter for unit in sources.CANON.units(written) for letter in unit[0])


@pytest.mark.parametrize(
    "written, with_o, rest",
    [
        ("qokeeody", True, "dy"),
        ("qokedy", False, "dy"),
        ("eodam", True, "dam"),
        ("cheeodam", True, "dam"),
        ("tcheodal", True, "dal"),
        ("oteeod", True, "d"),
        ("kedaiin", False, "daiin"),
        ("shedaiin", False, "daiin"),
        ("qokedam", False, "dam"),
        ("chedy", False, "dy"),
        ("cphedam", False, "dam"),
        ("ckhhhdy", False, "dy"),
        ("cheodaiin", True, "daiin"),
        ("qokedar", False, "other"),
    ],
)
def test_sign_of_the_words_of_the_question(written: str, with_o: bool, rest: str) -> None:
    mark = common.sign_of(units_of(written))

    assert mark is not None
    assert (mark.with_o, mark.rest, mark.disagree) == (with_o, rest, False)


@pytest.mark.parametrize(
    "written", ["chdy", "shdy", "cheol", "cheooky", "okeeo", "octhody", "dy", "daiin", "qokeey", "okchody"]
)
def test_words_without_the_sign(written: str) -> None:
    assert common.sign_of(units_of(written)) is None


def test_two_o_between_are_not_the_sign() -> None:
    assert common.sign_of(("ch", "e", "o", "o", "d", "y")) is None


def test_a_word_with_two_places_takes_the_last_and_says_when_they_disagree() -> None:
    assert common.sign_of(("k", "e", "d", "e", "o", "d", "y")) == common.Mark(True, "dy", True)
    assert common.sign_of(("k", "e", "o", "d", "e", "d", "y")) == common.Mark(False, "dy", True)
    assert common.sign_of(("k", "e", "d", "e", "e", "d")) == common.Mark(False, "d", False)


def test_kinds_of_a_paragraph() -> None:
    assert common.kind_of(15, 0) == common.KIND_O
    assert common.kind_of(7, 1) == common.KIND_O
    assert common.kind_of(2, 15) == common.KIND_MIXED
    assert common.kind_of(1, 9) == common.KIND_PLAIN
    assert common.kind_of(7, 0) == common.KIND_FEW


def test_the_first_paragraph_of_f57r_is_fifteen_of_fifteen_and_the_second_two_of_seventeen() -> None:
    first, second = common.paragraphs_of(sources.page("f57r"))

    assert (first.with_o, first.without) == (15, 0)
    assert (second.with_o, second.without) == (2, 15)
    assert [word.written for word, mark in second.words if mark and mark.with_o] == ["tcheodal", "oteeod"]


def test_dealt_values_keep_the_number_of_o_and_find_no_paragraph_where_there_is_no_o() -> None:
    paragraphs = common.paragraphs_of(sources.page("f57r"))
    draws = common.dealt_o_paragraphs(paragraphs, "page", draws=20, seed=1)

    assert len(draws) == 20
    assert all(0 <= found <= 1 for found in draws)


@pytest.mark.parametrize(
    "written, found",
    [
        ("cheo", (1, 0)),
        ("cheotey", (1, 1)),
        ("okeey", (0, 1)),
        ("qokeeody", (0, 0)),
        ("chedy", (0, 0)),
        ("shekey", (0, 2)),
        ("okeeo", (1, 0)),
    ],
)
def test_runs_of_e_outside_the_sign(written: str, found: tuple[int, int]) -> None:
    assert common.after_e_runs(units_of(written)) == found
