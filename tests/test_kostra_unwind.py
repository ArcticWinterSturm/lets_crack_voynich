import sys
import math
import random
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import kostra_unwind  # noqa: E402


def word(first: str, last: str) -> list[tuple[str, ...]]:
    return [(first,), (last,)]


def test_continuity_too_few_pairs_is_undetermined():
    lines = [[word("a", "b"), word("c", "d")] for _ in range(10)]
    assert kostra_unwind.continuity(lines, random.Random(1)) == 0.0


def test_continuity_short_shuffles_left_out_of_the_null():
    # 60 pairs as unwound, but a shuffle that moves the unparsed word into the middle loses the pair: most shuffles fall under 50
    rng = random.Random(2)
    lines = [[word(rng.choice("ab"), rng.choice("ab")), word(rng.choice("ab"), rng.choice("ab")), None] for _ in range(60)]
    z = kostra_unwind.continuity(lines, random.Random(3))
    assert math.isfinite(z)


def test_continuity_running_text_stands_above_shuffles():
    rng = random.Random(4)
    lines = []
    for _ in range(80):
        letters = [rng.choice("abcd") for _ in range(7)]
        lines.append([word(letters[i], letters[i + 1]) for i in range(6)])
    assert kostra_unwind.continuity(lines, random.Random(5)) > 3


def test_close_only_drops_the_weak_configurations():
    data = {
        "branches": {
            "vword_e1": {
                "controls": {"seams": {"s1": {"passed": False}, "s2": {"passed": True}}},
                "steps": {
                    "3": {"pf_rs_s1_strip": {"close": True}, "pf_rs_s1_keep": {"close": False}, "pf_rs_s2_strip": {"close": False}},
                    "4": {"impossible": "no"},
                },
            }
        }
    }
    assert kostra_unwind.standing_of(data) == {("vword_e1", "3"): {"pf_rs_s1_strip", "pf_rs_s1_keep"}}
    assert kostra_unwind.standing_of(data, close_only=True) == {("vword_e1", "3"): {"pf_rs_s1_strip"}}


def test_parts_cover_the_configurations_once_with_seams_together():
    from types import SimpleNamespace

    todo = [("vword_e1", SimpleNamespace(seam_name=f"s{j % 3}"), f"c{j}") for j in range(10)]
    parts = [kostra_unwind.part_of(todo, f"{i}/3") for i in (1, 2, 3)]
    assert sorted(name for part in parts for _, _, name in part) == sorted(name for _, _, name in todo)
    assert [len({sk.seam_name for _, sk, _ in part}) for part in parts] == [1, 2, 2]


def test_v2_stands_out_only_below_every_null():
    nulls = [(4.0 + j / 100, 0.9) for j in range(19)]
    assert kostra_unwind.verdict_v2((3.9, 1.0), nulls)["stands_out"]
    assert not kostra_unwind.verdict_v2((4.05, 1.0), nulls)["stands_out"]


def test_max_statistic_compares_the_best_of_each_null_wheel():
    configs = [{"bits": 3.0, "null_bits": [3.5, 2.9, 3.6]}, {"bits": 3.2, "null_bits": [3.1, 3.3, 3.4]}]
    real, nulls, p = kostra_unwind.max_statistic(configs)
    assert (real, nulls) == (3.0, [3.1, 2.9, 3.4])
    assert p == 0.5
