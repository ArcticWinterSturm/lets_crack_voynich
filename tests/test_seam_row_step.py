import sys
from pathlib import Path
from collections import Counter

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import corpus  # noqa: E402
import metrics  # noqa: E402
import canon_alphabet as canon  # noqa: E402
from box import sources  # noqa: E402
from box.sources import paths  # noqa: E402
from box.sources import manuscript  # noqa: E402
from box.sources.alphabet import Alphabet  # noqa: E402
from box.sources.provenance import Source  # noqa: E402
from box.sources.alphabet import SH_BEFORE_26OCT  # noqa: E402
from analysis.sev import seam_row_step as srs  # noqa: E402

OLD = sources.using("zl", Alphabet(sh_bench=True, ch_bench=True, sh_letters=SH_BEFORE_26OCT, bench="split"))


def word_of(written: str, setting: sources.Sources = OLD) -> sources.Word:
    return manuscript.Word(written, (written,), "f1", "f1.1", "P", "1", "A", 0, False, Source("test", "", "zl"), setting.alphabet)


def table_with(words: list[str], q_strip: bool = False) -> tuple[srs.Table, list[int]]:
    table = srs.Table(srs.Reading(q_strip, False, False), OLD)
    return table, [table.word(word_of(w)) for w in words]


def test_first_unit_weights_follow_the_readings():
    table, (okeey, ckhy, qokeey, sheey) = table_with(["okeey", "ckhy", "qokeey", "sheey"])
    assert table.firsts[okeey] == ((0, 1.0),)
    weights = dict(table.firsts[ckhy])
    assert abs(weights[6] - 1 / 3) < 1e-9 and abs(weights[15] - 2 / 3) < 1e-9
    assert table.firsts[qokeey][0][0] >= srs.PLACES
    weights = dict(table.firsts[sheey])
    assert abs(weights[15] - 6 / 9) < 1e-9 and abs(weights[3] - 1 / 9) < 1e-9 and abs(weights[2] - 1 / 9) < 1e-9


def test_q_strip_reads_the_unit_after_q():
    table, (qokeey,) = table_with(["qokeey"], q_strip=True)
    assert table.firsts[qokeey] == ((0, 1.0),)


def test_the_bench_of_sh_before_7_nov_reads_sh_with_y_on_the_row():
    bench = sources.using("zl", sources.BENCH_BEFORE_7NOV)
    table = srs.Table(srs.Reading(False, False, False), bench)
    weights = dict(table.firsts[table.word(word_of("sheey", bench))])
    assert abs(weights[15] - 8 / 12) < 1e-9 and abs(weights[14] - 1 / 12) < 1e-9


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



def old_pieces(form: str, hand: str) -> list[tuple[str, str | None, list[str]]]:
    """The loader before 30 Oct 2026 (corpus.tokens; words without units left out), its words as written."""
    layers = metrics.STACKS[form]
    letters = "letters" in layers
    out = []
    here = None
    for token in corpus.tokens():
        if token.kind != "P" or token.hand != hand or token.page == "f57v":
            continue

        words = [w for w in ("".join(g) for g in corpus.words_of(token, layers)) if canon.unit_readings(w)]
        key = (token.page, token.locus, token.part)
        if key != here:
            if not words:
                continue
            here = key
            letter = token.letter.split(":")[1] if letters and token.letter != "-" else None
            out.append((token.page, letter, []))
        out[-1][2].extend(words)
    return out


@pytest.mark.parametrize("form", ["written", "clean", "standing", "bucket"])
def test_pieces_under_zl_are_the_old_pieces(form):
    table = srs.Table(srs.Reading(False, False, False), OLD)
    new = table.pieces(form, "2")
    with paths.in_data(), manuscript.transcription_corpus("zl"):
        old = old_pieces(form, "2")
    assert [(piece.page, piece.letter, piece.words) for piece in new] == [(page, table.symbols(letter) if letter else None, [table.word(word_of(w)) for w in words]) for page, letter, words in old]
