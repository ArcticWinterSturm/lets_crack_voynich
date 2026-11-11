"""
box.wheel.ways against the wheel: at a standing of every way the pieces lie under their marks; what left() keeps is
what a search over every choice of ways keeps (knife.chains over one way a word); line 5 of f66r, where the three
qok- words have one way each and pin sheky to the whole item of ring 4.
"""

import random
import itertools

import pytest

from box.wheel import cut
from box.wheel import arcs
from box.wheel import disc
from box.wheel import ways
from box.wheel import knife

LAYOUT = "12|3|4"
RULE = cut.Rule(cut.SIGN, cut.SKIP)
LINE_5 = ("qokeeody", "qokeody", "qokeody", "qokar", "sheky", "qokeeody", "okedy", "kodary")


def spelled(word: str) -> tuple[str, ...]:
    return ("sh", *word[2:]) if word.startswith("sh") else tuple(word)


@pytest.fixture(scope="module")
def wired() -> ways.Wired:
    return ways.Wired(LAYOUT, (1, 2, 2, 0), RULE)


def test_sixteen_wirings_and_no_ring_cut_by_its_own_disc():
    found = ways.wirings(LAYOUT)
    of = knife.disc_of(LAYOUT)

    assert len(found) == 16 and len(set(found)) == 16
    assert all(marked != of[ring] for wiring in found for ring, marked in zip(cut.ROUND_RINGS, wiring))


@pytest.mark.parametrize("wiring", ways.wirings(LAYOUT)[::3])
def test_at_a_standing_of_a_way_its_pieces_lie_under_their_marks(wiring):
    wheel = ways.Wired(LAYOUT, wiring, RULE)
    checked = 0
    for word in ("qokeeody", "qokar", "sheky", "okedy", "dar", "chedy", "kolar"):
        for way in random.Random(1018).sample(found := wheel.ways(spelled(word)), min(len(found), 12)):
            stood = disc.Wheel(LAYOUT, turns=knife.standing(way.stand))
            for index, letters in zip(way.parts, way.pieces):
                part = wheel.parts[index]
                cut_here = {piece.text for piece in cut.pieces(knife.under(stood, part.knife, cut.SIGN), RULE) if piece.kind == part.kind}
                assert "".join(letters) in cut_here, f"{word}: {wheel.describe(way)}"
            assert "".join(sign for letters in way.pieces for sign in letters) == "".join(spelled(word))
            checked += 1
    assert checked > 20


def test_a_wiring_with_both_knives_between_one_pair_of_discs_does_not_write_the_anchors():
    """Ring 1 cut by a mark of disc 2 and ring 4 by a mark of disc 0: qok and eeody would hang on one lead."""
    assert ways.Wired(LAYOUT, (2, 1, 0, 0), RULE).ways(spelled("qokeeody"), 2) == []
    assert len(ways.Wired(LAYOUT, (1, 2, 2, 0), RULE).ways(spelled("qokeeody"), 2)) == 1


@pytest.mark.parametrize("turning", ((1, 2), (2,)))
def test_left_keeps_what_a_search_over_every_choice_of_ways_keeps(wired, turning):
    """Rows of three words of line 5: a way is left exactly when it stands in some row of three ways that chains."""
    for row in (LINE_5[2:5], LINE_5[3:6], ("dar", "qotey", "kolar")):
        rows = [wired.ways(spelled(word), 2) for word in row]
        kept, breaks = ways.left(rows, turning)
        chained = [set(), set(), set()]
        for choice in itertools.product(*[range(len(found)) for found in rows]):
            if knife.chains([(rows[at][index].stand,) for at, index in enumerate(choice)], turning)[0] == 3:
                for at, index in enumerate(choice):
                    chained[at].add(index)
        if any(breaks[1:]):
            assert not chained[0]
            continue
        assert [{index for index, stand in enumerate(found) if stand is not None} for found in kept] == chained


