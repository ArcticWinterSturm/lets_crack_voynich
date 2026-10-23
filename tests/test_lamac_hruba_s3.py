import sys
import json
import random
import hashlib
import argparse
from types import SimpleNamespace
from collections import Counter

import pytest

import lamac
import lamac_native
import lamac_kolo as kolo
import lamac_sito as sito
import lamac_hruba as hruba
import wheel_programs as wp
from language_model import Language

CANON = hruba.Reading()
MANUSCRIPT = "qokeedy daiin chol shey okaiin qokain cthey dar okedy sholdy ykeey chedy otaiin lchedy qokal".split()
MS_LINES = [[MANUSCRIPT[(i * 8 + j) % len(MANUSCRIPT)] for j in range(8)] for i in range(30)]
MS_PAGES = [f"f{i // 6}" for i in range(30)]
PLANT_A = "k2 opposite prev proj_above + prev prev proj_below"
TABLE_LIKE = "k2 quarter proj_above"
RIVALS = (TABLE_LIKE, "k3 facing twin whole", "k2 next opposite proj_below + next twin whole")
PLAIN = SimpleNamespace(held_out="gallia est omnis divisa in partes tres quarum unam incolunt belgae aliam aquitani tertiam qui ipsorum lingua celtae nostra galli appellantur".split() * 30)
S2_DIGEST = "5fd076dd8b9f9631"
S3B_DIGEST = "aa8ca7d336049134"


@pytest.fixture(scope="module")
def wheel():
    return wp.Wheel(kolo.load_rings())


@pytest.fixture(scope="module")
def lang():
    return Language("latin", "medieval")


def text_of(wheel, lines, rule):
    text = [[hruba.word_readings(w, CANON) for w in ws] for ws in lines]
    if not rule:
        return text, None
    text, indicators = hruba.split_indicators(text, rule)
    return text, hruba.relative_turns(text, indicators, rule, hruba.row_places(wheel.rings))


def scored(wheel, lang, name, text, rel, score, moves=3000):
    prog = sito.parse_program(name)
    device = hruba.ProgramDevice(wheel, prog, hruba.table_key(wheel, prog), CANON)
    cut = [[device.cut(w) for w in ws] for ws in text]
    args = argparse.Namespace(moves=moves, cap=1, freq_cost=0.0, step=0, click="row", mode="shift", row12="r", state="pageline", lang="latin", part="rukopis", checkpoint=None, status_dir=None, draws=1, control_draws=1, variant="hruba", bench="sign", restarts=1, tie_cost=0.5, control_deviation=0.4, null="random")
    job = kolo.WheelJob(args, lang, lamac.unigram_entropy(lang), device, {0: 0})
    job.state = {"done": {}, "phase": None}
    return hruba.score_program(job, device, cut, MS_PAGES, "pageline", rel, score)[0]


@pytest.mark.skipif(lamac_native.LIB is None, reason="the digest is of the native annealer")
def test_s2_scores_bit_by_bit_as_before_s3(wheel, lang):
    out = {}
    for mode in ("coverage", "prevword"):
        rule = None if mode == "coverage" else hruba.TurnRule("prevword", 0)
        prog = sito.parse_program(PLANT_A)
        if rule:
            lines, _, _ = hruba.planted_lines_by_rule(wheel, prog, MS_LINES, PLAIN, random.Random(3), "sign", rule, 0.04)
        else:
            lines, _ = hruba.planted_lines(wheel, prog, MS_PAGES, MS_LINES, PLAIN, random.Random(3), "sign")
        text, rel = text_of(wheel, lines, rule)
        for name in (PLANT_A, TABLE_LIKE):
            f = scored(wheel, lang, name, text, rel, "s2")
            out[f"{mode} {name}"] = {k: f[k] for k in ("single", "program_bits", "null", "gain", "vs_single")}
    assert hashlib.sha256(json.dumps(out, sort_keys=True).encode()).hexdigest()[:16] == S2_DIGEST


