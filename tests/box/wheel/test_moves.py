import numpy as np
import pytest
from box.sources import f66r
from box.wheel import moves
from box.wheel import thread
from box.wheel import readers
from box.wheel import envelope

BASIC = thread.BASIC
NOTHING = moves.Step("nothing between words", lambda k: (0.0,) * 4)


def round_robin(angle: float, shift: int = 0):
    def turns(k: int) -> tuple[float, ...]:
        out = [0.0] * 4
        out[(k + shift) % 4] = angle
        return tuple(out)

    return turns


RIGHT = moves.Step("round robin +90", round_robin(90.0))
WRONG_DISC = moves.Step("round robin +90 shifted", round_robin(90.0, 1))
WRONG_ANGLE = moves.Step("round robin +45", round_robin(45.0))
FREELY = moves.Step("free", lambda k: (None,) * 4)


@pytest.fixture(scope="module")
def paper() -> list:
    return f66r.lines("paper")


def slots_of(words: list[str]) -> list[moves.Slot]:
    return [moves.Slot(w, moves.shapes_of(envelope.decompose_spellings((w,), rings=thread.RINGS), BASIC)) for w in words]


def planted_turn_matches(solution: moves.FreeSolution) -> tuple[int, int]:
    """Turns of the free solution, and how many are the round robin's: its disc turned since the last use, the quarters inside the arc."""
    found = matched = 0
    last_use: dict[int, int] = {}
    for k in range(len(solution.slots)):
        shape = solution.shape(k)
        for d in solution.turned_before(k):
            part = solution.turn_of(k, d)
            if part is None:
                continue
            quarters = sum(1 for j in range(last_use.get(d, 0) + 1, k + 1) if j % 4 == d)
            found += 1
            matched += quarters > 0 and (90.0 * quarters - part[0]) % 360 <= part[1] - part[0]
        for d, entry in enumerate(shape.entry if shape else ()):
            if entry is not None:
                last_use[d] = k
    return found, matched


def test_disc_arcs_meet_across_zero_and_keep_one_id_per_arc() -> None:
    table = moves.DiscArcs()
    a, b, c = table.intern(np.array([350.0, 5.0, 100.0]), np.array([20.0, 10.0, 5.0]))

    assert table.meet(a, b) == table.intern(np.array([5.0]), np.array([5.0]))[0]
    assert table.meet(a, c) == -1
    assert table.meet(0, c) == c
    assert table.intern(np.array([710.0]), np.array([20.0]))[0] == a


def test_turned_shapes_move_every_disc_by_its_own_turn() -> None:
    shape = slots_of(["qokar"])[0].shapes[0]
    turned = moves.turned_shapes([shape], (10.0, 20.0, 30.0, 40.0))[0]

    assert turned.spots == shape.spots
    for d, (before, after) in enumerate(zip(shape.entry, turned.entry)):
        assert (before is None) == (after is None)
        if before is not None:
            assert (after[0] - before[0]) % 360 == pytest.approx(10.0 * (d + 1))


def test_i290_first_four_words_of_f66r_line_5_without_a_move(paper) -> None:
    words = paper[4][:4]
    assert [w.written for w in words] == ["qokeeody", "qokeody", "qokeody", "qokar"]
    slots = [moves.Slot(w.written, moves.shapes_of(envelope.decompose(w).variants, BASIC)) for w in words]

    assert moves.solve_free(slots, BASIC).moves == 0
    assert sorted(moves.solve_step(slots, BASIC, NOTHING).written) == [0, 1, 2, 3]


def test_the_right_step_writes_a_clean_plant_at_the_planted_positions() -> None:
    rng = np.random.default_rng(5)
    words, at = moves.plant_line(rng, [6, 7, 5, 6, 7, 6], BASIC, RIGHT, slip=0.0)
    slots = slots_of(words)
    right = moves.solve_step(slots, BASIC, RIGHT)

    assert len(right.written) == len(words)
    for k in right.written:
        for d in range(4):
            here = right.position(k, d)
            assert here is None or (at[k][d] - here[0]) % 360 <= here[1] - here[0] + 1e-6


