"""
Tests of section_common.py and section_run.py. Run from data/ with the paths of section_run.py:
    timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest ../workbench/b0/2026-12-07_usek/ -q
"""

import json
import functools
import collections
import dataclasses

import numpy as np

import section_run
import anchor_common as anchor
import section_common as section
from box.battery import many_to_one
from box.battery import additive_key

TALL = anchor.Axis("sum", "near", False, "tall")
QUICK = many_to_one.Budget(restarts=2, heats=30, moves=20, hot=6.0, cold=0.3, kicks=3, kick=3, sweeps=20)
STAGES = additive_key.Stages(classes=None, fits=2000, polish=2)


@functools.cache
def special() -> section.Cut:
    return section.manuscript("special", 3, "paragraph")


@functools.cache
def hand() -> section.Cut:
    return section.manuscript("hand 2", 3, "paragraph")


def test_special_is_fifteen_blocks_and_five_paragraphs_split_by_sections():
    cut = special()
    assert [sum(s.page == page for s in cut.sections) for page in range(3)] == [15, 2, 3]
    assert "".join(cut.sections[2].sign) == "qor"
    assert (cut.sections[2].with_o, cut.sections[2].signed) == (7, 8)
    assert (cut.sections[15].with_o, cut.sections[15].signed) == (13, 13)
    assert cut.sections[16].with_o == 0
    assert list(cut.learning()[:4]) == [True, False, True, False]
    assert sum(len(run) for run in cut.runs(True)) + sum(len(run) for run in cut.runs(False)) == len(cut.text.labels())
    assert all(len(set(cut.of_word()[run])) == 1 for run in cut.runs(False)[:7])


def test_hands_split_by_pages_and_grains_cover_the_same_words():
    cut = hand()
    assert cut.split == "pages"
    assert [s.page % 2 == 0 for s in cut.sections] == list(cut.learning())
    words = len(cut.text.labels())
    for grain in ("line", "page"):
        other = section.manuscript("hand 2", 3, grain)
        assert sum(s.size for s in other.sections) == words
        assert other.text.pages == cut.text.pages
    assert len(section.manuscript("hand 2", 3, "page").sections) == 3


def test_sign_of_is_the_rule_of_the_inserted_o():
    assert section.sign_of(("q", "o", "k", "e", "o", "d", "y")) == 1
    assert section.sign_of(("q", "o", "k", "e", "e", "d", "y")) == 0
    assert section.sign_of(("q", "o", "k", "o", "d", "y")) == -1
    assert section.sign_of(("d", "aiin")) == -1


def test_given_states_follow_the_signs():
    cut = special()
    half = section.given_state(cut, section.Setting("o_regime", sign="half"), TALL, None)
    some = section.given_state(cut, section.Setting("o_regime", sign="any"), TALL, None)
    assert half.mode[2] == 1 and half.mode[0] == 0 and half.mode[15] == 1 and half.mode[16] == 0
    assert (some.mode >= half.mode).all() and some.mode.sum() > half.mode.sum()
    place = section.given_state(cut, section.Setting("sign_place"), TALL, None)
    assert place.shift[0] == anchor.row_places()["r"]
    order = np.arange(17)[::-1]
    assert section.given_state(cut, section.Setting("sign_place"), TALL, order).shift[0] == order[place.shift[0]]
    regime = section.given_state(cut, section.Setting("sign_regime"), TALL, None)
    assert regime.mode[15] == section.SIGN_MODES["p"] and regime.mode[0] == 0


def test_parts_fold_the_shift_into_the_anchor_and_the_mode_into_the_adjustment():
    cut = hand()
    words = section.Words(cut, TALL, None)
    seen = int(np.flatnonzero(~words.bare)[0])
    plain = words.parts(seen, 0, 0)
    moved = words.parts(seen, 5, 1)
    assert moved[0] == ("anchor", (plain[0][1] + 5) % 17)
    assert [part[1] for part in moved[1:]] == [1, 1, 1] and [part[1] for part in plain[1:]] == [0, 0, 0]
    assert [part[2] for part in moved[1:]] == [part[2] for part in plain[1:]]
    bare = int(np.flatnonzero(words.bare)[0])
    assert words.parts(bare, 5, 0)[0] == ("bare", 5)


