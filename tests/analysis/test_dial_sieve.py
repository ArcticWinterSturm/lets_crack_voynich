"""dial_sieve: the walk of a word through the standings on cells made by hand, and line 5 of f66r on the wheel."""

from __future__ import annotations

from box.wheel import cut
from box.wheel import knife
from analysis.kolo import dial_sieve as ds

QOK = ("q", "o", "k")
EODY = ("e", "o", "d", "y")
EEODY = ("e", "e", "o", "d", "y")


def cells_of(pieces: dict[tuple[int, int], tuple[str, ...]]) -> ds.Cells:
    return tuple(tuple(frozenset([pieces[(sign_3, sign_4)]] if (sign_3, sign_4) in pieces else []) for sign_4 in range(ds.SIGNS)) for sign_3 in range(ds.SIGNS))


def marker(ring: int, place: int, text: str = "v") -> knife.Marker:
    (found,) = [one for one in knife.markers(rings=(ring,)) if one.place == place and one.text == text]
    return found


def test_a_word_is_walked_through_the_discs_in_turn():
    ring_3 = cells_of({(2, sign_4): QOK for sign_4 in range(ds.SIGNS)})
    ring_4 = cells_of({(2, 5): EODY, (2, 6): EEODY, (3, 5): EODY})

    found = ds.walked(QOK + EODY, 3, {3: ring_3, 4: ring_4}, ds.EVERYWHERE)

    assert set(found) == {(2, 5)}
    begun, steps = found[(2, 5)]
    assert steps == [(3, 2, QOK), (4, 5, EODY)]
    assert begun in ds.EVERYWHERE
    assert not ds.walked(QOK + EODY, 4, {3: ring_3, 4: ring_4}, ds.EVERYWHERE)


def test_the_piece_of_a_disc_depends_on_where_the_other_one_was_left():
    ring_3 = cells_of({(2, 5): QOK})
    ring_4 = cells_of({(2, 5): EODY, (2, 6): EEODY})
    cells = {3: ring_3, 4: ring_4}

    assert set(ds.walked(QOK + EODY, 3, cells, frozenset([(0, 5)]))) == {(2, 5)}
    assert not ds.walked(QOK + EODY, 3, cells, frozenset([(0, 6)]))


def test_the_beak_of_ring_3_writes_qok_on_d_of_quarter_4():
    setting = ds.Setting((marker(3, 20), marker(4, 1)), (3, 0))
    part = ds.Part(knife.Knife(marker(3, 20), 1), cut.BEFORE, cut.SKIP)

    cells = part.cells(setting)

    assert setting.place(3, 2) == 53
    assert setting.sign(3, 2) == "d q4"
    assert all(QOK in cells[2][sign_4] for sign_4 in range(ds.SIGNS))


def test_a_dial_anywhere_on_its_sign_cuts_what_its_middle_cuts_and_more(monkeypatch):
    setting = ds.Setting((marker(3, 20), marker(4, 17, "@1171;")), (3, 1))
    part = ds.Part(knife.Knife(marker(1, 0), 4), cut.AFTER, cut.SKIP)

    monkeypatch.setattr(ds, "DIAL_LIES_ON", ds.MIDDLE)
    exact = part.cells(setting)
    monkeypatch.setattr(ds, "DIAL_LIES_ON", ds.SIGN)
    wide = part.cells(setting)

    assert all(len(cell) <= 1 for row in exact for cell in row)
    assert all(exact[sign_3][sign_4] <= wide[sign_3][sign_4] for sign_3 in range(ds.SIGNS) for sign_4 in range(ds.SIGNS))
    assert EODY in wide[0][16]


def test_parts_have_the_disc_of_the_letter_on_one_side():
    for ring in ds.DISCS:
        for part in ds.parts_of(ring):
            assert ring in (part.blade.marker.ring, part.blade.ring)
            assert part.blade.marker.ring != part.blade.ring


def test_a_procedure_key_names_the_same_procedure_again():
    program = ds.Program(ds.settings()[37], 4, ds.parts_of(3)[5], ds.parts_of(4)[9])

    procedure = ds.procedure_of(ds.procedure_key(program))

    assert procedure == ds.Procedure(program.setting.dials, 4, program.part_3, program.part_4)


def test_a_line_counts_its_words_in_a_row_and_frees_the_standing_at_a_bench(monkeypatch):
    ring_3 = cells_of({**{(2, sign_4): QOK for sign_4 in range(ds.SIGNS)}, (4, 9): ("d",)})
    ring_4 = cells_of({(2, 5): EODY, (2, 6): EEODY, (4, 9): ("y",)})
    monkeypatch.setattr(ds, "cells_of", lambda part, setting: {"three": ring_3, "four": ring_4}[part])
    ds.written_anew.cache_clear()
    program = ds.Program(None, 3, "three", "four")
    written, other, bench = (QOK + EODY,), (QOK + EEODY,), (("o", "ckh", "y"),)
    only_anew = (("d", "y"),)

    assert ds.line_cover(program, [written, other, written]) == (3, 0, 3)
    assert ds.line_cover(program, [written, (("x",),), other]) == (2, 0, 1)
    assert ds.line_cover(program, [written, only_anew, written]) == (2, 1, 2)
    assert ds.line_cover(program, [written, bench, other, written]) == (3, 0, 2)
    assert ds.row_length(program, [written, other, (("x",),), written]) == 2
    assert ds.row_length(program, [written, only_anew]) == 1


def test_capacity_counts_the_letters_written_and_those_told_apart(monkeypatch):
    ring_3 = cells_of({(sign_3, sign_4): piece for sign_4 in range(ds.SIGNS) for sign_3, piece in ((0, QOK), (1, QOK), (2, EODY))})
    ring_4 = cells_of({})
    monkeypatch.setattr(ds, "exact_cells", lambda part, setting: {"three": ring_3, "four": ring_4}[part])

    written, apart = ds.capacity(ds.Program(None, 3, "three", "four"))

    assert written == round(3 / 34, 4)
    assert apart == round(1 / 34, 4)
