import sys
import json
import random
from types import SimpleNamespace

import pytest

import lamac_api
import lamac_kolo as kolo
import lamac_sito as sito
import lamac_queue as queue
import lamac_hruba as hruba
import wheel_programs as wp

CANON = hruba.Reading()
PLANT_A = "k2 opposite prev proj_above + prev prev proj_below"
TABLE = "k1 whole"
PLAIN = SimpleNamespace(held_out="gallia est omnis divisa in partes tres quarum unam incolunt belgae aliam aquitani tertiam qui ipsorum lingua celtae nostra galli appellantur".split() * 30)
MANUSCRIPT = "qokeedy daiin chol shey okaiin qokain cthey dar okedy sholdy ykeey chedy otaiin lchedy qokal chos".split()
MS_LINES = [[MANUSCRIPT[(i * 8 + j) % len(MANUSCRIPT)] for j in range(8)] for i in range(30)]
MS_PAGES = [f"f{i // 6}" for i in range(30)]


@pytest.fixture(scope="module")
def wheel():
    return wp.Wheel(kolo.load_rings())


def test_the_input_ring_finds_s_and_the_a_family_where_the_wheel_has_them(wheel):
    row = hruba.row_places(wheel.rings)
    assert hruba.input_places(wheel.rings, "row_hook3")["s"] == (3,) and hruba.input_places(wheel.rings, "row_hook3+11")["s"] == (3, 11)
    ring4 = hruba.input_places(wheel.rings, "ring4_sign")
    assert ring4["aiin"] == (6,) and ring4["ar"] == (9,) and len(ring4["s"]) == 2 and "al" not in ring4
    assert ring4["o"] != (row["o"],)
    behind = hruba.input_places(wheel.rings, "row+ring4_sign")
    assert behind["o"] == (row["o"],) and behind["aiin"] == (6,)
    assert hruba.input_places(wheel.rings, "ring4_any")["al"] == (0,)
    family = hruba.input_places(wheel.rings, "row+afam4")
    assert family["aiin"] == family["al"] == family["ain"] and 6 in family["aiin"] and "s" not in family
    with pytest.raises(ValueError):
        hruba.input_places(wheel.rings, "ring2_sign")
    assert hruba.in_ring_segment("row+ring4_sign") == "inrowring4sign" and hruba.in_ring_segment("row_hook3+11") == "inrowhook311"


def test_prevring_gives_a_word_the_candidates_of_the_last_unit_before_or_leaves_the_wheel(wheel):
    places = hruba.row_places(wheel.rings)
    rule = hruba.TurnRule("prevring", 1, in_ring="row+ring4_sign")
    in_places = hruba.rule_places(wheel.rings, rule)
    text = [[(("d", "aiin"),), (("o", "l"),), (("q", "o", "k", "al"),), (("o", "k", "y"),), (("s",),), (("d",),)]]
    rel = hruba.relative_turns(text, ["y"], rule, places, in_places)
    assert rel == [[14, (7,), (2,), hruba.STAY, (15,), (1, 14)]]
    assert hruba.relative_turns(text, ["y"], hruba.TurnRule("prevring", 0, -1, in_ring="row+ring4_sign"), places, in_places)[0][1] == (-6,)
    assert hruba.relative_turns(text, ["s"], rule, places, in_places)[0][0] is None


def test_the_reader_takes_the_candidate_the_program_writes_and_a_stay_keeps_the_turn(wheel):
    prog = sito.parse_program(PLANT_A)
    device = hruba.ProgramDevice(wheel, prog, hruba.table_key(wheel, prog), CANON)
    piece = next(p for p in device.by_turn[5] if p not in device.by_turn[9])
    cut = [[[piece], [piece], [piece]], [[piece], [piece]]]
    rel = [[(9, 5), hruba.STAY, None], [hruba.STAY, (5,)]]
    assert hruba.word_turns_at(device, cut, rel, 0) == [[5, 5, None], [None, 5]]
    assert hruba.word_turns_at(device, [[["zzz"]]], [[(9, 5)]], 0) == [[9]]
    assert hruba.word_turns_at(device, cut, [[3, None]], 16) == [[2, None]]


