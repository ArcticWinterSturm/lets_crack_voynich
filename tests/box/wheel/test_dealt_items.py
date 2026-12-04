"""
box.wheel.dealt_items: the items of a ring dealt among its places, the marks kept, the arcs of the places kept.
"""

import os
import sys
import random
import subprocess
import collections
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))

from box.wheel import cut
from box.wheel import knife
from box.wheel import dealt_items


def arc(item) -> tuple[float, float]:
    return round(item.start, 6), round(item.end, 6)


def test_a_dealt_ring_keeps_its_items_its_places_and_arcs_and_its_marks_where_drawn():
    drawn = {ring: cut.items(ring) for ring in (3, 4)}
    dealt = dealt_items.dealt_rings(drawn, random.Random(5))

    for ring in (3, 4):
        assert collections.Counter(item.text for item in dealt[ring]) == collections.Counter(item.text for item in drawn[ring])
        assert [item.place for item in dealt[ring]] == [item.place for item in drawn[ring]]
        assert [arc(item) for item in dealt[ring]] == [arc(item) for item in drawn[ring]]
        marks = [k for k, item in enumerate(drawn[ring]) if dealt_items.holds_mark(item, knife.SPECIAL)]
        assert marks, "rings 3 and 4 hold marks"
        assert all(dealt[ring][k] == drawn[ring][k] for k in marks)
        assert [item.text for item in dealt[ring]] != [item.text for item in drawn[ring]]


def texts_of(rings: dict) -> collections.Counter:
    return collections.Counter(item.text for items in rings.values() for item in items)


def test_pooled_rings_trade_items_and_keep_how_many_each_holds():
    drawn = {ring: cut.items(ring) for ring in (3, 4)}
    dealt = dealt_items.dealt_rings(drawn, random.Random(5), pooled=True)

    assert {ring: len(items) for ring, items in dealt.items()} == {ring: len(items) for ring, items in drawn.items()}
    assert texts_of(dealt) == texts_of(drawn)
    assert all(item.ring == ring for ring, items in dealt.items() for item in items)
    assert collections.Counter(item.text for item in dealt[3]) != collections.Counter(item.text for item in drawn[3])


def test_matched_rings_deal_an_item_only_onto_the_place_of_an_item_of_as_many_signs():
    drawn = {ring: cut.items(ring) for ring in (1, 3, 4)}
    dealt = dealt_items.dealt_rings(drawn, random.Random(5), matched=True)

    def signs(item) -> int:
        return len(cut.atoms_of(item, cut.SIGN))

    for ring in (1, 3, 4):
        assert [signs(item) for item in dealt[ring]] == [signs(item) for item in drawn[ring]]
        assert collections.Counter(item.text for item in dealt[ring]) == collections.Counter(item.text for item in drawn[ring])
    assert any([item.text for item in dealt[ring]] != [item.text for item in drawn[ring]] for ring in (1, 3, 4))


def test_an_item_laid_onto_a_place_spans_its_arc_and_keeps_the_order_of_its_glyphs():
    items = cut.items(3)
    long_, short = max(items, key=lambda item: len(item.glyphs)), min(items, key=lambda item: len(item.glyphs))
    laid = dealt_items.laid_onto(long_, short)

    assert arc(laid) == arc(short)
    assert laid.place == short.place and laid.text == long_.text
    starts = [(glyph.start - laid.start) % 360 for glyph in laid.glyphs]
    assert starts == sorted(starts)


def test_install_refuses_a_process_that_has_cut_the_wheel():
    cut.items(3)
    with pytest.raises(ValueError, match="cut in this process already"):
        dealt_items.install(1)


def test_install_at_source_refuses_a_process_that_has_cut_the_wheel():
    cut.items(3)
    with pytest.raises(ValueError, match="cut in this process already"):
        dealt_items.install_at_source(1)


def test_install_at_source_deals_the_wheel_the_thread_and_the_envelope_read():
    program = (
        "from box.wheel import dealt_items\n"
        "dealt_items.install_at_source(5, matched=True)\n"
        "from box.wheel import cut\n"
        "from box.wheel import thread\n"
        "from box.sources import wheel\n"
        "assert [item.text for item in cut.items(1)] == [item.text for item in wheel.glyphs(1)]\n"
        "assert [item.text for item in thread.glyph_items(1)] == [item.text for item in cut.items(1)]\n"
        "from box.wheel import envelope\n"
        "whole = {where.place: where.item for found in envelope.index().values() for where in found if where.ring == 1 and where.whole}\n"
        "assert [whole[place] for place in sorted(whole)] == [item.text for item in cut.items(1)]\n"
        "print('|'.join(item.text for item in cut.items(1)))\n"
        "print('|'.join(item.text for item in cut.items(2)))\n"
    )
    scripts = str(Path(__file__).resolve().parents[3] / "scripts")
    found = subprocess.run(
        [sys.executable, "-c", program], capture_output=True, text=True, check=True, env={**os.environ, "PYTHONPATH": scripts}
    )
    dealt_ring, row = found.stdout.strip().splitlines()[-2:]

    drawn = [item.text for item in cut.items(1)]
    assert dealt_ring.split("|") != drawn
    assert sorted(dealt_ring.split("|")) == sorted(drawn)
    assert row.split("|") == [item.text for item in cut.items(2)]
