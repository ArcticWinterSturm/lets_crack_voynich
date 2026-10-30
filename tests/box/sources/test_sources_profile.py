import pytest
import canon_alphabet

from box import sources
from box import control
from box.sources import alphabet

WORDS = ("qokchedy", "chckhy", "shedy", "ctaiin", "cthol", "chey", "daiin", "okeeody", "@169;ar", "cphedy")


def test_the_canon_profile_reads_as_canon_alphabet_does():
    for word in WORDS:
        assert alphabet.CANON.units(word) == tuple(canon_alphabet.unit_readings(word, sh_letters=alphabet.SH_CANON))
    assert alphabet.CANON.profile()["name"] == "canon"
    assert alphabet.CANON.describe() == "units, bench orders tee/ete/eet, sh bench s|r|d|y"


def test_a_profile_is_named_by_the_switches_that_differ_and_hashed_over_all_of_them():
    mark = alphabet.Alphabet(bench="mark")
    nine = alphabet.Alphabet(sh_letters=alphabet.SH_BEFORE_26OCT, rs_hook=True)
    assert mark.profile()["name"] == "bench=mark"
    assert nine.profile()["name"] == "rs_hook+sh_letters=s|r|d"
    shas = {a.profile()["sha"] for a in (alphabet.CANON, alphabet.RS_HOOK, mark, nine)}
    assert len(shas) == 4 and all(len(sha) == 64 for sha in shas)
    assert alphabet.Alphabet().profile() == alphabet.CANON.profile()


def test_the_bench_switch_cuts_benches_only():
    mark = alphabet.Alphabet(bench="mark")
    unit = alphabet.Alphabet(bench="unit")
    assert mark.units("cthol") == ((("^", "t"),), (("o",),), (("l",),))
    assert unit.units("cthol") == ((("cth",),), (("o",),), (("l",),))
    assert mark.units("shedy")[0] == tuple(("^", x) for x in alphabet.SH_CANON)
    assert mark.units("chey")[0] == (("^",),) and unit.units("chey")[0] == (("ch",),)
    assert mark.units("ctaiin")[0] == (("^", "t"),) and unit.units("ctaiin")[0] == (("ct",),)
    assert alphabet.Alphabet(bench="mark", merge_pf=True).units("cfhey")[0] == (("^", "p"),)
    assert alphabet.Alphabet(bench="mark", bench_e=True).units("chey")[0] == (("e", "e"), ("e",))
    for word in WORDS:
        canon = alphabet.CANON.units(word)
        for profile in (mark, unit):
            cut = profile.units(word)
            assert len(cut) == len(canon)
            assert all(a == b for a, b, s in zip(canon, cut, alphabet.bench_slots(word, True, False)) if s is None)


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
