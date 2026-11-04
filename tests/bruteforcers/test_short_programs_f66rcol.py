import re
import types

import numpy as np

from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import f66r_column as fc
from bruteforcers.short_programs import short_programs_f66rcol as job


def test_every_line_has_the_sign_of_its_row():
    lines = fc.lines()
    assert len(lines) == 32
    assert sum(line.place is not None for line in lines) == 29
    by_locus = {line.locus: line for line in lines}
    assert by_locus["f66r.74"].sign == "@195;" and by_locus["f66r.74"].place == 16
    assert by_locus["f66r.71"].place == 16
    assert by_locus["f66r.58"].place == 9
    assert by_locus["f66r.80"].sign == "p" and by_locus["f66r.80"].place == 8
    assert [line.sign for line in lines if line.place is None] == ["sh", "air", "sh"]


def test_sections_are_lines():
    assert [len(s) for s in fc.sections()] == [len(line.words) for line in fc.lines()]
    assert all(set(row) == {0} for row in fc.section_lines())


def test_a_column_followed_is_found_and_a_dealt_one_is_not():
    lines = fc.lines()
    places = [None if line.place is None else [(line.place + 5) % fc.PLACES] for line in lines]
    found = fc.measure(places, lines)
    assert (found.best, found.k, found.read) == (29, 5, 29)
    assert found.p < 0.001
    null_p = fc.null_p_values(found.null_best)
    assert null_p.min() > 0 and null_p.max() <= 1

    rng = np.random.default_rng(1)
    random_places = [[int(rng.integers(fc.PLACES))] for _ in lines]
    assert fc.measure(random_places, lines).p > 0.01


def test_settings_of_one_table_share_their_places():
    book = np.zeros((len(st.settings()), 2, 1), dtype=np.int64)
    book[0] = -1
    book[1:3] = 7
    assert fc.places_of_choice(book, [1, -1]) == [[0, 1], None]
    book[3:] = 100 + np.arange(3, len(st.settings()))[:, None, None]
    book[69] = 7
    assert fc.places_of_choice(book, [1, 5, 0]) == [[0, 1], [4], []]


def test_job_names_and_the_queue(capsys):
    job.jobs(types.SimpleNamespace(hours=1.0))
    lines = capsys.readouterr().out.splitlines()
    names = [line.split("--job ")[1] for line in lines]
    assert len(names) == len(set(names))
    pattern = re.compile(r"^short_programs_f66rcol_w1(any|para|step|drive|cut|cutany|cutpara)?(_[a-z0-9]+)?_\d{4}$")
    assert all(pattern.match(name) for name in names)
    assert all(line.startswith("short_programs_f66rcol: run ") for line in lines)


def test_the_pairs_find_a_column_of_steps_with_o_as_reset():
    """colops.py's model: `o` (and an empty `o` row) back to a start, any other sign one fixed step of the beak."""
    lines = fc.lines()
    family = {
        s.target: index
        for index, s in enumerate(st.settings())
        if s.layout == "12|34" and s.anchor is not None and (s.anchor.text, s.anchor.ring) == ("v", 4)
    }
    rng = np.random.default_rng(3)
    steps, place, settings = {}, 5, []
    for line in lines:
        sign = fc.ALIASES.get(line.sign, line.sign)
        place = (
            5 if line.after_empty or sign == "o" else (place + steps.setdefault(sign, int(rng.integers(1, 17)))) % 17
        )
        settings.append(family[place])
    found = fc.pair_statistics(settings, lines)
    assert found["rel"].p < 0.01 and found["o"].p < 0.01
    dealt = fc.pair_statistics([family[int(rng.integers(68))] for _ in lines], lines)
    assert dealt["rel+o"].p > 0.01
    assert [line.locus for line in lines if line.after_empty] == ["f66r.67", "f66r.74"]


def test_the_pairs_are_colops_statistic():
    """The vectorised port equals the f66r agent's colops.statistic, the reference, on any settings."""
    from analysis.f66r import colops

    lines = fc.lines()
    coordinates = colops.setting_coordinates(st.Wheel())
    rng = np.random.default_rng(5)
    for _ in range(30):
        settings = [int(s) for s in rng.integers(-1, len(st.settings()), len(lines))]
        if rng.random() < 0.5:
            settings = [int(s) for s in rng.choice(settings[:6], len(lines))]
        mine = fc.pair_statistics(settings, lines)
        assert (mine["rel"].value, mine["o"].value, mine["abs"].value) == colops.statistic(
            settings, colops.COLUMN, coordinates
        )