def s3b_fingerprint(wheel, lang) -> dict:
    """The s3b fields (and its shuffled text) of the plant and a table-like rival under both kinds of turns: the digest s3c must leave alone."""
    out = {}
    for mode in ("coverage", "prevword"):
        rule = None if mode == "coverage" else hruba.TurnRule("prevword", 0)
        prog = sito.parse_program(PLANT_A)
        if rule:
            lines, _, _ = hruba.planted_lines_by_rule(wheel, prog, MS_LINES, PLAIN, random.Random(3), "sign", rule, 0.04)
        else:
            lines, _ = hruba.planted_lines(wheel, prog, MS_PAGES, MS_LINES, PLAIN, random.Random(3), "sign")
        text = [[hruba.word_readings(w, CANON) for w in ws] for ws in lines]
        rel = None
        if rule:
            text, indicators = hruba.split_indicators(text, rule)
            rel = hruba.relative_turns(text, indicators, rule, hruba.row_places(wheel.rings))
        shuffled = hruba.shuffled_words(text, random.Random(1009))
        null_text = (shuffled, hruba.relative_turns(shuffled, indicators, rule, hruba.row_places(wheel.rings)) if rule else None)
        for name in (PLANT_A, TABLE_LIKE):
            p = sito.parse_program(name)
            device = hruba.ProgramDevice(wheel, p, hruba.table_key(wheel, p), CANON)
            cut = [[device.cut(w) for w in ws] for ws in text]
            job = job_of(lang, device)
            f = hruba.score_program(job, device, cut, MS_PAGES, "pageline", rel, "s3")[0]
            f |= hruba.shuffled_fields(job, device, null_text, MS_PAGES, "pageline", f["gain"])
            out[f"{mode} {name}"] = {k: v for k, v in f.items() if k != "turns" and not k.startswith("wl_")}
    return out


def job_of(lang, device, moves=3000, null_draws=None):
    args = argparse.Namespace(moves=moves, cap=1, freq_cost=0.0, step=0, click="row", mode="shift", row12="r", state="pageline", lang="latin", part="rukopis", checkpoint=None, status_dir=None, draws=1, control_draws=1, variant="hruba", bench="sign", restarts=1, tie_cost=0.5, control_deviation=0.4, null="random")
    if null_draws is not None:
        args.null_draws = null_draws
    job = kolo.WheelJob(args, lang, lamac.unigram_entropy(lang), device, {0: 0})
    job.state = {"done": {}, "phase": None}
    return job


@pytest.mark.skipif(lamac_native.LIB is None, reason="the digest is of the native annealer")
def test_s3b_scores_bit_by_bit_as_before_s3c(wheel, lang):
    out = s3b_fingerprint(wheel, lang)
    assert hashlib.sha256(json.dumps(out, sort_keys=True).encode()).hexdigest()[:16] == S3B_DIGEST


def test_s3_gives_a_table_like_program_no_gain_on_text_it_does_not_encipher(wheel, lang):
    lines = [words for _, words in lamac.lines_with_pages("23")[:120]]
    text, _ = text_of(wheel, lines, None)
    f = scored(wheel, lang, TABLE_LIKE, text, None, "s3")
    assert f["turn_written"] > 0.5
    assert abs(f["gain"]) < 0.05
    assert "null" not in f and f["score"] == "s3"


def test_s3_ranks_the_plant_first(wheel, lang):
    lines, _ = hruba.planted_lines(wheel, sito.parse_program(PLANT_A), MS_PAGES, MS_LINES, PLAIN, random.Random(3), "sign")
    text, _ = text_of(wheel, lines, None)
    gains = {name: scored(wheel, lang, name, text, None, "s3")["gain"] for name in (PLANT_A, *RIVALS)}
    assert max(gains, key=gains.get) == PLANT_A
    assert gains[PLANT_A] > 0.3 and abs(gains[TABLE_LIKE]) < 0.05


