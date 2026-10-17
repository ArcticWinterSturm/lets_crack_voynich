import gzip
import json
import base64
import pytest
import lamac_api
import threading
import lamac_prehled as prehled
import lamac_hruba_rank as rank
from pathlib import Path
from lamac_prehled import Row

prehled.hope_text = lambda row: prehled.hope(row)[1]

STATUS = (
    "jadro_letter_ofr @rpi5  kontrola 3/8 nula 0  27%  849 tahů/s  zbývá 21 min  běží 30 min  16:49:33\n"
    "bity  dno 3.02 ├───────●○───────────────────┤ 5.41 náhodný klíč    teď 3.72  nejlepší 3.68  cíl ≤ 3.27\n"
    "hotové fáze: stavy 3.30\n"
)


def test_read_progress_takes_phase_times_and_gauge():
    row = Row("jadro_letter_ofr")
    prehled.read_progress(row, STATUS)
    assert (row.phase_k, row.phase_n, row.phase_text) == (3, 8, "kontrola 3/8 · nula 0")
    assert (row.pct, row.speed, row.left, row.elapsed, row.stamp) == (27.0, 849.0, 21.0, 30.0, "16:49")
    assert (row.floor, row.start_bits, row.now, row.best, row.goal) == (3.02, 5.41, 3.72, 3.68, 3.27)


def test_read_progress_unknown_time_left():
    row = Row("x")
    prehled.read_progress(row, "x @rpi5  kontrola 1/8 jeden klíč  0%  0 tahů/s  zbývá ?  běží 0 min  16:49:33\n")
    assert row.left is None and row.phase_k == 1


def test_whole_job_left_from_running_phase_or_finished_seconds():
    row = Row("x", phase_k=3, phase_n=8, pct=50.0, left=10.0)
    assert prehled.whole_job_left(row) == 10.0 + 5 * 20.0
    row.done_seconds = [600.0, 1200.0]
    assert prehled.whole_job_left(row) == 10.0 + 5 * 15.0
    assert prehled.whole_job_left(Row("x")) is None


def test_span():
    assert prehled.span(21) == "21 min"
    assert prehled.span(190) == "3 h 10 min"
    assert prehled.span(3000) == "2 d 2 h"
    assert prehled.span(None) == "?"


def test_bar():
    assert prehled.bar(0, 4) == "░░░░"
    assert prehled.bar(50, 4) == "██░░"
    assert prehled.bar(100, 4) == "████"


def test_human_names():
    assert prehled.human_name("jadro_letter_ofr") == "jádro slova → písmeno, stará francouzština"
    assert prehled.human_name("jadro_syllable_latin_kontrola") == "jádro slova → slabika, latina (jen kontrola)"
    assert prehled.human_name("teorie_o2_v13_pageline_s6_ofr") == "stroj z teorie: otevřená strana řada sedmnácti, psaný prstenec 1 i 3, otočení per stránka + řádek, 6 stránek, stará francouzština"
    assert prehled.human_name("teorie_o4_v3_page_latin") == "stroj z teorie: otevřená strana kruh 4, psaný prstenec 3, otočení per stránka, latina"
    assert prehled.human_name("hruba_9of12_ofr") == "hrubá síla přes programy kola, střípek 10/12, stará francouzština"
    assert prehled.human_name("kolo_shift_step0_line_latin") == "kolo řada → řada, otočení, krok 0, otočení per řádek, latina"
    assert prehled.human_name("kolo_facing_stepx_ofr") == "kolo řada → řada, proti sobě, krok hledaný, otočení per stav slova, stará francouzština"
    assert prehled.human_name("prstenec13_pageline_ofr") == "dvojník na kole 4, psaný prstenec 1 i 3, otočení per stránka + řádek, stará francouzština"
    assert prehled.human_name("states64_ofr_nullclass_rukopis") == "klíč podle stavu: 64 stavů slova, stará francouzština (jen rukopis, nula drží třídu slova)"
    assert prehled.human_name("position_latin_cap6") == "klíč podle stavu: místo ve slově, latina (homofony 6)"
    assert prehled.human_name("sito_2of12_ofr_c23-12") == "síto programů kola (šifruj a změř), řezy 2/3 + 1/2, střípek 3/12, stará francouzština"
    assert prehled.human_name("neznamy_stroj_ofr") == "neznamy_stroj_ofr"


def test_balls():
    assert prehled.balls(0) == "○○○○" and prehled.balls(4) == "●●●●" and prehled.balls(2) == "●●○○" and prehled.balls(None) == "····"


def test_hope_balls():
    assert prehled.hope(Row("x", verdict="KONTROLA neprošla"))[0] == "○○○○"
    assert prehled.hope(Row("x", verdict="VOYNICH: stavy nesou klíč"))[0] == "●●●●"
    assert prehled.hope(Row("x", verdict="VOYNICH: ještě se počítá", live_part="kontrola"))[0] == "····"
    assert prehled.hope(Row("x", verdict="VOYNICH: ještě se počítá", live_part="rukopis", states=3.0, nulls=[3.5]))[0] == "●●●○"


def test_hope_follows_the_verdict_when_there_is_one():
    assert prehled.hope_text(Row("x", verdict="KONTROLA neprošla: ...  VOYNICH: ještě se počítá")).startswith("žádná")
    assert prehled.hope_text(Row("x", verdict="KONTROLA prošla: ...  VOYNICH: stavy nesou klíč, číst")).startswith("VELKÁ")
    assert prehled.hope_text(Row("x", verdict="VOYNICH: něco tam je; jestli šifra")).startswith("malá")
    assert prehled.hope_text(Row("kolo_x", verdict="VOYNICH: tahle šifra to není, kolo čtení zhoršuje", single=3.06, states=3.72)) == "žádná: s kolem čte hůř než bez něj (3.06 bez, 3.72 s kolem)"
    assert prehled.hope_text(Row("x", verdict="VOYNICH: tahle šifra to není")) == "žádná: tahle šifra to není"
    assert prehled.hope_text(Row("x", verdict="VOYNICH: nerozhodnuto, slabý rozdíl")).startswith("nejasná")


