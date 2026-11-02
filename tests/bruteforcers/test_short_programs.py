import numpy as np

from box.wheel import angle_rings
from box.wheel import geometry_vm as geo
from bruteforcers.short_programs import steps as st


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
        c = next(i for i, ch in enumerate(choices) if ch and ch["anchor"]["label"] == setting.anchor.label and ch["target"] == {"ring": 2, "place": setting.target, "text": ch["target"]["text"], "run": -1})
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


def test_the_list_merges_the_gate_program_and_keeps_the_strict_flag():
    import json
    from pathlib import Path

    from box import job

    data = json.loads(Path(job.bundle_file("short_programs_w1.json")).read_text())
    assert data["gap"] == "letter" and data["angle_rings"] == angle_rings.fingerprint()
    names = {p["name"]: p for p in data["programs"]}
    assert "q2+thread4+item" in names and "q1+next2+thread4+item" not in names
    assert names["q2+thread4+item"]["strict_settings"] == 0
    assert sum(p["strict_settings"] > 0 for p in data["programs"]) < len(data["programs"])
