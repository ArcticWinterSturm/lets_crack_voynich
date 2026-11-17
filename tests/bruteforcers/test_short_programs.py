import itertools

import numpy as np
import pytest

from box import sources
from box.battery import models
from box.control import streams
from box.wheel import angle_rings
from box.wheel import geometry_vm as geo
from bruteforcers.short_programs import plant as pl
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import pieces as pc
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import scoring as sc
from bruteforcers.short_programs import straighten as sg
from bruteforcers.short_programs import unit_test as ut
from bruteforcers.short_programs import short_programs as lamac

GATE_PROGRAM = st.Program("q1", ("next2", "thread4"), "item")


@pytest.fixture(scope="module")
def ctx():
    return sc.Context.of(rd.manuscript_sections())


@pytest.fixture(scope="module")
def plain():
    return pl.latin_letters(8000)


def test_the_settings_are_the_cuts_and_the_beaks_on_the_row():
    settings = st.settings()
    assert len(settings) == 1 + 3 * 68 + 68
    assert settings[0].layout == "1234"


def test_below_from_the_row_is_layer_1s_table_for_the_same_aim():
    """q1 -> below = the thread from a sign of the row onto ring 3; layer 1's table of 12|34 for the same beak."""
    wheel = st.Wheel()
    tables = geo.build_tables("12|34")
    choices = tables.meta["pairs"][0]["choices"]
    book = st.Composer(wheel).position("q1", ("below",))
    agree = total = 0
    for s, setting in enumerate(wheel.settings):
        if setting.layout != "12|34" or setting.anchor.ring != 3:
            continue
        c = next(
            i
            for i, ch in enumerate(choices)
            if ch
            and ch["anchor"]["label"] == setting.anchor.label
            and ch["target"] == {"ring": 2, "place": setting.target, "text": ch["target"]["text"], "run": -1}
        )
        for letter in range(17):
            mine = book.item[s * 17 + letter]
            theirs = tables.arrays["ring3_item"][c, letter, 0]
            theirs = -1 if tables.arrays["ring3_clearance"][c, letter, 0] < 0 else theirs
            agree += mine == theirs
            total += 1
    assert agree / total > 0.99


def test_counts_merges_and_the_identity():
    wheel = st.Wheel()
    composer = st.Composer(wheel)
    plain = composer.codebook(st.Program("q1", ("next2",), "item"))
    assert st.identity(wheel, plain)
    a = composer.codebook(st.Program("q1", ("below",), "item"))
    b = composer.codebook(st.Program("q1", ("below", "below", "above"), "item"))
    assert a.shape == (len(wheel.settings), 17, 1)
    assert st.fingerprint(a) != st.fingerprint(composer.codebook(st.Program("q2", ("below",), "item")))
    assert (a >= 0).any() and (b >= 0).any()


def test_a_thread_across_the_gap_is_two_steps_below_where_both_write():
    wheel = st.Wheel()
    composer = st.Composer(wheel)
    one = composer.position("q1", ("thread4",))
    two = composer.position("q1", ("below", "below"))
    assert (one.item == two.item).all() and (one.cell == two.cell).all()
    across = composer.position("q1", ("below",))
    assert (across.item < 0).any()


def test_the_gap_rule_is_a_parameter_and_the_letter_rule_extends_the_strict_one():
    composer = st.Composer(st.Wheel())
    program = st.Program("any", ("thread4",), "item")
    strict = composer.codebook(program, "setting")
    wide = composer.codebook(program, "letter")
    alive_strict = (strict >= 0).any((1, 2))
    alive_wide = (wide >= 0).any((1, 2))
    assert alive_strict.sum() < alive_wide.sum()
    assert not (alive_strict & ~alive_wide).any()
    assert (wide[alive_wide] >= 0).any(2).sum(1).min() >= st.MIN_LETTERS


def test_a_job_line_goes_through_the_queue_under_its_own_name():
    import shlex

    import lamac_queue as queue

    line = shlex.split("short_programs: run --inputs quarter --first 0 --count 18 --job short_programs_w1_0000")
    assert queue.job_name(line) == "short_programs_w1_0000"
    assert queue.SCRIPTS[line[0]] == "bruteforcers/short_programs/short_programs.py"


