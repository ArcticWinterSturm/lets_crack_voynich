import sys
import random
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


def test_the_canon_reads_every_bench_as_alternatives_and_keeps_t_k_p_f_apart():
    assert hruba.word_readings("chol", CANON) == (("e", "e", "o", "l"),)
    sh = hruba.word_readings("shol", CANON)
    assert len(sh) == 9 and ("s", "e", "e", "o", "l") == sh[0] and ("e", "r", "e", "o", "l") in sh and ("e", "e", "d", "o", "l") in sh
    assert hruba.word_readings("cthy", CANON) == (("t", "e", "e", "y"), ("e", "t", "e", "y"), ("e", "e", "t", "y"))
    assert hruba.word_readings("ckhy", CANON)[0] == ("k", "e", "e", "y")
    assert hruba.word_readings("cfhy", CANON)[0] == ("f", "e", "e", "y")
    assert hruba.word_readings("tokpf", CANON) == (("t", "o", "k", "p", "f"),)
    assert hruba.word_readings("cthy", hruba.Reading("fixed")) == (("t", "e", "e", "y"),)
    assert hruba.word_readings("shol", None) == (("sh", "o", "l"),)


def test_the_a_family_is_one_unit_kept_as_written():
    assert hruba.word_readings("daiin", CANON) == (("d", "aiin"),)
    assert hruba.word_readings("qokain", CANON) == (("q", "o", "k", "ain"),)
    assert hruba.word_readings("oiiry", CANON) == (("o", "i", "r", "y"),)
    assert hruba.word_readings("arals", CANON) == (("ar", "al", "s"),)
    assert hruba.word_readings("dain", None) == (("d", "a", "i", "n"),)


def test_a_bare_c_is_e_or_the_begun_bench_of_the_gallows_after_it():
    assert hruba.word_readings("ctol", CANON) == (("e", "t", "o", "l"), ("t", "e", "e", "o", "l"), ("e", "t", "e", "o", "l"), ("e", "e", "t", "o", "l"))
    assert hruba.word_readings("col", CANON) == (("e", "o", "l"),)
    assert hruba.word_readings("cko", hruba.Reading("fixed"))[1] == ("k", "e", "e", "o")


def test_p_and_f_merge_only_on_request():
    assert hruba.word_readings("fo", CANON) == (("f", "o"),)
    merged = hruba.Reading(merge_pf=True)
    assert hruba.word_readings("fo", merged) == (("p", "o"),)
    assert hruba.word_readings("cfh", merged)[0] == ("p", "e", "e")
    assert hruba.word_readings("to", merged) == (("t", "o"),)


def test_a_word_is_cut_in_the_reading_the_pieces_compose():
    table = (("ese", "ol", "eet"),) * kolo.TURNS
    device = hruba.ProgramDevice(None, None, table, CANON)
    assert device.cut(hruba.word_readings("shol", CANON)) == ["ese", "ol"]
    assert device.cut(hruba.word_readings("cthol", CANON)) == ["eet", "ol"]
    assert device.cut(hruba.word_readings("shy", CANON)) == ["ese", "y"]
    written = hruba.ProgramDevice(None, None, (("sh", "ol"),) * kolo.TURNS, None)
    assert written.cut(hruba.word_readings("shol", None)) == ["sh", "ol"]
    assert written.cut(hruba.word_readings("chol", None)) == ["ch", "ol"]


def test_the_wheel_piece_sh_is_read_as_a_bench_too():
    device = hruba.ProgramDevice(None, None, (("sho", "l"),) * kolo.TURNS, CANON)
    assert device.cut(hruba.word_readings("eedol", CANON)) == ["seeo", "l"]
    assert device.item_of == {"seeo": 0, "l": 1}