@pytest.mark.parametrize("in_ring", ["row+ring4_sign", pytest.param("row_hook3+11", marks=pytest.mark.integration), pytest.param("ring1_any", marks=pytest.mark.integration)])
def test_the_plant_of_prevring_is_read_back_at_its_input_ring(wheel, in_ring):
    prog = sito.parse_program(PLANT_A)
    device = hruba.ProgramDevice(wheel, prog, hruba.table_key(wheel, prog), CANON)
    rule = hruba.TurnRule("prevring", 0, in_ring=in_ring)
    covers = {}
    for shape in ("word", "manuscript"):
        if shape == "word":
            lines, key, _ = hruba.planted_lines_by_rule(wheel, prog, MS_LINES, PLAIN, random.Random(3), "sign", rule, 0.0)
        else:
            lines, key, _ = hruba.planted_lines_manuscript(wheel, prog, MS_PAGES, MS_LINES, PLAIN, random.Random(3), "sign", rule, 0.0)
        assert key
        text = [[hruba.word_readings(w, CANON) for w in row] for row in lines]
        text, indicators = hruba.split_indicators(text, rule)
        cut = [[device.cut(w) for w in row] for row in text]
        for name in (in_ring, "row"):
            other = rule if name == in_ring else hruba.TurnRule("prevword", 0)
            covers[shape, name] = hruba.best_offset(device, cut, hruba.relative_turns(text, indicators, other, hruba.row_places(wheel.rings), hruba.rule_places(wheel.rings, other)))[1]
    assert covers["word", in_ring] > 0.85 and covers["manuscript", in_ring] > 0.85
    assert covers["word", in_ring] > covers["word", "row"] + 0.02


def test_prevring_needs_its_input_ring_and_a_tag_naming_it(monkeypatch):
    base = ["lamac_hruba.py", "--cap", "1", "--score", "s3c"]
    for argv in (
        ["--turns", "prevring", "--tag", "shbench_open_s3c_cap1_prevring_k0"],
        ["--turns", "prevring", "--in-ring", "row+ring4_sign", "--tag", "shbench_open_s3c_cap1_prevring_k0"],
        ["--turns", "prevring", "--in-ring", "row+ring4_sign", "--tag", "shbench_open_s3c_cap1_prevring_k0_inrowring4any"],
        ["--turns", "prevword", "--in-ring", "row+ring4_sign", "--tag", "shbench_open_s3c_cap1_prevword_k0_inrowring4sign"],
        ["--turns", "prevword", "--tag", "shbench_open_s3c_cap1_prevword_k0_inrowring4sign"],
    ):
        monkeypatch.setattr(sys, "argv", [*base, *argv])
        with pytest.raises(SystemExit):
            hruba.parse_args()
    monkeypatch.setattr(sys, "argv", [*base, "--turns", "prevring", "--in-ring", "row+ring4_sign", "--direction", "-1", "--tag", "shbench_open_s3c_cap1_prevring_k0_rev_inrowring4sign"])
    assert hruba.turn_rule_of(hruba.parse_args()) == hruba.TurnRule("prevring", 0, -1, in_ring="row+ring4_sign")
    line = "hruba: --shard 0 --shards 100 --lang latin --cap 1 --turns prevring --in-ring row+ring4_sign --score s3c --tag shbench_open_s3c_cap1_prevring_k0_inrowring4sign_s18"
    assert lamac_api.topic_of(line) == "hruba"
    assert queue.job_name(line.split()) == "hruba_0of100_latin_shbench_open_s3c_cap1_prevring_k0_inrowring4sign_s18"


@pytest.mark.integration
def test_a_table_is_skipped_under_a_rule_and_the_other_programs_score_bit_by_bit_as_without_it(tmp_path, monkeypatch):
    programs = [sito.parse_program(TABLE), sito.parse_program(PLANT_A)]
    records = {}
    for name, listed in (("both", programs), ("alone", programs[1:])):
        source = tmp_path / f"{name}.jsonl"
        source.write_text(
            "".join(json.dumps({"start": p.start, "path1": list(p.path1), "emit1": p.emit1, "path2": list(p.path2) if p.path2 else None, "emit2": p.emit2, "join": p.join}) + "\n" for p in listed)
        )
        checkpoint = tmp_path / f"{name}.json"
        monkeypatch.setattr(
            sys,
            "argv",
            [
                "lamac_hruba.py",
                "--programs",
                str(source),
                "--lang",
                "latin",
                "--sample",
                "2",
                "--moves",
                "300",
                "--cap",
                "1",
                "--min-cover",
                "0",
                "--turns",
                "indicator",
                "--tag",
                "shbench_open_s2_cap1_ind_k0",
                "--checkpoint",
                str(checkpoint),
                "--status-dir",
                str(tmp_path / "status"),
            ],
        )
        hruba.main()
        records[name] = {r["program"]: {k: v for k, v in r.items() if k != "seconds"} for r in json.loads(checkpoint.read_text())["records"]}
    table = str(programs[0])
    assert records["both"][table]["skipped"] == "turn does not matter" and not records["both"][table]["turn_matters"]
    plant = str(programs[1])
    assert records["both"][plant] == records["alone"][plant] and "gain" in records["alone"][plant]
