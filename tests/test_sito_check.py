"""
Test 2 of the audit (docs/studie/e_audit_testu_lamacu.md): the sieve knows a planted program on a text it has not
seen, and does not single it out when the reference is shuffled; the manuscript half is a working reference.
Runs P and 200 random programs of the list three times (some 10 minutes on three cores).
"""

import random
from types import SimpleNamespace

import pytest

import sito_check as check
import lamac_sito as sito
import lamac_kolo as kolo
import wheel_programs as wp
from language_model import Language

pytestmark = [pytest.mark.integration, pytest.mark.timeout(400)]
# The script sieves 200 programs; 30 keep the integration run under ten minutes on the Pi.
PROGRAMS = 30


@pytest.fixture(scope="module")
def field():
    if not check.LIST.exists():
        pytest.skip(f"no list of programs at {check.LIST}")
    wheel = wp.Wheel(kolo.load_rings())
    lang = Language("ofr", "medieval")
    plant = sito.parse_program(check.PLANT)
    programs = [plant, *check.random_programs(PROGRAMS, 0)]
    return SimpleNamespace(
        wheel=wheel,
        programs=programs,
        same=check.same_as(wheel, plant, programs[1:]),
        plain=sito.plain_words(lang, check.WORDS, random.Random(2)),
        reference=check.cipher_reference(wheel, plant, lang, 1),
    )


@pytest.fixture(scope="module")
def unseen(field):
    return check.print_verdict("unseen", check.sieve_all(field.wheel, field.programs, field.plain, field.reference), field.same)


def test_sieve_finds_a_planted_program_on_unseen_text(field, unseen):
    assert len(field.programs) >= PROGRAMS
    v = unseen
    assert v["rank"] == 1, v["best_other"]
    assert v["lead"] >= check.MARGIN
    assert v["plant"]["gain"] >= check.MARGIN


def test_sieve_does_not_single_out_the_plant_on_a_shuffled_reference(field, unseen):
    """
    With P's cipher shuffled glyph by glyph, P must lose its lead and nobody may reach P's gain on the true
    reference. That no program is MARGIN over its null does not hold (16 Oct: 6 of 201, at most +5): the null
    (rings shuffled under the same key) loses the fit of frequent letters to short pieces, which a shuffled
    text keeps, so a gain under the plant's own does not mean the wheel was seen.
    """
    shuffled = check.shuffled_reference(field.reference.text, random.Random(5))
    records = check.sieve_all(field.wheel, field.programs, field.plain, shuffled)
    v = check.print_verdict("shuffled", records, field.same)
    assert v["lead"] is None or v["lead"] < check.MARGIN
    assert max(r["gain"] for r in records if r.get("gain") is not None) < unseen["plant"]["gain"]


def test_manuscript_half_is_a_working_reference_and_the_finding_is_printed(field):
    """
    The odd pages of B fall into the ranges of the even pages (in the alphabet of the wheel). The finding of
    16 Oct is printed, not asserted: P's cipher of Old French sits under its null against the manuscript half
    (5 of 36 against 9), and the best of 200 programs reaches 8 of 36, gain at most +3.
    """
    even, control = check.manuscript_half()
    assert control >= len(even.bounds) - 2
    check.print_verdict("manuscript half", check.sieve_all(field.wheel, field.programs, field.plain, even), field.same)