def test_the_regrouped_null_keeps_the_written_pieces_and_every_cells_count():
    table = tuple((("ol", "dy", "ar", "or") if t % 2 else ("dy", "ol", "or", "ar")) for t in range(kolo.TURNS))
    device = hruba.ProgramDevice(None, None, table, CANON)
    cut = [[["ol", "dy"], ["ar", "qo"]], [["or", "ol"]]]
    turns = [[0, 1], [2]]
    regrouped = hruba.regrouped_cells(device, cut, turns, random.Random(1))
    assert set(regrouped) == {"ol", "dy", "ar", "or"} and set(regrouped.values()) <= set(device.signs)
    program = hruba.items_at_turns(device, cut, turns)
    null = hruba.items_at_turns(device, cut, turns, regrouped)
    assert [[len(x) for _, x in row] for row in program] == [[len(x) for _, x in row] for row in null]
    assert [x for row in program for _, xs in row for x in xs if x not in device.signs] == ["qo"] == [x for row in null for _, xs in row for x in xs if x not in device.signs]
    assert hruba.written_pieces(device, cut, turns) == 5


def test_s3_needs_its_own_tag_and_min_written_belongs_to_it(monkeypatch):
    for argv in (
        ["--score", "s3", "--tag", "shbench_open_s2_cap1"],
        ["--score", "s3", "--tag", "shbench_open_s2_s3_cap1"],
        ["--tag", "shbench_open_s3b_cap1"],
        ["--tag", "shbench_open_s2_s3_cap1"],
        ["--min-written", "500", "--tag", "shbench_open_s2_cap1"],
        ["--score", "s3", "--tag", "shbench_open_s3_cap1"],
        ["--score", "s3", "--tag", "shbench_open_s3_s3b_cap1"],
    ):
        monkeypatch.setattr(sys, "argv", ["lamac_hruba.py", "--cap", "1", *argv])
        with pytest.raises(SystemExit):
            hruba.parse_args()
    monkeypatch.setattr(sys, "argv", ["lamac_hruba.py", "--cap", "1", "--score", "s3", "--tag", "shbench_open_s3b_cap1"])
    args = hruba.parse_args()
    assert args.score == "s3" and args.min_written is None and args.null_text == "none"
    cut = [[["ol"] * 10] * 100]
    assert hruba.min_written(args, cut, None) == 300 and hruba.min_written(args, [[["ol"] * 10] * 1000], None) == 500
    for argv in (["--score", "s3", "--null-text", "shuffled", "--tag", "shbench_open_s3b_cap1"], ["--null-text", "shuffled", "--tag", "shbench_open_s2_cap1_nsh"]):
        monkeypatch.setattr(sys, "argv", ["lamac_hruba.py", "--cap", "1", *argv])
        with pytest.raises(SystemExit):
            hruba.parse_args()
    monkeypatch.setattr(sys, "argv", ["lamac_hruba.py", "--cap", "1", "--score", "s3", "--null-text", "shuffled", "--tag", "shbench_open_s3b_cap1_nsh"])
    assert hruba.parse_args().null_text == "shuffled"
    assert hruba.ranking_score({"score": "s3", "gain": 0.2, "gain_diff": 0.05, "vs_single": -1.0}) == 0.05
    monkeypatch.setattr(sys, "argv", ["lamac_hruba.py", "--cap", "1", "--tag", "shbench_open_s2_cap1"])
    assert hruba.parse_args().score == "s2"
    assert hruba.ranking_score({"score": "s3", "gain": 0.2, "vs_single": -1.0}) == 0.2
    assert hruba.ranking_score({"gain": 0.2, "vs_single": -1.0}) == -1.0


