import math
import random
import numpy as np
from box import sources
from analysis.lavice import bench_event as be


def triple(stratum: str, benched: bool, step: float) -> be.Triple:
    values = [0.0] * len(be.STATS)
    values[be.STATS.index("step")] = step
    return be.Triple(("hand", "f1r", stratum), benched, False, tuple(values))


def token(written: str) -> be.Token:
    return be.Token(written, (), ())


def test_tokens_take_the_bench_and_the_class_from_the_registered_parsers():
    assert token("qockhy").benched and token("qockhy").kind == "B"
    assert not token("qokeey").benched and token("qokeey").kind == "H"
    assert token("daiin").kind == "N"


def test_contrast_is_bench_minus_plain_without_nan():
    values = np.array([[1.0, math.nan], [0.0, 2.0], [0.5, 4.0]])
    labels = np.array([True, False, False])
    out = be.contrast(values, labels)
    assert out[0] == 0.75 and math.isnan(out[1])


def test_balanced_keeps_only_strata_with_both_kinds():
    triples = [triple("a", True, 0), triple("a", False, 0), triple("b", True, 0)]
    assert [t.stratum[2] for t in be.balanced(triples)] == ["a", "a"]


def test_measure_finds_a_planted_window_and_not_an_empty_one():
    rng = random.Random(1)
    planted = [triple(f"s{k}", b, float(b)) for k in range(40) for b in (True, False)]
    flat = [triple(f"s{k}", b, rng.random()) for k in range(40) for b in (True, False)]
    assert be.measure(planted, random.Random(2))["step z"] > 5
    assert abs(be.measure(flat, random.Random(3))["step z"]) < 3.5
    assert {"alike", "same z", "ring excess", "half sd", "bench", "strata"} <= set(be.measure(planted, random.Random(4)))


def test_the_machine_turns_after_a_bench_only():
    rng = random.Random(5)
    assert be.turned("turn 90", 300.0, 1, rng) == (30.0, 1)
    assert be.turned("no turn", 300.0, 3, rng) == (300.0, 3)
    assert be.turned("ring", 300.0, 3, rng)[1] in (1, 4)


def test_plant_keeps_the_layout_and_the_class_of_every_slot():
    words = {"qockhy": token("qockhy"), "qokeey": token("qokeey"), "daiin": token("daiin")}
    kinds = {w.kind: ([w.written], [1]) for w in words.values()}
    near = {(w.kind, None, 10): ([w.written], [1]) for w in words.values()}
    vocab = be.Vocab(words, kinds, near, 1.0)
    base = be.Text("hand", [[words["daiin"], words["qockhy"], words["qokeey"]]] * 3, ["f1r"] * 3, [0, 0, 1])
    out, missed = be.plant(base, vocab, "turn 90", random.Random(6))
    assert [[t.kind for t in line] for line in out.lines] == [[t.kind for t in line] for line in base.lines]
    assert out.pages == base.pages and 0 <= missed <= 1


def test_a_whole_item_lies_on_its_measured_arc():
    angles = be.Angles()
    found = angles.of("daiin", False)
    item = next(i for i in sources.wheel.glyphs(3) if i.text == "daiin")
    assert set(found.ring.tolist()) == {3} and math.isclose(found.weight.sum(), 1.0)
    assert any((m - item.start) % 360 <= (item.end - item.start) % 360 for m in found.mid)