def test_hope_while_running():
    assert prehled.hope_text(Row("x", verdict="VOYNICH: ještě se počítá", live_part="kontrola")).startswith("zkouší sama sebe")
    assert prehled.hope_text(Row("x", verdict="KONTROLA prošla: ...  VOYNICH: ještě se počítá", live_part="kontrola")).startswith("kontrola prošla, zkouší")
    wheel = Row("teorie_x", verdict="VOYNICH: ještě se počítá", live_part="rukopis", single=3.06, best=3.72)
    assert prehled.hope_text(wheel) == "zatím žádná: s kolem čte hůř než bez něj (3.06 bez, 3.72 s kolem)"
    partial = Row("x", verdict="VOYNICH: ještě se počítá", live_part="rukopis", states=3.0, nulls=[3.5, 3.4])
    assert prehled.hope_text(partial) == "zatím je: nad nulou o +0.45 bitu (2 nuly ze 3)"
    searching = Row("x", verdict="VOYNICH: ještě se počítá", live_part="rukopis", best=3.5, goal=3.27)
    assert prehled.hope_text(searching) == "zatím nic: počítá klíče po stavech, nejlepší 3.50, cíl ≤ 3.27"


def test_dead_hosts_need_hours_of_silence():
    rows = [Row("a", host="t14", order=1, age=700), Row("b", host="t14", order=1, age=650), Row("c", host="rfoxstaging", order=1, age=26), Row("d", host="rpi5", order=0, age=1)]
    assert set(prehled.dead_hosts(rows)) == {"t14"}


def test_rank_histogram_and_verdicts():
    assert rank.histogram([-1.3, -1.2, -0.4, 0.0]).startswith("−1 │█")
    assert rank.verdict({"gain": 0.5, "vs_single": 0.35}) == "velmi dobrý"
    assert rank.verdict({"gain": 0.5, "vs_single": -0.5}) == "špatný"
    assert rank.overall_verdict([], []) == "zatím nic prožíháno"
    bad = [{"gain": 0.3, "vs_single": -0.5}]
    assert rank.overall_verdict(bad, []).startswith("žádná naděje")
    good = [{"gain": 0.5, "vs_single": 0.4}]
    assert rank.overall_verdict(good, good).startswith("JE CO ČÍST")
    weak = [{"gain": 0.1, "vs_single": 0.05}]
    assert rank.overall_verdict(weak, weak).startswith("slabé")


def test_only_breaker_families_are_jobs():
    assert prehled.is_job_name("teorie_o2_v13_page_s6_ofr") and prehled.is_job_name("hruba_0of4_latin") and prehled.is_job_name("states64_ofr_kontrola")
    assert not prehled.is_job_name("c") and not prehled.is_job_name("smoke_x")


def test_shard_label_and_current_program():
    assert prehled.shard_label("sito_36of120_ofr_c23-12") == "síto 2/3+1/2, střípek 37/120"
    assert prehled.shard_label("hruba_2of4_latin_v2") == "hrubá síla latina, střípek 3/4 (v2)"
    assert prehled.shard_label("sito_plant_0of1800_ofr_c23") == "síto 2/3, zasazená šifra, střípek 1/1800"
    assert prehled.current_program(Row("sito_0of12_ofr_c23", phase_text="sito 381/9321 · k2 above facing sign")) == "k2 above facing sign"
    assert prehled.current_program(Row("sito_0of12_ofr_c23", phase_text="běží, stav ještě nepíše")) == ""


def test_program_words():
    assert prehled.program_words("k4 opposite opposite sign") == "písmeno najdi na kruhu 4 → naproti → naproti → opiš značku"
    assert prehled.program_words("k2 below half1 + twin next whole") == "písmeno najdi na kruhu 2 → dovnitř → opiš první půlku a k tomu přidej: od téhož písmene → na stejný text jiného kruhu → o položku dál → opiš celou položku"


def test_program_short():
    assert prehled.program_short("k2 opposite next whole + facing opposite proj_above") == "k2: naproti · dál · opiš celé + od téhož: zrcadlo · naproti · opiš nad"
    assert prehled.program_short("k4 · sign | k1 below half1") == "k4: opiš značku, jinak k1: dovnitř · opiš 1. půl"


def test_sieve_null_that_failed_or_found_no_word_is_not_ranked():
    assert prehled.null_failed({"null_inside": 0, "null_known_share": 0.0})
    assert not prehled.null_failed({"null_inside": 3, "null_known_share": 0.0})
    assert prehled.null_wordless({"null_inside": 3, "null_known_share": 0.0})
    assert prehled.null_failed({"v": 2, "null_failed": "cover", "gain": None})
    assert not prehled.null_failed({"v": 2, "null_inside": 0, "null_known_share": 0.0, "gain": 5})
    assert prehled.degenerate({"out": "degenerate", "endings_ratio": 0.5, "frames_ratio": 0.5}) and prehled.degenerate({"endings_ratio": 0.5, "frames_ratio": 0.1}) and not prehled.degenerate({"endings_ratio": 0.5, "frames_ratio": 0.3})
    good = {"program": "k2 below sign", "inside": 10, "null_inside": 3, "gain": 7, "known_share": 0.25, "null_known_share": 0.18, "frames_ratio": 0.9, "cover": 0.8}
    wordless = {"program": "k4 above sign", "inside": 8, "null_inside": 2, "gain": 6, "known_share": 0.40, "null_known_share": 0.0, "frames_ratio": 0.9, "cover": 0.8}
    failed = {"program": "k1 next whole", "inside": 30, "null_inside": 0, "gain": 30, "known_share": 0.30, "null_known_share": 0.0, "frames_ratio": 0.9, "cover": 0.8}
    degenerate = {"program": "k4 next quarter half1", "inside": 6, "null_inside": 3, "gain": 3, "known_share": 0.01, "null_known_share": 0.84, "frames_ratio": 0.02, "endings_ratio": 0.05, "cover": 1.0}
    rows = [Row("sito_0of12_ofr_c23", host="vps", order=0, records=[good, wordless, failed, degenerate])]
    text = "\n".join(prehled.sieve_lines(rows, 300, top=5))
    assert "zdegenerovaných 1" in text and "nula selhala u 1" in text and "k4 next quarter half1" not in text
    assert "nejlepší zisk +7 měr (10/36 proti 3): k2 below sign" in text
    assert "slova knihy nejvíc nad nulou +7.0 b. (25.0% proti 18.0%): k2 below sign" in text
    assert "nula bez slov knihy u 1" in text
    assert "k4 above sign" not in text.split("nejlepších podle")[1]


