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
