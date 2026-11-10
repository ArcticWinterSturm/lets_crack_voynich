"""
box.wheel.cut and box.wheel.arcs: the one place that says what a line crosses on the wheel and what it cuts out.

Four kinds of test, none of them a snapshot of the module's own output:
  made-up spans    a layout with round numbers, where every answer can be read off by hand;
  the scan         what lies over what on the parchment, read by eye off images/teorie/f57v_strips_q1, q2, q4.jpg
                   (10 Nov 2026) and off his notes on the wheel;
  the whole wheel  properties that must hold for every glyph, every gap and every rule;
  turning          a turned disc carries its items with it and nothing else moves.
"""

import itertools

import numpy as np
import pytest

from box.wheel import cut
from box.wheel import arcs
from box.wheel import disc
from box.sources import wheel as data

ALL_RINGS = (data.OUTSIDE_RING, 1, 2, 3, 4, data.CENTRE_RING)
RULES = tuple(cut.Rule(atom, under) for atom in cut.ATOMS for under in cut.UNDERS)
INSIDE = 1e-4


def atom(text: str, start: float, end: float) -> cut.Atom:
    return cut.Atom(text, (0, 1), start, end)


def made_up() -> cut.Layout:
    """abc at 10-40 (a 10-20, b 20-30, c 30-40), a gap 40-50, de at 50-70 (d 50-60, a valley 60-62, e 62-70)."""
    return cut.layout_of(((atom("a", 10, 20), atom("b", 20, 30), atom("c", 30, 40)), (atom("d", 50, 60), atom("e", 62, 70))))


def row_middle(place: int) -> float:
    item = data.glyphs(data.ROW_RING)[place]
    return arcs.middle(arcs.arc(item.start, item.end))


def item_named(ring: int, text: str) -> data.GlyphItem:
    (found,) = [item for item in data.glyphs(ring) if item.text == text]
    return found


def texts(found: tuple[cut.Piece, ...]) -> list[tuple[str, str]]:
    return [(piece.kind, piece.text) for piece in found]


def test_arc_is_brought_into_one_turn_and_keeps_a_whole_turn():
    assert arcs.arc(350, 370) == (350, 370)
    assert arcs.arc(-10, 10) == (350, 370)
    assert arcs.arc(0, 360) == (0, 360)


def test_arc_holds_its_start_and_not_its_end():
    one = arcs.arc(350, 10)

    assert arcs.holds(one, 350) and arcs.holds(one, 0) and arcs.holds(one, 9.999)
    assert not arcs.holds(one, 10) and not arcs.holds(one, 349.999)


def test_arcs_meet_across_the_top_of_the_wheel():
    assert arcs.meet(arcs.arc(350, 10), arcs.arc(5, 20)) == (5, 10)
    assert arcs.meet(arcs.arc(5, 20), arcs.arc(350, 10)) == (5, 10)
    assert arcs.meet(arcs.arc(0, 10), arcs.arc(10, 20)) is None
    assert arcs.meet(None, arcs.arc(3, 4)) == (3, 4)


def test_arcs_are_merged_where_they_touch_and_across_the_top():
    assert arcs.merged([(20, 30), (0, 10), (10, 20)]) == ((0, 30),)
    assert arcs.merged([(350, 360), (0, 10), (100, 110)]) == ((100, 110), (350, 370))
    assert arcs.merged([(0, 180), (180, 360)]) == ((0, 360),)
    assert arcs.merged([]) == ()
    assert arcs.merged([(5, 8), (12, 15), (350, 380)]) == ((350, 380),), "an arc across the top takes every arc it covers"


