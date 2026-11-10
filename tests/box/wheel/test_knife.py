"""
box.wheel.knife against the wheel: a mark on one disc as the line that cuts a ring on another. What reach() promises
(this piece at these mutual turns of the two discs) is tried the other way round: the discs are turned there, the
line of the mark is laid over the ring and box.wheel.cut says what it cuts. Line 5 of f66r (I290) without a thread:
the beak vo of ring 3 on the a of qokar and the beak v of ring 1 on oteeody, at one turn.
"""

import random

import pytest

from box.wheel import cut
from box.wheel import disc
from box.wheel import arcs
from box.wheel import knife

RULES = tuple(cut.Rule(cut.SIGN, under) for under in (cut.BEFORE, cut.AFTER, cut.SKIP))
TURNING = tuple(layout for layout in disc.LAYOUTS if "|" in layout)
TWO_DISCS = tuple(layout for layout in TURNING if layout.count("|") == 1)


def marker(text: str, ring: int, place: int) -> knife.Marker:
    (found,) = [one for one in knife.markers((text,), (ring,)) if one.place == place]
    return found


def stood(layout: str, blade: knife.Knife, lead: float) -> disc.Wheel:
    """A wheel of the layout with the disc of the knife's ring turned `lead` ahead of the marker's disc."""
    wheel = disc.Wheel(layout)
    of = knife.disc_of(layout)
    if of[blade.ring]:
        return wheel.rotate(of[blade.ring], lead)
    return wheel.rotate(of[blade.marker.ring], -lead)


def test_the_special_signs_and_the_beaks_are_markers_at_their_middles():
    marks = knife.markers()

    assert {one.text for one in marks} == set(knife.SPECIAL)
    assert sum(one.ring in (3, 4) for one in marks) == 9 and sum(one.ring in (1, 2) for one in marks) == 27
    beak = marker("v", 1, 0)
    item = cut.items(1)[0]
    assert item.start < beak.angle < item.end
    assert knife.markers(("v",), (1,), point=0.0)[0].angle == pytest.approx(item.start)
    assert marker("v", 3, 20).item == "vo" and marker("v", 1, 3).item == "vs", "the beak of vo and vs is their v"
    assert marker("v", 3, 20).describe() == "v r3:20 (of vo)"
    with pytest.raises(ValueError):
        knife.markers(point=1.5)


@pytest.mark.parametrize("layout", TURNING)
def test_a_knife_cuts_a_ring_of_another_disc_only(layout):
    of = knife.disc_of(layout)
    blades = knife.knives(layout, knife.markers())

    assert blades
    assert all(of[blade.ring] != of[blade.marker.ring] for blade in blades)
    assert len(blades) == sum(of[ring] != of[one.ring] for one in knife.markers() for ring in cut.ROUND_RINGS)


@pytest.mark.parametrize("rule", RULES, ids=lambda rule: rule.under)
@pytest.mark.parametrize("layout", TURNING)
def test_the_discs_turned_where_reach_says_put_that_piece_under_the_mark(layout, rule):
    """Every eleventh piece of every seventh knife: at the middle of each arc of the lead the core cuts that piece."""
    blades = knife.knives(layout, knife.markers())[::7]
    checked = 0
    for blade in blades:
        for (letters, kind), leads in list(knife.reach(blade, rule).items())[::11]:
            for one in leads:
                wheel = stood(layout, blade, arcs.middle(one))
                assert knife.lead(wheel, blade) == pytest.approx(arcs.middle(one))
                found = {(piece.text, piece.kind) for piece in cut.pieces(knife.under(wheel, blade, cut.SIGN), rule)}
                assert ("".join(letters), kind) in found, f"{blade.describe()} lead {arcs.middle(one):.2f}"
                checked += 1
    assert checked > 50


