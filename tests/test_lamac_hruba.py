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

CANON = ("bench", "open")


def test_the_canon_reads_every_bench_as_alternatives_and_keeps_t_k_p_f_apart():
    assert hruba.word_readings("chol", CANON) == (("e", "e", "o", "l"),)
    sh = hruba.word_readings("shol", CANON)
    assert len(sh) == 9 and ("s", "e", "e", "o", "l") == sh[0] and ("e", "r", "e", "o", "l") in sh and ("e", "e", "d", "o", "l") in sh
    assert hruba.word_readings("cthy", CANON) == (("t", "e", "e", "y"), ("e", "t", "e", "y"), ("e", "e", "t", "y"))
    assert hruba.word_readings("ckhy", CANON)[0] == ("k", "e", "e", "y")
    assert hruba.word_readings("cfhy", CANON)[0] == ("f", "e", "e", "y")
    assert hruba.word_readings("tokpf", CANON) == (("t", "o", "k", "p", "f"),)
    assert hruba.word_readings("cthy", ("bench", "fixed")) == (("t", "e", "e", "y"),)
    assert hruba.word_readings("shol", None) == (("sh", "o", "l"),)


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


def test_the_canon_needs_a_tag_naming_it(monkeypatch):
    for argv in ([], ["--tag", "v2"], ["--tag", "shbench"], ["--bench-order", "fixed", "--tag", "shbench_open"], ["--sh", "glyph", "--bench-order", "fixed"]):
        monkeypatch.setattr(sys, "argv", ["lamac_hruba.py", *argv])
        with pytest.raises(SystemExit):
            hruba.parse_args()
    monkeypatch.setattr(sys, "argv", ["lamac_hruba.py", "--tag", "shbench_open"])
    assert hruba.reading_of(hruba.parse_args()) == CANON
    monkeypatch.setattr(sys, "argv", ["lamac_hruba.py", "--sh", "glyph"])
    assert hruba.reading_of(hruba.parse_args()) is None


def test_a_reading_tag_stays_in_the_topic_hruba_and_the_plant_has_its_own_job():
    line = "hruba: --shard 0 --shards 6000 --lang latin --tag shbench_open"
    assert lamac_api.topic_of(line) == "hruba"
    assert lamac_api.topic_of("hruba: --shard 2 --shards 14 --lang ofr --tag v2") == "hruba_v2"
    assert lamac_api.topic_of("hruba: --shard 2 --shards 14 --lang ofr --tag v2_shbench_open") == "hruba_v2"
    assert queue.job_name(line.split()) == "hruba_0of6000_latin_shbench_open"
    plant = queue.job_name([*line.split(), "--plant", "k2 below proj_below"])
    assert plant == "hruba_plant_0of6000_latin_shbench_open"
    for name in (plant, "hruba_0of6000_latin_shbench_open"):
        assert queue.topic_of_name(name, ()) == "hruba"
    assert queue.topic_of_name("hruba_2of14_ofr_v2_shbench_open", ()) == "hruba_v2"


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
    cut = [p for line in lines for w in line for p in device.cut(hruba.word_readings(w, CANON))]
    assert sum(p in device.item_of for p in cut) / len(cut) > 0.95
