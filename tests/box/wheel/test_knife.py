"""
box.wheel.knife against the wheel: a mark on one disc as the line that cuts a ring on another. What reach() promises
(this piece at these mutual turns of the two discs) is tried the other way round: the discs are turned there, the
line of the mark is laid over the ring and box.wheel.cut says what it cuts. Line 5 of f66r (I290) without a thread:
the beak vo of ring 3 on the a of qokar and the beak v of ring 1 on oteeody, at one turn. A wheel of three discs:
the discs stood where stands() says cut the word, turned() against every standing of a grid, and the same line 5 with
only the innermost disc turning between the words.
"""

import random
import itertools
from dataclasses import replace

import pytest

from box.wheel import cut
from box.wheel import disc
from box.wheel import arcs
from box.wheel import knife

RULES = tuple(cut.Rule(cut.SIGN, under) for under in (cut.BEFORE, cut.AFTER, cut.SKIP))
TURNING = tuple(layout for layout in disc.LAYOUTS if "|" in layout)
TWO_DISCS = tuple(layout for layout in TURNING if layout.count("|") == 1)
THREE_DISCS = tuple(layout for layout in TURNING if layout.count("|") == 2)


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


@pytest.mark.parametrize("layout", THREE_DISCS)
def test_three_discs_stood_where_stands_says_cut_the_word(layout):
    """Drawn programs of two parts: at standing() of every Stand both pieces lie under their marks on the real wheel."""
    rule = cut.Rule(cut.SIGN, cut.SKIP)
    rng = random.Random(1013)
    blades = knife.knives(layout, knife.markers())
    tried = 0
    for _ in range(600):
        first, second = rng.choice(blades), rng.choice(blades)
        (head, kind_a), (tail, kind_b) = rng.choice(list(knife.reach(first, rule))), rng.choice(list(knife.reach(second, rule)))
        program = (knife.Part(first, kind_a), knife.Part(second, kind_b))
        for stand in knife.stands(layout, program, head + tail, rule):
            wheel = disc.Wheel(layout, turns=knife.standing(stand))
            texts = [{piece.text for piece in cut.pieces(knife.under(wheel, part.knife, cut.SIGN), rule) if piece.kind == part.kind} for part in program]
            assert any(a + b == "".join(head + tail) for a in texts[0] for b in texts[1]), f"{program[0].describe()} + {program[1].describe()} at {wheel.describe()}"
            tried += 1
    assert tried > 300


def test_a_stand_is_of_three_discs_and_two_different_discs():
    rule = RULES[0]
    with pytest.raises(ValueError, match="three discs"):
        knife.stand_of("12|34", knife.Part(knife.Knife(marker("v", 1, 0), 4), cut.AFTER), ("y",), rule)
    with pytest.raises(ValueError, match="one disc"):
        knife.stand_of("1|2|34", knife.Part(knife.Knife(marker("v", 3, 20), 4), cut.AFTER), ("y",), rule)
    with pytest.raises(ValueError, match="items"):
        knife.reach(knife.Knife(marker("v", 1, 0), 4), rule, (1.0, 2.0))
    assert knife.stand_of("1|2|34", knife.Part(knife.Knife(marker("v", 1, 0), 4), cut.AFTER), ("q", "q"), rule) is None


def drawn_stand(rng: random.Random) -> knife.Stand:
    """A Stand whose arcs end on multiples of four degrees: one or two of the three leads tied, the rest free."""
    drawn = lambda: arcs.merged([(low, low + rng.choice((4, 8, 12, 40))) for low in rng.sample(range(0, 360, 4), rng.choice((1, 2, 3)))])
    tied = rng.sample(range(3), rng.choice((1, 2, 2, 3)))
    return tuple(drawn() if index in tied else arcs.WHOLE for index in range(3))


def holds(stand: knife.Stand, first: float, second: float) -> bool:
    """Whether the wheel with discs 1 and 2 turned by `first` and `second` stands in the Stand."""
    leads = (second - first, second, first)
    return all(any(arcs.holds(one, lead % 360) for one in found) for found, lead in zip(stand, leads))