def test_wave_one_picks_its_walks_and_cuts_and_names_its_jobs_by_family():
    from bruteforcers.short_programs import short_programs as sp
    from bruteforcers.short_programs import short_programs_floor as floor

    assert [len(sp.wave_walks(w)) for w in ("para", "step", "driven")] == [1, 9, 5]
    assert sp.rules_of("wave1") == list(st.BY_THREAD) + ["wnext2", "wprev2", "waround3"]
    assert sp.job_prefix("walk", "para", "unit") == "w1cutpara_unit"
    assert sp.job_prefix("any", "all", "wnext2") == "w1cutany_wnext2"
    assert sp.job_prefix("walk", "driven", None) == "w1drive"
    paragraph = sp.walk_programs(0, 3, "para", "unit")
    assert all(p.input == "para" and p.output == "unit" for p in paragraph)
    assert sp.has_fixed_cuts(paragraph) and not sp.has_fixed_cuts(sp.walk_programs(0, 3, "step"))
    assert floor.family_of(paragraph[0]) == "free per paragraph · unit"
    assert floor.family_of(sp.program_named("any+thread4+item")) == "any"
    with pytest.raises(ValueError):
        sp.rules_of("first2,thread")
    import argparse

    for inputs, walks in (("walk", "para"), ("any", "all")):
        base = dict(programs="", rule="unit", inputs=inputs, walks=walks, parts=3, first=0, count=0)
        parts = [sp.chosen_programs(argparse.Namespace(**base, part=k)) for k in range(3)]
        names = [p.name for part in parts for p in part]
        whole = sp.chosen_programs(argparse.Namespace(**base | {"parts": None}, part=None))
        assert sorted(names) == sorted(p.name for p in whole) and len(set(names)) == len(names)


def test_the_list_merges_the_gate_program_and_keeps_the_strict_flag():
    import json
    from pathlib import Path

    from box import job

    data = json.loads(Path(job.bundle_file("short_programs_w1.json")).read_text())
    assert data["gap"] == "letter" and data["angle_rings"] == angle_rings.fingerprint()
    names = {p["name"]: p for p in data["programs"]}
    assert "q2+thread4+item" in names and "q1+next2+thread4+item" not in names
    assert names["q2+thread4+item"]["strict_settings"] == 0
    assert any("opposite2" in name for name in names)
    assert sum(p["strict_settings"] > 0 for p in data["programs"]) < len(data["programs"])


def test_the_quarters_start_where_the_row_repeats():
    items = [item.text for item in sources.wheel.rings()[st.ROW_RING]]
    assert sources.wheel.geometry().row_places == st.QUARTER
    assert items[:17] == items[17:34] and items[34:51] == items[51:68]
    assert [k for k in range(17) if items[k] != items[k + 34]] == [8]
    assert items[0] == items[17] == items[34] == items[51] == sources.wheel.row()[0].text


def test_the_quarter_jumps_move_by_places_of_the_row(ctx):
    composer = ctx.composer
    start = composer.position("q1", ())
    for step, places in (("next2", 17), ("prev2", 51), ("opposite2", 34)):
        assert (composer.position("q1", (step,)).item == (start.item + places) % 68).all()
    assert st.COST["opposite2"] == 1
    assert (
        composer.codebook(st.Program("q1", ("opposite2", "thread4"), "item"))
        == composer.codebook(st.Program("q3", ("thread4",), "item"))
    ).all()
    assert (composer.position("q1", ("opposite2",)).cell != composer.position("q1", ("opposite",)).cell).any()


def test_a_quarter_jump_from_a_gap_of_the_row_writes_nothing():
    """`opposite` may fall between two signs of the row; a jump from there once landed on place 50 (-1 - 17 mod 68)."""
    composer = st.Composer(st.Wheel())
    across = composer.position("q1", ("opposite",))
    gap = across.alive & (across.item < 0)
    assert gap.any()
    for step in st.QUARTER_JUMPS:
        jumped = composer.position("q1", ("opposite", step))
        assert not jumped.alive[gap].any()
        on_sign = across.alive & (across.item >= 0)
        assert jumped.alive[on_sign].all()
        assert (jumped.item[on_sign] == (across.item[on_sign] + st.QUARTER_JUMPS[step]) % st.PLACES).all()
    book = composer.codebook(st.Program("q1", ("opposite", "prev2", "below"), "sign"))
    letters = np.unique(across.letter[gap])
    assert (book[:, letters] < 0).all()


def plant_of(ctx, plain, settings, permutation):
    book = ctx.composer.codebook(GATE_PROGRAM)
    return book, pl.write(ctx.universe, book, settings, pl.lengths_of(ctx.sections), plain, 1, permutation=permutation)