def test_a_plant_word_reads_back_into_its_pieces() -> None:
    spots, _, _ = moves.plant_spots()
    cut_inside = next(spot for spot in spots if "".join(spot.letters) == "chedaii" or envelope.render(spot.letters) == "chedaii")
    tail = next(spot for spot in spots if envelope.render(spot.letters) == "s" and spot.cut == thread.WHOLE)

    assert not moves.reads_back((cut_inside, tail))
    rng = np.random.default_rng(3)
    written = [found for _ in range(60) if (found := moves.plant_word(rng, tuple(rng.uniform(0, 360, 4)), BASIC, 7, slip=0.0)) is not None]

    assert len(written) >= 55
    for _, chosen in written:
        assert moves.reads_back(chosen)


@pytest.mark.integration
@pytest.mark.timeout(540)
def test_plant_in_the_layout_of_f66r(paper) -> None:
    rng = np.random.default_rng(811)
    share: dict[str, dict[str, float]] = {}
    turns: dict[str, tuple[int, int]] = {}
    for writer in (RIGHT, FREELY):
        written = {step.name: 0 for step in (RIGHT, WRONG_DISC, WRONG_ANGLE)}
        total = found = matched = 0
        for number in (5, 15) if writer is RIGHT else (5,):
            words, _ = moves.plant_line(rng, [len(w.written) for w in paper[number - 1]], BASIC, writer)
            slots = slots_of(words)
            for step in (RIGHT, WRONG_DISC, WRONG_ANGLE):
                written[step.name] += len(moves.solve_step(slots, BASIC, step).written)
            f, m = planted_turn_matches(moves.solve_free(slots, BASIC))
            found, matched, total = found + f, matched + m, total + len(words)
        share[writer.name] = {name: count / total for name, count in written.items()}
        turns[writer.name] = (found, matched)

    by_step, by_free = share[RIGHT.name], share[FREELY.name]
    assert by_step[RIGHT.name] >= 0.9
    assert by_step[WRONG_DISC.name] <= by_step[RIGHT.name] - 0.15
    assert by_step[WRONG_ANGLE.name] <= by_step[RIGHT.name] - 0.15
    assert by_free[RIGHT.name] <= max(by_free[WRONG_DISC.name], by_free[WRONG_ANGLE.name]) + 0.1
    assert by_free[RIGHT.name] <= by_step[RIGHT.name] - 0.15
    found, matched = turns[RIGHT.name]
    assert found and matched / found >= 0.5
    found, matched = turns[FREELY.name]
    assert matched <= 0.3 * max(1, found)


def greedy_line(line) -> list[list[thread.Composition]]:
    return [readers.greedy(envelope.decompose(word).variants, thread.LEFT) for word in line]


def test_the_i290_setting_holds_line_5_at_least_four_words(paper) -> None:
    words = greedy_line(paper[4])
    r1 = r4 = None
    for found in words[:4]:
        [composition] = found if len(found) == 1 else [c for c in found if c.basic[3] is None]
        r1 = thread.meet(r1, composition.basic[0])
        r4 = thread.meet(r4, composition.basic[3]) if composition.basic[3] else r4
    aim = (moves.beak_tip(4) - moves.middle(r4) + moves.middle(r1)) % 360

    held = moves.hold(words, moves.POINTERS[5], thread.arc(aim - 0.1, aim + 0.1))

    assert held.words >= 4


def test_a_target_the_first_word_cannot_reach_breaks_on_the_beak(paper) -> None:
    words = greedy_line(paper[4])

    held = moves.hold(words, moves.POINTERS[5], thread.arc(100.25, 101.9))

    assert (held.words, held.breaker, held.disc) == (0, 0, "beak")
    assert held.places > 1


def test_a_crack_passes_and_binds_nothing() -> None:
    assert moves.hold([[], []], moves.POINTERS[0], thread.arc(0.0, 5.0)) == moves.Hold(2)


