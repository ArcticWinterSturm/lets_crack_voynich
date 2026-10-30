import sys
import json
import random
import hashlib
from types import SimpleNamespace

import pytest

import lamac_api
import lamac_kolo as kolo
import lamac_sito as sito
import lamac_queue as queue
import lamac_hruba as hruba
import wheel_programs as wp
import canon_alphabet as canon

CANON = hruba.Reading()
PLANT = "k3 prev whole + next next proj_above"
PLAIN = SimpleNamespace(held_out="gallia est omnis divisa in partes tres quarum unam incolunt belgae aliam aquitani tertiam qui ipsorum lingua celtae nostra galli appellantur".split() * 30)


@pytest.fixture(scope="module")
def wheel():
    return wp.Wheel(kolo.load_rings())


def test_the_row_of_ring_two_gives_a_sign_its_place(wheel):
    places = hruba.row_places(wheel.rings)
    assert places["o"] == 0 and places["d"] == 2 and places["r"] == 3 and places["t"] == 10 and places["y"] == 14 and places["e"] == 15
    assert places["f"] == places["p"] == 8
    assert "s" not in places and "q" not in places and "v" in places
    assert all(x in places for x in hruba.INDICATOR_LETTERS)


def test_the_indicator_leaves_the_text_as_a_glyph_or_as_a_word():
    text = [[hruba.word_readings(w, CANON) for w in ("ydaiin", "okey")], [hruba.word_readings(w, CANON) for w in ("o", "dar")]]
    glyph, indicators = hruba.split_indicators(text, hruba.TurnRule("indicator"))
    assert indicators == ["y", "o"]
    assert glyph[0][0] == (("d", "aiin"),) and len(glyph[0]) == 2
    assert len(glyph[1]) == 1
    word, _ = hruba.split_indicators(text, hruba.TurnRule("indicator", indicator="word"))
    assert [len(row) for row in word] == [1, 1]


def test_the_turn_of_a_word_follows_the_indicator_or_the_word_before(wheel):
    places = hruba.row_places(wheel.rings)
    text = [[(("d", "aiin"),), (("o", "l"),), (("aiin",),), (("o", "k", "y"),)]]
    rel = hruba.relative_turns(text, ["y"], hruba.TurnRule("indicator", 2), places)
    assert rel == [[14, 16, 18, 20]]
    assert hruba.relative_turns(text, ["y"], hruba.TurnRule("indicator", -1, -1), places) == [[-14, -15, -16, -17]]
    assert hruba.relative_turns(text, ["s"], hruba.TurnRule("indicator", 2), places) == [[None] * 4]
    prev = hruba.relative_turns(text, ["y"], hruba.TurnRule("prevword", 1), places)
    assert prev == [[14, 14, 2, 2]]
    assert hruba.relative_turns(text, ["s"], hruba.TurnRule("prevword", 0), places) == [[None, None, 1, 1]]


@pytest.mark.parametrize("mode", ["indicator", "prevword"])
def test_the_plant_of_a_rule_is_written_at_the_turns_the_rule_reads_back(wheel, mode):
    prog = sito.parse_program(PLANT)
    device = hruba.ProgramDevice(wheel, prog, hruba.table_key(wheel, prog), CANON)
    places = hruba.row_places(wheel.rings)
    covers = {}
    for errors in (0.0, 0.05):
        lines, key, said = hruba.planted_lines_by_rule(wheel, prog, [["w"] * 8] * 30, PLAIN, random.Random(3), "sign", hruba.TurnRule(mode, 2), errors)
        assert key and len(lines) == len(said) == 30
        text = [[hruba.word_readings(w, CANON) for w in row] for row in lines]
        text, indicators = hruba.split_indicators(text, hruba.TurnRule(mode, 2))
        assert all(i in hruba.INDICATOR_LETTERS for i in indicators)
        cut = [[device.cut(w) for w in row] for row in text]
        for step in (2, 1):
            covers[errors, step] = hruba.best_offset(device, cut, hruba.relative_turns(text, indicators, hruba.TurnRule(mode, step), places))[1]
        if errors:
            assert any(w.startswith("[") for row in said for w in row)
    assert covers[0.0, 2] > 0.9 and covers[0.05, 2] > 0.8
    assert covers[0.0, 2] > covers[0.0, 1] + 0.05


