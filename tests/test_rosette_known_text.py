"""A planted label is written by its setting; the same-mode bound holds; units follow the canon."""

import random
import numpy as np
from analysis.popisky import rosette_known_text as kt
from analysis.popisky import rosette_path_reverse as rp


def test_units_follow_the_canon():
    assert kt.units_of("otchdy") == ["o", "t", "e", "e", "d", "y"]
    assert kt.units_of("sarchcphdy") == ["s", "a", "r", "e", "e", "e", "p", "e", "d", "y"]
    assert kt.units_of("opa{sh}efchdy") == ["o", "p", "a", "sh", "e", "f", "e", "e", "d", "y"]
    assert kt.units_of("[d:?]dsschx") == ["d", "d", "s", "s", "e", "e", "x"]


def test_planted_labels_are_written_by_their_setting():
    wheel = rp.Wheel.load()
    bits = kt.place_bits(wheel)
    rng = random.Random(7)
    singles = [e for e in wheel.elements if len(e.text) == 1 and e.text.isalpha()]
    planted = 0
    for _ in range(12):
        sigma, step_index, a = rng.randrange(68), rng.randrange(len(kt.STEP_LIST)), rng.randrange(34)
        origin, direction = kt.ALPHABETS[a]
        step = rp.STEPS[kt.STEP_LIST[step_index]]
        word = rng.choice([c for c in kt.CANDIDATES if 4 <= len(kt.fold(c)) <= 6])
        chosen: dict[str, rp.Element] = {}
        pieces = []
        for k, letter in enumerate(kt.letters_of(word)):
            wanted = (origin + direction * letter) % 17
            turn = (sigma + step * k) % 68
            fits = [e for e in singles if any(p % 17 == wanted for p in wheel.places_of(e, turn)) and chosen.get(e.text, e) is e]
            if not fits:
                break
            e = rng.choice(fits)
            chosen.setdefault(e.text, e)
            pieces.append(e.text)
        else:
            label = kt.Label.his("x", ("".join(pieces),), wheel, {})
            found = kt.attack(bits, wheel, [label], kt.CANDIDATES, "same")
            words, hit = found.hit[0]
            assert hit[sigma, step_index, a, words.index(word)]
            planted += 1
    assert planted >= 6


def test_same_mode_is_within_free_mode():
    wheel = rp.Wheel.load()
    bits = kt.place_bits(wheel)
    label = kt.Label.his("fRos.14", ("ddssshx",), wheel, {})
    letters = np.array([kt.letters_of(c) for c in kt.CANDIDATES if len(kt.fold(c)) == len(label.segs[0])])
    same, matched = kt.hits(bits, wheel, label.segs[0], letters)
    assert not (same & (matched < len(label.segs[0]))).any()
    assert kt.volumes(wheel, bits, label.segs).shape == (68, len(kt.STEP_LIST))


def test_zl_groups_come_through_box_sources():
    groups = kt.zl_groups()
    assert groups["fRos.14"] == "2" and groups["fRos.65"] == "5" and groups["fRos.112"] == "left of clock"
