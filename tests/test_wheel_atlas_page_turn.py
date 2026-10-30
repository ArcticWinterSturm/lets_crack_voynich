import random
from box.wheel import atlas
from analysis.kolo import wheel_atlas as wa
from analysis.kolo import wheel_atlas_rules as rules
from analysis.kolo import wheel_atlas_page_turn as turn


def test_delta_mask_is_a_subset_of_the_row_deltas_and_the_same_as_the_rules():
    wheel = atlas.load_wheel()
    index = atlas.PieceIndex(wheel)
    relations = rules.Relations(wheel)
    run = wa.decompose(atlas.word_readings(("qokal",), False), index, backward=False, letters=True)
    deltas = rules.delta_mask(run.kept, index, relations)
    found = dict(rules.rules_of(run.kept, index, relations))
    assert deltas <= set(rules.ROW_DELTAS)
    assert deltas == {k for k in rules.ROW_DELTAS if f"row delta {k:+d}" in found}


def test_score_pages_takes_the_best_common_delta():
    admits = {"a": frozenset({1, 2}), "b": frozenset({2}), "c": frozenset({3})}
    pages = {("1", "p"): ["a", "b", "c"] * 5, ("1", "q"): ["c"] * 3}
    scores = turn.score_pages(pages, admits)
    assert ("1", "q") not in scores
    n, share, k = scores[("1", "p")]
    assert (n, k) == (15, 2) and abs(share - 10 / 15) < 1e-9


def test_dealt_keeps_page_sizes_and_the_multiset_of_tokens():
    pages = {("1", "p"): ["a", "b", "c"], ("2", "q"): ["d", "e"]}
    out = turn.dealt(pages, random.Random(1))
    assert [len(v) for v in out.values()] == [3, 2]
    assert sorted(t for v in out.values() for t in v) == ["a", "b", "c", "d", "e"]