def test_a_rule_of_turns_needs_its_own_tag(monkeypatch):
    base = ["lamac_hruba.py", "--cap", "1"]
    for argv in (
        ["--turns", "indicator", "--step", "2", "--tag", "shbench_open_s2_cap1"],
        ["--turns", "indicator", "--step", "2", "--tag", "shbench_open_s2_cap1_ind_k3"],
        ["--turns", "indicator", "--step", "2", "--tag", "shbench_open_s2_cap1_ind_k2_k3"],
        ["--turns", "prevword", "--step", "2", "--tag", "shbench_open_s2_cap1_ind_k2"],
        ["--step", "2", "--tag", "shbench_open_s2_cap1"],
        ["--tag", "shbench_open_s2_cap1_k2"],
        ["--turns", "indicator", "--direction", "-1", "--tag", "shbench_open_s2_cap1_ind_k0"],
        ["--turns", "indicator", "--sh", "glyph", "--tag", "shglyph_s2_cap1_ind_k0"],
        ["--plant-errors", "0.04", "--plant", PLANT, "--tag", "shbench_open_s2_cap1"],
    ):
        monkeypatch.setattr(sys, "argv", [*base, *argv])
        with pytest.raises(SystemExit):
            hruba.parse_args()
    monkeypatch.setattr(sys, "argv", [*base, "--turns", "indicator", "--step", "2", "--tag", "shbench_open_s2_cap1_ind_k2"])
    args = hruba.parse_args()
    assert hruba.turn_rule_of(args) == hruba.TurnRule("indicator", 2) and args.step == 0
    monkeypatch.setattr(sys, "argv", [*base, "--turns", "prevword", "--step", "-1", "--direction", "-1", "--tag", "shbench_open_s2_cap1_prevword_km1_rev"])
    assert hruba.turn_rule_of(hruba.parse_args()) == hruba.TurnRule("prevword", -1, -1)
    monkeypatch.setattr(sys, "argv", [*base, "--tag", "shbench_open_s2_cap1"])
    assert hruba.turn_rule_of(hruba.parse_args()) is None


def test_a_rule_of_turns_stays_in_the_topic_hruba_with_a_job_of_its_own():
    line = "hruba: --shard 0 --shards 20 --lang latin --cap 1 --turns indicator --step 2 --tag shbench_open_s2_cap1_ind_k2"
    assert lamac_api.topic_of(line) == "hruba"
    name = queue.job_name(line.split())
    assert name == "hruba_0of20_latin_shbench_open_s2_cap1_ind_k2"
    assert queue.topic_of_name(name, ()) == "hruba"
    assert queue.job_name(line.replace("ind_k2", "prevword_k0").split()) != name


def test_the_second_stage_reads_with_the_rule_of_turns(monkeypatch):
    import lamac_hruba_read as read

    monkeypatch.setattr(sys, "argv", ["lamac_hruba_read.py", "--plant", PLANT, "--cap", "1", "--turns", "prevword", "--plant-errors", "0.04", "--tag", "shbench_open_s2_cap1"])
    with pytest.raises(SystemExit):
        read.parse_args()
    monkeypatch.setattr(sys, "argv", ["lamac_hruba_read.py", "--plant", PLANT, "--cap", "1", "--turns", "prevword", "--plant-errors", "0.04", "--tag", "shbench_open_s2_cap1_prevword_k0"])
    args = read.parse_args()
    assert hruba.turn_rule_of(args) == hruba.TurnRule("prevword") and args.plant_errors == 0.04


