import sito_lavice_check as check
from word_parts import ENDINGS
from word_parts import PREFIXES


def test_bench_gallows_expand_in_every_order():
    word = ("ch", "ckh", "y")
    assert check.expand_word(word, "as today") == word
    assert check.expand_word(word, "ete") == ("ch", "e", "k", "e", "y")
    assert check.expand_word(word, "eet") == ("ch", "e", "e", "k", "y")
    assert check.expand_word(word, "tee") == ("ch", "k", "e", "e", "y")
    assert check.expand_word(("cph", "cfh", "cth"), "ete") == ("e", "p", "e", "e", "p", "e", "e", "k", "e")


def test_expand_text_keeps_the_shape():
    text = [[[("o", "ckh", "y"), ("d", "y")]], [[("cph",)]]]
    assert check.expand_text(text, "tee") == [[[("o", "k", "e", "e", "y"), ("d", "y")]], [[("p", "e", "e")]]]


def test_beginnings_and_endings_can_never_hold_a_bench_gallows():
    assert not any(g in check.BENCH for part in (*ENDINGS, *PREFIXES) for g in part)
    classes = check.classes_of([("q", "o", "ckh", "e", "d", "y"), ("cph", "y")])
    assert not any(g in check.BENCH for name in ("beginnings", "endings", "frames") for kind in classes[name] for g in kind)
    assert ("ckh",) in classes["cores"]


def test_cipher_merged_like_the_manuscript():
    text = [[[("t", "e", "y"), ("sh", "o", "f"), ("a", "ii", "n")]]]
    assert check.merged_text(text) == [[[("k", "e", "y"), ("ch", "o", "p"), ("a", "i", "n")]]]


def test_first_words_cuts_by_lines():
    text = [[[("a",), ("b",)], [("c",)]], [[("d",)]]]
    assert check.first_words(text, 2) == [[[("a",), ("b",)]]]
    assert check.first_words(text, 3) == [[[("a",), ("b",)], [("c",)]]]