def test_nulls_keep_what_they_say():
    cut = hand()
    rng = np.random.default_rng(1)
    labels = cut.text.labels()
    turned = section.null_cut(cut, "sections", "paragraph", rng)
    assert turned.sections == cut.sections
    assert turned.text.labels() != labels
    at = 0
    for page in cut.text.pages:
        size = sum(len(line) for line in page)
        assert collections.Counter(turned.text.labels()[at : at + size]) == collections.Counter(labels[at : at + size])
        at += size
    signs = section.null_cut(cut, "signs", "paragraph", rng)
    assert signs.text == cut.text
    assert sorted(s.sign for s in signs.sections) == sorted(s.sign for s in cut.sections)
    assert [s.size for s in signs.sections] == [s.size for s in cut.sections]
    assert [s.sign for s in signs.sections] != [s.sign for s in cut.sections]


def test_plant_reads_back_by_its_own_rule_and_tables_differ():
    cut = hand()
    counts = collections.Counter(cut.text.labels())
    classes = sorted(counts, key=lambda label: (-counts[label], repr(label)))
    weights = np.array([counts[label] for label in classes], dtype=float)
    shares = np.exp2(section.latin_model("latin").uni)
    places, _, _ = section.plant_key(classes, weights, TALL, 2, shares, np.random.default_rng(2))
    assert places.shape == (2, len(classes))
    assert weights[places[0] != places[1]].sum() / weights.sum() > 0.5

    plant = section.planted(cut, TALL, section.Setting("shift"), "latin", 0.0, 1)
    assert plant.cut.sections == cut.sections
    assert len(plant.truth) == len(cut.text.labels())
    assert len(set(plant.state.shift)) > 3
    plain = section.planted(cut, TALL, section.Setting(), "latin", 0.0, 1)
    assert not plain.state.shift.any() and not plain.state.mode.any()


def test_settings_hit_takes_one_turn_of_the_row_and_the_names_of_modes():
    cut = hand()
    count = len(cut.sections)
    rng = np.random.default_rng(3)
    truth = section.State(rng.integers(0, 17, count), rng.integers(0, 2, count))
    found = section.State((truth.shift + 4) % 17, 1 - truth.mode)
    assert section.settings_hit(found, truth, cut, section.Setting("shift")) == (1.0, 1.0)
    assert section.settings_hit(found, truth, cut, section.Setting("regime", modes=2)) == (1.0, 1.0)
    found.shift[~cut.learning()] += 1
    assert section.settings_hit(found, truth, cut, section.Setting("shift")) == (1.0, 0.0)


def test_reader_finds_planted_shifts_on_three_pages():
    cut = hand()
    setting = section.Setting("sign_shift", sign="char")
    plant = section.planted(cut, TALL, setting, "latin", 0.0, 1)
    model = section.latin_model("latin")
    found = section.read(plant.cut, TALL, setting, model, np.random.default_rng(4), budget=QUICK, stages=STAGES)
    assert section.letters_back(found, plant.truth) > 0.8
    assert len(found.letters) == len(cut.runs(False))


def test_cells_have_distinct_names_and_views_need_their_units():
    cells = section_run.plant_cells()
    assert len({cell.name for cell in cells}) == len(cells)
    assert all(cell.unit != "hand 2" for cell in cells if cell.setting.kind == "o_regime")
    assert section_run.Cell.of(json_like(cells[0])) == cells[0]
    crossed = next(cell for cell in cells if cell.planted is not None)
    assert section_run.Cell.of(json_like(crossed)) == crossed
    assert "sections" in section_run.nulls_of(cells[0]) and "signs" not in section_run.nulls_of(cells[0])
    assert section_run.nulls_of(next(c for c in cells if c.setting.kind == "none")) == ("line", "adjust", "r2_order")
    assert all(len(units) for _, _, _, units in section_run.views())


def json_like(cell: section_run.Cell) -> dict:
    return json.loads(json.dumps(dataclasses.asdict(cell)))
