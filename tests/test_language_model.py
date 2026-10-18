import random
from collections import Counter

import pytest

from language_model import Language, ioc, shuffled, silent_tag, threshold


@pytest.mark.integration
def test_latin_detector_separates_language_from_shuffle():
    lang = Language("latin", "medieval")
    rng = random.Random(3)
    own = lang.control(1500, rng)
    sh = shuffled(own, rng)
    assert lang.bits(own) < 3.5
    assert lang.bits(sh) > 4.0
    assert lang.bits(own) < threshold(lang.bits, own, rng, draws=20)
    assert abs(ioc(own) - ioc(sh)) < 1e-12
    _, share = lang.segment(own[:300])
    _, share_sh = lang.segment(sh[:300])
    assert share > 0.5 and share_sh < 0.1


@pytest.mark.integration
def test_fold_drops_and_merges():
    lang = Language("latin", {"v": "u", "h": ""})
    assert lang.fold_word("vah") == "ua"
    assert "v" not in lang.alphabet and "h" not in lang.alphabet


@pytest.mark.integration
def test_silent_none_is_the_plain_model():
    plain = Language("latin", "medieval")
    same = Language("latin", "medieval", silent="none")
    assert same.silent == frozenset()
    assert same.alphabet == plain.alphabet and same.held_out == plain.held_out
    assert repr(same) == repr(plain)


@pytest.mark.integration
def test_silent_vowels_drops_them_from_training_control_and_text():
    lang = Language("latin", "medieval", silent="vowels")
    assert not set(lang.alphabet) & set("aeiouy")
    assert not set(lang.control(500, random.Random(1))) & set("aeiouy")
    assert lang.fold_text("Vita brevis") == list("tbrvs".replace("v", ""))
    own = lang.control(1500, random.Random(3))
    assert lang.bits(own) < threshold(lang.bits, own, random.Random(3), draws=20)


@pytest.mark.integration
def test_silent_top_takes_the_most_frequent_classes():
    plain = Language("latin", "medieval")
    lang = Language("latin", "medieval", silent="top3")
    counts = Counter(c for w in plain._words() for c in w)
    assert lang.silent == frozenset(c for c, _ in counts.most_common(3))
    assert not set(lang.alphabet) & lang.silent


def test_silent_tag_and_bad_sets():
    assert silent_tag("none") == ""
    assert silent_tag("vowels") == "_sv"
    assert silent_tag("top12") == "_st12"
    for bad in ("top", "top0", "vowel", "Top3", ""):
        with pytest.raises(ValueError):
            silent_tag(bad)