@pytest.mark.parametrize("pointer", moves.POINTERS)
def test_a_pinned_start_aims_the_beak_at_its_target(pointer) -> None:
    rng = np.random.default_rng(7)
    target = thread.arc(100.25, 101.9)
    for _ in range(20):
        start = moves.pinned_start(rng, pointer, target)
        if pointer.beak is None:
            at = start[pointer.discs[0]]
        else:
            b, e = pointer.discs
            at = moves.beak_tip(pointer.beak) - start[b] + start[e]
        assert thread.meet(thread.arc(at - 1e-6, at + 1e-6), target) is not None
        assert [d for d, p in enumerate(start) if p is not None] == sorted(pointer.discs)


def test_a_held_plant_keeps_the_bound_discs_and_its_reader() -> None:
    rng = np.random.default_rng(11)
    pointer = moves.POINTERS[5]
    read = []

    def accept(text: str, chosen: tuple) -> bool:
        read.append(text)
        return True

    start = moves.pinned_start(rng, pointer, thread.arc(281.6, 283.05))
    words, at = moves.plant_line(rng, [6, 7, 5, 8], BASIC, moves.held_step(pointer), start, accept=accept)

    assert len(words) == 4 and read
    assert {tuple(p[d] for d in pointer.discs) for p in at} == {tuple(start[d] for d in pointer.discs)}


def ties(*boxes) -> moves.Ties:
    return moves.ties_of([moves.Reading(box, None) for box in boxes], len(boxes[0]) if boxes else 1)


def test_the_lazy_reader_holds_where_it_can_and_turns_the_fewest_discs_by_the_least_turn() -> None:
    first = ties(((10.0, 20.0), (100.0, 110.0)))
    turn = ties(((50.0, 60.0), (100.0, 110.0)), ((15.0, 18.0), (200.0, 210.0)))
    hold = ties(((52.0, 58.0), None))

    read = moves.lazy_read([first, turn, hold], 2)

    assert [w.kind for w in read] == [moves.HELD, moves.TURNED, moves.HELD]
    assert read[1].turns == ((0, ((310.0, 330.0),)),)
    assert read[2].states == (((52.0, 58.0), (100.0, 110.0)),)
    assert not read[1].held and read[2].held


def test_two_fitting_ties_far_apart_make_a_word_ambiguous_and_near_ones_do_not() -> None:
    start = ties(((0.0, 100.0),))

    far = moves.lazy_read([start, ties(((10.0, 12.0),), ((80.0, 82.0),))], 1)[1]
    near = moves.lazy_read([start, ties(((10.0, 12.0),), ((13.0, 14.0),))], 1)[1]

    assert far.kind == near.kind == moves.HELD
    assert far.ambiguous and not near.ambiguous


def test_a_word_with_no_tie_is_a_crack_and_the_state_passes() -> None:
    read = moves.lazy_read([ties(((10.0, 20.0),)), moves.ties_of([], 1), ties(((15.0, 30.0),))], 1)

    assert [w.kind for w in read] == [moves.HELD, moves.CRACK, moves.HELD]
    assert read[2].states == (((15.0, 20.0),),)


def test_one_disc_alone_sees_a_quarter() -> None:
    quarter = 17 * thread.CLICK
    read = moves.lazy_read([ties(((100.0, 101.0), (0.0, 1.0))), ties(((100.0 - quarter, 101.0 - quarter), (0.0, 1.0)))], 2)[1]

    assert read.alone[0] == (False, False, True, False)
    assert read.alone[1] == (False, False, False, False)


def test_a_line_written_with_no_turn_is_read_without_a_turn() -> None:
    grouping = "12|3|4"
    rng = np.random.default_rng(3)
    found = {}

    def greedy(text: str) -> list:
        if text not in found:
            found[text] = readers.greedy(envelope.decompose_spellings((text,), rings=thread.RINGS), grouping=grouping)
        return found[text]

    still = moves.Step("nothing", lambda k: (0.0, 0.0, 0.0))
    words, at, pieces = moves.planted_line(rng, [5, 6, 5, 7, 6], grouping, still, slip=0.0, accept=lambda text, chosen: any(c.spots == chosen for c in greedy(text)))

    read = moves.lazy_read([moves.ties_of(moves.readings(greedy(w), grouping), 3) for w in words], 3)

    assert len(set(at)) == 1 and len(pieces) == 5
    assert [w.kind for w in read] == [moves.HELD] * 5


