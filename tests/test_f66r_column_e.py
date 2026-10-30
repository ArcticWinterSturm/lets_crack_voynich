import random
from types import SimpleNamespace

from box.score import page_sigma
from box.language import i_tokens
from analysis.stranka import f66r_column_e as fce


def lines_by_sign(values_by_sign: dict[str, list[list[int]]]) -> list[fce.Line]:
    out = []
    for sign, lines in values_by_sign.items():
        for k, values in enumerate(lines):
            out.append(fce.Line(sign, f"{sign}.{k}", tuple(("ol", v) for v in values)))
    return out


def test_i_item_is_the_key_and_value_of_i_state_mark():
    words = "daiin okal qokain dain chol aiiin otaiin".split()
    page = SimpleNamespace(name="f1r", paragraphs=[[[SimpleNamespace(written=w) for w in words]]])
    assert [page_sigma.i_item(w) for w in words if page_sigma.i_item(w)] == [(t.key, t.value) for t in i_tokens.tokens_of([page])]


def test_measure_finds_a_strong_column_and_not_a_flat_one():
    base = fce.Baseline({"ol": 1.0}, {"ol": [0, 1, 2, 3]})
    strong = lines_by_sign({s: [[v, v, v + 1], [v + 1, v + 1, v]] for s, v in zip("abcdef", (0, 2, 0, 2, 0, 2))})
    flat = lines_by_sign({s: [[0, 1, 2], [2, 1, 0]] for s in "abcdef"})
    assert fce.measure((strong, base), random.Random(1))["z"] >= 3
    got = fce.measure((flat, base), random.Random(1))
    assert got["signs"] == 6 and got["lines"] == 12 and not got["z"] >= 3


def test_measure_leaves_out_signs_beside_one_line():
    base = fce.Baseline({"ol": 1.0}, {"ol": [0, 1, 2]})
    lines = lines_by_sign({"a": [[0], [1]], "b": [[2], [1]], "c": [[0]]})
    assert fce.measure((lines, base), random.Random(1))["lines"] == 4
    assert fce.measure((lines, base), random.Random(1), min_lines=1)["lines"] == 5


def test_plant_keeps_the_keys_and_the_range_of_the_key():
    base = fce.Baseline({"ol": 1.0, "dy": 0.5}, {"ol": [0, 1, 2], "dy": [0, 1]})
    lines = [fce.Line("a", "a.0", (("ol", 1), ("dy", 0))), fce.Line("b", "b.0", (("ol", 2),))]
    for strength in (0.0, 8.0):
        planted = fce.plant(lines, base, strength, 0.5, random.Random(3))
        assert [[k for k, _ in line.items] for line in planted] == [["ol", "dy"], ["ol"]]
        assert all(min(base.values[k]) <= v <= max(base.values[k]) for line in planted for k, v in line.items)


def test_shift_moves_by_the_whole_and_a_coin():
    rng = random.Random(0)
    moved = [fce.shift(1, 0.25, 0, 9, rng) for _ in range(4000)]
    assert set(moved) == {1, 2} and 0.2 < sum(m == 2 for m in moved) / len(moved) < 0.3
    assert fce.shift(1, -3.0, 0, 9, rng) == 0


def test_f66r_lines_carry_the_signs_of_paper():
    signed = fce.f66r_signed_lines()
    assert len(signed) == 32
    assert (signed[0][0], signed[0][1]) == ("y", "f66r.50")
    assert [s for s, _, _ in signed].count("d") == 4


def test_f49v_lines_carry_the_sign_before_them():
    signed = fce.f49v_signed_lines()
    assert len(signed) == 26
    assert [(s, locus) for s, locus, _ in signed[:2]] == [("f", "f49v.2"), ("o", "f49v.4")]


def test_rule_checks_the_realistic_plant_and_the_dealt_text():
    rule = fce.rule("e")
    assert {(c.name, c.candidates) for c in rule.checks} == {("K1", "plant 1.0"), ("K2", "0 dealt")}
    assert rule.power.reference == "plant 1.0"