def test_host_header_counts_families_and_waiting_line_groups(monkeypatch):
    rows = [Row("sito_1of120_ofr_c23", host="t14", order=0), Row("sito_2of120_ofr_c23", host="t14", order=0), Row("teorie_o2_v1_page_ofr", host="t14", order=0), Row("jadro_letter_me", host="t14", order=3), Row("hruba_0of4_latin", host="rfoxstaging", order=3)]
    assert prehled.host_header(rows, "t14") == "── t14 ──  běží 3: síto 2, teorie 1"
    view(monkeypatch, ["hruba: --shard 0 --shards 4 --lang latin", "jadro: --unit letter --lang me"])
    assert prehled.queue_families() == " (hrubá síla 1, jádra 1)"
    assert prehled.waiting_lines(rows) == ["── rozdělané checkpointy bez běžícího stroje: hrubá síla 1, jádra 1 ──"]
    assert prehled.waiting_lines(rows[:3]) == []
    monkeypatch.setattr(prehled, "store", lambda: None)
    assert prehled.waiting_lines(rows) == ["── rozdělané checkpointy bez běžícího stroje: hrubá síla 1, jádra 1 ──"]
    assert prehled.waiting_lines([]) == []


def view(monkeypatch, lines: list[str], topics: list[str] | None = None, in_flight: list[dict] = (), inflight: dict | None = None) -> prehled.StoreView:
    """The store as the overview reads it: `lines` waiting in the queue (all of them peeked)."""
    topics = topics or [lamac_api.topic_of(line) for line in lines]
    waiting = [{"receipt": f"r{i}", "topic": t, "content_str": line} for i, (line, t) in enumerate(zip(lines, topics))]
    v = prehled.StoreView(None, {"ceka": len(lines), "bezi": len(in_flight), "vysledky": 0, "dlq": 0, "topics": {}}, {}, {}, inflight or {}, {}, waiting, list(in_flight))
    monkeypatch.setattr(prehled, "store", lambda: v)
    return v


def test_queue_line_is_exact_by_family_and_names_checkpoints_without_a_message(monkeypatch):
    rows = [Row("hruba_0of4_latin", host="?", order=3), Row("hruba_1of4_latin", host="?", order=3), Row("teorie_o2_v13_page_s6_ofr", host="?", order=3)]
    lines = ["hruba: --shard 0 --shards 4 --lang latin", "teorie: --open 2 --out 13 --state page --sample 6 --lang ofr", "teorie: --open 2 --out 13 --state page --sample 6 --lang latin", "sito: --shard 3 --shards 120 --lang ofr --cuts 23"]
    view(monkeypatch, lines, ["hruba", "pomalu", "skipped", "sito"])
    assert prehled.queue_families() == " (teorie 2, hrubá síla 1, síto 1 · odložených (skip) 1)"
    assert prehled.waiting_lines(rows) == [
        "── rozdělané checkpointy bez běžícího stroje: hrubá síla 2, teorie 1 ──",
        "── checkpointy bez zprávy ve frontě: hrubá síla 1 ──",
    ]
    view(monkeypatch, [])
    assert prehled.waiting_lines([]) == [] and prehled.queue_families() == ""


def test_a_message_in_flight_without_a_record_is_counted(monkeypatch):
    in_flight = [{"receipt": "a", "topic": "cpu", "age_s": 4000.0, "timeout_s": 0}, {"receipt": "b", "topic": "cpu", "age_s": 4000.0, "timeout_s": 0}, {"receipt": "c", "topic": "cpu", "age_s": 5.0, "timeout_s": 0}]
    view(monkeypatch, [], in_flight=in_flight, inflight={"jadro_letter_ofr": {"receipt": "a", "host": "vps", "pid": 1}})
    assert prehled.waiting_lines([])[-1] == "── v letu bez záznamu: 1 (vrátit: lamac_api.py in-flight --put-back) ──"


def test_job_lines_put_shards_under_their_machine_and_leave_finished_out(monkeypatch):
    view(monkeypatch, [])
    shard = Row("sito_5of120_ofr_c23", host="vps", order=0, phase_text="sito 100/932 · k2 above sign", pct=11.0, elapsed=5.0, left=40.0)
    done = Row("jadro_letter_ofr", host="rpi5", order=2, verdict="KONTROLA prošla: x  VOYNICH: tahle šifra to není")
    lines = prehled.job_lines([shard, done], 230)
    assert lines[0] == "── vps ──  běží 1: síto 1"
    assert lines[1].startswith("  síto 2/3, střípek 6/120") and "· k2 above sign = k2: ven · opiš značku" in lines[1]
    assert lines[2:] == []


def offline(monkeypatch):
    v = view(monkeypatch, ["jadro: --unit letter --lang me"] * 5)
    v.counts["bezi"] = 1
    monkeypatch.setattr(prehled, "machine_lines", list)
    monkeypatch.setattr(prehled, "core_time_lines", list)
    monkeypatch.setattr(prehled, "put_aside_shards", lambda family: [])