def test_line_5_three_words_of_one_way_pin_sheky_to_the_whole_item_of_ring_4(wired):
    rows = [wired.ways(spelled(word)) for word in LINE_5]
    kept, breaks = ways.left(rows)
    alive = [[(way, stand) for way, stand in zip(found, here) if stand is not None] for found, here in zip(rows, kept)]

    assert [len(found) for found in rows[:3]] == [1, 1, 1] and len(rows[4]) > 20
    assert [len(found) for found in alive[:6]] == [1, 1, 1, 7, 1, 1]
    assert breaks == [True, False, False, False, False, False, True, False]
    assert wired.describe(*alive[4][0]) == "sheky = whole r4 sheky[e]"
    assert wired.describe(*alive[0][0]) == "qok = before r1 qokar[a]  +  eeody = after r4 oteeody[t]"
    assert any(wired.describe(way, stand) == "qok = before r1 qokar[a]  +  ar = after r4 teodar[d]" for way, stand in alive[3])


def test_a_dial_is_one_sign_of_a_ring_under_the_mark_that_cuts_it(wired):
    dials = wired.dials()
    (way,) = wired.ways(tuple("qokeody"))
    on = {dial.text: dial for dial in dials if dial.ring == 1 and dial.item == "qokar"}

    assert len(dials) == sum(len(atoms) for ring in cut.ROUND_RINGS for atoms in cut.ring_atoms(ring, cut.SIGN))
    assert all(sum(lead != knife.ANYWHERE[0] for lead in dial.stand) == 1 for dial in dials), "a dial fixes one lead, the third disc stands anywhere"
    assert ways.set_at([way], on["a"].stand) == [way], "qok of qokar is cut with the mark on its a"
    assert ways.set_at([way], on["q"].stand) == [] and ways.set_at([way], knife.ANYWHERE) == [way]
    assert on["a"].describe() == "r1:39 qokar[3]=a"


def test_the_dial_of_a_text_is_the_mark_on_any_sign_of_that_text(wired):
    dials = wired.dials()
    (alone,) = [dial for dial in dials if dial.ring == 1 and dial.text == "q"]
    on_o = [dial for dial in dials if dial.ring == 1 and dial.text == "o"]
    everywhere = wired.dial_of(1, "o")

    assert wired.dial_of(1, "q") == alone.stand, "ring 1 has q in qokar only"
    assert len(on_o) > 1 and all(knife.met(everywhere, dial.stand) == dial.stand for dial in on_o)
    assert wired.dial_of(1, "no such sign") is None


def test_steps_are_the_turns_of_one_disc_between_two_words(wired):
    first, second = wired.ways(tuple("qokeeody")), wired.ways(tuple("qokeody"))
    holds = lambda turns, angle: any(arcs.holds(one, angle) for one in turns)

    assert all(holds(ways.steps(first, first, turner), 0.0) for turner in range(knife.DISCS)), "no turn brings a word to itself"
    assert ways.steps(first, second, 1) == (), "the mark stays on the a of qokar, so disc 1 cannot be what turned"
    turns = ways.steps(first, second, 2)
    assert turns and holds(turns, 357.0) and not holds(turns, 3.0), "line 5 of f66r: ring 4 on under its mark from one e to the next, one way round only"
    assert all((high - low) % 360 < 7 for low, high in turns), "a turn of at most two signs"


def test_the_sources_of_a_way_are_the_items_its_pieces_are_copied_from(wired):
    (whole,) = [way for way in wired.ways(("t", "ch"), 1)]
    bare = {wired.item(way.parts[0], place) for way in wired.ways(("ch",), 1) for place in wired.sources(way)[0]}

    assert [wired.item(whole.parts[0], place) for place in wired.sources(whole)[0]] == ["r3 tchor"]
    assert bare == {"r3 chedaiin", "r3 chety"}, "a piece is a whole item, its start or its end: ch alone is only the start of an item that begins with it"
    for key, places in knife.cuts(wired.parts[0].knife, wired.rule).items():
        assert arcs.merged([one for lines in places.values() for one in lines]) == knife.reach(wired.parts[0].knife, wired.rule)[key]


