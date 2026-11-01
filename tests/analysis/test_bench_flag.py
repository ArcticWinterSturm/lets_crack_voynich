import random
from collections import Counter

import numpy as np
import pytest

from analysis.kolo import bench_flag as bf

INPUT = (1, 3, 4)


@pytest.fixture(scope="module")
def four() -> bf.Text:
    return bf.prepare(bf.FOUR_PAGES, bf.four_pages())


def unit(letters: str, kind: str | None = None) -> bf.Unit:
    found = bf.unit_of(tuple(letters))
    return found if kind is None else bf.Unit(found.letters, found.inner, kind)


def test_a_bench_is_one_unit_with_its_gallows_sh_ch_letters_and_a_bare_gallows_marked() -> None:
    found = bf.word_units("qocthy")
    assert [(u.letters, u.kind) for u in found] == [
        (("q",), bf.PLAIN),
        (("o",), bf.PLAIN),
        (("t",), bf.BENCH),
        (("y",), bf.PLAIN),
    ]
    assert [u.letters for u in bf.word_units("shckhy")] == [("sh",), ("k",), ("y",)]
    assert [u.kind for u in bf.word_units("okedy")][1] == bf.BARE
    assert bf.word_units("daiin")[1].inner == frozenset({1, 2, 3})


def test_his_examples_stand_in_their_quarters() -> None:
    profiler = bf.profiler_of(INPUT)

    dkals = profiler.letters(tuple("dkals"), frozenset()).sum(axis=0)
    otal = profiler.letters(tuple("otal"), frozenset()).sum(axis=0)

    assert np.argmax(dkals) == 2
    assert np.argmax(otal) == 3
    assert profiler.cheapest(tuple("dkals"), frozenset()) == ["dkals(r1:27q3)"]


def test_the_gallows_null_keeps_page_place_and_gallows_and_the_random_null_takes_other_units(four) -> None:
    flags = bf.benches(four)

    gallows = bf.dealt_among_gallows(four, flags, random.Random(1))
    units = bf.dealt_among_units(four, flags, random.Random(1))

    def strata(keys) -> Counter:
        return Counter((key[0], four.place[key], four.units[key].letters[0]) for key in keys)

    assert len(gallows) == len(flags) == len(units)
    assert sum((strata(flags) - strata(gallows)).values()) <= 3
    assert all(four.units[key].kind in (bf.BENCH, bf.BARE) for key in gallows)
    assert all(four.units[key].kind == bf.PLAIN for key in units)
    assert Counter(key[0] for key in units) == Counter(key[0] for key in flags)


def synthetic(after: str) -> bf.Text:
    """One paragraph of two lines: dkals words (quarter 3), a bench, then words of `after`."""
    words = [[unit(c) for c in "dkals"] for _ in range(4)]
    words.append([unit("o"), unit("k", bf.BENCH), unit("y")])
    words += [[unit(c) for c in after] for _ in range(4)]
    return bf.prepare("synthetic", [bf.Page("p", [[words[:5], words[5:]]])])


def test_the_profile_changes_at_a_bench_where_the_pieces_change_quarter() -> None:
    profiler = bf.profiler_of(INPUT)
    moved = synthetic("otal")
    kept = synthetic("dkals")

    found = bf.measure(bf.Measured(moved, bf.benches(moved), "paragraph", profiler, ("profile",)), None)
    same = bf.measure(bf.Measured(kept, bf.benches(kept), "paragraph", profiler, ("profile",)), None)
    short = bf.measure(bf.Measured(moved, bf.benches(moved), "line", profiler, ("profile",)), None)

    assert found["points"] == 1 and found["D"] > 0.6 and found["Fq"] > 0.3
    assert same["D"] < 0.1
    assert short["points"] == 0


def test_the_quarter_scribe_takes_pieces_on_the_rays_of_its_quarter_and_jumps_at_the_bench(monkeypatch) -> None:
    monkeypatch.setattr(bf, "FOREIGN", 0.0)
    monkeypatch.setattr(bf, "RING_2_SHARE", 0.0)
    monkeypatch.setattr(bf, "SLIPS", 0.0)
    wheel = bf.plant_wheel()
    letters = iter("abcdefghijklmnopqrstuvwxyz" * 200)

    scribe = bf.Scribe(
        "quarter", wheel, {letter: 0 for letter in "abcdefghijklmnopqrstuvwxyz"}, letters, random.Random(3)
    )
    scribe.state = 0
    allowed = {id(u) for item in wheel.on_ray[0] for u in item.units}
    pieces = scribe.pieces(40, 0)
    word = scribe.word([unit("o"), unit("o"), unit("k", bf.BENCH), unit("o")])

    assert all(id(u) in allowed for u in pieces)
    assert {item.ring for item in wheel.on_ray[0]} == set(INPUT)
    assert scribe.state == bf.ROW_PLACES
    assert word[2].kind == bf.BENCH and len(word) == 4
    for mechanism in ("ring 2", "cleartext", "canon"):
        other = bf.Scribe(mechanism, wheel, {"a": 0}, iter("a" * 500), random.Random(4))
        other.word([unit("o"), unit("k", bf.BENCH), unit("o")])
        assert other.state == 0


def test_periodic_benches_are_more_regular_than_the_manuscripts(four) -> None:
    flags = bf.benches(four)
    periodic = bf.placed_flags(four, "periodic", random.Random(2))

    assert bf.spacing(four, periodic)["regularity"] > bf.spacing(four, flags)["regularity"]
    assert len(periodic) == len(flags)


def test_break_is_minus_the_skip_pair_pmi_of_the_units_around_a_flag() -> None:
    words = [[unit("o"), unit("k"), unit("e")] for _ in range(8)] + [
        [unit("a"), unit("k"), unit("o")] for _ in range(8)
    ]
    words += [[unit("o"), unit("t", bf.BENCH), unit("o")], [unit("y"), unit("t", bf.BENCH)]]
    text = bf.prepare("synthetic", [bf.Page("p", [[words]])])

    found = bf.coupling(text, bf.benches(text))

    assert found["pairs"] == 1
    assert found["break"] == pytest.approx(-np.log(1 * 17 / (9 * 9)))
    assert bf.skip_pmi(text, ("o",), ("e",)) == pytest.approx(np.log(8 * 17 / (9 * 8)))


def test_a_plant_has_benches_and_bare_gallows_exactly_where_the_manuscript_has_them(four) -> None:
    for mechanism in bf.MECHANISMS:
        plant = bf.prepare("plant", bf.plant_text(four, mechanism, bf.plant_wheel(), random.Random(7)))

        def marks(text: bf.Text) -> Counter:
            return Counter(unit.kind for unit in text.units.values() if unit.kind != bf.PLAIN)

        assert marks(plant) == marks(four)
        assert Counter(plant.units[key].letters for key in bf.benches(plant)) == Counter(
            four.units[key].letters for key in bf.benches(four)
        )
