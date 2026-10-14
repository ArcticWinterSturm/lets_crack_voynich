import random
from collections import Counter

import lamac
import lamac_queue
import lamac_jadro as jadro
from language_model import Language


def test_core_symbols_and_rare():
    assert jadro.core_of("qokeedy") == "k"
    assert jadro.core_of("daiin") == jadro.EMPTY
    assert jadro.symbol("qokeedy", {"k"}) == "k"
    assert jadro.symbol("qolkeedy", {"k"}) == jadro.RARE


def test_shuffle_keeps_counts_and_lengths():
    lines = [["k", "t", "ch"], ["∅", "k"]]
    out = jadro.shuffle_symbols(lines, random.Random(1))
    assert [len(l) for l in out] == [3, 2]
    assert Counter(s for l in out for s in l) == Counter(s for l in lines for s in l)


def test_control_letter_mode_uses_cores_as_homophones():
    lang = Language("ofr", "medieval")
    cores = [f"c{i}" for i in range(60)]
    enc, plain_bits, planted = jadro.control_lines(lang, random.Random(5), 50, cores, "letter")
    assert len(enc) == 50
    assert all(s in planted for line in enc for s in line)
    assert all(len(v) == 1 for v in planted.values())
    assert len(set(planted.values())) >= 15
    assert plain_bits < 3.5


def test_control_syllable_mode_plants_syllables_and_letters():
    lang = Language("ofr", "medieval")
    cores = [f"c{i}" for i in range(80)]
    enc, _, planted = jadro.control_lines(lang, random.Random(5), 50, cores, "syllable")
    assert any(len(v) >= 2 for v in planted.values())
    assert any(len(v) == 1 for v in planted.values())
    assert all(s in planted for line in enc for s in line)


def test_queue_names_core_jobs():
    assert lamac_queue.job_name(["jadro:", "--unit", "syllable", "--lang", "ofr"]) == "jadro_syllable_ofr"
    assert lamac_queue.job_name(["jadro:", "--part", "kontrola"]) == "jadro_letter_latin_kontrola"
