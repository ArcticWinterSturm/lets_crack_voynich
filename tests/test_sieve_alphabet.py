import json
import random
import dataclasses
from collections import Counter

import sieve_grammar as sg
import sieve_axes as sx
import sieve_pool


def test_fold_has_19_letters_in_every_language():
    for group in sg.LANGUAGES:
        assert len(Counter("".join(sg.language_words(group)[:20000]))) == sg.FOLD_LETTERS == 19


def test_the_alphabet_fits_the_cells():
    assert sg.alphabet_name("fold", 10) == "fold"
    assert sg.alphabet_name("merge", 16) == "merge16"
    assert sg.alphabet_name("drop", 3) == "drop10"
    assert sg.alphabet_name("merge", 43) == "merge19"
    for mode in ("merge", "drop"):
        for n in (10, 12, 15, 16, 17, 18):
            for group in ("latin", "mhg"):
                assert len(set("".join(sg.alphabet_words(group, f"{mode}{n}")))) == n


def test_fold_is_language_words_itself():
    assert sg.alphabet_words("latin") is sg.language_words("latin")
    assert sg.alphabet_words("latin", "merge19") == sg.language_words("latin")


def test_merge_follows_the_order():
    words = sg.alphabet_words("latin", "merge16")
    assert not set("hqg") & set("".join(words))
    assert "f" in "".join(words)


def test_a_key_on_fewer_cells_is_injective_only_with_a_shrunk_alphabet():
    device = sieve_pool.device_of(sg.Program((2, "item"), (), (2, "spoke")))
    assert len(device.cells) == 16
    folded = sg.key_of(device, "latin", random.Random(1))
    shrunk = sg.key_of(device, "latin", random.Random(1), sg.alphabet_name("merge", len(device.cells)))
    assert len(set(folded.values())) < len(folded) == 19
    assert len(set(shrunk.values())) == len(shrunk) == 16


def test_the_core_string_is_unchanged_under_fold_and_parses_back():
    core = sx.Core(sg.Program((2, "item"), (), (2, "spoke")), "letter", 2, "one", "inscriptions", "word", "output")
    assert "alphabet" not in str(core)
    for alphabet in sg.ALPHABET_MODES:
        c = dataclasses.replace(core, alphabet=alphabet)
        assert sx.parse_core(str(c)) == c
    plain = sx.Core(sg.Program((3, "sign"), (), (3, "spoke")), "page", 0, "any", alphabet="drop")
    assert sx.parse_core(str(plain)) == plain


def test_records_of_another_alphabet_never_merge(tmp_path):
    space = sieve_pool.Space("l2xd")
    i = 12345
    core = space.core_at(i)
    fold = {"i": i, "core": str(core), "mv": sx.MEASURE, "f1": [], "rb": 0.6, "rbp": False, "sec": 1.0, "rb_sec": 1.0}
    merge = {**fold, "core": str(dataclasses.replace(core, alphabet="merge")), "ab": "merge16", "rb": 0.05, "rbp": True}
    path = tmp_path / "run.txt"
    path.write_text("\n".join("RESULT " + json.dumps(r) for r in (fold, merge, {"i": 7, "na": 1})) + "\n")
    assert [r["rb"] for r in sieve_pool.load_records([str(path)])] == [0.6]
    assert [r["rb"] for r in sieve_pool.load_records([str(path)], alphabet="merge")] == [0.05]
    assert sieve_pool.load_records([str(path)], alphabet="drop") == []


def test_only_inputs_under_19_cells_take_the_alphabet():
    assert sieve_pool.alphabet_applies(sg.Program((1, "item"), (), (1, "spoke")), "fold")
    assert not sieve_pool.alphabet_applies(sg.Program((1, "unit"), (), (1, "spoke")), "merge")
    assert sieve_pool.alphabet_applies(sg.Program((4, "unit"), (), (1, "spoke")), "merge")