def test_the_manuscript_shaped_plant_needs_the_plant_and_its_tag(monkeypatch):
    import lamac_hruba_read as read

    base = ["lamac_hruba.py", "--cap", "1"]
    for argv in (
        ["--plant-shape", "manuscript", "--tag", "shbench_open_s3b_cap1_msh", "--score", "s3"],
        ["--plant", PLANT_A, "--plant-shape", "manuscript", "--tag", "shbench_open_s2_cap1"],
        ["--plant", PLANT_A, "--tag", "shbench_open_s2_cap1_msh"],
    ):
        monkeypatch.setattr(sys, "argv", [*base, *argv])
        with pytest.raises(SystemExit):
            hruba.parse_args()
    monkeypatch.setattr(sys, "argv", [*base, "--plant", PLANT_A, "--plant-shape", "manuscript", "--plant-foreign", "0.7", "--plant-foreign-mode", "insert", "--score", "s3", "--tag", "shbench_open_s3b_cap1_msh_ins70"])
    assert hruba.parse_args().plant_shape == "manuscript"
    monkeypatch.setattr(sys, "argv", ["lamac_hruba_read.py", "--plant", PLANT_A, "--cap", "1", "--plant-shape", "manuscript", "--score", "s3", "--tag", "shbench_open_s3b_cap1_msh"])
    assert read.parse_args().score == "s3"


@pytest.mark.parametrize("rule", [None, hruba.TurnRule("prevword", 0)])
def test_the_manuscript_shaped_plant_keeps_the_words_lengths_in_pieces_and_one_plain_text(wheel, rule):
    prog = sito.parse_program(PLANT_A)
    device = hruba.ProgramDevice(wheel, prog, hruba.table_key(wheel, prog), CANON)
    lines, key, said = hruba.planted_lines_manuscript(wheel, prog, MS_PAGES, MS_LINES, PLAIN, random.Random(3), "sign", rule)
    assert len(lines) == len(MS_LINES)
    stream = "".join(c for w in PLAIN.held_out for c in w if c in key)
    assert "".join(w for row in said for w in row)[:200] in stream + stream
    text, _ = text_of(wheel, lines, rule)
    if rule is None:
        shape = [len(device.cut(hruba.word_readings(w, CANON))) for row in MS_LINES for w in row]
        planted = [len(device.cut(w)) for row in text for w in row]
        assert abs(sum(planted) / len(planted) - sum(shape) / len(shape)) < 0.3
    nulls = hruba.ForeignPieces(wheel, prog, MS_LINES, 0.7, "insert")
    inserted, _, said_in = hruba.planted_lines_manuscript(wheel, prog, MS_PAGES, MS_LINES, PLAIN, random.Random(3), "sign", rule, 0.0, nulls)
    assert sum(len(w) for row in said_in for w in row) < 0.5 * sum(len(w) for row in said for w in row)


def test_the_shuffled_text_keeps_every_word_and_every_line_length():
    text = [[("a",), ("b",)], [], [("c",), ("d",), ("e",)]]
    out = hruba.shuffled_words(text, random.Random(1))
    assert [len(r) for r in out] == [2, 0, 3] and sorted(w for r in out for w in r) == sorted(w for r in text for w in r)


def test_the_plant_on_its_shuffled_text_loses_its_gain(wheel, lang):
    lines, _ = hruba.planted_lines(wheel, sito.parse_program(PLANT_A), MS_PAGES, MS_LINES, PLAIN, random.Random(3), "sign")
    text, _ = text_of(wheel, lines, None)
    prog = sito.parse_program(PLANT_A)
    device = hruba.ProgramDevice(wheel, prog, hruba.table_key(wheel, prog), CANON)
    cut = [[device.cut(w) for w in ws] for ws in text]
    args = argparse.Namespace(moves=3000, cap=1, freq_cost=0.0, step=0, click="row", mode="shift", row12="r", state="pageline", lang="latin", part="rukopis", checkpoint=None, status_dir=None, draws=1, control_draws=1, variant="hruba", bench="sign", restarts=1, tie_cost=0.5, control_deviation=0.4, null="random")
    job = kolo.WheelJob(args, lang, lamac.unigram_entropy(lang), device, {0: 0})
    job.state = {"done": {}, "phase": None}
    f = hruba.score_program(job, device, cut, MS_PAGES, "pageline", None, "s3")[0]
    g = hruba.shuffled_fields(job, device, (hruba.shuffled_words(text, random.Random(1009)), None), MS_PAGES, "pageline", f["gain"])
    assert g["gain_diff"] > 0.1 and g["gain_shuffled"] < f["gain"] - 0.1


