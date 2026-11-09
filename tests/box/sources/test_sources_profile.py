import pytest
import canon_alphabet

from box import sources
from box import control
from box.sources import alphabet

WORDS = ("qokchedy", "chckhy", "shedy", "ctaiin", "cthol", "chey", "daiin", "okeeody", "@169;ar", "cphedy")


def test_the_canon_profile_reads_as_canon_alphabet_does():
    for word in WORDS:
        assert alphabet.CANON.units(word) == tuple(canon_alphabet.unit_readings(word, sh_letters=alphabet.SH_CANON))
        nine = canon_alphabet.unit_readings(word, sh_letters=alphabet.SH_CANON, bench_split=True)
        assert alphabet.BENCH_BEFORE_9NOV.units(word) == tuple(nine)
        before = canon_alphabet.unit_readings(word, sh_bench=True, ch_bench=True, sh_letters=alphabet.SH_CANON, bench_split=True)
        assert alphabet.BENCH_BEFORE_7NOV.units(word) == tuple(before)
    assert alphabet.CANON.profile()["name"] == "canon"
    assert alphabet.CANON.describe() == "units, bench gallows unit, sh a sign of the wheel, ch a sign of the wheel"
    assert alphabet.BENCH_BEFORE_9NOV.describe() == "units, bench gallows split tee/ete/eet, sh a sign of the wheel, ch a sign of the wheel"
    assert alphabet.BENCH_BEFORE_7NOV.describe() == "units, bench gallows split tee/ete/eet, sh bench s|r|d|y, ch e e"


def test_ch_sh_and_a_bench_gallows_are_signs_as_written_and_the_old_benches_only_by_name():
    assert alphabet.CANON.units("chedy") == ((("ch",),), (("e",),), (("d",),), (("y",),))
    assert alphabet.CANON.units("shedy")[0] == (("sh",),)
    assert alphabet.CANON.units("chcthy") == ((("ch",),), (("cth",),), (("y",),))
    assert alphabet.CANON.units("ctaiin")[0] == (("ct",),)
    assert alphabet.BENCH_BEFORE_9NOV.units("chcthy") == ((("ch",),), (("t", "e", "e"), ("e", "t", "e"), ("e", "e", "t")), (("y",),))
    assert alphabet.BENCH_BEFORE_9NOV.units("ctaiin")[0] == (("e", "t"), ("t", "e", "e"), ("e", "t", "e"), ("e", "e", "t"))
    assert alphabet.BENCH_BEFORE_7NOV.units("chedy")[0] == (("e", "e"),)
    assert len(alphabet.BENCH_BEFORE_7NOV.units("shedy")[0]) == 12
    assert alphabet.named("bench=split") == alphabet.BENCH_BEFORE_9NOV
    assert alphabet.named("sh_bench+ch_bench+bench=split") == alphabet.BENCH_BEFORE_7NOV


def test_a_switch_of_the_old_bench_without_the_bench_is_refused():
    with pytest.raises(ValueError, match="sh_letters"):
        alphabet.Alphabet(sh_letters=alphabet.SH_BEFORE_26OCT)
    with pytest.raises(ValueError, match="bench_e"):
        alphabet.Alphabet(bench_e=True)
    with pytest.raises(ValueError, match="bench_e"):
        canon_alphabet.unit_readings("chey", bench_e=True)


def test_a_profile_is_named_by_the_switches_that_differ_and_hashed_over_all_of_them():
    mark = alphabet.Alphabet(bench="mark")
    nine = alphabet.Alphabet(sh_bench=True, ch_bench=True, sh_letters=alphabet.SH_BEFORE_26OCT, rs_hook=True, bench="split")
    assert mark.profile()["name"] == "bench=mark"
    assert nine.profile()["name"] == "sh_bench+ch_bench+rs_hook+sh_letters=s|r|d+bench=split"
    assert alphabet.BENCH_BEFORE_9NOV.profile()["name"] == "bench=split"
    assert alphabet.BENCH_BEFORE_7NOV.profile()["name"] == "sh_bench+ch_bench+bench=split"
    found = (alphabet.CANON, alphabet.RS_HOOK, mark, nine, alphabet.BENCH_BEFORE_9NOV, alphabet.BENCH_BEFORE_7NOV)
    shas = {a.profile()["sha"] for a in found}
    assert len(shas) == 6 and all(len(sha) == 64 for sha in shas)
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
    assert alphabet.CANON == unit
    for word in WORDS:
        canon = alphabet.BENCH_BEFORE_9NOV.units(word)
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