def test_sets_of_arcs_common_added_and_mirrored():
    assert arcs.common(((0, 200),), ((150, 370),)) == ((0, 10), (150, 200)), "two long arcs meet twice"
    assert arcs.common(arcs.WHOLE, ((350, 370),)) == ((350, 370),)
    assert arcs.common(((0, 10),), ((10, 20),)) == ()
    assert arcs.common(((0, 10), (100, 110)), ((5, 105),)) == ((5, 10), (100, 105))
    assert arcs.added(((350, 355),), ((10, 20),)) == ((0, 15),)
    assert arcs.added(((0, 10), (100, 110)), ((0, 5),)) == ((0, 15), (100, 115))
    assert arcs.added(((0, 200),), ((0, 160),)) == arcs.WHOLE
    assert arcs.added(arcs.WHOLE, ((3, 4),)) == arcs.WHOLE and arcs.added((), ((3, 4),)) == ()
    assert arcs.mirrored(((10, 20), (350, 355))) == ((5, 10), (340, 350))
    assert arcs.mirrored(arcs.WHOLE) == arcs.WHOLE


def test_made_up_spans_a_line_inside_an_atom():
    crossed = cut.cross_many(made_up(), np.array([24.0, 26.0]))

    assert list(crossed.item) == [0, 0]
    assert list(crossed.through) == [1, 1]
    assert list(crossed.before) == [1, 1]
    assert list(crossed.nearer) == [1, 2]
    assert crossed.clearance == pytest.approx([14, 14])
    assert crossed.margin == pytest.approx([1, 1])


def test_made_up_spans_a_line_in_the_valley_between_two_atoms():
    crossed = cut.cross_many(made_up(), np.array([61.0]))

    assert (crossed.item[0], crossed.through[0], crossed.before[0], crossed.nearer[0]) == (1, -1, 1, 1)


def test_made_up_spans_a_line_in_the_gap_between_two_spans():
    crossed = cut.cross_many(made_up(), np.array([43.0, 5.0]))

    assert list(crossed.item) == [cut.GAP, cut.GAP]
    assert (crossed.left[0], crossed.right[0]) == (0, 1)
    assert (crossed.left[1], crossed.right[1]) == (1, 0)
    assert crossed.clearance == pytest.approx([-3, -5])


def test_made_up_spans_a_narrow_gap_is_taken_as_the_nearer_span_when_asked():
    crossed = cut.cross_many(made_up(), np.array([43.0, 48.0]), tolerance=4.0)

    assert list(crossed.item) == [0, 1]
    assert list(crossed.before) == [3, 0]
    assert list(crossed.through) == [-1, -1]
    assert np.all(crossed.clearance < 0)


def test_spans_that_overlap_are_refused():
    with pytest.raises(ValueError):
        cut.layout_of(((atom("a", 10, 30),), (atom("b", 20, 40),)))
    with pytest.raises(ValueError):
        cut.layout_of(((atom("a", 10, 30), atom("b", 20, 40)),))


def test_a_rule_names_a_known_atom_and_a_known_way():
    with pytest.raises(ValueError):
        cut.Rule("letter", cut.BOTH)
    with pytest.raises(ValueError):
        cut.Rule(cut.GLYPH, "left")


def test_a_rule_does_not_cut_a_crossing_made_over_other_atoms():
    (crossing,) = cut.cross(1, 226.0, cut.GLYPH)

    with pytest.raises(ValueError):
        cut.split(crossing, cut.Rule(cut.UNIT, cut.BOTH))


def test_atoms_of_three_kinds():
    spelled = lambda ring, text, kind: [one.text for one in cut.atoms_of(item_named(ring, text), kind)]

    assert spelled(1, "pchchy", cut.GLYPH) == ["p", "c", "h", "c", "h", "y"]
    assert spelled(1, "pchchy", cut.SIGN) == ["p", "ch", "ch", "y"]
    assert spelled(1, "opaiin", cut.GLYPH) == ["o", "p", "a", "i", "i", "n"]
    assert spelled(1, "opaiin", cut.UNIT) == ["o", "p", "aiin"]
    assert [one.text for one in cut.atoms_of(data.glyphs(data.ROW_RING)[9], cut.SIGN)] == ["@169;v"]