@pytest.mark.parametrize("turning", ((1, 2), (0, 1, 2), (2,)))
def test_turned_against_every_standing_of_a_grid(turning):
    """
    Rows of three drawn words. The arcs end on multiples of 4, so the standings are whole cells (a square of 4 by 4
    degrees cut along its diagonal) and each holds a point of the grid (disc 1 at odd degrees, disc 2 at even + 0.5):
    by cells of 4 degrees of the kept lead the grid is exact. What turned() holds is what the grid reaches with at
    most one disc turned between two words, and chains() counts the row.
    """
    rng = random.Random(1014)
    grid = [(first, second) for first in range(1, 360, 2) for second in [0.5 + step for step in range(0, 360, 2)]]
    kept = {0: lambda point: int((point[1] - point[0]) % 360 // 4), 1: lambda point: int(point[1] // 4), 2: lambda point: int(point[0] // 4)}
    cells = lambda found: {cell for cell in range(90) if any(arcs.holds(one, 4 * cell + 2) for one in found)}
    followed = 0
    for _ in range(25):
        words = [tuple(drawn_stand(rng) for _ in range(rng.choice((1, 2)))) for _ in range(3)]
        here = {point for point in grid if any(holds(stand, *point) for stand in words[0])}
        before = knife.held(words[0], turning)
        length = 0
        for found in words[1:]:
            if not here:
                break
            length += 1
            for turner in turning:
                assert {kept[turner](point) for point in here} == cells(before[turner])
            reached = {turner: {kept[turner](point) for point in here} for turner in turning}
            here = {point for point in grid if any(holds(stand, *point) for stand in found) and any(kept[turner](point) in reached[turner] for turner in turning)}
            before = knife.turned(before, found)
            assert bool(here) == any(before.values())
        length += bool(here)
        followed += length == 3
        assert knife.chains(words, turning)[0] == length
    assert 3 < followed < 25


LINE_5 = ("qokeeody", "qokeody", "qokeody", "qokar", "sheky", "qokeeody", "okedy", "kodary")


def test_line_5_on_three_discs_only_the_innermost_disc_turns():
    """
    12|3|4, the sign under the mark left out: vo of ring 3 stays on the a of qokar (ring 1) and ring 4 turns under
    the beak v of ring 1: qokeeody, qokeody, qokeody (t, e of oteeody under the beak) and qokar (d of teodar), four
    words of the line in a row with one disc turned between them. With the innermost disc held they do not follow.
    """
    rule = cut.Rule(cut.SIGN, cut.SKIP)
    program = (knife.Part(knife.Knife(marker("v", 3, 20), 1), cut.BEFORE), knife.Part(knife.Knife(marker("v", 1, 0), 4), cut.AFTER))
    words = [knife.stands("12|3|4", program, ("sh", *word[2:]) if word.startswith("sh") else tuple(word), rule) for word in LINE_5]

    assert [bool(found) for found in words] == [True] * 7 + [False], "two free turns write most words; only the row tells"
    assert knife.chains(words) == [4, 3, 2, 1, 1, 1, 1, 0]
    assert knife.chains(words, turning=(2,)) == [4, 3, 2, 1, 1, 1, 1, 0], "disc 2 alone turns: the lead of discs 0 and 1 is kept"
    assert knife.chains(words, turning=(1,)) == [1, 2, 1, 1, 1, 1, 1, 0], "disc 1 alone turns: the beak of ring 1 stays on one sign of ring 4"

    lead, written = knife.most_held(words, 2)
    assert written == [True, True, True, True, False, True, False, False], "ring 3 set once: five words of the line"
    assert knife.most_held(words, 1)[1].count(True) == 2 and knife.most_held([(), ()], 2) == (None, [False, False])

    under = []
    for found in words[:4]:
        wheel = disc.Wheel("12|3|4", turns=knife.stood(found[0], 2, lead))
        assert wheel.turns[1] == pytest.approx(lead, abs=1e-3), "discs 0 and 1 stand as set: ring 3 is turned by that lead"
        under.append([(crossing.item.text, crossing.through[0].text) for crossing in (knife.under(wheel, part.knife, cut.SIGN) for part in program)])
    assert [first for first, _ in under] == [("qokar", "a")] * 4
    assert [second for _, second in under] == [("oteeody", "t"), ("oteeody", "e"), ("oteeody", "e"), ("teodar", "d")]


@pytest.mark.parametrize("layout", THREE_DISCS)
def test_between_different_pairs_of_discs_the_place_of_a_marker_changes_no_chain(layout):
    """
    Two parts between different pairs of discs: moving either marker along its disc turns every standing by the
    same amount, so the words written and the chains are the same as before. Between one pair they are not.
    """
    rule = cut.Rule(cut.SIGN, cut.AFTER)
    rng = random.Random(1015)
    of = knife.disc_of(layout)
    blades = knife.knives(layout, knife.markers())
    pair = lambda blade: frozenset((of[blade.ring], of[blade.marker.ring]))
    apart = [(first, second) for first, second in itertools.product(blades[::5], blades[::7]) if pair(first) != pair(second)]
    compared = 0
    for first, second in rng.sample(apart, 12):
        (_, kind_a), (_, kind_b) = rng.choice(list(knife.reach(first, rule))), rng.choice(list(knife.reach(second, rule)))
        heads, tails = [letters for letters, kind in knife.reach(first, rule) if kind == kind_a], [letters for letters, kind in knife.reach(second, rule) if kind == kind_b]
        row = [rng.choice(heads) + rng.choice(tails) for _ in range(40)]
        program = (knife.Part(first, kind_a), knife.Part(second, kind_b))
        elsewhere = tuple(knife.Part(knife.Knife(replace(part.knife.marker, angle=rng.uniform(0, 360)), part.knife.ring), part.kind) for part in program)
        real = knife.chains([knife.stands(layout, program, word, rule) for word in row])
        assert real == knife.chains([knife.stands(layout, elsewhere, word, rule) for word in row])
        compared += max(real) > 1
    assert compared > 3


def test_a_marker_lies_on_a_sign_where_lying_says():
    """12|3|4: the beak vo of ring 3 set on d of the row (any of its four) and on the a of qokar, checked on the wheel."""
    beak = marker("v", 3, 20)
    on_row = knife.Knife(beak, 2)
    leads = knife.lying(on_row, "d")

    assert len(leads) == 4
    for one in leads:
        wheel = disc.Wheel("12|3|4").rotate(1, -arcs.middle(one))
        crossing = knife.under(wheel, on_row, cut.SIGN)
        assert [atom.text for atom in crossing.through] == ["d"]
    stand = knife.stand_from("12|3|4", on_row, leads)
    assert stand[0] == arcs.WHOLE and stand[1] == arcs.WHOLE and len(stand[2]) == 4
    assert knife.lying(on_row, "q") == ()

    rule = cut.Rule(cut.SIGN, cut.SKIP)
    program = (knife.Part(knife.Knife(beak, 1), cut.BEFORE), knife.Part(knife.Knife(marker("v", 1, 0), 4), cut.AFTER))
    (qokeody,) = knife.stands("12|3|4", program, tuple("qokeody"), rule)
    assert knife.shadow(knife.met(qokeody, stand), 0), "vo on d of the fourth quarter is where it lies on the a of qokar"