@pytest.mark.parametrize("rule", RULES, ids=lambda rule: rule.under)
def test_what_lies_under_the_mark_at_any_turn_is_in_its_reach(rule):
    """The other direction, 12|34: at 300 drawn turns everything the core cuts under a mark is promised at that lead."""
    rng = random.Random(1011)
    blades = knife.knives("12|34", knife.markers())
    for _ in range(300):
        blade = rng.choice(blades)
        wheel = disc.Wheel("12|34").rotate(1, rng.uniform(0, 360))
        here = knife.lead(wheel, blade)
        promised = knife.reach(blade, rule)
        for piece in cut.pieces(knife.under(wheel, blade, cut.SIGN), rule):
            key = (tuple(atom.text for atom in knife.under(wheel, blade, cut.SIGN).atoms[piece.atoms[0] : piece.atoms[1]]), piece.kind)
            assert any(arcs.holds(one, here) for one in promised[key]), f"{blade.describe()} {piece.text} at lead {here:.3f}"


def test_line_5_of_f66r_without_a_thread_two_beaks_at_one_turn():
    """
    12|34, the sign under the mark left out: with the beak vo of ring 3 on the a of qokar (ring 1) the beak v of
    ring 1 lies on oteeody (ring 4). qok + eeody while v is on t, qok + eody while it is on the first e, qok + ody on
    the second, all inside the three degrees of that one a.
    """
    rule = cut.Rule(cut.SIGN, cut.SKIP)
    program = (knife.Part(knife.Knife(marker("v", 3, 20), 1), cut.BEFORE), knife.Part(knife.Knife(marker("v", 1, 0), 4), cut.AFTER))
    spans = {word: knife.writes("12|34", program, tuple(word), rule) for word in ("qokeeody", "qokeody", "qokody", "qokar")}

    assert all(len(spans[word]) == 1 for word in ("qokeeody", "qokeody", "qokody")) and spans["qokar"] == ()
    lows = [spans[word][0][0] for word in ("qokody", "qokeody", "qokeeody")]
    highs = [spans[word][0][1] for word in ("qokody", "qokeody", "qokeeody")]
    assert lows == sorted(lows) and highs[-1] - lows[0] < 3.0
    assert highs[0] == pytest.approx(lows[1]) and highs[1] == pytest.approx(lows[2])

    for word, taken in (("qokeeody", "t"), ("qokeody", "e"), ("qokody", "e")):
        wheel = disc.Wheel("12|34").rotate(1, arcs.middle(spans[word][0]))
        outer = knife.under(wheel, program[0].knife, cut.SIGN)
        inner = knife.under(wheel, program[1].knife, cut.SIGN)
        assert outer.item.text == "qokar" and [atom.text for atom in outer.through] == ["a"]
        assert inner.item.text == "oteeody" and [atom.text for atom in inner.through] == [taken]


def test_turns_are_for_two_discs_and_two_different_discs():
    rule = RULES[0]
    with pytest.raises(ValueError, match="two discs"):
        knife.turns("1|2|34", knife.Part(knife.Knife(marker("v", 1, 0), 4), cut.AFTER), ("y",), rule)
    with pytest.raises(ValueError, match="one disc"):
        knife.turns("12|34", knife.Part(knife.Knife(marker("v", 1, 0), 2), cut.AFTER), ("y",), rule)
    with pytest.raises(ValueError):
        knife.Part(knife.Knife(marker("v", 1, 0), 4), "middle")


@pytest.mark.parametrize("layout", TWO_DISCS)
def test_a_word_is_written_where_both_its_parts_are_cut(layout):
    """A program of two parts on a wheel of two discs: at the middle of every arc of writes() both pieces lie under their marks."""
    rule = cut.Rule(cut.SIGN, cut.AFTER)
    rng = random.Random(1012)
    blades = knife.knives(layout, knife.markers())
    tried = 0
    for _ in range(4000):
        first, second = rng.choice(blades), rng.choice(blades)
        (head, kind_a), (tail, kind_b) = rng.choice(list(knife.reach(first, rule))), rng.choice(list(knife.reach(second, rule)))
        program = (knife.Part(first, kind_a), knife.Part(second, kind_b))
        for one in knife.writes(layout, program, head + tail, rule):
            wheel = disc.Wheel(layout).rotate(1, arcs.middle(one))
            texts = [{piece.text for piece in cut.pieces(knife.under(wheel, part.knife, cut.SIGN), rule) if piece.kind == part.kind} for part in program]
            assert any(a + b == "".join(head + tail) for a in texts[0] for b in texts[1])
            tried += 1
    assert tried > 20