def test_a_planted_line_by_the_round_robin_turns_one_disc_a_quarter_between_words() -> None:
    rng = np.random.default_rng(4)
    step = moves.Step("round robin of three", lambda k: tuple(90.0 if d == k % 3 else 0.0 for d in range(3)))

    words, at, pieces = moves.planted_line(rng, [5, 6, 5, 7], "12|3|4", step, slip=0.0)

    assert len(words) == len(at) == len(pieces) == 4
    for k in range(1, 4):
        moved = [d for d in range(3) if abs((at[k - 1][d] - at[k][d]) % 360) > 1e-9]
        assert moved == [k % 3]
        assert (at[k - 1][k % 3] - at[k][k % 3]) % 360 == pytest.approx(90.0)
def beak_difference(pointer: moves.Pointer, positions: tuple[float, ...]) -> float:
    if pointer.beak is None:
        return positions[pointer.discs[0]]
    b, e = pointer.discs
    return positions[e] - positions[b]


def holds_angle(part: tuple[float, float], angle: float) -> bool:
    return (angle - part[0]) % 360 <= part[1] - part[0]


@pytest.mark.parametrize("k", [0, 2])
def test_drawn_wheel_aims_pointers_1_and_3_at_the_cell_of_o_in_quarter_1(k) -> None:
    pointer = moves.POINTERS[k]

    assert holds_angle(pointer.allowed(moves.cell(2, 0)), beak_difference(pointer, (0.0,) * 4))


def test_the_beak_of_r4_on_the_drawn_wheel_misses_the_glyph_of_o_but_not_its_cell() -> None:
    o = thread.glyph_items(2)[0].glyphs[0]

    assert not holds_angle(thread.arc(o.start, o.end), moves.beak_tip(4))
    assert holds_angle(moves.cell(2, 0), moves.beak_tip(4))


@pytest.mark.parametrize("k", [0, 1])
@pytest.mark.parametrize("place", [0, 13, 40, 61])
def test_the_beak_agrees_with_geometry_vm_aim(k, place) -> None:
    from box.wheel import geometry_vm

    pointer = moves.POINTERS[k]
    anchor = next(a for a in moves.BEAK_ANCHORS if a.ring == pointer.beak)
    rotation = geometry_vm.Rotation.of(BASIC, geometry_vm.aim(BASIC, anchor, (2, place)))
    positions = tuple(-rotation.disc_turn(d) for d in range(4))
    item = thread.glyph_items(2)[place]
    middle = thread.arc(item.glyphs[0].start, item.glyphs[0].end)
    middle = thread.arc(sum(middle) / 2 - 0.01, sum(middle) / 2 + 0.01)

    assert holds_angle(pointer.allowed(middle), beak_difference(pointer, positions))


def test_cells_of_the_row_tile_the_ring() -> None:
    cells = [moves.cell(2, p) for p in range(68)]

    assert sum(hi - lo for lo, hi in cells) == pytest.approx(360.0)
    assert all(holds_angle(c, thread.glyph_items(2)[p].glyphs[0].start + 1e-3) for p, c in enumerate(cells))
    assert all(thread.meet(a, b) is None for a, b in zip(cells, cells[1:]))


def test_bind_is_the_first_word_that_takes_a_bound_disc(paper) -> None:
    words = greedy_line(paper[4])

    held = moves.hold(words, moves.POINTERS[5], thread.arc(0.0, 359.0))

    assert held.bind == 0