def test_the_rule_decides_the_glyph_under_the_line():
    """A line through the k of qokar (ring 1): the five rules give five different cuts."""
    qokar = item_named(1, "qokar")
    k = qokar.glyphs[2]
    angle = arcs.middle(arcs.arc(k.start, k.end)) + 0.01
    (crossing,) = cut.cross(1, angle, cut.GLYPH)
    cutting = lambda under: texts(cut.pieces(crossing, cut.Rule(cut.GLYPH, under)))

    assert [one.text for one in crossing.through] == ["k"]
    assert cutting(cut.BEFORE) == [("whole", "qokar"), ("before", "qok"), ("after", "ar")]
    assert cutting(cut.AFTER) == [("whole", "qokar"), ("before", "qo"), ("after", "kar")]
    assert cutting(cut.SKIP) == [("whole", "qokar"), ("before", "qo"), ("after", "ar")]
    assert cutting(cut.BOTH) == [("whole", "qokar"), ("before", "qo"), ("after", "kar"), ("before", "qok"), ("after", "ar")]
    assert cutting(cut.NEARER) == cutting(cut.BEFORE)


def test_nearer_turns_over_at_the_middle_of_the_glyph():
    k = item_named(1, "qokar").glyphs[2]
    middle = arcs.middle(arcs.arc(k.start, k.end))
    cutting = lambda angle: texts(cut.pieces(cut.cross(1, angle, cut.GLYPH)[0], cut.Rule(cut.GLYPH, cut.NEARER)))

    assert cutting(middle - 0.01) == [("whole", "qokar"), ("before", "qo"), ("after", "kar")]
    assert cutting(middle + 0.01) == [("whole", "qokar"), ("before", "qok"), ("after", "ar")]


def test_a_line_through_the_first_or_last_glyph_leaves_one_piece_whole():
    qokar = item_named(1, "qokar")
    first = cut.cross(1, qokar.glyphs[0].start + INSIDE, cut.GLYPH)[0]
    last = cut.cross(1, qokar.glyphs[-1].end - INSIDE, cut.GLYPH)[0]

    assert texts(cut.pieces(first, cut.Rule(cut.GLYPH, cut.AFTER))) == [("whole", "qokar")]
    assert texts(cut.pieces(last, cut.Rule(cut.GLYPH, cut.BEFORE))) == [("whole", "qokar")]
    assert texts(cut.pieces(first, cut.Rule(cut.GLYPH, cut.SKIP))) == [("whole", "qokar"), ("after", "okar")]


def test_a_unit_is_not_split_where_a_glyph_is():
    """A line through the first i of opaiin (ring 1): by glyphs it cuts opa|iin or opai|in, by units aiin stays whole."""
    opaiin = item_named(1, "opaiin")
    i = opaiin.glyphs[3]
    angle = arcs.middle(arcs.arc(i.start, i.end))

    by_glyph = cut.pieces(cut.cross(1, angle, cut.GLYPH)[0], cut.Rule(cut.GLYPH, cut.BOTH))
    by_unit = cut.pieces(cut.cross(1, angle, cut.UNIT)[0], cut.Rule(cut.UNIT, cut.BOTH))

    assert texts(by_glyph) == [("whole", "opaiin"), ("before", "opa"), ("after", "iin"), ("before", "opai"), ("after", "in")]
    assert texts(by_unit) == [("whole", "opaiin"), ("before", "op"), ("after", "aiin")]


SEEN_ON_THE_SCAN = (
    ("saiin of ring 1 stands over 172 of quarter 4", 67, 1, "saiin"),
    ("saly of ring 1 stands over l of quarter 1", 1, 1, "saly"),
    ("saly of ring 1 stands over d of quarter 1", 2, 1, "saly"),
    ("soefchees of ring 1 stands over t of quarter 1", 10, 1, "soefchees"),
    ("okeeod of ring 3 stands under t of quarter 1", 11, 3, "okeeod"),
    ("the bare sh of ring 1 stands over d of quarter 2", 19, 1, "sh"),
    ("the four-loop 171 of ring 4 stands under m of quarter 2", 24, 4, "@1171;"),
    ("chedaiin of ring 3 stands under 170 of quarter 2", 29, 3, "chedaiin"),
    ("qokar of ring 1 stands over l of quarter 4", 52, 1, "qokar"),
    ("qokar of ring 1 stands over d of quarter 4", 53, 1, "qokar"),
    ("qokar of ring 1 stands over r of quarter 4", 54, 1, "qokar"),
    ("172 of ring 3 stands under v of quarter 4", 55, 3, "@172;"),
    ("oteeody of ring 4 stands under 169v of quarter 4", 60, 4, "oteeody"),
    ("oteeody of ring 4 stands under t of quarter 4", 61, 4, "oteeody"),
)


