"""forward_sieve: the counts on books made by hand, the cut on known codes, the cover against reading.Coverage."""

from __future__ import annotations

import numpy as np

from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import forward_sieve as fs


def book_of(letters: dict[int, tuple[int, ...]], choices: int) -> np.ndarray:
    book = np.full((1, fs.LETTERS, choices), -1, dtype=np.int64)
    for letter, pieces in letters.items():
        book[0, letter, : len(pieces)] = pieces
    return book


def test_a_letter_that_shares_its_piece_is_not_apart():
    book = book_of({0: (5,), 1: (5,), 2: (6,)}, choices=1)

    assert fs.written_letters(book)[0].sum() == 3
    assert fs.letters_apart(book)[0].tolist()[:3] == [False, False, True]
    assert fs.letters_apart(book)[0].sum() == 1


def test_homophones_of_one_letter_do_not_collide_with_themselves():
    book = book_of({0: (5, 6), 1: (7, 6), 2: (8, 8), 3: (9,)}, choices=2)

    assert fs.letters_apart(book)[0].tolist()[:4] == [False, False, True, True]


def test_cut_one_way_on_known_codes():
    assert fs.cut_one_way({("a",), ("b", "a"), ("b", "b")})
    assert fs.cut_one_way({("a",), ("a", "b")})
    assert not fs.cut_one_way({("a",), ("a", "b"), ("b",)})
    assert not fs.cut_one_way({("a", "i"), ("a",), ("i", "n"), ("n",), ("i",)})


def test_the_text_holds_no_numbered_sign_and_no_beak():
    assert fs.text_holds(("o", "k"))
    assert fs.text_holds(("x",))
    assert not fs.text_holds(("@170;",))
    assert not fs.text_holds(("o", "v"))


def test_the_cover_is_reading_coverage_and_narrows_with_the_conditions():
    sieve = fs.Sieve.of(("f58r",))
    program = st.Program("q1", ("thread4",), "sign")

    row = sieve.row(program, "test")

    book = sieve.composer.codebook(program, "none")
    book = np.where(sieve.held[book], book, -1)
    cover = sieve.covers["f58r"]
    by_hand = int(cover.per_setting(book).max(0).sum()) / len(cover.word_type)
    assert row["covers"]["any"]["f58r"] == by_hand
    assert row["covers"]["strict"]["all"] <= row["covers"]["loose"]["all"] <= row["covers"]["any"]["all"]
    assert row["covers"]["any"]["f58r"] <= row["ceiling"]["f58r"]
    assert row["strict"] <= row["loose"]
    assert row["cut"] <= row["loose"]
    assert row["most_letters"] <= fs.LETTERS
    assert row["most_apart"] <= row["most_letters"]
    curve = [row["apart_covers"][str(n)] for n in fs.APART_STEPS]
    assert curve == sorted(curve, reverse=True)
    assert curve[0] <= row["covers"]["any"]["all"]
    assert row["covers"]["strict"]["all"] <= curve[-1]
