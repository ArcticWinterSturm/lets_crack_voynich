"""
analysis.kolo.bench_seam: the bench at the start of a word and the last sign of the word before.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

from analysis.kolo import bench_seam as script
from box.language import bench_seam


def test_the_bare_form_reads_a_bench_as_its_gallows():
    assert bench_seam.bare("cthol") == "tol"
    assert bench_seam.bare("chckhy") == "chky"


def test_only_words_that_begin_with_a_gallows_and_have_no_bench_inside_are_taken():
    lines = [[("daiin", "p"), ("cthy", "p"), ("chckhy", "p"), ("ty", "p"), ("tockhy", "p")]]
    starts = bench_seam.starts_of(lines)

    assert [(one.form, one.bench, one.before, one.after) for one in starts] == [("ty", True, "n", "c"), ("ty", False, "y", "t")]


def test_the_first_word_of_a_line_has_no_word_before():
    starts = bench_seam.starts_of([[("tol", "p"), ("daiin", "p")]])

    assert [(one.before, one.after) for one in starts] == [("^", "d")]


def test_a_stratum_where_the_bench_follows_the_seam_stands_above_what_it_expects():
    make = lambda bench, before: bench_seam.Start("ty", "p", bench, before, "d")
    starts = [make(True, "n")] * 8 + [make(False, "n")] * 2 + [make(True, "y")] * 2 + [make(False, "y")] * 8
    seen, expected, z = script.stratified(starts, lambda one: one.form, lambda one: one.before == "n")

    assert (seen, expected) == (8, 5.0) and z > 2.5


def test_in_language_a_the_bench_follows_n_and_is_not_written_first_in_a_line():
    starts = bench_seam.starts_of(bench_seam.manuscript("A"))
    share = lambda sign: sum(one.bench for one in starts if one.before == sign) / sum(one.before == sign for one in starts)

    assert share("n") > 0.8 and share("r") > 0.75
    assert share("^") < 0.05 and share("y") < 0.4