@pytest.mark.parametrize("what, place, ring, text", SEEN_ON_THE_SCAN, ids=[row[0] for row in SEEN_ON_THE_SCAN])
def test_a_thread_through_a_sign_of_the_row_meets_what_the_scan_shows(what, place, ring, text):
    (crossing,) = cut.cross(ring, row_middle(place), cut.GLYPH)

    assert crossing.item is not None, what
    assert crossing.item.text.replace(" ", "") == text, what


def test_the_row_is_seventeen_signs_four_times_round():
    names = [item.text for item in data.glyphs(data.ROW_RING)]

    assert len(names) == 68
    assert [names[k] for k in (0, 17, 34, 51)] == ["o", "o", "o", "o"]
    assert [names[k] for k in (8, 25, 42, 59)] == ["f", "f", "p", "p"]


def test_dairal_stands_outside_ring_1_at_the_zero_line_and_nowhere_else():
    dairal = data.glyphs(data.OUTSIDE_RING)[0]

    assert [one.item.text for one in cut.cross(data.OUTSIDE_RING, dairal.start + 1, cut.GLYPH)] == ["dairal"]
    assert cut.cross(data.OUTSIDE_RING, 100.0, cut.GLYPH) == ()
    assert abs(dairal.start - data.glyphs(data.ROW_RING)[0].start) < 1.5


@pytest.mark.parametrize("ring", (data.OUTSIDE_RING, 1, 2, 3, 4))
def test_a_line_through_the_middle_of_any_glyph_passes_through_that_glyph(ring):
    for item in data.glyphs(ring):
        for index, glyph in enumerate(item.glyphs):
            (crossing,) = cut.cross(ring, arcs.middle(arcs.arc(glyph.start, glyph.end)), cut.GLYPH)

            assert (crossing.place, crossing.on) == (item.place, (index, index + 1)), f"ring {ring} {item.text} glyph {index}"


@pytest.mark.parametrize("ring", cut.ROUND_RINGS)
def test_a_line_between_two_items_is_in_the_gap_between_exactly_them(ring):
    items = data.glyphs(ring)
    for item, following in zip(items, items[1:] + items[:1]):
        width = (following.start - item.end) % 360
        if width < 2 * INSIDE:
            continue
        (crossing,) = cut.cross(ring, item.end + width / 2, cut.GLYPH)

        assert crossing.item is None and crossing.place == cut.GAP
        assert crossing.neighbours == (item.place, following.place)
        assert crossing.clearance == pytest.approx(-width / 2, abs=1e-6)
        assert cut.pieces(crossing, cut.Rule(cut.GLYPH, cut.BOTH)) == ()


@pytest.mark.parametrize("ring", cut.ROUND_RINGS)
def test_going_round_a_ring_meets_every_glyph_once_and_in_order(ring):
    met = []
    for _, _, crossing in cut.walked(ring, cut.GLYPH, cut.CANON):
        here = (crossing.place, crossing.on[0]) if crossing.item is not None and crossing.on[0] != crossing.on[1] else None
        if here is not None and (not met or met[-1] != here):
            met.append(here)
    if len(met) > 1 and met[0] == met[-1]:
        met.pop()

    expected = [(item.place, index) for item in data.glyphs(ring) for index in range(len(item.glyphs))]
    start = met.index(expected[0])

    assert met[start:] + met[:start] == expected


