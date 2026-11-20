"""
bruteforcers.short_programs.round_trip: every short program with a state as a cipher of Latin, the round trip first.
"""

import json
import random
import argparse

import pytest

from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import round_trip as rt
from bruteforcers.short_programs import bench_sieve as bz
from bruteforcers.short_programs import wheel_rules as wr

SMALL = bz.Shape(rt.trip_shape().pages[:1])


@pytest.fixture(scope="module")
def trial():
    return rt.Trial.built(rt.DRAW_SEED, 1)


def test_every_member_of_a_base_is_listed_once_without_the_random_aim():
    names = [(rules.name, stretch) for rules, stretch in rt.member_rules()]

    assert len(names) == len(set(names)) == 2 * (1 + 14 * 3 + 3)
    assert ("off", "line") in names and ("aim:plain.q1", "page") in names and ("turn:word:67,aim:plain.same", "line") in names
    assert not any("random" in rules for rules, _ in names)


def test_the_bases_are_distinct_books_and_take_their_operations(monkeypatch):
    programs = [program for program in st.programs(max_steps=2) if program.input == "q1"][:12]
    monkeypatch.setattr(st, "programs", lambda: programs)

    bases, counts = rt.enumerated(bz.World.built())

    assert len(bases) == len(set(bases)) > 0
    assert sum(value for key, value in counts.items() if key.startswith("bases")) == len(bases)
    for name in bases:
        base = bz.base_named(name)
        assert base.op in rt.operations_of(bz.program_of(base.program))
    with pytest.raises(ValueError):
        rt.bound_of(bz.World.built(), bz.Base("q1+below+bench2+item", "none", 0))


def test_the_planted_member_gives_its_latin_back_whole(trial):
    base, rules, stretch = bz.member_named(rt.PLANTED)

    back, lost = trial.round_trip(trial.bound(base), base.family, rules, stretch, SMALL)

    assert back >= rt.LEAST_BACK and lost == 0.0


def test_a_member_that_writes_two_letters_alike_does_not_give_its_latin_back(trial):
    base, rules, stretch = bz.member_named("q1+thread4+item|none|f0|off|line")

    back, lost = trial.round_trip(trial.bound(base), base.family, rules, stretch, SMALL)

    assert back < rt.LEAST_BACK and lost > 0.2


def test_a_member_that_fails_the_round_trip_stops_there(trial):
    one, parsed = trial.member(*bz.member_named("q1+thread4+item|none|f0|off|line"))

    assert set(one) == {"back", "lost", "parsed", "unparsed", "battery", "latin", "seconds"}
    assert one["parsed"] is None and one["battery"] is None and one["latin"] is None and not parsed
    assert json.loads(json.dumps(one)) == one


def test_a_member_that_gives_its_latin_back_reads_the_manuscript(trial, monkeypatch):
    monkeypatch.setattr(rt, "LEAST_PARSED", 2.0)
    one, parsed = trial.member(*bz.member_named(rt.PLANTED))

    assert one["back"] >= rt.LEAST_BACK and set(one["parsed"]) == set(rt.TEXTS)
    assert all(0.0 <= share <= 1.0 for share in one["parsed"].values())
    assert len(one["unparsed"]) <= rt.UNPARSED_SHOWN and all(n > 0 for _, n in one["unparsed"]) and parsed
    assert one["battery"] is None and set(one["seconds"]) == {"trip", "parse"}


def test_a_stretch_of_a_line_is_a_page_of_its_own():
    shape = bz.Shape((("f1r", ((2, 3), (4,))),))

    assert rt.stretched(shape, "page") == shape
    assert rt.stretched(shape, "line").pages == (("f1r:0", ((2, 3),)), ("f1r:1", ((4,),)))


def test_shuffled_words_keep_the_labels_of_their_lines():
    lines = [[("a", "f1r:0"), ("b", "f1r:0")], [("c", "f1r:1")], [("d", "f2r:0")]]

    mixed = rt.shuffled_by_page(lines, random.Random(3))

    assert [[label for _, label in line] for line in mixed] == [[label for _, label in line] for line in lines]
    assert sorted(word for line in mixed[:2] for word, _ in line) == ["a", "b", "c"] and mixed[2] == lines[2]


def test_the_samples_of_a_and_b_are_whole_pages_of_at_least_the_words_asked():
    for text in rt.SAMPLED:
        pages = rt.manuscript(text)
        words = sum(len(line) for _, lines in pages for line in lines)

        assert rt.SAMPLE_WORDS <= words < 3 * rt.SAMPLE_WORDS
        assert len({page for page, _ in pages}) == len(pages)


def test_the_job_lines_carry_the_batch(capsys):
    rt.jobs(argparse.Namespace(steps="1,2", parts=3))

    lines = capsys.readouterr().out.splitlines()
    assert lines[0] == "round_trip: run --steps 1,2 --part 0 --parts 3 --job round_trip_s12_0000"
    assert len(lines) == 3


def test_the_summary_reads_a_made_up_checkpoint(tmp_path, capsys):
    passed = {"back": 0.99, "lost": 0.1, "parsed": {"pages": 0.6, "A": 0.5, "B": 0.4}, "unparsed": [["daiin", 3]], "battery": {"C_latin": [-4.1, 6.0], "E_covered": [0.5, 7.0]}, "latin": "in principio", "seconds": {"trip": 0.1}}
    failed = {"back": 0.4, "lost": 0.5, "parsed": None, "unparsed": [], "battery": None, "latin": None, "seconds": {"trip": 0.1}}
    record = {
        "finished": True,
        "planted": passed,
        "members": {"q1+below+item|none|f0|off|page": failed, "q1+below+item|none|f0|aim:plain.q1|page": passed},
        "tokens": {"daiin": 3, "chol": 2},
        "parsed_by": {"chol": 1},
    }
    path = tmp_path / "part.json"
    path.write_text(json.dumps(record))

    rt.summary(argparse.Namespace(files=[str(path)]))

    out = capsys.readouterr().out
    assert "members: 2" in out and "give their Latin back: 1" in out and "through the battery: 1" in out
    assert "holds in 1 of 1 parts" in out and "daiin 3" in out and "chol 2 1" in out
    assert "aim:plain.q1|page: back 0.990" in out


def test_the_family_members_name_a_rule_of_the_wheel():
    for rules, _ in rt.member_rules():
        assert wr.rules_named(rules.name) == rules