def test_two_states_equal_but_for_rounding_leave_one_state() -> None:
    start = ties(((0.0, 100.0),))
    near = ties(((10.0, 20.0),), ((10.0, 20.0 + 1e-10),))

    read = moves.lazy_read([start, near, ties(((15.0, 16.0),))], 1)

    assert len(read[1].states) == 1
    assert read[2].kind == moves.HELD
def test_the_thread_moving_holds_at_least_as_long_as_the_pair_standing(paper) -> None:
    words = greedy_line(paper[4])
    for place in range(0, 51, 5):
        target = moves.cell(1, place)

        assert moves.hold_moving(words, moves.POINTERS[5], target).words >= moves.hold(words, moves.POINTERS[5], target).words


def test_the_thread_moving_has_nothing_to_hold_on_one_disc() -> None:
    with pytest.raises(ValueError):
        moves.hold_moving([], moves.POINTERS[3], thread.arc(0.0, 5.0))


def test_a_moving_plant_keeps_the_beak_and_moves_the_pair() -> None:
    rng = np.random.default_rng(13)
    pointer = moves.POINTERS[5]
    target = moves.cell(1, 47)
    start = moves.pinned_start(rng, pointer, target)

    words, at = moves.plant_line(rng, [6, 7, 5, 8], BASIC, moves.moving_step(pointer, rng), start)

    b, e = pointer.discs
    assert all(holds_angle(pointer.allowed(target), (p[e] - p[b]) % 360) for p in at)
    assert len({round(p[b], 6) for p in at}) == 4


def test_widest_keeps_the_first_of_states_inside_each_other() -> None:
    a, b = ((10.0, 20.0),), ((10.0, 20.0 + 1e-10),)

    assert moves.widest([a, b]) == [a]
    assert moves.widest([b, a, ((12.0, 15.0),)]) == [b]
    assert moves.widest([((0.0, 5.0),), ((1.0, 2.0),), ((30.0, 40.0),)]) == [((0.0, 5.0),), ((30.0, 40.0),)]


def test_pointers_under_three_discs_bind_the_groupings_discs() -> None:
    p = moves.POINTERS

    assert [x.discs_in(BASIC) for x in p] == [x.discs for x in p]
    assert not p[0].binds("12|3|4") and not p[1].binds("1|23|4") and p[1].binds("12|3|4")
    assert [x.discs_in("12|3|4") for x in p[1:]] == [(1, 0), (2, 0), (0,), (1, 0), (2, 0)]
    assert moves.disc_names("12|3|4") == ("r1+r2", "r3", "r4")
    with pytest.raises(ValueError):
        p[0].discs_in("12|3|4")


def all_compositions(words: list[str], grouping: str) -> list[list[thread.Composition]]:
    variants = [envelope.decompose_spellings((w,), rings=thread.RINGS) for w in words]
    return [[c for v in found for c in thread.compositions(v, thread.PROTOTYPE_CUTS, groupings=(grouping,))] for found in variants]


@pytest.mark.parametrize("grouping, k", [("12|3|4", 2), ("12|3|4", 5), ("1|23|4", 0), ("1|2|34", 4)])
def test_a_planted_setting_under_three_discs_holds_its_line(grouping, k) -> None:
    rng = np.random.default_rng(17 + k)
    pointer = moves.POINTERS[k]
    target = moves.cell(pointer.target, 3)
    start = moves.pinned_start(rng, pointer, target, grouping=grouping)

    held, _ = moves.plant_line(rng, [5, 6, 5, 6], grouping, moves.held_step(pointer, grouping=grouping), start, slip=0.0)
    moving, at = moves.plant_line(rng, [5, 6, 5, 6], grouping, moves.moving_step(pointer, rng, grouping=grouping), start, slip=0.0)

    assert len(start) == 3
    assert moves.hold(all_compositions(held, grouping), pointer, target, grouping).words == 4
    assert moves.hold_moving(all_compositions(moving, grouping), pointer, target, grouping).words == 4
    b, e = pointer.discs_in(grouping)
    assert all(holds_angle(pointer.allowed(target), (p[e] - p[b]) % 360) for p in at)
