import random
import dataclasses
from pathlib import Path

import pytest

import native_sieve
import sieve_pool
import sieve_axes as sx
import sieve_lmreader as lmr
import sieve_readback_audit as audit

needs_native = pytest.mark.skipif(native_sieve.LIB is None, reason=native_sieve.BACKEND)
DATA = Path(native_sieve.__file__).parent.parent / "data"
PAGES = 5
# in4item (22 cells: both keys under fold), in2item (16 cells: merge, both keys), in1sign (12 cells, cell any)
CORES = (
    "in4item . out1arc | prevword k16 | cell one | quarters views word output",
    "in2item . out2spoke | letter k2 | cell one | quarters none",
    "in1sign . out3below | word k3 | cell any | quarters inscriptions char input",
)


def variants(text: str) -> list[sx.Core]:
    core = sx.parse_core(text)
    if len(sieve_pool.device_of(core.program).cells) >= sx.sg.FOLD_LETTERS:
        return [core, dataclasses.replace(core, key="designed")]
    return [core, dataclasses.replace(core, alphabet="merge"), dataclasses.replace(core, alphabet="merge", key="designed")]


def test_the_reader_with_the_language_is_the_audits(monkeypatch):
    monkeypatch.chdir(DATA)
    monkeypatch.setattr(native_sieve, "ACTIVE", False)
    core = sx.parse_core(CORES[0])
    device = sieve_pool.device_of(core.program)
    for designed in (False, True):
        c = dataclasses.replace(core, key="designed") if designed else core
        a = audit.judge(device, core, 77, pages=PAGES, designed=designed)
        m = sx.judge_readback(device, c, 77, pages=PAGES, measure=3)
        assert m["lmcer"] == a["lmcer"] and m["amb2"] == a["amb2"] and m["lmk"] == [k["lmcer"] for k in a["keys"]]
        assert m["passed"] == (a["lmcer"] <= sx.TAU)


@needs_native
def test_native_lmcer_is_the_pythons_bit_for_bit(monkeypatch):
    monkeypatch.chdir(DATA)
    for text in CORES:
        for core in variants(text):
            device = sieve_pool.device_of(core.program)
            got = {}
            for mode in (False, True):
                monkeypatch.setattr(native_sieve, "ACTIVE", mode)
                got[mode] = sx.judge_readback(device, core, 5, pages=PAGES, measure=3)
            assert got[False] == got[True], core


@needs_native
def test_measure_2_readback_is_unchanged_by_measure_3(monkeypatch):
    monkeypatch.chdir(DATA)
    core = sx.parse_core(CORES[2])
    device = sieve_pool.device_of(core.program)
    plain = sx.judge_readback(device, core, 9, pages=PAGES)
    three = sx.judge_readback(device, core, 9, pages=PAGES, measure=3)
    assert set(plain) == {"amb2", "wrong", "lost", "letters", "passed"}
    assert three["lmcer"] == min(three["lmk"]) and len(three["lmk"]) == sx.KEYS
    assert three["amb2"] <= plain["amb2"]

def test_the_designed_key_draws_nothing_and_needs_the_cells(monkeypatch):
    monkeypatch.chdir(DATA)
    core = dataclasses.replace(sx.parse_core(CORES[0]), key="designed")
    device = sieve_pool.device_of(core.program)
    rng = random.Random(3)
    state = rng.getstate()
    key = sx.key_for(device, core, "latin", rng, "fold")
    assert rng.getstate() == state and key == audit.designed_key(device, core, "latin", "fold")
    assert len(set(key.values())) == len(key) and list(key) == list(sx.sg.key_of(device, "latin", random.Random(1), "fold"))
    small = dataclasses.replace(sx.parse_core(CORES[1]), key="designed")
    with pytest.raises(ValueError):
        sx.key_for(sieve_pool.device_of(small.program), small, "latin", rng, "fold")
    assert sx.key_applies(16, "merge", "designed") and not sx.key_applies(16, "fold", "designed") and sx.key_applies(16, "fold", "drawn")


def test_a_core_with_both_axes_round_trips_through_its_text():
    core = sx.parse_core(CORES[1])
    for alphabet in sx.sg.ALPHABET_MODES:
        for key in sx.KEY_MODES:
            c = dataclasses.replace(core, alphabet=alphabet, key=key)
            assert sx.parse_core(str(c)) == c
    assert str(core) == CORES[1] and "key" not in str(dataclasses.replace(core, alphabet="drop"))


def test_the_trigram_table_is_its_logp():
    lm = lmr.trigram("latin", "merge16")
    table, v, ls = lm.table(), lm.v, lm.letters
    for a, b, c in ((0, 0, 0), (3, 1, v - 1), (v - 1, v - 2, 5)):
        assert table[(a * v + b) * v + c] == lm.logp(ls[a] + ls[b], ls[c]) <= 0.0
    assert lm.logp("", ls[0]) == lm.logp(ls[1], ls[0]) < 0.0