def test_up_to_duplicates_forgives_only_the_signs_of_one_piece(ctx, plain):
    book = ctx.composer.codebook(GATE_PROGRAM)
    settings, permutation = pl.favourable_draw(book, plain, 1)
    book, made = plant_of(ctx, plain, settings, permutation)
    key = pl.true_key(made)
    truth = rd.Read(made.truth_reading(), settings, [], [])
    both = pl.up_to_duplicates(key, truth, made, book)
    assert both["exact"] == 1.0 and both["up_to_duplicates"] == 1.0

    label = pl.collisions(book, settings[0])
    a = next(p for p in range(17) if (label == label[p]).sum() > 1 and (book[settings[0], p] >= 0).any())
    b = next(p for p in range(17) if p != a and label[p] == label[a])
    moved = [[tuple(b if x == a else x for x in word) for word in made.truth[0]], *made.truth[1:]]
    read = rd.Read(rd.decrypt.Reading(moved), settings, [], [])
    swapped = pl.up_to_duplicates(key, read, made, book)
    assert swapped["exact"] < 1.0 and swapped["up_to_duplicates"] == 1.0

    other = next(p for p in range(17) if label[p] != label[a] and (book[settings[0], p] >= 0).any())
    wrong = [[tuple(other if x == a else x for x in word) for word in made.truth[0]], *made.truth[1:]]
    assert (
        pl.up_to_duplicates(key, rd.Read(rd.decrypt.Reading(wrong), settings, [], []), made, book)["up_to_duplicates"]
        < 1.0
    )


def test_a_valid_draw_keeps_its_bound_and_the_text_differs_by_seed(ctx, plain):
    book = ctx.composer.codebook(GATE_PROGRAM)
    shares = np.bincount(plain[: pl.PAGE_LETTERS], minlength=17) / pl.PAGE_LETTERS
    for seed in (11, 12, 13):
        settings, permutation = pl.valid_draw(book, plain, seed)
        inverse = np.argsort(permutation)
        for t in settings:
            assert shares[inverse[np.flatnonzero(~(book[t] >= 0).any(1))]].sum() <= pl.LEFT_OUT_MAX
        assert (
            min(pl.table_distance(book, a, b) for a, b in itertools.combinations(settings, 2)) >= pl.MIN_TABLE_DISTANCE
        )


def stream_of(ctx, book, setting, tokens):
    table = book[setting]
    pieces = [ctx.universe.pieces[table[p, 0]] for p in tokens]
    return pc.Stream.of(ctx.universe, table, [pieces])


def test_exact_is_the_sum_over_every_path(ctx):
    """Brute force over the places behind three pieces against the forward algorithm, and the gap's credit is capped."""
    latin = models.latin()
    objective = pc.Objective(latin)
    book = ctx.composer.codebook(GATE_PROGRAM)
    settings, _ = pl.favourable_draw(book, pl.latin_letters(8000), 1)
    setting = settings[0]
    table = book[setting, :, 0]
    shared = next(p for p in range(17) if table[p] >= 0 and (table == table[p]).sum() > 1)
    single = next(p for p in range(17) if table[p] >= 0 and (table == table[p]).sum() == 1)
    stream = stream_of(ctx, book, setting, [shared, single, shared])
    key = np.random.default_rng(1).permutation(23)[:17]
    u, b, t = 2.0**latin.uni, 2.0**latin.bi, 2.0**latin.tri
    total = 0.0
    for p in np.flatnonzero(table == table[shared]):
        for r in np.flatnonzero(table == table[shared]):
            total += u[key[p]] * b[key[p], key[single]] * t[key[p], key[single], key[r]]
    mass = u[key]
    freed = -np.log2(mass[table >= 0].sum() / mass.sum())
    want = np.log2(total) + 3 * min(pc.GAP_BITS, freed)
    assert objective.exact(key[None], [stream])[0] == pytest.approx(want)


def test_the_blind_straightener_returns_the_text_up_to_duplicates(ctx, plain):
    """The unit test on one plant: program given, substitution and settings unknown."""
    book = ctx.composer.codebook(GATE_PROGRAM)
    settings, permutation = pl.favourable_draw(book, plain, 1)
    made = pl.write(ctx.universe, book, settings, pl.lengths_of(ctx.sections), plain, 1, permutation=permutation)
    plant = ctx.with_page(made.sections)
    got = sg.straighten(plant.universe, book, plant.page, 1, restarts=3, whole=1, chains=8, steps=500, attempts=1)
    assert pl.up_to_duplicates(got.solution.mapping, got.read, made, book)["up_to_duplicates"] >= ut.STABLE
    assert all(pl.table_distance(book, a, b) == 0 for a, b in zip(got.settings, settings))