def test_finished_section_closes_both_layouts(monkeypatch):
    offline(monkeypatch)
    rows = [
        Row("teorie_o2_v1_page_s6_ofr", host="rpi5", order=0, phase_text="kontrola 1/8", pct=10.0, elapsed=5.0, left=40.0),
        Row("hruba_0of4_latin", host="rpi5", order=3),
        Row("jadro_letter_ofr", host="rpi5", order=2, verdict="KONTROLA prošla: x  VOYNICH: tahle šifra to není"),
    ]
    for lines in (prehled.overview_lines(rows, 200), prehled.column_lines(rows, 200, 200), prehled.column_lines(rows, 200, 10)):
        assert lines[0].split("  ", 1)[1].startswith("běží 1 · hotových, čeká na zápis 1 · ztichlo 0")
        assert lines[1].startswith("   fronta: čeká 5 (jádra 5) · v letu 1 · výsledků k vyzvednutí 0 · DLQ 0")
        order = [next(i for i, line in enumerate(lines) if line.startswith(head)) for head in ("── rpi5 ──", "── rozdělané checkpointy bez běžícího stroje: hrubá síla 1 ──", "── hrubá síla přes programy kola ──", "── síto programů kola ──", "── hotovo, čeká na zápis: 1 ──")]
        assert order == sorted(order)
        assert "jádro slova → písmeno" in lines[-1] and lines[-2] == "── hotovo, čeká na zápis: 1 ──"


def test_machine_line_says_paused_instead_of_slots():
    beat = {"running": 2, "slots": 4, "available_mb": 2048, "time": 100.0}
    assert prehled.machine_line("t14", beat, 130.0) == "   t14            běží 2/4 · volná paměť 2.0 GB · hlásí se před 30 s"
    assert prehled.machine_line("t14", beat | {"state": "running"}, 130.0) == "   t14            běží 2/4 · volná paměť 2.0 GB · hlásí se před 30 s"
    assert prehled.machine_line("t14", beat | {"state": "paused"}, 130.0) == "   t14            pozastaven · volná paměť 2.0 GB · hlásí se před 30 s"
    assert prehled.machine_line("t14", None, 130.0).endswith("nehlásí se (runner neběží, nebo stroj spadl)")


def test_machine_line_counts_the_records_and_marks_the_machines_own_count():
    beat = {"running": 3, "slots": 4, "available_mb": 2048, "time": 100.0}
    assert prehled.machine_line("t14", beat, 130.0, 2).startswith("   t14            běží 2/4 (stroj hlásí 3) · volná")
    assert prehled.machine_line("t14", beat, 130.0, 3).startswith("   t14            běží 3/4 · volná")
    assert prehled.machine_line("t14", None, 130.0, 1).endswith("· podle záznamů běží 1")


def test_occupancy_runs_only_records_with_a_heartbeat_and_counts_the_rest_apart():
    inflight = {"a": {"host": "vps", "receipt": "r1"}, "b": {"host": "vps", "receipt": "r2"}, "c": {"host": "t14", "receipt": "r3"}}
    in_flight = [{"receipt": r, "age_s": 900} for r in ("r1", "r2", "r3", "lost")] + [{"receipt": "young", "age_s": 10}]
    view = prehled.StoreView(None, {}, {}, {"vps": {"running": 3, "slots": 4}}, inflight, {"a": 1.0, "b": 1.0}, [], in_flight)
    occ = view.occupancy
    assert occ.jobs == {"a": "vps", "b": "vps"} and occ.on("vps") == 2 and occ.on("t14") == 0
    assert occ.stale == ["c"] and occ.orphans == 1
    assert view.occupancy is occ
    assert prehled.pool_cores(view.machines, occ) == (2, 4, 1)


def test_machine_line_shows_the_niceness_when_the_beat_has_it():
    beat = {"running": 2, "slots": 4, "available_mb": 2048, "time": 100.0, "all_cores": True, "cores": 8}
    assert prehled.machine_line("t14", beat | {"nice": 19}, 130.0) == "   t14            běží 2/4 · jader 8 · volná paměť 2.0 GB · hlásí se před 30 s · nice 19"
    assert prehled.machine_line("t14", beat | {"nice": 0}, 130.0).endswith("před 30 s · nice 0")
    assert prehled.machine_line("t14", beat | {"nice": None}, 130.0).endswith("před 30 s")
    assert prehled.machine_line("t14", {k: v for k, v in beat.items() if k != "cores"}, 130.0).startswith("   t14            běží 2/4 · volná paměť")


def test_piece_lines_assemble_the_verdict_from_the_best_seed_of_every_phase():
    from lamac_prehled import Row
    from lamac_prehled import piece_lines
    phases = ["kontrola:single", "kontrola:states", "kontrola:null0", "rukopis:single", "rukopis:states", "rukopis:null0", "rukopis:null1"]
    base = "jadro_letter_ofr"
    def piece(phase, seed, bits, **extra):
        return Row(f"{base}_{phase.replace(':', '-')}_s{seed}", done={phase: {"bits": bits, **extra}}, floor=3.0, phases=phases)
    rows = [
        piece("kontrola:states", 0, 3.40, key_back={"units_right": 0.8}), piece("kontrola:states", 1, 3.20, key_back={"units_right": 0.1}),
        piece("kontrola:null0", 0, 3.70), piece("rukopis:states", 0, 3.70), piece("rukopis:null0", 0, 3.72), piece("rukopis:null1", 0, 3.72),
    ]
    (line,) = piece_lines(rows, 400)
    assert line.startswith("jadro_letter_ofr · kusů hotovo 6 z 6, chybí kontrola:single, rukopis:single")
    assert "kontrola: stavy 3.20 / nula 3.70 / zisk +0.50, klíč vrácen 10% → NEPROŠLA" in line
    assert "rukopis: stavy 3.70 / nula 3.72 / zisk +0.02 (rozpětí 0.00) → ✖ NE" in line