def test_every_run_needs_a_tag_naming_its_reading_and_the_score_s2(monkeypatch):
    for argv in (
        [],
        ["--tag", "v2"],
        ["--tag", "shbench_open"],
        ["--tag", "shbench_s2"],
        ["--bench-order", "fixed", "--tag", "shbench_open_s2_cap2"],
        ["--sh", "glyph", "--bench-order", "fixed", "--tag", "shglyph_s2_cap2"],
        ["--sh", "glyph"],
        ["--merge-pf", "--tag", "shbench_open_s2_cap2"],
        ["--tag", "shbench_open_mergepf_s2_cap2"],
        ["--foreign", "keep", "--tag", "shbench_open_s2_cap2"],
        ["--tag", "shbench_open_keepforeign_s2_cap2"],
    ):
        monkeypatch.setattr(sys, "argv", ["lamac_hruba.py", *argv])
        with pytest.raises(SystemExit):
            hruba.parse_args()
    monkeypatch.setattr(sys, "argv", ["lamac_hruba.py", "--tag", "shbench_open_s2_cap2"])
    args = hruba.parse_args()
    assert hruba.reading_of(args) == CANON and args.foreign == "drop"
    monkeypatch.setattr(sys, "argv", ["lamac_hruba.py", "--merge-pf", "--tag", "shbench_open_mergepf_s2_cap2"])
    assert hruba.reading_of(hruba.parse_args()) == hruba.Reading(merge_pf=True)
    monkeypatch.setattr(sys, "argv", ["lamac_hruba.py", "--sh", "glyph", "--tag", "shglyph_s2_cap2"])
    assert hruba.reading_of(hruba.parse_args()) is None
    monkeypatch.setattr(sys, "argv", ["lamac_hruba.py", "--foreign", "keep", "--tag", "shbench_open_keepforeign_s2_cap2"])
    assert hruba.parse_args().foreign == "keep"
    monkeypatch.setattr(sys, "argv", ["lamac_hruba.py", "--cells", "item", "--tag", "shbench_open_s2_cap2"])
    with pytest.raises(SystemExit):
        hruba.parse_args()
    monkeypatch.setattr(sys, "argv", ["lamac_hruba.py", "--cells", "item", "--tag", "shbench_open_cellitem_s2_cap2"])
    assert hruba.parse_args().cells == "item"
    for argv in (["--tag", "shbench_open_s2"], ["--cap", "1", "--tag", "shbench_open_s2_cap2"], ["--tag", "shbench_open_s2_cap1_cap2"]):
        monkeypatch.setattr(sys, "argv", ["lamac_hruba.py", *argv])
        with pytest.raises(SystemExit):
            hruba.parse_args()
    monkeypatch.setattr(sys, "argv", ["lamac_hruba.py", "--cap", "1", "--tag", "shbench_open_s2_cap1"])
    assert hruba.parse_args().cap == 1


def test_a_piece_no_item_writes_at_the_turn_writes_nothing_unless_kept():
    table = (("ol", "dy"),) + (("dy", None),) * (kolo.TURNS - 1)
    device = hruba.ProgramDevice(None, None, table, CANON)
    assert device.map("ol", 0, 0) == (["i00"], 3)
    assert device.map("ol", 0, 1) == ([], 0)
    assert device.map("dy", 0, 1) == (["i00"], 3)
    kept = hruba.ProgramDevice(None, None, table, CANON, "keep")
    assert kept.map("ol", 0, 1) == (["ol"], 0)


def test_the_turn_of_a_page_is_where_the_program_writes_most_of_it():
    table = tuple((("ol", "dy") if t == 5 else ("dy", "ol") if t == 6 else ("ar", "or")) for t in range(kolo.TURNS))
    device = hruba.ProgramDevice(None, None, table, CANON)
    cut = [[["ol", "dy"], ["ol"]], [["dy", "ol"]], [["ol"]]]
    assert hruba.coverage_turns(device, cut, ["f1", "f1", "f2"], "pageline") == [5, 6, 5]
    assert hruba.coverage_turns(device, cut, ["f1", "f1", "f2"], "page") == [5, 5, 5]
    assert device.written("ol", 5) == "i00" and device.written("ol", 0) == "ol"
    fixed = hruba.FixedTurns(device)
    assert fixed.map("i01", 0, 3) == (["i01"], 3) and fixed.map("ol", 0, 3) == ([], 0)
    assert hruba.FixedTurns(hruba.ProgramDevice(None, None, table, CANON, "keep")).map("ol", 0, 3) == (["ol"], 0)


def test_a_key_cell_is_a_sign_the_copies_of_a_row_place_and_one_sign_items_share_it():
    wheel = wp.Wheel(kolo.load_rings())
    row = hruba.item_cells(wheel, sito.parse_program("k2 prev whole + next next proj_above"), "sign")
    assert len(row) == 68 and len(set(row)) == 16
    assert all(row[i] == row[i % 17] for i in range(68))
    assert row[8] == row[42] == "z:f" and row[3] == row[11] == "z:r"
    ring3 = hruba.item_cells(wheel, sito.parse_program("k3 prev whole + next next proj_above"), "sign")
    texts = [t for t, _, _ in wheel.rings[3]]
    o = [i for i, t in enumerate(texts) if t == "o"]
    daiin = [i for i, t in enumerate(texts) if t == "daiin"]
    assert len(o) == 2 and ring3[o[0]] == ring3[o[1]] == "z:o"
    assert len(daiin) == 2 and ring3[daiin[0]] != ring3[daiin[1]]
    assert hruba.item_cells(wheel, sito.parse_program("k2 prev whole + next next proj_above"), "item")[42] == "i42"


def test_the_plant_gives_a_letter_a_cell_and_starts_from_any_of_its_items():
    wheel = wp.Wheel(kolo.load_rings())
    prog = sito.parse_program("k2 prev whole + next next proj_above")
    key = hruba.cell_key(wheel, prog, ["eeaaiost", "eat"])
    cells = hruba.item_cells(wheel, prog, "sign")
    assert len({cells[items[0]] for items in key.values()}) == len(key)
    assert all(len({cells[i] for i in items}) == 1 and len(items) >= 4 for items in key.values())
    pieces = {hruba.enciphered(wheel, prog, key["e"], 0, random.Random(k)) for k in range(40)}
    assert len(pieces) > 1


