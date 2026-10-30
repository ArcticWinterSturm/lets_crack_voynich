from types import SimpleNamespace

from box.language import i_tokens
from analysis.stranka import i_state_mark as ism


def page(name: str, lines: list[str]) -> SimpleNamespace:
    words = [[SimpleNamespace(written=w) for w in line.split()] for line in lines]
    return SimpleNamespace(name=name, paragraphs=[words])


def test_tokens_take_the_number_of_i_and_blank_it_in_the_key():
    text = [page("f1r", ["daiin okal qokain dain chol", "aiiin s?ain otaiin"])]
    got = [(t.key, t.value, t.pos, t.inner, t.first_line) for t in i_tokens.tokens_of(text)]
    assert got == [
        ("da·n", 2, 0, False, True),
        ("qoka·n", 1, 1, True, True),
        ("da·n", 1, 2, True, True),
        ("a·n", 3, 0, False, False),
        ("ota·n", 2, 1, False, False),
    ]


def test_d_rule_checks_line_08_only():
    d = ism.rules()["D"]
    assert {c.name for c in d.checks} == {"K1 0.8", "K2"}
    assert d.power.reference == "line 0.8"


def test_k1_04_moves_a_only_and_keeps_the_power_on_02():
    plain, moved = ism.rules(), ism.rules(k1_04=True)
    assert {c.name for c in moved["A"].checks} == {"K1 0.4", "K2"}
    assert moved["A"].power.reference == "page 0.2"
    assert moved["A"].changes.startswith("K1 moved to the plant 0.4 after the look")
    assert moved["B"] == plain["B"] and moved["D"] == plain["D"]
    assert plain["A"].changes == ism.STREAMS_CHANGES and moved["A"].changes.endswith(ism.STREAMS_CHANGES)
