import lamac_prehled as prehled
import lamac_hruba_rank as rank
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
