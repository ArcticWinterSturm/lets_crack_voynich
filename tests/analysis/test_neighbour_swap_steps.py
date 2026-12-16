import random

from analysis.slovo import neighbour_swap_steps as nss


def token(*readings: tuple[str, ...], locus: str = "f1r.1") -> nss.Token:
    return nss.Token(tuple(readings), 1, locus)


def test_one_swap_between_otar_and_okar():
    assert nss.align_units(("o", "t", "ar"), ("o", "k", "ar"), 1) == (1, (("t", "k"),))


def test_qokedy_after_otedy_is_a_q_put_in_and_t_to_k():
    assert nss.align_units(("o", "t", "e", "d", "y"), ("q", "o", "k", "e", "d", "y"), 2) == (2, (("t", "k"),))


def test_over_the_limit_is_not_similar():
    assert nss.align_units(("o", "t", "ar"), ("q", "k", "al"), 1) is None
    assert nss.align_units(("o", "t", "e", "d", "y"), ("o", "t", "e", "d", "y", "e", "e", "y"), 2) is None


def test_places_of_the_row_and_the_step_of_t_and_k():
    places, letters = nss.row_places()
    assert {u: places[u] for u in "oldrktfpye"} == {"o": 1, "l": 2, "d": 3, "r": 4, "k": 7, "t": 11, "f": 9, "p": 9, "y": 15, "e": 16}
    assert letters[12] == "s" and letters[4] == "r"
    alignment = nss.Alignment(1, ("o", "t", "ar"), ("o", "k", "ar"), (("t", "k"),))
    assert nss.pair_shifts(alignment, places) == [13]
    assert nss.pair_shifts(alignment.reversed(), places) == [4]


def test_swaps_off_the_row_have_no_shift():
    places, _ = nss.row_places()
    alignment = nss.Alignment(2, ("q", "o", "k", "al"), ("s", "o", "t", "ar"), (("q", "s"), ("k", "t"), ("al", "ar")))
    assert nss.pair_shifts(alignment, places) == [4]
    tally = nss.Tally()
    tally.add(alignment, places)
    assert (tally.on_row, tally.off_row, tally.multi) == (1, 2, 0)


def test_deletion_variants():
    assert nss.deletion_variants(("a", "b", "c"), 1) == {("a", "b", "c"), ("b", "c"), ("a", "c"), ("a", "b")}
    assert len(nss.deletion_variants(("a", "b", "c", "d", "e"), 2)) == 1 + 5 + 10


def test_similar_types_finds_both_orders_and_drops_the_same_word():
    otar, okar = token(("o", "t", "ar")), token(("o", "k", "ar"))
    same = token(("s", "e", "e", "o", "l"), ("e", "s", "e", "o", "l"))
    other = token(("e", "s", "e", "o", "l"))
    sims = nss.similar_types(nss.PageText("f1r", [[otar, okar, same, other]]))
    assert sims[otar.readings, okar.readings].swaps == (("t", "k"),)
    assert sims[okar.readings, otar.readings].swaps == (("k", "t"),)
    assert (same.readings, other.readings) not in sims


def test_neighbours_leave_out_the_edges_and_the_parts():
    words = [token(("o", "t", "ar")), token(("o", "t", "ar")), token(("o", "k", "ar")), token(("o", "t", "ar")), token(("o", "k", "ar"))]
    page = nss.PageText("f1r", [words])
    pairs = nss.neighbour_pairs(page, nss.similar_types(page))
    assert len(pairs) == 2
    split = words[:2] + [nss.Token(words[2].readings, 2, "f1r.1")] + words[3:]
    page = nss.PageText("f1r", [split])
    assert len(nss.neighbour_pairs(page, nss.similar_types(page))) == 0


def test_null_a_keeps_the_seam_and_leaves_out_neighbours():
    a, b, c, d = (token(r) for r in (("o", "t", "ar"), ("e", "d", "ar"), ("o", "k", "ar"), ("y", "y", "y")))
    page = nss.PageText("f1r", [[d, a, b, c, d]])
    pool = nss.null_a_pool(page, nss.similar_types(page))
    assert [p.swaps for p in pool] == [(("t", "k"),)]
    page = nss.PageText("f1r", [[d, a, d, c, d]])
    assert nss.null_a_pool(page, nss.similar_types(page)) == []


def test_null_a_does_not_use_a_seam_across_a_drawing():
    a, before, b, edge = (token(r) for r in (("o", "t", "ar"), ("e", "d", "ar"), ("o", "k", "ar"), ("y", "y", "y")))
    split_b = nss.Token(b.readings, 2, b.locus)
    split_edge = nss.Token(edge.readings, 2, edge.locus)
    split = nss.PageText("f1r", [[edge, a, edge], [edge, before, split_b, split_edge]])
    assert nss.null_a_pool(split, nss.similar_types(split)) == []

    same_part = nss.PageText("f1r", [[edge, a, edge], [edge, before, b, edge]])
    assert [p.swaps for p in nss.null_a_pool(same_part, nss.similar_types(same_part))] == [(("t", "k"),)]


def test_the_planted_step_moves_units_by_four_along_the_row():
    places, letters = nss.row_places()
    rng = random.Random(1)
    for _ in range(50):
        word = ("q", "o", "k", "e", "d", "y")
        moved = nss.stepped(word, rng, places, letters, (), ())
        shifts = [(places[y] - places[x]) % nss.RING for x, y in zip(word, moved) if x != y]
        assert shifts and set(shifts) == {nss.STEP}


def test_coherence_is_zero_for_one_pair_of_letters_and_positive_for_a_fixed_step():
    places, _ = nss.row_places()
    one, step = nss.Tally(), nss.Tally()
    for _ in range(20):
        one.add(nss.Alignment(1, ("o", "t", "ar"), ("o", "k", "ar"), (("t", "k"),)), places)
    for x, y in (("k", "t"), ("o", "v"), ("d", "k"), ("e", "d"), ("y", "l")):
        for _ in range(4):
            step.add(nss.Alignment(1, (x,), (y,), ((x, y),)), places)
    kappa = nss.coherence([one, step], places, nss.row_permutations())
    assert abs(kappa[0]) < 1e-12
    assert kappa[1] > 0.5