def test_shard_line_says_what_the_estimate_is_of():
    row = Row("hruba_0of4_latin")
    prehled.read_progress(row, "hruba_0of4_latin @rpi5  hruba 11169/27964 k1 below sign  40%  0.05 tahů/s  zbývá 130 min  běží 200 min  12:06:44\n")
    line = prehled.shard_line(row, 20, 200)
    assert line.startswith("  hrubá síla latina, střípek 1/4  40 % · programů 11 168/27 964 · zbývá ")
    assert line.endswith(" · k1 below sign = " + prehled.program_short("k1 below sign"))


def test_rank_shard_state_and_host_come_from_the_store_statuses():
    import time
    fresh = {"time": time.time() - 60, "text": "hruba_0of4_latin @rpi5  hruba 1/2 x  0%"}
    old = {"time": time.time() - 3600, "text": "hruba_1of4_latin @rfoxstaging  hruba 1/2 x  0%"}
    assert rank.shard_state({"finished": True}, None) == "hotovo"
    assert rank.shard_state({}, fresh) == "běží"
    assert rank.shard_state({}, old) == "stojí"
    assert rank.shard_state({}, None) == "stojí"
    assert rank.shard_host(fresh) == "rpi5"
    assert rank.shard_host(None) == ""


def test_finished_pieces_fold_into_one_line_per_run():
    rows = [Row("teorie_o2_v1_page_s6_ofr_rukopis-null1_s1", order=2), Row("teorie_o2_v1_page_s6_ofr_kontrola-single_s2", order=2), Row("jadro_letter_ofr", order=2)]
    lines = prehled.finished_lines(rows, 300)
    assert lines[0] == "── hotovo, čeká na zápis: 3 ──"
    assert len(lines) == 3
    assert "(jadro_letter_ofr)  ·  naděje ····  zkouší sama sebe" in lines[1]
    assert lines[2].endswith("(teorie_o2_v1_page_s6_ofr)  ·  hotových kusů 2, verdikt v oddílu po kusech")


def test_whole_job_left_at_the_last_move_of_a_phase():
    row = Row("teorie_o2_v1_page_s6_ofr_kontrola-states_s0", phase_k=1, phase_n=1, pct=100.0, left=0.0)
    assert prehled.whole_job_left(row) is None


class FakeApi:
    """The store and the results queue in memory; every call that settles or deletes is recorded."""

    def __init__(self, checkpoints: dict[str, dict], results: list[tuple[str, dict]] = (), aside: Path | None = None):
        self.store = {name: json.dumps(state).encode() for name, state in checkpoints.items()}
        self.messages = list(results)
        self.aside = aside
        self.acked = []
        self.forgotten = []

    def results(self) -> list[tuple[str, dict]]:
        return list(self.messages)

    def fetch_checkpoint(self, job: str) -> bytes | None:
        return self.store.get(job)

    def results_done(self, receipts: list[str]) -> None:
        self.acked.extend(receipts)

    def forget_jobs(self, jobs: list[str]) -> None:
        for job in jobs:
            assert (self.aside / f"{job}.json").exists(), "deleted from the store before the copy was put aside"
            self.forgotten.append(job)
            self.store.pop(job, None)


def message(name: str) -> dict:
    return {"name": name, "line": f"sito: {name}", "host": "t14", "time": "2026-10-15T10:00:00", "status": "done"}


def test_collect_results_copies_before_acking_and_keeps_unfinished_in_the_queue(tmp_path):
    folder = tmp_path / "checkpoints"
    folder.mkdir()
    (folder / "sito_2of4_ofr_c23.json").write_text(json.dumps({"finished": True, "records": [1, 2, 3, 4]}))
    api = FakeApi(
        {"sito_0of4_ofr_c23": {"finished": True, "records": [1, 2, 3]}, "sito_1of4_ofr_c23": {"records": [1]}, "sito_2of4_ofr_c23": {"finished": True, "records": [1, 2]}},
        [("r0", message("sito_0of4_ofr_c23")), ("r1", message("sito_1of4_ofr_c23")), ("r2", message("sito_2of4_ofr_c23")), ("r3", message("sito_3of4_ofr_c23"))],
    )
    verdicts = lamac_api.collect_results(api, folder)
    assert verdicts == {
        "sito_0of4_ofr_c23": "saved 3 records, acked",
        "sito_1of4_ofr_c23": "NOT acked: the store's checkpoint is not finished",
        "sito_2of4_ofr_c23": "already here, acked",
        "sito_3of4_ofr_c23": "NOT acked: no checkpoint in the store and none here",
    }
    assert api.acked == ["r0", "r2"]
    assert json.loads((folder / "sito_0of4_ofr_c23.json").read_text())["records"] == [1, 2, 3]
    assert len(json.loads((folder / "sito_2of4_ofr_c23.json").read_text())["records"]) == 4
    logged = [json.loads(line) for line in (tmp_path / "results_log.jsonl").read_text().splitlines()]
    assert [(e["receipt"], e["name"], e["host"]) for e in logged] == [("r0", "sito_0of4_ofr_c23", "t14"), ("r2", "sito_2of4_ofr_c23", "t14")]
    assert not list(folder.glob("*.tmp"))