MANUSCRIPT = "qokeedy daiin chol shey okaiin qokain cthey dar okedy sholdy ykeey chedy otaiin lchedy qokal".split()
MS_LINES = [[MANUSCRIPT[(i * 8 + j) % len(MANUSCRIPT)] for j in range(8)] for i in range(30)]
MS_PAGES = [f"f{i // 6}" for i in range(30)]
PLANT_A = "k2 opposite prev proj_above + prev prev proj_below"
DIGESTS_BEFORE_FOREIGN = {
    (PLANT_A, "coverage"): "278a4596d60042af",
    (PLANT_A, "indicator"): "3fcba5e06b40904c",
    (PLANT_A, "prevword"): "03118f5046e898db",
    (PLANT, "coverage"): "28d3d8325ebae337",
    (PLANT, "indicator"): "649e63d0dc76d2da",
    (PLANT, "prevword"): "3b77d17510decdb0",
}


def planted(wheel, prog_s: str, mode: str, foreign: float, errors: float = 0.04, foreign_mode: str = "replace"):
    prog = sito.parse_program(prog_s)
    nulls = hruba.ForeignPieces(wheel, prog, MS_LINES, foreign, foreign_mode) if foreign else None
    if mode == "coverage":
        return hruba.planted_lines(wheel, prog, MS_PAGES, MS_LINES, PLAIN, random.Random(3), "sign", nulls)
    return hruba.planted_lines_by_rule(wheel, prog, MS_LINES, PLAIN, random.Random(3), "sign", hruba.TurnRule(mode, 2), errors, nulls)


@pytest.mark.parametrize("key", list(DIGESTS_BEFORE_FOREIGN))
def test_the_plant_without_foreign_pieces_is_the_plant_before_them_bit_by_bit(wheel, key):
    out = planted(wheel, *key, 0.0)
    assert hashlib.sha256(json.dumps(out, sort_keys=True).encode()).hexdigest()[:16] == DIGESTS_BEFORE_FOREIGN[key]


@pytest.mark.parametrize("foreign_mode", ["replace", "insert"])
@pytest.mark.parametrize("mode", ["coverage", "indicator", "prevword"])
def test_foreign_pieces_lower_the_cover_and_keep_the_key_and_the_plain_text(wheel, mode, foreign_mode):
    prog = sito.parse_program(PLANT_A)
    device = hruba.ProgramDevice(wheel, prog, hruba.table_key(wheel, prog), CANON)
    places = hruba.row_places(wheel.rings)
    covers = {}
    for foreign in (0.0, 0.5):
        out = planted(wheel, PLANT_A, mode, foreign, foreign_mode=foreign_mode)
        assert out[1] == planted(wheel, PLANT_A, mode, 0.0)[1]
        if mode == "indicator":
            assert out[2] == planted(wheel, PLANT_A, mode, 0.0)[2]
        text = [[hruba.word_readings(w, CANON) for w in row] for row in out[0]]
        if mode == "coverage":
            cut = [[device.cut(w) for w in row] for row in text]
            pieces = [p for row in cut for ps in row for p in ps]
            covers[foreign] = sum(p in device.item_of for p in pieces) / len(pieces)
            continue
        rule = hruba.TurnRule(mode, 2)
        text, indicators = hruba.split_indicators(text, rule)
        cut = [[device.cut(w) for w in row] for row in text]
        covers[foreign] = hruba.best_offset(device, cut, hruba.relative_turns(text, indicators, rule, places))[1]
    assert covers[0.5] < covers[0.0] - 0.1


def test_a_foreign_chunk_is_manuscript_the_program_does_not_write_at_the_turn(wheel):
    prog = sito.parse_program(PLANT_A)
    nulls = hruba.ForeignPieces(wheel, prog, MS_LINES, 1.0)
    for turn in range(kolo.TURNS):
        chunk = nulls.write("ol", turn)
        assert any(chunk in w for w in MANUSCRIPT)
        assert not any(p in nulls.device.by_turn[turn] for p in nulls.device.cut(hruba.word_readings(chunk, CANON)))
    assert hruba.ForeignPieces(wheel, prog, MS_LINES, 0.0).write("ol", 3) == "ol"


