import pytest
from facts import FACTS
from facts import score
from facts import reference_texts

pytestmark = pytest.mark.integration

TEXTS = reference_texts()


@pytest.mark.parametrize("half", ["Voynich B 1st", "Voynich B 2nd"])
def test_every_fact_holds_on_both_halves_of_voynich_b(half):
    failed = {name: value for name, (value, ok) in score(TEXTS[half]).items() if not ok}
    assert not failed


def test_plain_italian_fails_most_facts():
    passed = [name for name, (_, ok) in score(TEXTS["Italian plain"]).items() if ok]
    assert len(passed) <= len(FACTS) - 9, passed