def test_a_piece_between_two_marks_lies_between_their_lines_and_holds_the_wheel():
    wheel = ways.Wired(LAYOUT, (1, 2, 2, 0), RULE, between=True)
    plain = ways.Wired(LAYOUT, (1, 2, 2, 0), RULE)
    checked = 0
    for word in (("ch",), ("e", "e"), ("o", "d"), ("a",), tuple("qokar"), tuple("okedy")):
        found = wheel.ways(word)
        assert set(plain.ways(word)) <= set(found), "the pieces of the wiring stay as they were"
        for way in random.Random(1111).sample(middle := [way for way in found if set(way.parts) & set(wheel.middles)], min(len(middle), 12)):
            stood = disc.Wheel(LAYOUT, turns=knife.standing(way.stand))
            for index, letters in zip(way.parts, way.pieces):
                if index in wheel.middles:
                    part = wheel.parts[index]
                    first, second = knife.under(stood, part.knife, cut.SIGN), knife.under(stood, part.other, cut.SIGN)
                    assert first.place == second.place and tuple(atom.text for atom in first.atoms[first.on[1] : second.on[0]]) == letters, wheel.describe(way)
                    assert all(sum((high - low) % 360 for low, high in knife.shadow(way.stand, turner)) < 20 for turner in range(knife.DISCS)), "both leads of the ring are held, so every lead is"
                    checked += 1
    assert checked > 20
    assert {wheel.item(way.parts[0], place) for way in wheel.ways(("ch",), 1) for place in wheel.sources(way)[0]} >= {"r3 tchor", "r1 pchchy", "r3 ofchey", "r1 soefchees"}


def test_the_sign_under_a_mark_is_a_piece_by_itself_when_asked_for():
    wheel = ways.Wired(LAYOUT, (1, 2, 2, 0), RULE, on=True)
    plain = ways.Wired(LAYOUT, (1, 2, 2, 0), RULE)
    lying = [way for way in wheel.ways(("ch",), 1) if wheel.parts[way.parts[0]].kind == cut.ON]
    checked = 0
    for word in (("ch",), ("e",), tuple("qokar"), ("o", "k", "ch", "d", "y")):
        assert set(plain.ways(word)) <= set(wheel.ways(word))
        for way in random.Random(1111).sample(found := wheel.ways(word), min(len(found), 20)):
            stood = disc.Wheel(LAYOUT, turns=knife.standing(way.stand))
            for index, letters in zip(way.parts, way.pieces):
                if wheel.parts[index].kind == cut.ON:
                    assert tuple(atom.text for atom in knife.under(stood, wheel.parts[index].knife, cut.SIGN).through) == letters, wheel.describe(way)
                    checked += 1
    assert checked > 10
    assert {wheel.item(way.parts[0], place) for way in lying for place in wheel.sources(way)[0]} == {"r1 soefchees", "r1 pchchy", "r3 ofchey", "r3 chedaiin", "r3 chety", "r3 tchor"}


def test_further_marks_of_a_disc_cut_a_ring_at_several_places_at_once(wired):
    of = knife.disc_of(LAYOUT)
    special = {marked: tuple(mark for mark in knife.markers() if of[mark.ring] == marked) for marked in (1, 2)}
    wheel = ways.Wired(LAYOUT, (1, 2, 2, 0), RULE, more=special)

    assert len(wheel.parts) == wheel.wired + 3 * (len(special[1]) - 1) + 2 * 3 * (len(special[2]) - 1), "ring 1 under the marks of disc 1, rings 2 and 3 under those of disc 2"
    for word in LINE_5 + ("qokchdy", "chotchy", "okedy"):
        assert wired.writes(spelled(word)) == bool(wired.ways(spelled(word))), word
        assert wheel.writes(spelled(word)) == bool(wheel.ways(spelled(word))), word
        assert set(wired.ways(spelled(word))) <= set(wheel.ways(spelled(word)))
    for way in wheel.ways(spelled("okedy"))[:40]:
        stood = disc.Wheel(LAYOUT, turns=knife.standing(way.stand))
        for index, letters in zip(way.parts, way.pieces):
            part = wheel.parts[index]
            assert "".join(letters) in {piece.text for piece in cut.pieces(knife.under(stood, part.knife, cut.SIGN), RULE) if piece.kind == part.kind}, wheel.describe(way)