def test_the_s3_rank_is_the_smaller_of_the_gain_and_the_diff():
    rival = {"score": "s3", "gain": 0.064, "gain_shuffled": -0.238, "gain_diff": 0.302, "vs_single": 0.0}
    plant = {"score": "s3", "gain": 0.203, "gain_shuffled": -0.066, "gain_diff": 0.269, "vs_single": 0.0}
    assert hruba.ranking_score(rival) == 0.064 and hruba.ranking_score(plant) == 0.203
    assert hruba.ranking_score({"score": "s3", "gain": 0.3, "gain_diff": 0.1}) == 0.1


def test_a_cover_band_needs_its_own_tag(monkeypatch):
    base = ["lamac_hruba.py", "--cap", "1", "--score", "s3"]
    for argv in (
        ["--min-cover", "0.2", "--max-cover", "0.4", "--tag", "shbench_open_s3b_cap1"],
        ["--min-cover", "0.2", "--max-cover", "0.4", "--tag", "shbench_open_s3b_cap1_cov10to40"],
        ["--min-cover", "0.4", "--max-cover", "0.2", "--tag", "shbench_open_s3b_cap1_cov40to20"],
        ["--tag", "shbench_open_s3b_cap1_cov20to40"],
    ):
        monkeypatch.setattr(sys, "argv", [*base, *argv])
        with pytest.raises(SystemExit):
            hruba.parse_args()
    monkeypatch.setattr(sys, "argv", [*base, "--min-cover", "0.2", "--max-cover", "0.4", "--tag", "shbench_open_s3b_cap1_cov20to40"])
    args = hruba.parse_args()
    assert args.max_cover == 0.4 and args.min_cover == 0.2


def test_the_dashboard_ranks_s3_records_by_their_rank_apart_from_vs_single():
    import lamac_dashboard

    records = [
        {"program": "plant", "score": "s3", "gain": 0.203, "gain_diff": 0.269, "vs_single": 0.09},
        {"program": "rival", "score": "s3", "gain": 0.064, "gain_diff": 0.302, "vs_single": 0.5},
        {"program": "old", "gain": 0.1, "vs_single": 0.2},
    ]
    summary = lamac_dashboard.summarize({"records": records, "finished": True})
    assert summary["top_s3"][0] == [0.203, "plant"] and [label for _, _, label in summary["top"]] == ["old"]
    headline, lines = lamac_dashboard.family_numbers([summary])
    assert any(line.startswith("best (s3, min(gain, diff)): plant (+0.203)") for line in lines)


def test_the_regrouped_null_keeps_the_count_of_every_cell():
    table = (("ol", "dy", "ar", "or", "y", "o"),) * kolo.TURNS
    device = hruba.ProgramDevice(None, None, table, CANON)
    cut = [[["ol"] * 9 + ["dy"] * 5 + ["ar", "or", "y", "o"] for _ in range(4)]]
    turns = [[t % kolo.TURNS for t in range(4)]]
    program = Counter(c for row in hruba.items_at_turns(device, cut, turns) for _, xs in row for c in xs)
    for seed in range(5):
        regrouped = hruba.regrouped_cells(device, cut, turns, random.Random(seed))
        null = Counter(c for row in hruba.items_at_turns(device, cut, turns, regrouped) for _, xs in row for c in xs)
        assert sorted(null.values()) == sorted(program.values())


