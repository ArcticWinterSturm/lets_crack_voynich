import json

import pytest

from box.wheel import cut
from box.wheel import knife
from box.wheel import dialing
from bruteforcers.short_programs import wheel_rules as wr
from bruteforcers.short_programs import round_trip_prefix as rp

MARK_BASE = "mark|q1|dr4.7|hr3.30|pr4.17.whole|rr4.7.tail"
THREAD_BASE = "thread|q4+thread1+before|q4+thread4+item|none|f0"


def test_every_rule_takes_every_q_and_the_mark_has_no_place():
    mark, thread = rp.member_rules(rp.MARK), rp.member_rules(rp.THREAD)

    assert len(thread) == len({(rules.name, stretch) for rules, stretch in thread})
    assert {(rules.q_prefix, rules.q_aim) for rules, _ in thread} == set(rp.Q_AXIS)
    assert any(rules.aim == wr.AIM_PLACE for rules, _ in thread)
    assert not any(rules.aim == wr.AIM_PLACE for rules, _ in mark)
    assert len(thread) == len(mark) + 3 * len(rp.Q_AXIS) * 2


def test_a_member_name_reads_back():
    base, rules, stretch = rp.member_named(rp.PLANTED[rp.MARK])

    assert rp.member_name(base, rules, stretch) == rp.PLANTED[rp.MARK]
    assert (rules.q_prefix, rules.q_aim, rules.aim) == ("qo", True, "plain.q1")
    with pytest.raises(ValueError):
        rp.member_named(MARK_BASE + "|off|word")


def test_the_mark_book_cuts_what_the_dials_say():
    book = rp.bound_named(MARK_BASE).books[rp.FAMILY]
    _, quarter, dial, hold, _, rest = MARK_BASE.split("|")
    dial, hold = rp.marker_of(dial[1:]), rp.marker_of(hold[1:])
    rest_marker = rest[1:].rsplit(".", 1)[0]
    rest_marker = rp.marker_of(rest_marker)
    table = dialing.table(knife.Knife(rest_marker, hold.ring), dialing.TAIL, cut.Rule(cut.SIGN, cut.SKIP), dial, hold)
    pieces = rp.world().universe.pieces

    assert book.shape == (wr.FAMILY, 17, wr.ROLES)
    assert (book[:, :, 0] == book[:1, :, 0]).all()
    for letter, turn in ((0, 0), (5, 30), (16, 67)):
        place = letter + 17 * (int(quarter[1:]) - 1)
        got = book[turn, letter, 1]
        assert (None if got < 0 else pieces[got]) == table[place][turn]
    assert len({tuple(book[:, letter, 1].tolist()) for letter in range(17)}) > 1


def test_the_thread_book_puts_the_prefix_of_ring_1_first():
    book = rp.bound_named(THREAD_BASE).books[rp.FAMILY]
    pieces = rp.world().universe.pieces
    prefixes = {pieces[x] for x in book[:, :, 0].reshape(-1).tolist() if x >= 0}

    assert ("q",) in prefixes and ("q", "o", "k", "a") in prefixes
    assert (book[:, :, 0] == book[:1, :, 0]).all()


def test_a_batch_counts_its_marks_or_its_steps():
    assert rp.batch_of(MARK_BASE) == "mark3"
    assert rp.batch_of(THREAD_BASE) == "thread11"
    assert rp.batch_of("thread|q1+find4+thread1+sign|q1+below+thread4+item|none|f2") == "thread22"


def test_the_shape_cuts_the_q_prefix_off_a_word():
    assert rp.q_cut_of("qokaiin", "qo") == ("q", "o")
    assert rp.q_cut_of("qokaiin", "qok") == ("q", "o", "k")
    assert rp.q_cut_of("okaiin", "q") == ()
    shape, cuts = rp.shape_for("pages", "qo", True)
    plain, none = rp.shape_for("pages", None, False)
    flat = [c for page in cuts for row in page for c in row]
    assert none is None and any(flat)
    lengths = [n for _, rows in shape.pages for row in rows for n in row]
    full = [n for _, rows in plain.pages for row in rows for n in row]
    assert sum(full) - sum(lengths) == sum(len(c) for c in flat if c)


def test_a_member_goes_through_the_round_trip_and_stops_or_reads(monkeypatch):
    trial = rp.Trial(rp.DRAW_SEED, 5)
    base, rules, stretch = rp.member_named(rp.PLANTED[rp.MARK])
    monkeypatch.setattr(rp, "LEAST_PARSED", 2.0)

    one, parsed = trial.member(base, rules, stretch)
    off, _ = trial.member(base, wr.Rules(), "line")

    assert one["back"] >= rp.LEAST_BACK and one["policy"] in (rp.SHAPE, rp.STUCK)
    assert set(one["parsed_q"]) == set(rp.TEXTS) and one["battery"] is None
    assert any(form.startswith("qo") for form in parsed)
    assert off["policy"] == rp.SHAPE and "lost" in off


def test_the_job_lines_carry_the_batch(capsys):
    rp.jobs(type("A", (), {"batch": "mark3", "parts": 2})())

    lines = capsys.readouterr().out.splitlines()
    assert lines[1] == "round_trip_prefix: run --batch mark3 --part 1 --parts 2 --job round_trip_prefix_mark3_0001"


def test_the_summary_reads_a_made_up_checkpoint(tmp_path, capsys):
    shares = {text: 0.5 for text in rp.TEXTS}
    one = {"back": 0.97, "lost": 0.1, "policy": "shape", "parsed": shares, "parsed_q": shares, "parsed_other": shares, "unparsed": [], "battery": None, "latin": None}
    record = {
        "finished": True,
        "tokens": {"qokaiin": 3, "daiin": 2},
        "parsed_by": {"daiin": 1},
        "planted": None,
        "members": {MARK_BASE + "|aim:plain.q1,q:qo@|page": one, MARK_BASE + "|off|line": one | {"back": 0.2}},
    }
    path = tmp_path / "a.json"
    path.write_text(json.dumps(record))

    rp.summary(type("A", (), {"files": [str(path)]})())

    out = capsys.readouterr().out
    assert "  members: 2" in out and "give their Latin back: 1" in out
    assert "qo@   1 / 1 / 1" in out and "qokaiin 3 0" in out


def test_writes_plain_text_drops_a_role_that_copies_the_letter():
    bound = rp.bound_named("thread|q4+thread1+before|q4+find4+sign|none|f0")

    assert rp.writes_plain_text(bound)
    assert not rp.writes_plain_text(rp.bound_named(THREAD_BASE))