def test_collect_results_takes_a_bigger_finished_copy_and_one_already_put_aside(tmp_path):
    folder = tmp_path / "checkpoints"
    (folder / "zpracovano").mkdir(parents=True)
    (folder / "sito_0of4_ofr_c23.json").write_text(json.dumps({"finished": True, "records": [1]}))
    (folder / "zpracovano" / "sito_1of4_ofr_c23.json").write_text(json.dumps({"finished": True, "records": [1]}))
    api = FakeApi({"sito_0of4_ofr_c23": {"finished": True, "records": [1, 2]}}, [("r0", message("sito_0of4_ofr_c23")), ("r1", message("sito_1of4_ofr_c23"))])
    assert lamac_api.collect_results(api, folder) == {"sito_0of4_ofr_c23": "saved 2 records, acked", "sito_1of4_ofr_c23": "already here, acked"}
    assert api.acked == ["r0", "r1"]


def test_put_aside_fetches_from_the_store_and_forgets_only_after_the_move(tmp_path, monkeypatch):
    monkeypatch.setattr(prehled, "DATA", tmp_path)
    (tmp_path / "checkpoints").mkdir()
    aside = tmp_path / "checkpoints" / "zpracovano"
    api = FakeApi({"sito_0of4_ofr_c23": {"finished": True, "records": [1, 2]}}, aside=aside)
    prehled.put_aside("sito_0of4_ofr_c23", api)
    assert api.forgotten == ["sito_0of4_ofr_c23"]
    assert json.loads((aside / "sito_0of4_ofr_c23.json").read_text())["records"] == [1, 2]
    assert not (tmp_path / "checkpoints" / "sito_0of4_ofr_c23.json").exists()


def test_put_aside_prefers_the_store_when_it_got_further(tmp_path, monkeypatch):
    monkeypatch.setattr(prehled, "DATA", tmp_path)
    (tmp_path / "checkpoints").mkdir()
    (tmp_path / "checkpoints" / "sito_0of4_ofr_c23.json").write_text(json.dumps({"records": [1]}))
    aside = tmp_path / "checkpoints" / "zpracovano"
    api = FakeApi({"sito_0of4_ofr_c23": {"finished": True, "records": [1, 2]}}, aside=aside)
    prehled.put_aside("sito_0of4_ofr_c23", api)
    assert json.loads((aside / "sito_0of4_ofr_c23.json").read_text())["finished"] is True


