"""
The tests of tests/box/test_sources_parity.py that ran archived modules, moved out in phase 1b of the refactor (frozen, not collected).
"""

import corpus
import fingerprints as fp
import f66r_figure as leaf
import f66r_wheel_match as match
from figures import f66r_signs
from canon_alphabet import unit_readings

from box import sources
from box.sources import paths


def test_units_and_readings_before_26oct_are_the_old_canon_and_fingerprints():
    before = sources.Alphabet(sh_letters=sources.alphabet.SH_BEFORE_26OCT)
    for word in sources.pages("zl", hands="1", alphabet=before).words()[:3000]:
        assert word.units == tuple(unit_readings(word.written))
        assert word.readings() == fp.readings(tuple(corpus.glyphs_of(word.written, False)), alphabet="units")


def test_f66r_blocks_are_the_groups_of_f66r_wheel_match():
    with paths.in_data():
        rows = leaf.read_rows()
        on_paper, by_height = match.groups_on_paper(rows), f66r_signs.groups_of_signs(rows)
    assert [len(b.signs) for b in sources.f66r.blocks("paper")] == [len(g) for g in on_paper]
    assert [len(b.signs) for b in sources.f66r.blocks("height")] == [len(g) for g in by_height]
