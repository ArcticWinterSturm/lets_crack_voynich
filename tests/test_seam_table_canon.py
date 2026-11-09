import pytest

from box import sources
from box.language import seam_table
from box.sources.alphabet import SH_BEFORE_26OCT

NINE = sources.Alphabet(sh_bench=True, ch_bench=True, sh_letters=SH_BEFORE_26OCT, bench="split")


def test_a_family_is_one_ending_and_one_last_unit():
    features = seam_table.Reader(sources.CANON).features("daiin")
    assert features["last"] == {"aiin": 1.0}
    assert features["ending"] == {"aiin": 1.0}
    assert features["shape"] == {("d", "aiin"): 1.0}


def test_ch_and_sh_are_signs_of_the_wheel():
    reader = seam_table.Reader(sources.CANON)
    assert reader.features("chedy")["first"] == {"ch": 1.0}
    assert reader.features("shey")["first"] == {"sh": 1.0}


def test_bench_is_e_e_and_sh_shares_one_count_before_7_nov():
    reader = seam_table.Reader(sources.BENCH_BEFORE_7NOV)
    assert reader.features("chedy")["first"] == {"e": 1.0}
    first = reader.features("shey")["first"]
    assert sum(first.values()) == pytest.approx(1.0)
    assert first["s"] == pytest.approx(1 / 12)
    assert first["e"] == pytest.approx(8 / 12)


def test_sh_before_26_oct_has_nine_readings():
    first = seam_table.Reader(NINE).features("shey")["first"]
    assert first["s"] == pytest.approx(1 / 9)
    assert first["e"] == pytest.approx(6 / 9)


def test_the_spellings_of_a_word_share_its_one_count():
    last = seam_table.Reader(sources.CANON).features("okeor", "okeos")["last"]
    assert last == pytest.approx({"r": 0.5, "s": 0.5})


def test_rs_hook_splits_bare_r_but_not_the_a_family():
    hooked = seam_table.Reader(sources.RS_HOOK)
    assert hooked.features("okeor")["last"] == pytest.approx({"r": 0.5, "s": 0.5})
    assert hooked.features("qokar")["last"] == {"ar": 1.0}


def test_k_and_t_stay_apart_and_a_bench_gallows_is_one_sign():
    first = seam_table.Reader(sources.BENCH_BEFORE_9NOV).features("cthy")["first"]
    assert "t" in first and "k" not in first
    assert set(seam_table.Reader(sources.CANON).features("cthy")["first"]) == {"cth"}


def test_groups_are_runs_of_marks_read_round_the_ring():
    items = ["v", "saly", "vs", "ar", "okees", "o", "d", "sos"]
    found = seam_table.groups("prstenec1", items)
    assert (["vs", "ar"], "saly", "okees") in found
    assert (["o", "d"], "okees", "sos") in found
    assert (["v"], "sos", "saly") in found