def test_put_aside_with_nothing_anywhere_deletes_nothing(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(prehled, "DATA", tmp_path)
    (tmp_path / "checkpoints").mkdir()
    (tmp_path / "lamac_status").mkdir()
    (tmp_path / "lamac_status" / "sito_0of4_ofr_c23.txt").write_text("status")
    api = FakeApi({}, aside=tmp_path / "checkpoints" / "zpracovano")
    prehled.put_aside("sito_0of4_ofr_c23", api)
    assert api.forgotten == []
    assert (tmp_path / "lamac_status" / "sito_0of4_ofr_c23.txt").exists()
    assert "nothing deleted" in capsys.readouterr().out


class WireApi(lamac_api.Api):
    """
    The server at the level of requests: the results queue, the checkpoints in the store and the kv batch, every
    request recorded. Acking a message whose checkpoint is not on the disk with its log line fails the test.
    """

    def __init__(self, version: str, folder: Path, checkpoints: dict[str, dict], results: list[tuple[str, dict]]):
        object.__setattr__(self, "server", version)
        object.__setattr__(self, "folder", folder)
        object.__setattr__(self, "kv", {f"voynich/checkpoint/{job}": gzip.compress(json.dumps(state).encode()) for job, state in checkpoints.items()})
        object.__setattr__(self, "queue", {receipt: info for receipt, info in results})
        object.__setattr__(self, "asked", [])
        object.__setattr__(self, "lock", threading.Lock())

    def clone(self):
        return self

    def request(self, method, path, body=None, content_type="application/json"):
        with self.lock:
            self.asked.append(f"{method} {path}")
            if method == "GET" and path.startswith("/kv/voynich/"):
                if path[4:] not in self.kv:
                    raise lamac_api.urllib.error.HTTPError(path, 404, "Not Found", None, None)
                return self.kv[path[4:]]
            return json.dumps(self.answer(method, path, json.loads(body) if body else None)).encode()

    def answer(self, method, path, body):
        results = f"/queue/sqs/{lamac_api.RESULTS}"
        if path == "/version":
            return self.server
        if path == f"{results}/peek?amount={lamac_api.PEEK_LIMIT}":
            return [{"receipt": r, "topic": "", "content_str": json.dumps(info)} for r, info in self.queue.items()]
        if path == "/kv/?prefix=voynich%2Fcheckpoint%2F&values=1":
            return {key: {"base64": base64.b64encode(blob).decode(), "content_type": "application/gzip"} for key, blob in self.kv.items()}
        if method == "DELETE" and path.startswith(f"{results}/message/"):
            self.ack(path.rsplit("/", 1)[1])
            return True
        if path == f"{results}/messages/ack":
            assert self.server >= "0.6.22"
            for receipt in body["receipts"]:
                self.ack(receipt)
            return True
        if path == "/kv/_batch":
            for op in body["operations"]:
                assert op["op"] == "delete"
                self.kv.pop(op["key"], None)
            return True
        raise AssertionError(f"unexpected {method} {path}")

    def ack(self, receipt: str) -> None:
        name = self.queue.pop(receipt)["name"]
        assert (self.folder / f"{name}.json").exists(), "acked before the checkpoint was on the disk"
        assert receipt in (self.folder.parent / "results_log.jsonl").read_text(), "acked before the log line"


def many_results(n: int, unfinished: set[int]) -> tuple[dict[str, dict], list[tuple[str, dict]]]:
    checkpoints = {f"sito_{i}of{n}_ofr_c23": {"finished": i not in unfinished, "records": list(range(i % 7 + 1))} for i in range(n)}
    return checkpoints, [(f"r{i}", message(f"sito_{i}of{n}_ofr_c23")) for i in range(n)]


@pytest.mark.parametrize("version", ["0.6.21", "0.6.22"])
def test_collecting_500_results_is_a_handful_of_requests_and_acks_only_what_is_on_the_disk(tmp_path, version):
    folder = tmp_path / "checkpoints"
    checkpoints, results = many_results(500, unfinished={3, 250})
    api = WireApi(version, folder, checkpoints, results)
    verdicts = lamac_api.collect_results(api, folder)
    assert verdicts["sito_3of500_ofr_c23"] == "NOT acked: the store's checkpoint is not finished"
    assert sum(v.endswith(", acked") for v in verdicts.values()) == 498
    assert set(api.queue) == {"r3", "r250"}
    reads = ["GET /queue/sqs/voynich_lamac_vysledky/peek?amount=5000", "GET /kv/?prefix=voynich%2Fcheckpoint%2F&values=1", "GET /version"]
    if version == "0.6.22":
        assert api.asked == [*reads, "POST /queue/sqs/voynich_lamac_vysledky/messages/ack"]
    else:
        assert api.asked[:3] == reads
        assert len(api.asked) == 3 + 498
        assert all(a.startswith("DELETE /queue/sqs/voynich_lamac_vysledky/message/") for a in api.asked[3:])
    assert len((tmp_path / "results_log.jsonl").read_text().splitlines()) == 498


def test_collecting_a_few_results_reads_their_checkpoints_one_by_one(tmp_path):
    folder = tmp_path / "checkpoints"
    checkpoints, results = many_results(3, unfinished=set())
    api = WireApi("0.6.21", folder, checkpoints, results)
    assert all(v.startswith("saved") for v in lamac_api.collect_results(api, folder).values())
    assert sorted(a for a in api.asked if "checkpoint" in a) == [f"GET /kv/voynich/checkpoint/sito_{i}of3_ofr_c23" for i in range(3)]
    assert api.queue == {}


def test_put_aside_of_many_jobs_is_two_requests_and_skips_a_job_with_no_checkpoint(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(prehled, "DATA", tmp_path)
    (tmp_path / "checkpoints").mkdir()
    checkpoints, _ = many_results(20, unfinished=set())
    api = WireApi("0.6.21", tmp_path / "checkpoints", checkpoints, [])
    names = [*checkpoints, "sito_nowhere"]
    prehled.put_aside_jobs(names, api)
    assert api.asked == ["GET /kv/?prefix=voynich%2Fcheckpoint%2F&values=1", "POST /kv/_batch"]
    assert api.kv == {}
    assert all((tmp_path / "checkpoints" / "zpracovano" / f"{name}.json").exists() for name in checkpoints)
    assert "sito_nowhere: no checkpoint here or in the store, nothing moved, nothing deleted" in capsys.readouterr().out


def test_put_aside_with_nothing_anywhere_sends_no_delete(tmp_path, monkeypatch):
    monkeypatch.setattr(prehled, "DATA", tmp_path)
    (tmp_path / "checkpoints").mkdir()
    api = WireApi("0.6.21", tmp_path / "checkpoints", {}, [])
    prehled.put_aside_jobs(["sito_nowhere"], api)
    assert api.asked == ["GET /kv/voynich/checkpoint/sito_nowhere"]


def test_checkpoints_due_come_one_by_one_and_many_in_one_read(tmp_path, monkeypatch):
    import gzip
    import time

    monkeypatch.setattr(prehled, "CHECKPOINT_CACHE", tmp_path)

    class Store:
        def __init__(self, jobs):
            self.blobs = {job: gzip.compress(json.dumps({"records": [job]}).encode()) for job in jobs}
            self.asked = []

        def checkpoint_jobs(self):
            return list(self.blobs)

        def kv_get_bytes(self, key):
            self.asked.append(key)
            return self.blobs.get(key.rsplit("/", 1)[1])

        def checkpoint_blobs(self):
            self.asked.append("all")
            return dict(self.blobs)

    few = Store([f"hruba_{i}of4_latin" for i in range(2)])
    assert prehled.remote_checkpoints(few, set(), {})["hruba_1of4_latin"] == {"records": ["hruba_1of4_latin"]}
    assert few.asked == ["voynich/checkpoint/hruba_0of4_latin", "voynich/checkpoint/hruba_1of4_latin"]
    few.asked.clear()
    prehled.remote_checkpoints(few, set(), {job: time.time() + 60 for job in few.blobs})
    assert few.asked == [], "a copy younger than CACHE_SECONDS is not fetched again"

    import os

    stale = time.time() - prehled.STATUSLESS_SECONDS - 1
    for job in few.blobs:
        os.utime(prehled.cache_path(job), (stale, stale))
    few.blobs["hruba_0of4_latin"] = gzip.compress(json.dumps({"records": [], "finished": True}).encode())
    assert prehled.remote_checkpoints(few, set(), {})["hruba_0of4_latin"]["finished"] is True
    assert len(few.asked) == 2, "unfinished copies without a status are fetched again after STATUSLESS_SECONDS"
    few.asked.clear()
    for job in few.blobs:
        os.utime(prehled.cache_path(job), (stale, stale))
    prehled.remote_checkpoints(few, set(), {})
    assert few.asked == ["voynich/checkpoint/hruba_1of4_latin"], "a finished copy is not fetched again"

    many = Store([f"hruba_{i}of8_latin" for i in range(8)])
    states = prehled.remote_checkpoints(many, {"hruba_7of8_latin"}, {})
    assert many.asked == ["all"] and len(states) == 7


def test_sieve_lists_have_their_own_totals_labels_and_blocks():
    assert prehled.shard_label("sito_0of600_ofr_c23_v2") == "síto 2/3, střípek 1/600 (v2)"
    assert prehled.shard_label("sito_plant_0of1800_ofr_c23-34_v2") == "síto 2/3+3/4, zasazená šifra, střípek 1/1800 (v2)"
    assert prehled.human_name("sito_5of600_ofr_c23-12_v2") == "síto programů kola (šifruj a změř), řezy 2/3 + 1/2, střípek 6/600, seznam v2, stará francouzština"
    assert prehled.is_job_name("sito_5of600_ofr_c23-12_v2")
    record = {"program": "k1 below sign", "out": "kinds", "endings_ratio": 3.0, "frames_ratio": 3.0}
    distinct = lambda n: [{**record, "program": f"k1 below sign {i}"} for i in range(n)]
    rows = [Row("sito_0of120_ofr_c23", host="vps", order=2, records=distinct(1119) + distinct(3)), Row("sito_0of600_ofr_c23_v2", host="rpi5", order=0, records=distinct(6313))]
    lines = prehled.sieve_lines(rows, 300)
    v1 = next(line for line in lines if line.startswith("   řezy 2/3 ") and "seznam" not in line)
    v2 = next(line for line in lines if "seznam v2" in line)
    assert "programů 1 119 z 111 859" in v1 and "neběží" in v1
    assert "řezy 2/3 (seznam v2: opisy 1 až 3 znaků, slepení)" in v2 and "programů 6 313 z 631 256" in v2 and "běží rpi5 1" in v2
    assert lines.index(v1) < lines.index(v2)


def test_sieve_shard_without_status_counts_against_its_own_list():
    v1 = Row("sito_0of120_ofr_c23", records=[{"seconds": 4.0}] * 466)
    v2 = Row("sito_0of600_ofr_c23_v2", records=[{"seconds": 4.0}] * 526)
    prehled.shard_progress_from_checkpoint(v1)
    prehled.shard_progress_from_checkpoint(v2)
    assert v1.phase_text == "programů 466/932" and v2.phase_text == "programů 526/1 052"
    assert round(v2.pct) == 50


def test_sieve_status_head_with_a_tag_parses():
    row = Row("sito_0of600_ofr_c23_v2")
    prehled.read_progress(row, "sito_0of600_ofr_c23_v2 @rpi5  sito 3/1052 k1 below above first2  0%  0.25 tahů/s  zbývá 70 min  běží 0 min  16:49:33\n")
    assert (row.phase_k, row.phase_n) == (3, 1052) and prehled.current_program(row) == "k1 below above first2"


def test_piece_hope_measures_the_control_against_its_goal():
    row = Row("teorie_o2_v1_page_s6_ofr_kontrola-states_s2", order=0, best=3.4, goal=3.28, start_bits=5.34)
    marks, text = prehled.hope(row)
    assert marks == "●●●○" and text.startswith("kontrola, klíče po stavech, seed 2: nejlepší 3.40 bitu, cíl ≤ 3.28")
    row.best = 3.2
    assert prehled.hope(row)[0] == "●●●●"
    manuscript = Row("teorie_o2_v1_page_s6_ofr_rukopis-null1_s0", order=0, best=3.9, goal=3.28, start_bits=5.3)
    marks, text = prehled.hope(manuscript)
    assert marks == "····" and text.startswith("rukopis, nula 1, seed 0: nejlepší 3.90 bitu")
    assert prehled.hope(Row("teorie_o2_v1_page_s6_ofr_rukopis-single_s3", order=0))[1].endswith("bity ještě nehlásí")


def test_sieve_name_carries_the_list_and_the_mark_of_the_measures():
    assert prehled.SIEVE_NAME.match("sito_0of600_ofr_c23_v2_m3").groups()[5:] == ("v2", "3")
    assert prehled.SIEVE_NAME.match("sito_0of600_ofr_c23-12_m3").groups()[5:] == (None, "3")
    assert prehled.SIEVE_NAME.match("sito_0of600_ofr_c23_v2").groups()[5:] == ("v2", None)
    assert prehled.SIEVE_NAME.match("sito_plant_0of1800_ofr_c23_h2cycle_m3").groups()[5:] == ("h2cycle", "3")


def test_machine_line_names_the_code_and_marks_a_machine_off_the_latest():
    beat = {"running": 2, "slots": 4, "available_mb": 2048, "time": 100.0, "version": "20261017T131019Z-19d42905", "release": "v37"}
    assert prehled.machine_line("t14", beat, 130.0, latest="v37") == "   t14 (v37)      běží 2/4 · volná paměť 2.0 GB · hlásí se před 30 s"
    assert prehled.machine_line("t14", beat | {"release": "v36"}, 130.0, latest="v37").endswith("hlásí se před 30 s · ≠ latest v37")
    assert prehled.machine_line("t14", beat | {"release": "v37+dirty"}, 130.0, latest="v37").startswith("   t14 (v37+dirty) běží")
    assert prehled.machine_line("t14", {k: v for k, v in beat.items() if k not in ("version", "release")}, 130.0, latest="v37").endswith("· ≠ latest v37")
    assert prehled.machine_line("t14", beat, 130.0).startswith("   t14 (v37)      běží")
    assert prehled.latest_release({"version": "20261017T131019Z-19d42905", "seq": 37}) == "v37"
    assert prehled.latest_release({"version": "old", "seq": None}) is None and prehled.latest_release(None) is None


def test_machine_line_without_a_release_names_the_git_revision_and_stays_off_the_latest():
    beat = {"running": 0, "slots": 4, "available_mb": 2048, "time": 100.0, "version": "9dccdc65+dirty", "release": None}
    line = prehled.machine_line("rpi5", beat, 130.0, latest="v1")
    assert line.startswith("   rpi5 (9dccdc65+dirty) běží") and line.endswith("· ≠ latest v1")
    assert prehled.machine_line("t14", beat | {"version": "unknown"}, 130.0, latest="v1").startswith("   t14 (?)        běží")
    assert prehled.code_label({"version": "9dccdc65"}) == "9dccdc65" and prehled.code_label({}) == "?"
    assert prehled.code_label({"version": "20261017T131019Z-19d42905", "release": "v37"}) == "v37"
