"""
Tests of pair_common.py. Run from the repository:
    W=workbench/b0; PYTHONPATH=scripts:$W/2026-11-25_poradi:$W/2026-12-04_kmen:$W/2026-12-05_homofon:$W/2026-12-07_kotva:$W/2026-12-07_spoj:$W/2026-12-07_disky:$W/2026-12-08_vynech:$W/2026-12-08_qok:$W/2026-12-08_dvojice timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest $W/2026-12-08_dvojice -q
"""

import numpy as np
import pytest

import pair_common as pair
from box.battery import stem_runs
from box.battery import edit_digits
from box.control import streams
from box.plaintext import folded17


def units(word: str) -> tuple[str, ...]:
    return tuple(word.split())


def small() -> pair.Halved:
    """Two pages of two lines; the word `x` is not decomposed."""
    first = ("a", "b", "a", None, "c", "a", "b", "b", "a", "c")
    second = ("1", "2", "3", None, "4", "5", "6", "7", "8", "9")
    page = np.array([0, 0, 0, 0, 0, 1, 1, 1, 1, 1])
    line = np.array([0, 0, 0, 0, 0, 1, 1, 1, 2, 2])
    return pair.Halved("small", 2, first, second, page, line)


def test_the_split_by_the_stem_is_the_stem_and_the_edit_of_the_component():
    word = units("q o k e e d y")
    assert pair.halves(word, "stem") == (("k", "y"), edit_digits.Edit("qo", 2, "dy"))


def test_the_split_by_the_head_puts_the_prefix_on_either_side():
    word = units("q o k e e d y")
    assert pair.halves(word, "head_p1") == (("q", "o", "k"), ("e", "e", "d", "y"))
    assert pair.halves(word, "head_p2") == (("k",), (("q", "o"), ("e", "e", "d", "y")))
    assert pair.halves(units("q o k ar"), "head_p1") == (("q", "o", "k", "ar"), ())


def test_the_mask_decomposes_only_a_known_stem_with_a_masked_end():
    assert pair.halves(units("q o k e e o d y"), "mask") == (("q", "o", "k"), ("e", "e", "o", "d", "y"))
    assert pair.halves(units("q o k ar"), "mask") == (("q", "o", "k"), ("ar",))
    assert pair.halves(units("sh e k y"), "mask") is None
    assert pair.halves(units("q o k"), "mask") is None
    with pytest.raises(ValueError):
        pair.halves(units("q o k"), "other")


def test_the_mask_is_the_one_of_the_probe_it_was_copied_from():
    qok_mask = pytest.importorskip("qok_mask")
    assert pair.STEMS == qok_mask.STEMS and pair.MASKED == qok_mask.MASKED and pair.A_FAMILY == qok_mask.A_FAMILY
    spelled = {"".join(end) for end in pair.mask_ends() if end[0] not in pair.A_FAMILY}
    assert spelled == set(qok_mask.forms(qok_mask.MASKED, qok_mask.ANY))
    for word in ("q o k e e o d y", "o t e d y", "ch e y", "d aiin", "l k e e y", "sh o l"):
        found = qok_mask.split(units(word))
        mine = pair.halves(units(word), "mask")
        if mine is not None:
            assert ("".join(mine[0]), mine[1]) == (found.stem, found.units)


def test_the_anchor_is_not_taken_from_the_y_of_the_ending():
    assert pair.anchor_head(("ch", "y")) == ("ch",)
    assert pair.anchor_head(("y",)) == ("y",)
    assert stem_runs.anchor(pair.anchor_head(("ch", "y")), "first") == stem_runs.BARE
    assert stem_runs.anchor(pair.anchor_head(("k", "y")), "last") == stem_runs.row_places()["k"]


def test_cut_drops_the_tall_sign_that_opens_a_paragraph_and_merge_drops_the_inserted_o():
    plain = pair.manuscript("f66r+f57r", 2, False, False)
    cut = pair.manuscript("f66r+f57r", 2, True, False)
    merged = pair.manuscript("f66r+f57r", 2, False, True)
    at = plain.loci.index("f57r.6")
    assert plain.units[at][0] == "t" and cut.units[cut.loci.index("f57r.6")] == plain.units[at][1:]
    assert len(cut) + cut.settings == len(plain)
    ends = [found for found in plain.units if found[-4:] == ("e", "o", "d", "y")]
    assert ends and not any(found[-4:] == ("e", "o", "d", "y") for found in merged.units)