def test_the_exact_null_keeps_every_cells_count_when_one_piece_dominates():
    table = tuple(tuple(("e", "ol", "dy", "ar", "or", "y")[(i + t) % 6] for i in range(6)) for t in range(kolo.TURNS))
    device = hruba.ProgramDevice(None, None, table, CANON)
    cut = [[["e"] * 40 + ["ol"] * 3 + ["dy", "ar", "or", "y", "qo"]] for _ in range(kolo.TURNS)]
    turns = [[t] for t in range(kolo.TURNS)]
    program = Counter(c for row in hruba.items_at_turns(device, cut, turns) for _, xs in row for c in xs)
    nulls, overlap = hruba.exact_regroupings(device, cut, turns, 4)
    fragments = hruba.program_fragments(device, cut, turns)
    assert sum(fragments.values()) == hruba.written_pieces(device, cut, turns) and len(nulls) == 4 and overlap < 0.5
    for cells in nulls:
        assert set(cells) == set(fragments)
        null = Counter(c for row in hruba.items_at_turns(device, cut, turns, fragment_cells=cells) for _, xs in row for c in xs)
        assert null == program
    assert any(cells != {f: f[1] for f in fragments} for cells in nulls)


def test_a_table_is_unmeasurable_by_s3c_and_the_plant_is_first(wheel, lang):
    lines, _ = hruba.planted_lines(wheel, sito.parse_program(PLANT_A), MS_PAGES, MS_LINES, PLAIN, random.Random(3), "sign")
    text, _ = text_of(wheel, lines, None)
    out = {}
    for name in (PLANT_A, *RIVALS):
        prog = sito.parse_program(name)
        device = hruba.ProgramDevice(wheel, prog, hruba.table_key(wheel, prog), CANON)
        cut = [[device.cut(w) for w in ws] for ws in text]
        turns = hruba.fixed_word_turns(device, cut, MS_PAGES, "pageline", None)
        if hruba.s3c_unmeasurable(device, [(cut, turns)], 3) is not None:
            out[name] = None
            continue
        out[name] = hruba.score_program(job_of(lang, device, null_draws=3), device, cut, MS_PAGES, "pageline", None, "s3c")[0]
    assert out[TABLE_LIKE] is None and out[PLANT_A] is not None
    plant = out[PLANT_A]
    assert plant["s3_null"] == "exact" and plant["null_draws"] == 3 and plant["gain_sd"] >= 0 and plant["null_overlap"] <= hruba.S3C_MAX_OVERLAP
    assert plant["gain"] > 0.3 and all(f is None or f["gain"] < plant["gain"] for name, f in out.items() if name != PLANT_A)
    assert hruba.ranking_score(plant) == plant["gain"]


def test_s3c_needs_its_own_tag_and_null_draws_belong_to_it(monkeypatch):
    base = ["lamac_hruba.py", "--cap", "1"]
    for argv in (
        ["--score", "s3c", "--tag", "shbench_open_s3b_cap1"],
        ["--score", "s3c", "--tag", "shbench_open_s3c_s3b_cap1"],
        ["--score", "s3", "--tag", "shbench_open_s3c_cap1"],
        ["--score", "s3", "--null-draws", "5", "--tag", "shbench_open_s3b_cap1"],
        ["--score", "s3c", "--null-draws", "1", "--tag", "shbench_open_s3c_cap1_nd1"],
        ["--score", "s3c", "--null-draws", "8", "--tag", "shbench_open_s3c_cap1"],
        ["--score", "s3c", "--tag", "shbench_open_s3c_cap1_nd5"],
    ):
        monkeypatch.setattr(sys, "argv", [*base, *argv])
        with pytest.raises(SystemExit):
            hruba.parse_args()
    monkeypatch.setattr(sys, "argv", [*base, "--score", "s3c", "--null-text", "shuffled", "--tag", "shbench_open_s3c_cap1_nsh"])
    args = hruba.parse_args()
    assert args.null_draws == hruba.S3C_DRAWS and hruba.null_draws(args) == hruba.S3C_DRAWS
    monkeypatch.setattr(sys, "argv", [*base, "--score", "s3c", "--null-draws", "8", "--tag", "shbench_open_s3c_cap1_nd8"])
    assert hruba.parse_args().null_draws == 8
    monkeypatch.setattr(sys, "argv", [*base, "--score", "s3", "--tag", "shbench_open_s3b_cap1"])
    assert hruba.parse_args().null_draws is None
