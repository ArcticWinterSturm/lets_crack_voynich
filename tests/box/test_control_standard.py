"""
box.control.standard end to end on a toy family (a unit set per page in front of half the words; the measure the
information of a word's first unit about its page): the plant passes, every standard negative and the null fail
in the plant's frame, a random manuscript gets no "holds"; a measure blind to the setting fails its control.
"""

import math
import random
from collections import Counter

from box import control
from test_control_plant import synthetic_hands

HOLDS = "z >= 3"
SPEC = control.PlantSpec(stride=8, size=2000)
NEGATIVES = control.STANDARD_NEGATIVES


def page_setting(plant: control.Plant, rng: random.Random) -> control.Written:
    """The family's generator: plant W with one unit fixed per page in front of half of the words."""
    unit_of = {page: rng.choice(plant.cipher.letters) for page in plant.base.pages}
    lines = [[(unit_of[page], *w) if rng.random() < 0.5 else w for w in line] for line, page in zip(plant.base.lines, plant.base.pages)]
    return plant.base.with_words("page setting", lines)


def first_unit_mi(text: control.Written, rng: random.Random) -> dict[str, float]:
    return {"mi": mutual_information([(w[0], page) for line, page in zip(text.lines, text.pages) for w in line])}


def last_unit_mi(text: control.Written, rng: random.Random) -> dict[str, float]:
    return {"mi": mutual_information([(w[-1], page) for line, page in zip(text.lines, text.pages) for w in line if len(w) > 1])}


def mutual_information(pairs: list[tuple[str, str]]) -> float:
    n = len(pairs)
    joint, a, b = Counter(pairs), Counter(x for x, _ in pairs), Counter(y for _, y in pairs)
    return sum(c / n * math.log2(c * n / (a[x] * b[y])) for (x, y), c in joint.items())


def toy_run(measure) -> control.Control:
    rule = control.Rule(
        holds=HOLDS,
        checks=control.standard_checks(HOLDS, NEGATIVES, ("words",), plant=0.75, others=0.25),
        power=control.Power(effect="excess", sd="null sd", reference="plant", share=0.25),
        show=("mi", "excess", "z"),
        prediction="the plant passes, the negatives and the null fail, the random manuscript does not hold",
    )
    hands = synthetic_hands()
    run = control.Control("toy", rule, measure, seed=11, spec=SPEC)
    run.header()
    book = control.Book.of(hands, run.rng)
    control.standard(run, SPEC, page_setting, hands, book, NEGATIVES, ("words",), value="mi", null_draws=9, null_kind="pages")
    return run


def test_plant_passes_and_negatives_fail():
    run = toy_run(first_unit_mi)
    verdict = run.verdict()
    assert all(ok for _, ok, _ in verdict.checks), verdict.checks
    plant = [r.values["z"] for r in run.rows if r.name == "plant"]
    assert len(plant) == 4 and min(plant) > 10
    assert verdict.word in ("no", "weak")
    assert {u.unit for u in verdict.units} == {"hand 1", "hand 2", "hand 3"}


def test_a_measure_blind_to_the_plant_fails_its_control():
    verdict = toy_run(last_unit_mi).verdict()
    assert verdict.word == "control failed" and "plant" in verdict.failed


def test_target_mode_measures_in_both_frames():
    def distance(data, rng):
        text, target = data
        a = Counter(u for w in text.tokens() for u in w)
        b = Counter(u for w in target.tokens() for u in w)
        units = set(a) | set(b)
        na, nb = sum(a.values()), sum(b.values())
        return {"d": sum(abs(a[u] / na - b[u] / nb) for u in units)}

    checks = control.standard_checks("d <= 0.1", ("blind",), (), plant=1.0, others=0.0, target=True)
    rule = control.Rule(holds="d <= 0.1", checks=checks, power=None, show=("d",), prediction="toy")
    hands = synthetic_hands()
    run = control.Control("toy target", rule, distance, seed=3, spec=SPEC)
    run.header()
    control.standard(run, SPEC, lambda plant, rng: plant.base, hands, control.Book.of(hands, run.rng), ("blind",), (), target=True)
    names = {r.name for r in run.rows}
    assert names == {"plant [plant frame]", "blind [plant frame]", "blind [manuscript frame]"}
    assert all(ok for _, ok, _ in run.verdict().checks)