def test_the_null_line_keeps_the_words_whole_and_the_edges_of_lines():
    text = small()
    null = pair.null_text(text, "line", np.random.default_rng(1))
    for line in np.unique(text.line):
        mine = np.flatnonzero(text.line == line)
        assert sorted(
            zip(map(str, np.array(null.first, dtype=object)[mine]), map(str, np.array(null.second, dtype=object)[mine]))
        ) == sorted(
            zip(map(str, np.array(text.first, dtype=object)[mine]), map(str, np.array(text.second, dtype=object)[mine]))
        )
        assert null.first[mine[0]] == text.first[mine[0]] and null.first[mine[-1]] == text.first[mine[-1]]


def test_the_null_adjust_deals_second_halves_within_a_first_half_and_a_page():
    text = small()
    null = pair.null_text(text, "adjust", np.random.default_rng(2))
    assert null.first == text.first
    for page in (0, 1):
        for stem in ("a", "b", "c"):
            mine = [at for at in range(len(text)) if text.page[at] == page and text.first[at] == stem]
            assert sorted(null.second[at] for at in mine) == sorted(text.second[at] for at in mine)
    assert null.second[3] is None


def test_the_null_halves_moves_the_second_halves_on_by_one_decomposed_word_of_the_page():
    text = small()
    null = pair.null_text(text, "halves", np.random.default_rng(3))
    assert null.first == text.first
    assert null.second == ("4", "1", "2", None, "3", "9", "5", "6", "7", "8")
    with pytest.raises(ValueError):
        pair.null_text(text, "r2_order", np.random.default_rng(3))


def test_the_rows_of_the_wheel_give_two_letters_a_word_and_a_place_of_its_own_to_a_bare_stem():
    first = (("k", "y"), ("ch", "y"), ("sh",), ("ch", "y"))
    second = tuple(edit_digits.Edit("", number, "y") for number in (1, 2, 1, 1))
    text = pair.Halved("wheel", 2, first, second, np.array([0, 0, 0, 1]), np.array([0, 0, 0, 1]))
    rows, params = pair.wheel_rows(text, pair.Axis("B", "stem", "12", "tall"), text.learning())
    place = stem_runs.row_places()["k"]
    bare = pair.PLACES + 1
    assert params == bare + 2 + 2
    assert rows[0].tolist() == [[place, pair.ZERO_PARAM], [place, bare + 2]]
    assert rows[1].tolist() == [[bare, pair.ZERO_PARAM], [bare, bare + 3]]
    assert rows[2, 0, 0] == bare + 1 and rows[3].tolist() == rows[1].tolist()[:1] + [[bare, bare + 2]]
    turned, _ = pair.wheel_rows(text, pair.Axis("B", "stem", "21", "tall"), text.learning())
    assert turned[0].tolist() == rows[0].tolist()[::-1]
    single, _ = pair.wheel_rows(text, pair.Axis("K", rule="tall"), text.learning())
    assert single.shape == (4, 1, 2) and single[0, 0].tolist() == [place, bare + 2]


def test_a_plant_of_two_letters_is_written_with_the_words_of_the_text_and_its_truth_is_read_by_its_own_key():
    shape = pair.manuscript("hand 2", 3, False, False)
    axis = pair.Axis("A", "stem", "21")
    plant = pair.planted(shape, axis, "latin", 0.0, 1)
    assert set(plant.text.units) <= set(shape.units) and len(plant.text) == len(shape)
    text = pair.halved(plant.text, axis.split)
    truth = np.concatenate(plant.truth).reshape(-1, 2)
    for column, labels in ((1, text.first), (0, text.second)):
        letter: dict = {}
        for label, wrote in zip(labels, truth[:, column]):
            assert letter.setdefault(label, wrote) == wrote
    plain = folded17.plain("latin", 6, 500 + 1511 % 6000)
    assert truth.reshape(-1)[:6].tolist() == plain.tolist()


def test_the_reader_of_two_free_maps_reads_its_plant_on_twelve_pages():
    shape = pair.manuscript("hand 2", 12, False, False)
    axis = pair.Axis("A", "stem", "12")
    plant = pair.planted(shape, axis, "latin", 0.0, 1)
    model = folded17.trained("latin", folded17.held_out_text("latin"))
    found = pair.read(pair.halved(plant.text, axis.split), axis, model, streams.np_rng(1, "test"))
    assert pair.letters_back(found, plant.truth) > 0.7
    assert found.order > 0.25 and found.every.shape == (len(shape), 2)