def test_the_row_writes_f_and_p_of_place_nine_as_one_sign():
    wheel = kolo.Wheel(kolo.load_rings(), "shift")
    assert wheel.quarters[2][8] == "p"
    assert wheel.map("m", 2, 1)[0] == ["f"] and wheel.map("m", 0, 1)[0] == ["f"]


def test_a_reading_tag_stays_in_the_topic_hruba_and_the_plant_has_its_own_job():
    line = "hruba: --shard 0 --shards 6000 --lang latin --tag shbench_open_s2_cap2"
    assert lamac_api.topic_of(line) == "hruba"
    assert lamac_api.topic_of("hruba: --shard 0 --shards 480 --lang ofr --sh glyph --tag shglyph_s2_cap2") == "hruba"
    assert lamac_api.topic_of("hruba: --shard 2 --shards 14 --lang ofr --tag v2") == "hruba_v2"
    assert lamac_api.topic_of("hruba: --shard 2 --shards 14 --lang ofr --tag v2_shbench_open_s2_cap2") == "hruba_v2"
    assert queue.job_name(line.split()) == "hruba_0of6000_latin_shbench_open_s2_cap2"
    plant = queue.job_name([*line.split(), "--plant", "k2 below proj_below"])
    assert plant == "hruba_plant_0of6000_latin_shbench_open_s2_cap2"
    for name in (plant, "hruba_0of6000_latin_shbench_open_s2_cap2", "hruba_0of480_ofr_shglyph_s2_cap2"):
        assert queue.topic_of_name(name, ()) == "hruba"
    assert queue.topic_of_name("hruba_2of14_ofr_v2_shbench_open_s2_cap2", ()) == "hruba_v2"
    homophones = "hruba: --shard 0 --shards 6000 --lang latin --cap 1 --tag shbench_open_s2_cap1"
    assert lamac_api.topic_of(homophones) == "hruba"
    assert queue.job_name(homophones.split()) == "hruba_0of6000_latin_shbench_open_s2_cap1" != queue.job_name(line.split())
    assert queue.topic_of_name("hruba_0of6000_latin_shbench_open_s2_cap1", ()) == "hruba"


def test_the_second_stage_needs_the_same_tag(monkeypatch):
    import lamac_hruba_read as read

    plant = "k3 prev whole + next next proj_above"
    for argv in (["--plant", plant], ["--plant", plant, "--cap", "1", "--tag", "shbench_open_s2_cap2"]):
        monkeypatch.setattr(sys, "argv", ["lamac_hruba_read.py", *argv])
        with pytest.raises(SystemExit):
            read.parse_args()
    monkeypatch.setattr(sys, "argv", ["lamac_hruba_read.py", "--plant", plant, "--cap", "1", "--tag", "shbench_open_s2_cap1"])
    assert read.parse_args().program == plant


def test_the_plant_verdict_ranks_by_the_smaller_gain():
    records = [
        {"program": "a", "gain": 0.9, "vs_single": 0.2},
        {"program": "p", "gain": 0.5, "vs_single": 0.6, "letters_right": 12, "letters_of": 17},
        {"program": "s", "cover": 0.1, "skipped": "málo kusů"},
    ]
    assert hruba.plant_verdict(records, "p").startswith("PLANT p: FOUND, rank 1 of 2 annealed (3 programs)")
    records[0]["vs_single"] = 0.7
    assert hruba.plant_verdict(records, "p").startswith("PLANT p: close, rank 2 of 2")
    assert hruba.plant_verdict(records, "s").startswith("PLANT s: FAILED")


def test_the_planted_text_read_as_the_manuscript_is_covered_by_its_own_program():
    wheel = wp.Wheel(kolo.load_rings())
    prog = sito.parse_program("k2 below proj_below")
    plain = "gallia est omnis divisa in partes tres quarum unam incolunt belgae aliam aquitani tertiam".split() * 20
    lang = SimpleNamespace(held_out=plain)
    pages = ["f1"] * 6 + ["f2"] * 6
    lines, key = hruba.planted_lines(wheel, prog, pages, [["w"] * 8] * 12, lang, random.Random(3))
    assert len(lines) == 12 and key
    device = hruba.ProgramDevice(wheel, prog, hruba.table_key(wheel, prog), CANON)
    words = [hruba.word_readings(w, CANON) for line in lines for w in line]
    cut = [device.cut(w) for w in words]
    assert sum(p in device.item_of for c in cut for p in c) / sum(len(c) for c in cut) > 0.85
    # the wheel writes a and r (l, m, n) as two pieces, the canon reads ar as one unit: only such words lose cover
    for alts, pieces in zip(words, cut):
        assert all(p in device.item_of for p in pieces) or any(canon.A_FAMILY.fullmatch(g) for g in alts[0])
