import sys
from pathlib import Path
from collections import Counter

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from analysis.sev import seam_row_step as srs  # noqa: E402


def table_with(words: list[str]) -> tuple[srs.Table, list[int]]:
    table = srs.Table(srs.Reading(False, False, False, False))
    return table, [table.word(w) for w in words]


def test_first_unit_weights_follow_the_readings():
    table, (okeey, ckhy, qokeey, sheey) = table_with(["okeey", "ckhy", "qokeey", "sheey"])
    assert table.firsts[okeey] == ((0, 1.0),)
    weights = dict(table.firsts[ckhy])
    assert abs(weights[6] - 1 / 3) < 1e-9 and abs(weights[15] - 2 / 3) < 1e-9
    assert table.firsts[qokeey][0][0] >= srs.PLACES
    weights = dict(table.firsts[sheey])
    assert abs(weights[15] - 6 / 9) < 1e-9 and abs(weights[3] - 1 / 9) < 1e-9 and abs(weights[2] - 1 / 9) < 1e-9


def test_q_strip_reads_the_unit_after_q():
    table = srs.Table(srs.Reading(True, False, False, False))
    assert table.firsts[table.word("qokeey")] == ((0, 1.0),)


def test_steps_counts_d_along_the_row():
    before = np.zeros((2, srs.PLACES))
    after = np.zeros((2, srs.PLACES))
    before[0, 0], after[0, 1] = 1, 1
    before[1, 16], after[1, 0] = 1, 1
    hist = srs.steps(before, after)
    assert hist[1] == 2 and hist.sum() == 2


def test_dealt_stays_inside_groups():
    rng = np.random.default_rng(1)
    groups = np.array([0, 1, 0, 1, 2, 0])
    values = np.array([10, 20, 11, 21, 30, 12])
    out = srs.dealt(groups, values, rng)
    for g in set(groups):
        assert Counter(out[groups == g]) == Counter(values[groups == g])


def test_seam_null_keeps_last_units_and_the_seam_table():
    table, ids = table_with(["okeey", "daiin", "lkeey", "dar", "qokeedy", "chedy", "okar", "daiin", "otedy", "sheedy"])
    pieces = [srs.Piece("f1", None, ids[:5]), srs.Piece("f1", None, ids[5:])]
    slots = srs.Slots(pieces, table)
    rng = np.random.default_rng(3)
    for _ in range(20):
        word = srs.dealt(slots.groups["b"], slots.word, rng)
        assert [table.last[w] for w in word] == [table.last[w] for w in slots.word]
        seam = Counter((table.last[a], table.canon[b]) for a, b in zip(word[slots.left], word[slots.right]))
        kept = Counter((table.last[a], table.canon[b]) for a, b in zip(slots.word[slots.left], slots.word[slots.right]))
        assert seam == kept


def test_plant_at_full_strength_steps_by_one():
    table, ids = table_with(["okeey"] * 8)
    rng = np.random.default_rng(5)
    srs_slip, srs_omit = srs.SLIP, srs.OMIT
    srs.SLIP, srs.OMIT = 0.0, 0.0
    try:
        planted = table.plant([srs.Piece("f1", None, ids)], 1.0, rng)
    finally:
        srs.SLIP, srs.OMIT = srs_slip, srs_omit
    places = [table.canon[w] for w in planted[0].words]
    assert places[:4] == [0, 1, 2, 3]


def test_hidden_position_finds_a_planted_step():
    rng = np.random.default_rng(7)
    n_lines, length, symbols = 120, 8, srs.PLACES + 2
    obs = np.zeros((n_lines, length, symbols), dtype=np.float32)
    for line in range(n_lines):
        pos = rng.integers(srs.PLACES)
        for t in range(length):
            if rng.random() < 0.2:
                obs[line, t, srs.PLACES + rng.integers(2)] = 1
            else:
                obs[line, t, pos] = 1
            pos = (pos + 1) % srs.PLACES if rng.random() < 0.8 else rng.integers(srs.PLACES)
    active = np.full(length, n_lines)
    ll, eps = srs.fit_hidden(obs, active, np.full(n_lines, -1), 20)
    assert int(np.argmax(ll[: srs.PLACES])) == 1
    assert ll[1] > ll[srs.PLACES]