@pytest.mark.parametrize("ring, rule", list(itertools.product(ALL_RINGS, RULES)), ids=lambda value: value if isinstance(value, int) else f"{value.atom}-{value.under}")
def test_where_and_cross_agree_for_every_piece_under_every_rule(ring, rule):
    """Inside an arc of where() the line cuts that piece out; just outside every arc of the piece it does not."""

    def cut_out(angle: float) -> set[tuple[int, int, int]]:
        found = set()
        for crossing in cut.cross(ring, angle, rule.atom):
            found |= {(piece.place, *piece.atoms) for piece in cut.pieces(crossing, rule)}
            if crossing.item is not None and crossing.item.layout == cut.RAY:
                found.add((crossing.place, *crossing.on))
        return found

    found = cut.where(ring, rule)

    assert found
    for key, places in found.items():
        for lo, hi in places:
            for angle in (lo + INSIDE, (lo + hi) / 2, hi - INSIDE):
                assert key in cut_out(angle), f"{key} at {angle:.4f}"
            for angle in (lo - INSIDE, hi + INSIDE):
                if not any(arcs.holds(other, angle % 360) for other in places):
                    assert key not in cut_out(angle), f"{key} at {angle:.4f}"


@pytest.mark.parametrize("ring", cut.ROUND_RINGS)
def test_every_piece_of_every_item_can_be_cut_out_somewhere(ring):
    """Under BOTH every run of glyphs from the start of an item and every run to its end has a line that cuts it."""
    found = cut.where(ring, cut.Rule(cut.GLYPH, cut.BOTH))

    for item in data.glyphs(ring):
        count = len(item.glyphs)
        for size in range(1, count + 1):
            assert (item.place, 0, size) in found
            assert (item.place, count - size, count) in found


def test_where_of_a_whole_item_is_its_arc():
    found = cut.where(1, cut.Rule(cut.GLYPH, cut.SKIP))
    qokar = item_named(1, "qokar")

    (whole,) = found[(qokar.place, 0, 5)]

    assert whole == pytest.approx(arcs.arc(qokar.start, qokar.end))


