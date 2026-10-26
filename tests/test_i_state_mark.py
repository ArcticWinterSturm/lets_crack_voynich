from types import SimpleNamespace

import i_state_mark as ism


def page(name: str, lines: list[str]) -> SimpleNamespace:
    words = [[SimpleNamespace(written=w) for w in line.split()] for line in lines]
    return SimpleNamespace(name=name, paragraphs=[words])


def test_tokens_take_the_number_of_i_and_blank_it_in_the_key():
    text = [page("f1r", ["daiin okal qokain dain chol", "aiiin s?ain otaiin"])]
    got = [(t.key, t.value, t.pos, t.inner, t.first_line) for t in ism.tokens_of(text)]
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
