import random

from language_model import Language, ioc, shuffled, threshold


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


def test_fold_drops_and_merges():
    lang = Language("latin", {"v": "u", "h": ""})
    assert lang.fold_word("vah") == "ua"
    assert "v" not in lang.alphabet and "h" not in lang.alphabet
