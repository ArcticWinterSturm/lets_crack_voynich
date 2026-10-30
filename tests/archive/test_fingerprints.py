"""
The fingerprints of the mechanism (scripts/fingerprints.py): the alphabet keeps `t` apart from `k`, the drifts
read the places of the line, the distance is in units of the reference's spread, and the queue names the
fingerprint jobs with their version so that they never mix with the sieve's.
"""

import math
import shlex

import pytest

import fingerprints as fp
import lamac_queue as queue
import sito_stateful as st
from lines import GLYPHS


def test_alphabet_keeps_t_and_the_letter_of_a_bench_gallows():
    assert fp.to_alphabet(("q", "o", "t", "ch", "y")) == ("q", "o", "t", "e", "e", "y")
    assert fp.to_alphabet(("cth", "a", "ii", "n")) == ("t", "e", "e", "a", "i", "n")
    assert fp.piece_glyphs("ofchey") == ("o", "f", "e", "e", "e", "y")
    assert fp.as_wheel([[[("t", "o", "f")]]]) == [[[("k", "o", "p")]]]


def line_with_drift(early: tuple, late: tuple) -> list:
    """Ten words: place 0 and 4, 5, 9 neutral, places 1..3 `early`, 6..8 `late`."""
    neutral = ("o", "l")
    return [neutral, early, early, early, neutral, neutral, late, late, late, neutral]


def test_drifts_read_the_places_of_the_line():
    e_word, a_word = ("o", "k", "e", "y"), ("o", "t", "a", "r")
    paragraph = [line_with_drift(e_word, a_word) for _ in range(6)]
    values = fp.measure([paragraph, paragraph])
    assert values["A drift"] == 1.0
    assert values["t drift"] == 1.0
    flat = fp.measure([[line_with_drift(e_word, e_word) for _ in range(6)]] * 2)
    assert flat["A drift"] == 0.0 and flat["t drift"] == 0.0


def test_q_after_y():
    line = [("o", "k", "y"), ("q", "o", "k", "y"), ("q", "o", "l"), ("d", "a", "r"), ("o", "l")]
    assert fp.start_after([line], "q") == 1.0 - 0.0


def test_distance_in_units_of_the_spread():
    reference = fp.Reference(dict.fromkeys(fp.NAMES, 0.0), dict.fromkeys(fp.NAMES, 2.0), ())
    d, z = fp.distance(dict.fromkeys(fp.NAMES, 4.0), reference)
    assert d == 2.0 and set(z.values()) == {2.0}
    flat = fp.Reference(dict.fromkeys(fp.NAMES, 0.0), dict.fromkeys(fp.NAMES, 0.0), ())
    assert fp.distance(dict.fromkeys(fp.NAMES, 0.0), flat)[0] == 0.0
    assert fp.distance(dict.fromkeys(fp.NAMES, math.nan), flat)[0] == fp.NAN_Z


def test_fingerprint_jobs_carry_their_version():
    assert queue.job_name(shlex.split("sito_stateful: --measure fingerprints --lang ofr --control")) == f"sitostav_{st.FP_VERSION}_control_ofr"
    assert queue.job_name(shlex.split("sito_stateful: --measure fingerprints --lang ofr --shard 3 --shards 300")) == f"sitostav_{st.FP_VERSION}_3of300_ofr"
    assert queue.job_name(shlex.split("sito_stateful: --shard 3 --shards 600 --lang ofr")) == "sitostav_3of600_ofr"
    assert queue.job_name(shlex.split("sito_stateful: --measure fingerprints --fixed-start --lang ofr --shard 3 --shards 300")) == f"sitostav_{st.FP_VERSION}_fs_3of300_ofr"


def test_the_units_alphabet_is_a_named_reading_and_the_glyphs_one_stays_the_default():
    daiin = tuple(GLYPHS.findall("daiin"))
    assert fp.readings(daiin) == (("d", "a", "i", "n"),)
    assert fp.readings(daiin, alphabet="units") == (("d", "aiin"),)
    assert fp.readings(tuple(GLYPHS.findall("ctor")), alphabet="units")[:2] == (("e", "t", "o", "r"), ("t", "e", "e", "o", "r"))
    assert fp.readings(tuple(GLYPHS.findall("ctor"))) == (("e", "t", "o", "r"),)
    assert fp.piece_readings("fo", alphabet="units", merge_pf=True) == (("p", "o"),)
    assert len(fp.piece_readings("shor", alphabet="units")) == 9
    with pytest.raises(ValueError):
        fp.readings(daiin, merge_pf=True)
    with pytest.raises(ValueError):
        fp.readings(daiin, alphabet="eva")
