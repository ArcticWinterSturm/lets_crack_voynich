import pytest

import canon_alphabet as canon


def test_benches_and_bench_gallows_become_e_and_gallows():
    assert canon.to_wheel(("ch", "e", "d", "y")) == ("e", "e", "e", "d", "y")
    assert canon.to_wheel(("ckh", "y")) == ("k", "e", "e", "y")
    assert canon.to_wheel(("q", "o", "cth", "y"), "ete") == ("q", "o", "e", "k", "e", "y")
    assert canon.to_wheel(("cph", "cfh"), "eet") == ("e", "e", "p", "e", "e", "p")


def test_free_variants_merge_and_sh_stays():
    assert canon.to_wheel(("t", "f", "sh", "a", "ii", "n", "iii", "iiii")) == ("k", "p", "sh", "a", "i", "n", "i", "i")


def test_readings_of_the_canon():
    assert canon.to_wheel(("g", "c", "h", "I", "j", "b", "u")) == ("m", "e", "e", "e", "d", "i", "n", "a", "n")


def test_a_sign_the_book_never_writes_passes_as_one_glyph():
    word = canon.wheel_glyphs("f@169;vx")
    assert word == ("p", chr(canon.PRIVATE_USE + 169), "v", "x")
    assert canon.wheel_glyphs("qokar") == ("q", "o", "k", "a", "r")
    assert canon.to_wheel(("?", "1", "z")) == ("?", "1", "z")


def test_the_conversion_is_idempotent_and_keeps_the_shape():
    text = [[[("ch", "ckh", "y"), ("sh", "o", "t")]], [[("a", "iii", "n")]]]
    once = canon.text_to_wheel(text)
    assert once == [[[("e", "e", "k", "e", "e", "y"), ("sh", "o", "k")]], [[("a", "i", "n")]]]
    assert canon.text_to_wheel(once) == once


def test_sh_reads_as_a_bench_with_its_sign_in_the_order_of_the_bench_gallows():
    assert canon.to_wheel(("sh", "o"), "ete", sh="r") == ("e", "r", "e", "o")
    assert canon.to_wheel(("sh", "ckh"), sh="s") == ("s", "e", "e", "k", "e", "e")
    assert canon.wheel_glyphs("qosheey", "eet", "d") == ("q", "o", "e", "e", "d", "e", "e", "y")
    assert canon.text_to_wheel([[[("sh", "y")]]], "ete", "s") == [[[("e", "s", "e", "y")]]]


def test_sh_none_keeps_the_glyph_and_another_sign_fails_loud():
    word = ("sh", "o", "cth", "ch")
    assert canon.to_wheel(word, "ete", sh=None) == canon.to_wheel(word, "ete") == ("sh", "o", "e", "k", "e", "e", "e")
    with pytest.raises(ValueError):
        canon.to_wheel(word, sh="k")


def test_the_units_alphabet_keeps_the_a_family_whole_and_a_bench_gallows_one_unit_as_written():
    assert canon.unit_readings("daiin") == [(("d",),), (("aiin",),)]
    assert canon.unit_readings("oiiry") == [(("o",),), (("i",),), (("r",),), (("y",),)]
    assert canon.unit_readings("ctol")[0] == (("ct",),)
    assert canon.unit_readings("chcthy") == [(("ch",),), (("cth",),), (("y",),)]
    assert canon.unit_readings("cfh", merge_pf=True) == [(("cfh",),)]
    assert canon.unit_readings("col")[0] == (("e",),)


def test_bench_split_reads_a_bench_gallows_as_e_the_gallows_e_and_a_bare_c_before_one_as_a_begun_bench():
    assert canon.unit_readings("ctol", bench_split=True)[0] == (("e", "t"), ("t", "e", "e"), ("e", "t", "e"), ("e", "e", "t"))
    assert canon.unit_readings("cthfo", ("tee",), bench_split=True) == [(("t", "e", "e"),), (("f",),), (("o",),)]
    assert canon.unit_readings("cthfo", ("tee",), merge_pf=True, bench_split=True)[1] == (("p",),)
    assert canon.unit_readings("cfh", ("tee",), merge_pf=True, bench_split=True) == [(("p", "e", "e"),)]
    assert canon.unit_readings("shu", ("tee",), sh_bench=True) == [(("s", "e", "e"), ("r", "e", "e"), ("d", "e", "e")), (("an",),)]
    assert canon.unit_readings("shu") == [(("sh",),), (("an",),)]
    assert canon.unit_readings("chu") == [(("ch",),), (("an",),)]
    assert canon.unit_readings("chu", ch_bench=True) == [(("e", "e"),), (("an",),)]
    assert canon.unit_readings("@170;k") == [((chr(canon.PRIVATE_USE + 170),),), (("k",),)]


def test_rs_hook_reads_a_bare_r_or_s_as_either_and_leaves_the_a_family_alone():
    assert canon.unit_readings("sor", rs_hook=True) == [(("s",), ("r",)), (("o",),), (("r",), ("s",))]
    assert canon.unit_readings("dair", rs_hook=True) == [(("d",),), (("air",),)]
    assert canon.unit_readings("sor") == [(("s",),), (("o",),), (("r",),)]


def test_bench_e_offers_the_bare_bench_as_one_e_and_only_with_the_bench_of_ch():
    assert canon.unit_readings("chey", ch_bench=True, bench_e=True)[0] == (("e", "e"), ("e",))
    assert canon.unit_readings("chey", ch_bench=True) == [(("e", "e"),), (("e",),), (("y",),)]
    assert canon.unit_readings("chey") == [(("ch",),), (("e",),), (("y",),)]
    assert canon.unit_readings("cthy", ch_bench=True, bench_e=True) == canon.unit_readings("cthy")
    assert canon.unit_readings("shey", ch_bench=True, bench_e=True) == canon.unit_readings("shey")
    with pytest.raises(ValueError, match="ch_bench"):
        canon.unit_readings("chey", bench_e=True)
