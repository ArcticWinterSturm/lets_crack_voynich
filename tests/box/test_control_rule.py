"""
box.control: the rule fixed before the run cannot be rewritten after a look, the checks read their rows as the
summary says, the power is computed from the null's sd, and a "no" without power comes out "weak".
"""

import math
import dataclasses

import pytest

from box import control
from box import sources
from box.control.run import normal_cdf
from box.control.rule import verify_header

RULE = control.Rule(
    holds="z >= 3",
    checks=(control.Check("plant", "plant", "z >= 3", "at least 0.9"), control.Check("garbled", "garbled", "z >= 3", "at most 0.1")),
    power=control.Power(effect="excess", sd="sd", reference="plant", share=0.5),
    show=("excess", "z"),
    prediction="plant passes, garbled fails",
)


def echo(data, rng):
    return data


def started(rule=RULE) -> control.Control:
    run = control.Control("test", rule, echo, seed=1)
    run.header()
    return run


def row(excess: float, sd: float) -> dict:
    return {"excess": excess, "sd": sd, "z": excess / sd}


def test_condition_parses_and_judges():
    assert control.Condition("z >= 3").holds(3.0)
    assert not control.Condition("z >= 3").holds(math.nan)
    neg = control.Condition("|null mean| <= 0.01")
    assert neg.absolute and neg.key == "null mean" and neg.value({"null mean": -0.02}) == 0.02
    with pytest.raises(ValueError):
        control.Condition("z is big")


def test_summaries():
    rows = [{"z": z} for z in (1, 4, 5, 6, 7)]
    assert control.Check("a", "x", "z >= 3").judge(rows)[0]
    assert not control.Check("a", "x", "z >= 3", "every").judge(rows)[0]
    assert control.Check("a", "x", "z >= 3", "at least 0.8").judge(rows)[0]
    assert not control.Check("a", "x", "z >= 3", "at most 0.1").judge(rows)[0]
    with pytest.raises(ValueError):
        control.Check("a", "x", "z >= 3", "mostly")


def test_rule_is_frozen():
    with pytest.raises(dataclasses.FrozenInstanceError):
        RULE.holds = "z >= 2"
    with pytest.raises(dataclasses.FrozenInstanceError):
        RULE.checks[0].condition = "z >= 0"


def test_nothing_is_measured_before_the_header():
    run = control.Control("test", RULE, echo, seed=1)
    with pytest.raises(ValueError, match="register the rule first"):
        run.candidate("plant", "t", row(1, 0.1))


def test_a_rule_swapped_after_the_header_is_refused():
    run = started()
    run.candidate("plant", "t", row(1, 0.1))
    run._rule = dataclasses.replace(RULE, holds="z >= 0")
    with pytest.raises(ValueError, match="changed after it was registered"):
        run.verdict()


def test_header_carries_the_hash_and_an_edit_is_caught():
    run = control.Control("test", RULE, echo, seed=1)
    header = run.header("box.sources: none")
    assert verify_header(header) == run.sha
    assert run.sha == control.Control("test", RULE, echo, seed=1).sha
    assert run.sha != control.Control("test", dataclasses.replace(RULE, holds="z >= 2"), echo, seed=1).sha
    with pytest.raises(ValueError, match="does not match its hash"):
        verify_header(header.replace('"holds": "z >= 3"', '"holds": "z >= 2"'))


def test_the_registration_carries_the_sources_and_a_new_alphabet_is_a_new_registration():
    run = control.Control("test", RULE, echo, seed=1)
    assert run.registration["sources"] == sources.fingerprint() and run.registration["sources"]["alphabet"] == sources.CANON.describe()
    before = sources.Alphabet(sh_bench=True, ch_bench=True, sh_letters=sources.alphabet.SH_BEFORE_26OCT, bench="split")
    old = control.Control("test", RULE, echo, seed=1, alphabet=before)
    assert old.registration["sources"]["alphabet"].endswith("sh bench s|r|d, ch e e") and old.sha != run.sha
    bench = control.Control("test", RULE, echo, seed=1, alphabet=sources.BENCH_BEFORE_7NOV)
    assert bench.sha not in (run.sha, old.sha)
    assert control.Control("test", RULE, echo, seed=1, alphabet=sources.RS_HOOK).sha != run.sha


def test_post_hoc_rows_never_enter_a_check():
    run = started()
    for k in range(10):
        run.candidate("plant", f"t{k}", row(1, 0.1))
        run.candidate("garbled", f"t{k}", row(0, 0.1))
    run.post_hoc("garbled", "late", row(5, 0.1))
    run.manuscript("hand 1", row(1, 0.1))
    verdict = run.verdict()
    assert [ok for _, ok, _ in verdict.checks] == [True, True]
    assert verdict.word == "holds"
    assert "(post hoc)" in run.report(verdict)


def test_power_from_the_null_sd():
    run = started()
    for k in range(5):
        run.candidate("plant", f"t{k}", row(0.2, 0.01))
        run.candidate("garbled", f"t{k}", row(0.0, 0.01))
    run.manuscript("strong", row(0.0, 0.01))
    run.manuscript("blurred", row(0.0, 0.1))
    power, seen, share = run.power_at(run.rows[-2])
    assert power == pytest.approx(normal_cdf(0.1 / 0.01 - 3))
    assert seen == pytest.approx((3 + 0.8416212) * 0.01, rel=1e-5)
    assert share == pytest.approx(seen / 0.2)
    words = {u.unit: u.word for u in run.verdict().units}
    assert words == {"strong": "no", "blurred": "weak"}
    assert run.verdict().word == "undecided"


def test_no_power_declared_gives_weak_not_no():
    run = started(dataclasses.replace(RULE, power=None))
    for k in range(5):
        run.candidate("plant", f"t{k}", row(0.2, 0.01))
        run.candidate("garbled", f"t{k}", row(0.0, 0.01))
    run.manuscript("hand 1", row(0.0, 0.01))
    assert run.verdict().word == "weak"


def test_a_failed_check_is_the_verdict():
    run = started()
    for k in range(5):
        run.candidate("plant", f"t{k}", row(0.2, 0.01))
        run.candidate("garbled", f"t{k}", row(0.2, 0.01))
    run.manuscript("hand 1", row(0.2, 0.01))
    verdict = run.verdict()
    assert verdict.word == "control failed" and verdict.failed == ["garbled"]