@pytest.mark.integration
@pytest.mark.timeout(300)
@pytest.mark.parametrize("seed", ut.FAVOURABLE_SEEDS)
def test_the_blind_straightener_is_stable_over_seeds_and_starts(ctx, plain, seed):
    book = ctx.composer.codebook(GATE_PROGRAM)
    text = plain[seed * ut.TEXT_STEP :]
    settings, permutation = pl.favourable_draw(book, text, seed)
    made = pl.write(ctx.universe, book, settings, pl.lengths_of(ctx.sections), text, seed, permutation=permutation)
    plant = ctx.with_page(made.sections)
    for start in (1, 2):
        got = sg.straighten(plant.universe, book, plant.page, start)
        assert pl.up_to_duplicates(got.solution.mapping, got.read, made, book)["up_to_duplicates"] >= ut.STABLE


REREAD_PROGRAM = "para+opposite+find1+thread4+item"


def test_the_floor_reads_under_the_settings_the_job_chose_not_under_new_ones(ctx):
    """
    The floors read a record again under its key and its settings: the objective under the final key may prefer other
    tables (wave 1 and 2 floors stopped on -6917.27 against the job's -6596.43 and -8394.86 against -8265.64).
    """
    latin = models.latin()
    program = lamac.program_named(REREAD_PROGRAM)
    book = ctx.book(program)
    reader = ctx.reader(program)
    tables = sg.Tables.of(ctx.universe, book, ctx.page, reader)
    key = np.random.default_rng(3).permutation(23)[:17]
    objective = pc.Objective(latin)
    chosen = tables.choose(objective.exact if tables.trigrams else objective.pairs, key)
    ours = tables.read(key, chosen, latin, "language").value
    other = next(
        [s] + chosen[1:]
        for s in tables.candidates[0]
        if abs(tables.read(key, [s] + chosen[1:], latin, "language").value - ours) > 1
    )

    got = sg.read_under(ctx.universe, book, ctx.page, key, other, latin, "language", reader)
    assert got.settings == other
    assert got.value == pytest.approx(tables.read(key, other, latin, "language").value)
    assert abs(got.value - ours) > 1
    with pytest.raises(ValueError, match="read nothing"):
        sg.read_under(ctx.universe, book, ctx.page, key, [-1] + chosen[1:], latin, "language", reader)


@pytest.mark.integration
@pytest.mark.timeout(300)
def test_a_record_of_f58r_is_read_back_to_its_value():
    """The job's straightener on f58r (its seed), read back as the floor does: its V, not the settings chosen anew."""
    ctx = sc.Context.of(rd.manuscript_sections(), lines=rd.manuscript_lines())
    latin = models.latin()
    program = lamac.program_named(REREAD_PROGRAM)
    book = ctx.book(program)
    reader = ctx.reader(program)
    got = sg.straighten(
        ctx.universe, book, ctx.page, streams.seed_of(sc.SEED, "straighten", program.name), reader=reader
    )
    tables = sg.Tables.of(ctx.universe, book, ctx.page, reader)
    objective = pc.Objective(latin)
    anew = tables.choose(objective.exact if tables.trigrams else objective.pairs, got.solution.mapping)
    assert anew != got.settings, "this program no longer shows the case; pick another"

    back = sg.read_under(ctx.universe, book, ctx.page, got.solution.mapping, got.settings, latin, "language", reader)
    assert back.value == pytest.approx(got.value)
    assert abs(tables.read(got.solution.mapping, anew, latin, "language").value - got.value) > 1


def test_the_cheap_stage_throws_nonsense_and_keeps_the_plant(ctx, plain):
    nonsense = rd.decrypt.Reading([[(0, 1, 0, 1, 0, 0, 1, 1, 1, 0) * 8]])
    assert sc.why_dropped(sc.output_shape(nonsense)) == "degenerate"
    short = rd.decrypt.Reading([[(0, 1, 2, 3)]])
    assert sc.why_dropped(sc.output_shape(short)) == "reads_too_little"

    book = ctx.composer.codebook(GATE_PROGRAM)
    settings, permutation = pl.valid_draw(book, plain, 11)
    made = pl.write(ctx.universe, book, settings, pl.lengths_of(ctx.sections), plain, 11, permutation=permutation)
    plant = ctx.with_page(made.sections)
    assert sc.why_dropped(sc.output_shape(rd.read(plant.universe, book, plant.page).reading)) is None


def test_a_dropped_program_keeps_its_record(ctx):
    plain_book = ctx.composer.codebook(st.Program("q1", ("find1", "thread3"), "sign"))
    record, stage = sc.score_program(ctx, st.Program("q1", ("find1", "thread3"), "sign"), plain_book)
    assert record["dropped"] in ("reads_too_little", "degenerate", None)
    if record["dropped"]:
        assert stage.got is None and record["gain_order"] is None and record["shape"]["letters"] < 10**6