def test_inserted_nulls_follow_the_piece_and_make_the_share_of_the_output(wheel):
    nulls = hruba.ForeignPieces(wheel, sito.parse_program(PLANT_A), MS_LINES, 0.7, "insert")
    written = [nulls.write("o", turn % kolo.TURNS) for turn in range(3000)]
    assert all(w.startswith("o") for w in written)
    chunks = sum(len(canon.UNIT.findall(w)) - 1 for w in written)
    assert 0.65 < chunks / (chunks + len(written)) < 0.75


def test_the_foreign_share_needs_the_plant_and_its_own_tag_in_the_topic_hruba(monkeypatch):
    import lamac_hruba_read as read

    base = ["lamac_hruba.py", "--cap", "1", "--plant", PLANT_A, "--turns", "prevword", "--plant-errors", "0.04"]
    for argv in (
        ["--plant-foreign", "0.4", "--tag", "shbench_open_s2_cap1_prevword_k0"],
        ["--plant-foreign", "0.4", "--tag", "shbench_open_s2_cap1_prevword_k0_for50"],
        ["--tag", "shbench_open_s2_cap1_prevword_k0_for40"],
        ["--plant-foreign", "1.5", "--tag", "shbench_open_s2_cap1_prevword_k0_for150"],
    ):
        monkeypatch.setattr(sys, "argv", [*base, *argv])
        with pytest.raises(SystemExit):
            hruba.parse_args()
    monkeypatch.setattr(sys, "argv", ["lamac_hruba.py", "--cap", "1", "--plant-foreign", "0.4", "--tag", "shbench_open_s2_cap1_for40"])
    with pytest.raises(SystemExit):
        hruba.parse_args()
    monkeypatch.setattr(sys, "argv", [*base, "--plant-foreign", "0.4", "--tag", "shbench_open_s2_cap1_prevword_k0_for40"])
    assert hruba.parse_args().plant_foreign == 0.4
    monkeypatch.setattr(sys, "argv", ["lamac_hruba_read.py", "--plant", PLANT_A, "--cap", "1", "--plant-foreign", "0.5", "--tag", "shbench_open_s2_cap1_for50"])
    assert read.parse_args().plant_foreign == 0.5

    for argv in (
        ["--plant-foreign", "0.7", "--plant-foreign-mode", "insert", "--tag", "shbench_open_s2_cap1_prevword_k0_for70"],
        ["--plant-foreign", "1", "--plant-foreign-mode", "insert", "--tag", "shbench_open_s2_cap1_prevword_k0_ins100"],
        ["--plant-foreign-mode", "insert", "--tag", "shbench_open_s2_cap1_prevword_k0"],
    ):
        monkeypatch.setattr(sys, "argv", [*base, *argv])
        with pytest.raises(SystemExit):
            hruba.parse_args()
    monkeypatch.setattr(sys, "argv", [*base, "--plant-foreign", "0.7", "--plant-foreign-mode", "insert", "--tag", "shbench_open_s2_cap1_prevword_k0_ins70"])
    assert hruba.parse_args().plant_foreign_mode == "insert"

    line = f"hruba: --shard 1 --shards 75 --lang latin --cap 1 --plant-foreign 0.4 --tag shbench_open_s2_cap1_ind_k0_for40 --plant {PLANT_A}"
    assert lamac_api.topic_of(line) == "hruba"
    name = queue.job_name(line.split())
    assert name.endswith("_for40") and name.startswith("hruba_plant_1of75_latin_")
    assert queue.topic_of_name(name, ()) == "hruba"
    inserted = line.replace("for40", "ins70").replace("0.4", "0.7 --plant-foreign-mode insert")
    assert lamac_api.topic_of(inserted) == "hruba"
    assert queue.job_name(inserted.split()).endswith("_ins70") and queue.topic_of_name(queue.job_name(inserted.split()), ()) == "hruba"


def test_a_foreign_chunk_drawn_as_it_falls_may_be_written_by_the_program(wheel):
    prog = sito.parse_program(PLANT_A)
    nulls = hruba.ForeignPieces(wheel, prog, MS_LINES, 1.0, avoid=False)
    written = 0
    for turn in range(kolo.TURNS):
        for _ in range(20):
            chunk = nulls.write("ol", turn)
            assert any(chunk in w for w in MANUSCRIPT)
            written += any(p in nulls.device.by_turn[turn] for p in nulls.device.cut(hruba.word_readings(chunk, CANON)))
    assert written > 0


