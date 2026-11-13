"""dial_sweep: the matrices against dial_sieve's walk on one pair of quarters, the capacity, line 5 of f66r."""

from __future__ import annotations

import numpy as np
import pytest

from box.wheel import cut
from box.wheel import knife
from analysis.kolo import dial_sieve as ds
from analysis.kolo import dial_sweep as sweep

PROGRAMS = ["92.3.19.86", "91.4.9.65"]


def marker(ring: int, place: int, text: str = "v") -> knife.Marker:
    (found,) = [one for one in knife.markers(rings=(ring,)) if one.place == place and one.text == text]
    return found


@pytest.fixture(scope="module")
def line_5() -> list[sweep.Word]:
    text = ds.Text.of(["f66r"], benches=True)
    return [text.types[text.type_of[token]] for token in text.lines[text.names.index("f66r.54")]]


def quartered(pieces: sweep.Pieces, quarters: tuple[int, int]) -> tuple[sweep.Pieces, np.ndarray]:
    """The pieces and the free standing of a wheel whose dials stay in one quarter each."""
    block = np.zeros((sweep.PLACES, sweep.PLACES), dtype=bool)
    block[quarters[0] * sweep.SIGNS : (quarters[0] + 1) * sweep.SIGNS, quarters[1] * sweep.SIGNS : (quarters[1] + 1) * sweep.SIGNS] = True
    return {ring: [(piece, where & block) for piece, where in found] for ring, found in pieces.items()}, block


@pytest.mark.parametrize("key", PROGRAMS)
def test_one_pair_of_quarters_is_the_walk_of_dial_sieve(key, line_5):
    program = ds.program_of(key)
    procedure = ds.Procedure(program.setting.dials, program.first, program.part_3, program.part_4)
    pieces, block = quartered(sweep.pieces_of(procedure, ds.SIGN), program.setting.quarters)
    low_3, low_4 = (quarter * sweep.SIGNS for quarter in program.setting.quarters)

    standings, walked = block, ds.EVERYWHERE
    for spellings in line_5:
        got = sweep.ends(spellings, procedure.first, pieces, standings)
        awaited = program.written(spellings, walked)
        assert {(int(a) - low_3, int(b) - low_4) for a, b in zip(*np.nonzero(got))} == set(awaited)
        standings, walked = (got, awaited) if awaited else (block, ds.EVERYWHERE)


def test_any_copy_of_the_sign_writes_at_least_what_one_quarter_writes(line_5):
    program = ds.program_of("92.3.19.86")
    procedure = ds.Procedure(program.setting.dials, program.first, program.part_3, program.part_4)

    assert sweep.writes_in_a_row(procedure, line_5[:3])
    assert not sweep.spelled_by((("x", "x", "x"),), 3, sweep.pieces_of(procedure, ds.SIGN))


def test_the_capacity_counts_a_letter_once_over_the_copies_of_its_sign():
    beak_3, beak_4, beak_1 = marker(3, 20), marker(4, 1), marker(1, 0)
    procedure = ds.Procedure((beak_3, beak_4), 3, ds.Part(knife.Knife(beak_3, 1), cut.BEFORE, cut.SKIP), ds.Part(knife.Knife(beak_1, 4), cut.AFTER, cut.SKIP))

    written, apart, sure = sweep.capacity(procedure)
    one_quarter = ds.capacity(ds.Program(ds.Setting((beak_3, beak_4), (3, 0)), 3, procedure.part_3, procedure.part_4))

    assert 0 < apart <= written <= 1
    assert 0 < sure <= 1
    assert written >= one_quarter[0]


def test_the_shape_is_cut_into_triples_that_cover_it():
    assert len(sweep.triples()) * len(ds.parts_of(4)) * len(ds.QUARTERS) == ds.program_count()


def test_the_chained_triples_are_those_whose_first_piece_hangs_on_both_discs():
    chained = sweep.chained_triples()

    assert len(chained) == 2880
    assert set(chained) <= {(dials, first, own) for dials in range(len(ds.dial_pairs())) for first in ds.DISCS for own in range(len(ds.parts_of(first)))}
    hang = 0
    for dials, first, own in chained[:: len(chained) // 12]:
        for _, where in sweep.matrices(ds.parts_of(first)[own], ds.dial_pairs()[dials], ds.SIGN):
            assert not where.all()
            hang += bool((where != where[:1, :]).any() and (where != where[:, :1]).any())
    assert hang


def test_a_word_has_a_reading_just_when_it_is_written(line_5):
    procedure = sweep.grown_of("5.3.19.86")
    pieces = sweep.pieces_of(procedure, ds.MIDDLE)
    text = ds.Text.of(["f66r"], benches=True)

    some = [spellings for spellings in text.types if spellings and not ds.benched(spellings)][:60]
    for spellings in some:
        found = sweep.readings(spellings, (procedure.first,), pieces)
        assert bool(found) == bool(sweep.ends(spellings, procedure.first, pieces, sweep.ANYWHERE).any())
        assert all(letter.split(":")[0] in ("3", "4") and 0 <= int(letter.split(":")[1]) < sweep.SIGNS for run in found for letter in run)
        assert all(run[0].startswith("3:") for run in found)
    assert any(sweep.readings(spellings, (procedure.first,), pieces) for spellings in some)


def test_the_forbidden_neighbours_are_the_words_scored_alone():
    procedure = sweep.grown_of("12.4.264.27")
    text = ds.Text.of(ds.PAGES.split(","), benches=True)

    found = sweep.forbidden(procedure, text)

    assert len(found) == sweep.scored(procedure, text).alone > 0
    assert sweep.neighbours(text, "y", "q") > 0


def test_a_grown_procedure_copies_what_each_of_its_parts_copies():
    seed = sweep.grown_of("15.4.183.66")
    more = sweep.grown_of("15.4.183+40.66")

    assert sweep.grown_of(more.key) == more
    assert len(more.parts_3) == 2 and more.parts_4 == seed.parts_4
    seed_pieces = {piece for piece, _ in sweep.pieces_of(seed, ds.SIGN)[3]}
    more_pieces = {piece for piece, _ in sweep.pieces_of(more, ds.SIGN)[3]}
    assert seed_pieces <= more_pieces
    assert {piece for piece, _ in sweep.matrices(ds.parts_of(3)[40], more.dials, ds.SIGN)} <= more_pieces
    assert sweep.capacity(more)[0] >= sweep.capacity(seed)[0]
