import math
import pytest
import random
from types import SimpleNamespace

import word_link as wl
import lamac_hruba as hruba

SMALL = {"groups": ("latin", "oldczech"), "windows": 2, "draws": 4}


def latin_lines(n_lines=300, per_line=9, offset=30000):
    words = wl.period_words("latin")[offset:]
    return [words[i * per_line : (i + 1) * per_line] for i in range(n_lines)]


def test_mutual_information_is_zero_for_independent_and_full_for_a_function():
    independent = {(a, b): 1 for a in "xy" for b in "uv"}
    function = {("x", "u"): 5, ("y", "v"): 5}
    assert abs(wl.mutual_information(wl.Counter(independent))) < 1e-12
    assert abs(wl.mutual_information(wl.Counter(function)) - 1.0) < 1e-12


def test_none_splits_a_line_and_one_word_runs_carry_no_pair():
    segments = wl.split_lines([["a", "b", None, "c"], [None], ["d"]])
    assert segments == [["a", "b"], ["c"], ["d"]]
    assert wl.word_link([["a", "b", None, "c"]], draws=2)["word"].pairs == 1


def test_inner_drops_the_edge_units_and_short_words_are_empty():
    tokens = wl.tokens_of([[("q", "o", "k", "y"), ("o", "l"), "daiin"]], "inner")
    assert tokens == [[("o", "k"), (), "aii"]]
    assert wl.tokens_of([[("q", "o", "k", "e", "y"), "daiin"]], "core") == [[("k",), "i"]]


def test_language_is_above_its_in_line_permutation_and_a_permuted_text_is_not():
    lines = latin_lines()
    link = wl.word_link(lines, draws=10, seed=1)
    assert link["top"].z > 3 and link["word"].excess > 0
    rng = random.Random(2)
    permuted = [rng.sample(line, len(line)) for line in lines]
    assert abs(wl.word_link(permuted, draws=10, seed=1)["top"].z) < 3


def test_periodic_goulash_is_degenerate_and_a_word_cycle_garbage():
    lines = latin_lines()
    band = wl.language_band(lines, **SMALL)
    periodic = [[("aiai", "aiaia")[j % 2] for j in range(9)] for _ in range(200)]
    ring = [f"w{i}x{i * 7 % 13}" for i in range(1500)]
    cycle = [[ring[(i * 9 + j) % 1500] for j in range(9)] for i in range(200)]
    assert wl.judge(periodic, band=band, draws=4).label == "degenerate"
    assert wl.judge(cycle, band=band, draws=4).label == "garbage"
    assert wl.judge(lines, band=band, draws=4).label == "language"


def test_mostly_empty_readings_do_not_bring_their_own_degenerate_band():
    rng = random.Random(3)
    lines = [[rng.choice(("", "", "", "s", "si", "i")) for _ in range(9)] for _ in range(200)]
    verdict = wl.judge(lines, draws=4, band_windows=1, band_draws=4)
    assert verdict.label == "degenerate"


def test_record_fields_are_flat_and_rounded():
    lines = latin_lines(60)
    fields = wl.record_fields(wl.judge(lines, band=wl.language_band(lines, **SMALL), draws=4))
    assert fields["wl_class"] in ("degenerate", "garbage", "language", "none")
    assert {"wl_word", "wl_inner", "wl_core", "wl_length", "wl_top", "wl_predict", "wl_inner_z", "wl_div_entropy"} <= set(fields)
    assert all(not isinstance(v, float) or math.isfinite(v) for v in fields.values())


def test_read_lines_follow_the_scorers_pieces_and_skip_words_without_a_turn():
    cut = [[["a", "b"], ["c"]], [["d"], ["e", "f"]]]
    turns = [[0, None], [1, 1]]
    sc = SimpleNamespace(out=["x", "", "y", "z", "w"])
    assert hruba.read_lines(cut, turns, sc) == [["x", None], ["y", "zw"]]


def test_predictability_is_full_for_a_cycle_and_low_for_a_language():
    ring = [f"w{i}" for i in range(50)]
    cycle = [[ring[(i * 9 + j) % 50] for j in range(9)] for i in range(100)]
    assert wl.word_link(cycle, ["predict"], draws=2)["predict"].observed == 1.0
    assert wl.word_link(latin_lines(), ["predict"], draws=2)["predict"].observed < 0.3


def test_the_seam_null_keeps_every_words_edges_and_removes_a_pure_seam_link():
    rng = random.Random(4)
    letters = "abcdefgh"
    lines = []
    for _ in range(300):
        line, last = [], rng.choice(letters)
        for _ in range(8):
            word = last + "".join(rng.choice(letters) for _ in range(3)) + rng.choice(letters)
            line.append(word)
            last = word[-1]
        lines.append(line)
    swapped = wl.seam_swapped(wl.split_lines(lines), random.Random(1))
    assert [[(w[0], w[-1]) for w in s] for s in swapped] == [[(w[0], w[-1]) for w in s] for s in lines]
    link = wl.word_link(lines, ["word", "top"], draws=6, null="seam")
    assert abs(link["word"].z) < 3 and abs(link["top"].z) < 3
    assert wl.word_link(lines, ["length"], draws=6)["length"].excess == pytest.approx(0, abs=0.05)