def test_the_copying_slip_swaps_one_unit_of_the_word():
    word = "qokeedy"
    units = canon.UNIT.findall(word)
    for seed in range(20):
        slipped = canon.UNIT.findall(hruba.copying_slip(word, ["o", "k", "aiin", "d"], random.Random(seed)))
        assert len(slipped) == len(units) and sum(a != b for a, b in zip(units, slipped)) == 1


def test_local_errors_never_leave_a_word_out(wheel):
    prog = sito.parse_program(PLANT_A)
    rule = hruba.TurnRule("indicator", 2)
    _, _, mixed = hruba.planted_lines_manuscript(wheel, prog, MS_PAGES, MS_LINES, PLAIN, random.Random(3), "sign", rule, 0.5)
    lines, _, local = hruba.planted_lines_manuscript(wheel, prog, MS_PAGES, MS_LINES, PLAIN, random.Random(3), "sign", rule, 0.5, None, "local")
    assert any(w.startswith("[") for row in mixed for w in row)
    assert not any(w.startswith("[") for row in local for w in row)
    clean, _, _ = hruba.planted_lines_manuscript(wheel, prog, MS_PAGES, MS_LINES, PLAIN, random.Random(3), "sign", rule, 0.0)
    assert [len(row) for row in lines] == [len(row) for row in clean]


def test_the_foreign_draw_and_the_local_errors_need_their_options_and_tags(monkeypatch):
    base = ["lamac_hruba.py", "--cap", "1", "--plant", PLANT, "--turns", "indicator", "--step", "2", "--plant-errors", "0.04", "--score", "s3c", "--plant-shape", "manuscript"]
    tag = "shbench_open_s3c_cap1_ind_k2_s18_msh"
    for argv in (
        ["--plant-foreign-draw", "any", "--tag", f"{tag}_fany"],
        ["--plant-foreign", "0.85", "--plant-foreign-draw", "any", "--tag", f"{tag}_for85"],
        ["--plant-foreign", "0.85", "--tag", f"{tag}_for85_fany"],
        ["--plant-error-kind", "local", "--tag", tag],
    ):
        monkeypatch.setattr(sys, "argv", [*base, *argv])
        with pytest.raises(SystemExit):
            hruba.parse_args()
    monkeypatch.setattr(sys, "argv", ["lamac_hruba.py", "--cap", "1", "--plant", PLANT, "--turns", "indicator", "--step", "2", "--plant-errors", "0.04", "--plant-error-kind", "local", "--tag", "shbench_open_s2_cap1_ind_k2_errloc"])
    with pytest.raises(SystemExit):
        hruba.parse_args()
    monkeypatch.setattr(sys, "argv", [*base, "--plant-foreign", "0.85", "--plant-foreign-draw", "any", "--plant-error-kind", "local", "--tag", f"{tag}_for85_fany_errloc"])
    args = hruba.parse_args()
    assert args.plant_foreign_draw == "any" and args.plant_error_kind == "local"
    monkeypatch.setattr(sys, "argv", [*base, "--plant-foreign", "0.85", "--tag", f"{tag}_for85"])
    args = hruba.parse_args()
    assert args.plant_foreign_draw == "avoid" and args.plant_error_kind == "mixed"


def test_the_unfiltered_plant_belongs_to_a_try_of_a_plant(monkeypatch, tmp_path):
    tag = ["--cap", "1", "--tag", "shbench_open_s2_cap1"]
    for argv in (["--plant-unfiltered"], ["--plant", PLANT, "--plant-unfiltered", "--checkpoint", str(tmp_path / "c.json")]):
        monkeypatch.setattr(sys, "argv", ["lamac_hruba.py", *tag, *argv])
        with pytest.raises(SystemExit):
            hruba.parse_args()
    monkeypatch.setattr(sys, "argv", ["lamac_hruba.py", *tag, "--plant", PLANT, "--plant-unfiltered"])
    assert hruba.parse_args().plant_unfiltered
