import random
from collections import namedtuple

import pytest

from analysis.sev import seam_without_state as s

Slot = namedtuple("Slot", "at length page paragraph")


@pytest.fixture(scope="module")
def machines():
    return s.Machines()


def one_line(n):
    return [Slot(0, n, "p", "p:0")]


def test_fold_keeps_17_letters_and_h():
    assert s.fold("quijxvphz") == "cuiisufhs"
    assert set(s.fold("abcdefghijklmnopqrstuvwxyz")) == set(s.LETTERS)


def test_places_of_a_sign_write_the_unit_of_its_row_place(machines):
    for p in range(s.PLACES):
        assert len(machines.places[p]) >= 4
        assert {s.sign(u) for u in machines.places[p]} == {s.sign(machines.row[p])}
        assert len(machines.items[p]) == 12


def test_homophones_on_the_wheel_change_nothing_but_f_and_p(machines):
    words = [tuple(range(s.PLACES))] * 20
    a = machines.encipher(words, one_line(20), "a", random.Random(1))
    b = machines.encipher(words, one_line(20), "b", random.Random(1))
    assert [s.sign(w) for w in a[0]] == [s.sign(w) for w in b[0]]


def test_the_reset_row_forgets_the_last_word_and_the_carried_row_does_not(machines):
    words = [(3, 4), (5,), (2, 9), (5,)]
    reset = machines.encipher(words, one_line(4), "d0", random.Random(1))[0]
    carried = machines.encipher(words, one_line(4), "d", random.Random(1))[0]
    assert reset[1] == reset[3] == machines.row[6]
    assert carried[0] == machines.row[4] + machines.row[9]
    assert carried[1] == machines.row[(9 + 5 + 1) % s.PLACES]
    assert carried[1] != carried[3]


def test_the_measure_sees_the_carried_state_and_not_a_stateless_exchange(machines):
    rng = random.Random(7)
    words = [(rng.choice((0, 1)),) + tuple(rng.randrange(s.PLACES) for _ in range(rng.randint(0, 5))) for _ in range(6000)]
    layout = [Slot(k, 10, f"p{k // 300}", "x") for k in range(0, 6000, 10)]
    pages = [slot.page for slot in layout]
    stateless = s.measure(s.Sample(machines.encipher(words, layout, "a", rng), pages), rng)
    carried = s.measure(s.Sample(machines.encipher(words, layout, "d", rng), pages), rng)
    assert abs(stateless["edge"]) < 0.02
    assert carried["edge"] > 0.15