def test_a_line_along_a_ray_of_the_centre_lies_on_a_run_of_its_glyphs():
    ray = next(item for item in data.glyphs(data.CENTRE_RING) if item.layout == cut.RAY)
    inner = ray.glyphs[len(ray.glyphs) // 2]
    crossing = next(one for one in cut.cross(data.CENTRE_RING, arcs.middle(arcs.arc(inner.start, inner.end)), cut.GLYPH) if one.place == ray.place)
    first, last = crossing.on
    (way,) = cut.split(crossing, cut.Rule(cut.GLYPH, cut.BEFORE))

    assert first <= len(ray.glyphs) // 2 < last
    assert (way.before, way.after) == (first, last)
    assert cut.split(crossing, cut.Rule(cut.GLYPH, cut.SKIP)) == (way,)


def test_frame_of_a_turned_ring_and_of_the_far_side_of_a_ruler():
    assert cut.frame(100.0, 30.0) == pytest.approx(70.0)
    assert cut.frame(10.0, 30.0) == pytest.approx(340.0)
    assert cut.frame(100.0, 30.0, cut.BACK) == pytest.approx(250.0)


def under_line(wheel: disc.Wheel, theta: float) -> dict[int, tuple]:
    return {found.ring: (found.item.text if found.item else None, tuple(unit.eva for unit in found.on)) for found in wheel.thread(theta).front if found.ring in cut.ROUND_RINGS}


@pytest.mark.parametrize("layout", disc.LAYOUTS[1:])
@pytest.mark.parametrize("turn", (5.3, 90.0, 123.456, 359.0))
def test_a_turned_disc_carries_its_rings_and_leaves_the_others(layout, turn):
    drawn = disc.Wheel(layout)
    last = len(drawn.groups) - 1
    turned = drawn.rotate(last, turn)

    for theta in np.arange(0.5, 360, 7.3):
        before, moved, still = under_line(drawn, theta), under_line(turned, theta + turn), under_line(turned, theta)
        for ring in cut.ROUND_RINGS:
            if drawn.disc_of(ring) == last:
                assert moved[ring] == before[ring], f"ring {ring} at {theta:.1f}"
                continue
            assert still[ring] == before[ring], f"ring {ring} at {theta:.1f}"


def test_a_whole_turn_and_two_turns_in_a_row():
    drawn = disc.Wheel("1|2|3|4")

    for theta in (3.0, 111.1, 226.65, 300.0):
        assert under_line(drawn.rotate(2, 360.0), theta) == under_line(drawn, theta)
        assert under_line(drawn.rotate(2, 40.0).rotate(2, 25.5), theta) == under_line(drawn.rotate(2, 65.5), theta)
        assert under_line(drawn.rotate(3, 40.0).rotate(3, -40.0), theta) == under_line(drawn, theta)


def test_stacked_discs_turn_what_lies_inside_them():
    loose = disc.Wheel("1|2|3|4").rotate(1, 30.0)
    stacked = disc.Wheel("1|2|3|4", stacked=True).rotate(1, 30.0)

    assert [loose.turn(ring) for ring in (1, 2, 3, 4)] == [0, 30, 0, 0]
    assert [stacked.turn(ring) for ring in (1, 2, 3, 4)] == [0, 30, 30, 30]
    assert under_line(stacked, 130.0)[4] == under_line(disc.Wheel("1|2|3|4"), 100.0)[4]


@pytest.mark.parametrize("target", (14, 31, 48, 65), ids=["y q1", "y q2", "y q3", "y q4"])
def test_a_beak_set_on_a_sign_of_the_row_lies_under_the_thread_through_that_sign(target):
    """Turn ring 4 so that its bare v stands at y of the row: a thread through that y passes through that v."""
    beak = item_named(4, "v")
    aim = row_middle(target)
    wheel = disc.Wheel("123|4").rotate(1, aim - arcs.middle(arcs.arc(beak.start, beak.end)))
    found = under_line(wheel, aim)

    assert found[2] == ("y", ("y",))
    assert found[4] == ("v", ("v",))
    assert found[1] == under_line(disc.Wheel("123|4"), aim)[1]


def test_a_ruler_is_a_thread_and_a_thread_half_a_turn_on():
    wheel = disc.Wheel("12|34").rotate(1, 77.7)
    describe = lambda cuts: [(found.ring, found.item.text if found.item else None, tuple(unit.eva for unit in found.before), tuple(unit.eva for unit in found.on)) for found in cuts]

    for theta in (12.0, 100.5, 226.65, 301.0):
        ruler = wheel.ruler(theta)

        assert describe(ruler.front) == describe(wheel.thread(theta).front)
        assert describe(ruler.back) == describe(wheel.thread(theta + 180).front)
        assert {found.side for found in ruler.back} == {disc.BACK}
        assert all(found.angle == pytest.approx(wheel.frame(found.ring, theta, disc.BACK)) for found in ruler.back)


def test_line_5_of_f66r_the_thread_through_d_of_quarter_4_and_the_rule():
    """
    I290: qokeeody = qok of ring 1 qokar + eeody of ring 4 oteeody at one thread. The thread through the middle of d
    of quarter 4 passes through the a of qokar, so qok is cut only when that a goes after the line.
    """
    (crossing,) = cut.cross(1, row_middle(53), cut.GLYPH)

    assert crossing.item.text == "qokar" and [one.text for one in crossing.through] == ["a"]
    assert ("before", "qok") in texts(cut.pieces(crossing, cut.Rule(cut.GLYPH, cut.AFTER)))
    assert ("before", "qoka") in texts(cut.pieces(crossing, cut.Rule(cut.GLYPH, cut.BEFORE)))
    assert texts(cut.pieces(crossing, cut.Rule(cut.GLYPH, cut.SKIP))) == [("whole", "qokar"), ("before", "qok"), ("after", "r")]


@pytest.mark.parametrize("under", (cut.NEARER, cut.BEFORE, cut.AFTER))
def test_the_tables_for_the_vm_say_what_cut_says(under):
    """
    Every turn of the inner disc of 12|34, every place of the row, both sides of the ruler: the item, the sign under
    the line and the number of signs before it in the tables are those of cut.cross and cut.split.
    """
    from box.wheel import geometry_vm

    tables = geometry_vm.build_tables("12|34", mode=geometry_vm.SEPARATE, under=under)
    rule = cut.Rule(cut.SIGN, under)
    row = [row_middle(place) for place in range(data.ROW_ITEMS)]

    assert tables.meta["under"] == under
    for ring in (3, 4):
        turns = tables.arrays[f"ring{ring}_turn"]
        shape = (len(turns), data.ROW_ITEMS, 2)
        angles = (np.array(row)[None, :, None] - turns[:, None, None] + 180.0 * np.arange(2)[None, None, :]).ravel()
        expected = cut.crossings(ring, angles, cut.SIGN)
        item = tables.arrays[f"ring{ring}_item"].reshape(-1)
        through = tables.arrays[f"ring{ring}_through"].reshape(-1)
        before = tables.arrays[f"ring{ring}_cut"].reshape(-1)
        first = tables.arrays[f"ring{ring}_first"].reshape(-1)
        last = tables.arrays[f"ring{ring}_last"].reshape(-1)

        assert tables.arrays[f"ring{ring}_item"].shape == shape
        for index, crossing in enumerate(expected):
            assert item[index] == crossing.place
            if crossing.item is None:
                continue
            (way,) = cut.split(crossing, rule)
            assert before[index] == way.before, f"ring {ring} entry {index}"
            assert through[index] == (crossing.on[0] if crossing.on[0] != crossing.on[1] else -1)
            assert (first[index], last[index]) == crossing.on, f"ring {ring} entry {index}"


def test_the_field_cut_of_the_tables_refuses_a_rule_that_gives_two_cuts_or_drops_a_sign():
    from box.wheel import geometry_vm

    for under in (cut.BOTH, cut.SKIP):
        with pytest.raises(ValueError):
            geometry_vm.crossing_at(1, 226.0, under=under)


@pytest.mark.parametrize("ring", cut.ROUND_RINGS)
@pytest.mark.parametrize("under", cut.UNDERS)
def test_a_crossing_for_the_vm_splits_as_cut_does_under_every_rule(ring, under):
    """Lines every 0.37 degrees round a ring: the pieces before and after the line by signs, under each rule."""
    from box.wheel import geometry_vm

    rule = cut.Rule(cut.SIGN, under)
    for angle in np.arange(0.0, 360.0, 0.37):
        (crossing,) = cut.cross(ring, float(angle), cut.SIGN)
        found = geometry_vm.crossing_at(ring, float(angle))
        if crossing.item is None:
            assert found.item == geometry_vm.GAP
            continue

        expected = {("".join(one.text for one in crossing.atoms[: way.before]), "".join(one.text for one in crossing.atoms[way.after :])) for way in cut.split(crossing, rule)}
        assert set(found.splits(under)) == expected, f"ring {ring} at {angle:.2f}"


def test_line_5_of_f66r_for_the_vm_under_every_rule():
    """The thread of I290 as the VM sees it: the a of qokar goes where the rule says."""
    from box.wheel import geometry_vm

    found = geometry_vm.crossing_at(1, row_middle(53))

    assert found.text() == "qokar" and (found.first, found.last) == (3, 4)
    assert found.splits(cut.AFTER) == (("qok", "ar"),)
    assert found.splits(cut.BEFORE) == (("qoka", "r"),)
    assert found.splits(cut.SKIP) == (("qok", "r"),)
    assert found.splits(cut.BOTH) == (("qok", "ar"), ("qoka", "r"))
    assert found.splits(cut.NEARER) in ((("qok", "ar"),), (("qoka", "r"),))
