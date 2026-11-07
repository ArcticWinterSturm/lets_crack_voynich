import pytest
import canon_alphabet

from box import sources
from box import control
from box.sources import alphabet

WORDS = ("qokchedy", "chckhy", "shedy", "ctaiin", "cthol", "chey", "daiin", "okeeody", "@169;ar", "cphedy")


def test_the_canon_profile_reads_as_canon_alphabet_does():
    for word in WORDS:
        assert alphabet.CANON.units(word) == tuple(canon_alphabet.unit_readings(word, sh_letters=alphabet.SH_CANON))
        before = canon_alphabet.unit_readings(word, sh_bench=True, ch_bench=True, sh_letters=alphabet.SH_CANON)
        assert alphabet.BENCH_BEFORE_7NOV.units(word) == tuple(before)
    assert alphabet.CANON.profile()["name"] == "canon"
    assert alphabet.CANON.describe() == "units, bench orders tee/ete/eet, sh a sign of the wheel, ch a sign of the wheel"
    assert alphabet.BENCH_BEFORE_7NOV.describe() == "units, bench orders tee/ete/eet, sh bench s|r|d|y, ch e e"


def test_ch_and_sh_are_signs_of_the_wheel_and_a_bench_gallows_stays_the_bench():
    assert alphabet.CANON.units("chedy") == ((("ch",),), (("e",),), (("d",),), (("y",),))
    assert alphabet.CANON.units("shedy")[0] == (("sh",),)
    assert alphabet.CANON.units("chckhy")[1] == (("k", "e", "e"), ("e", "k", "e"), ("e", "e", "k"))
    assert alphabet.BENCH_BEFORE_7NOV.units("chedy")[0] == (("e", "e"),)
    assert len(alphabet.BENCH_BEFORE_7NOV.units("shedy")[0]) == 12
    assert alphabet.named("sh_bench+ch_bench") == alphabet.BENCH_BEFORE_7NOV


def test_a_switch_of_the_old_bench_without_the_bench_is_refused():
    with pytest.raises(ValueError, match="sh_letters"):
        alphabet.Alphabet(sh_letters=alphabet.SH_BEFORE_26OCT)
    with pytest.raises(ValueError, match="bench_e"):
        alphabet.Alphabet(bench_e=True)
    with pytest.raises(ValueError, match="bench_e"):
        canon_alphabet.unit_readings("chey", bench_e=True)


def test_a_profile_is_named_by_the_switches_that_differ_and_hashed_over_all_of_them():
    mark = alphabet.Alphabet(bench="mark")
    nine = alphabet.Alphabet(sh_bench=True, ch_bench=True, sh_letters=alphabet.SH_BEFORE_26OCT, rs_hook=True)
    assert mark.profile()["name"] == "bench=mark"
    assert nine.profile()["name"] == "sh_bench+ch_bench+rs_hook+sh_letters=s|r|d"
    assert alphabet.BENCH_BEFORE_7NOV.profile()["name"] == "sh_bench+ch_bench"
    shas = {a.profile()["sha"] for a in (alphabet.CANON, alphabet.RS_HOOK, mark, nine, alphabet.BENCH_BEFORE_7NOV)}
    assert len(shas) == 5 and all(len(sha) == 64 for sha in shas)
    assert alphabet.Alphabet().profile() == alphabet.CANON.profile()


def test_the_bench_switch_cuts_benches_only():
    mark = alphabet.Alphabet(bench="mark")
    unit = alphabet.Alphabet(bench="unit")
    assert mark.units("cthol") == ((("^", "t"),), (("o",),), (("l",),))
    assert unit.units("cthol") == ((("cth",),), (("o",),), (("l",),))
    assert mark.units("shedy")[0] == (("sh",),) and unit.units("shedy")[0] == (("sh",),)
    assert mark.units("chey")[0] == (("ch",),) and unit.units("chey")[0] == (("ch",),)
    old_mark = alphabet.Alphabet(bench="mark", sh_bench=True, ch_bench=True)
    assert old_mark.units("shedy")[0] == tuple(("^", x) for x in alphabet.SH_CANON)
    assert old_mark.units("chey")[0] == (("^",),)
    assert mark.units("ctaiin")[0] == (("^", "t"),) and unit.units("ctaiin")[0] == (("ct",),)
    assert alphabet.Alphabet(bench="mark", merge_pf=True).units("cfhey")[0] == (("^", "p"),)
    assert alphabet.Alphabet(bench="mark", ch_bench=True, bench_e=True).units("chey")[0] == (("e", "e"), ("e",))
    for word in WORDS:
        canon = alphabet.CANON.units(word)
        for profile in (mark, unit):
            cut = profile.units(word)
            assert len(cut) == len(canon)
            assert all(a == b for a, b, s in zip(canon, cut, alphabet.bench_slots(word, False, False)) if s is None)


def test_an_unknown_bench_is_refused():
    with pytest.raises(ValueError, match="bench is one of"):
        alphabet.Alphabet(bench="lavice")


def test_the_registration_carries_the_profile():
    mark = alphabet.Alphabet(bench="mark")
    assert sources.fingerprint()["profile"] == alphabet.CANON.profile()
    assert sources.fingerprint(mark)["profile"]["name"] == "bench=mark"
    rule = control.Rule(holds="x > 0", checks=(), power=None, show=("x",), prediction="-", changes="-")
    run = control.Control("profile", rule, lambda data, rng: {"x": 1.0}, seed=1, alphabet=mark)
    assert run.registration["sources"]["profile"] == mark.profile()
    assert control.Control("profile", rule, lambda data, rng: {"x": 1.0}, seed=1).sha != run.sha
