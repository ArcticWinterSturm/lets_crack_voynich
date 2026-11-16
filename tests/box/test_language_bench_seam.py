"""
box.language.bench_seam: the sieve of the bench at the start of a word.
"""

import sys
import random
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

from box.language import bench_seam


def test_the_manuscript_passes_in_both_languages():
    for which in ("A", "B"):
        assert bench_seam.passes(bench_seam.profile_of(bench_seam.manuscript(which))), which


def test_the_manuscript_with_its_words_shuffled_does_not_pass():
    rng = random.Random(1)
    lines = bench_seam.manuscript("A")

    assert not any(bench_seam.passes(bench_seam.profile_of(bench_seam.shuffled(lines, rng))) for _ in range(5))


def test_benches_drawn_by_the_rule_pass_and_stop_passing_when_shuffled():
    rng = random.Random(2)
    planted = bench_seam.planted(bench_seam.manuscript("B"), rng)
    profile = bench_seam.profile_of(planted)

    assert bench_seam.passes(profile) and 0.75 < profile.high_share < 0.92 and profile.first_share < 0.06
    assert not bench_seam.passes(bench_seam.profile_of(bench_seam.shuffled(planted, rng)))


def test_a_text_too_small_does_not_pass():
    lines = [[("daiin", "p"), ("cthy", "p")], [("ty", "p"), ("oky", "p"), ("ty", "p")]]

    assert not bench_seam.passes(bench_seam.profile_of(lines))


def test_the_profile_counts_by_the_sign_before():
    lines = [[("daiin", "p"), ("cthy", "p"), ("ty", "p")], [("ty", "p"), ("dar", "p"), ("tol", "p"), ("dal", "p"), ("cthol", "p")]]
    profile = bench_seam.profile_of(lines)

    assert (profile.high_benched, profile.high_plain) == (1, 1)
    assert (profile.low_benched, profile.low_plain) == (0, 1)
    assert (profile.first_benched, profile.first_plain) == (0, 1)
    assert (profile.other_benched, profile.other_plain) == (1, 0)
