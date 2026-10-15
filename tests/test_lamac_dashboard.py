import re
import time
import pytest
import lamac_prehled
import lamac_dashboard
from lamac_prehled import Row
from lamac_prehled import StoreView


class NoMetricsApi:
    def kv_get(self, key):
        return None

    def metric_values(self, name, since=None, tags=None, limit=1000):
        return []

    def metric_latest(self, name, tags=None):
        return None


def fake_view() -> StoreView:
    machines = {"rpi5": {"running": 3, "slots": 4, "available_mb": 2048, "time": time.time() - 12, "nice": 10, "cores": 4, "all_cores": True}}
    counts = {"ceka": 0, "bezi": 0, "vysledky": 0, "dlq": 0}
    return StoreView(api=NoMetricsApi(), counts=counts, statuses={}, machines=machines, inflight={}, heartbeats={}, waiting=[], in_flight=[])


def fake_rows() -> list[Row]:
    running = Row("teorie_o2_v1_line_ofr", host="rpi5", order=0, phase_text="rukopis 2/5 · klíče po stavech", pct=42.0, phase_k=2, phase_n=5, elapsed=30.0, left=40.0)
    odd = Row("teorie_<b>x</b>_ofr", host="rpi5", order=0, phase_text="kontrola 1/5 · jeden klíč", pct=7.0, phase_k=1, phase_n=5, elapsed=3.0, left=50.0)
    done = Row("slovo_ofr", host="rpi5", order=2, verdict="KONTROLA neprošla: lamač by tuhle šifru ani nenašel")
    return [running, odd, done]


@pytest.fixture
def page(monkeypatch) -> str:
    view = fake_view()
    monkeypatch.setattr(lamac_prehled, "store", lambda: view)
    monkeypatch.setattr(lamac_prehled, "put_aside_shards", lambda family: [])
    lamac_prehled.pool_core_time.cache_clear()
    return lamac_dashboard.render_page(fake_rows(), store_up=True)


def test_page_has_title_refresh_and_machine_table(page):
    assert "<title>Lamač: přehled</title>" in page
    assert '<meta http-equiv="refresh" content="30">' in page
    assert '<table class="machines">' in page
    assert "<td>rpi5</td>" in page and "3/4 · jader 4<" in page and "všechna jádra" not in page and "2.0 GB" in page and re.search("před 1[23] s", page)
    assert "nehlásí se (runner neběží, nebo stroj spadl)" in page
    assert "<script" not in page


def test_running_job_has_bar_width_times_and_hope(page):
    assert "stroj z teorie: otevřená strana řada sedmnácti" in page
    assert 'style="width:42.0%"' in page and "42 %" in page
    assert "běží 30 min · zbývá 40 min" in page
    assert 'class="dots" title="naděje neví' in page


def test_sections_in_order_finished_last(page):
    order = ["<h2>Stroje</h2>", "<h2>Výpočetní čas</h2>", "<h2>Fronta v čase</h2>", "<h2>Běží</h2>", "<h2>hrubá síla přes programy kola</h2>", "<h2>síto programů kola</h2>", "<h2>hotovo, čeká na zápis: 1</h2>"]
    positions = [page.index(heading) for heading in order]
    assert positions == sorted(positions)
    assert page.rindex("<h2>") == positions[-1]


def test_strings_are_escaped(page):
    assert "<b>x</b>" not in page
    assert "teorie_&lt;b&gt;x&lt;/b&gt;_ofr" in page


def test_store_down_notice_and_atomic_write(monkeypatch, tmp_path):
    monkeypatch.setattr(lamac_prehled, "store", lambda: None)
    monkeypatch.setattr(lamac_prehled, "put_aside_shards", lambda family: [])
    page = lamac_dashboard.render_page(fake_rows(), store_up=False)
    assert lamac_dashboard.STORE_DOWN in page
    assert "<h2>Stroje</h2>" not in page

    out = tmp_path / "dash.html"
    lamac_dashboard.write_atomically(out, page)
    assert out.read_text(encoding="utf-8") == page
    assert [p.name for p in tmp_path.iterdir()] == ["dash.html"]


def test_text_line_draws_bars_and_balls():
    line = lamac_dashboard.text_line("      ●●○○  slova knihy ██░░ (sito_0of4_ofr_c23)")
    assert line.count('class="dot on"') == 2 and line.count('class="dot off"') == 2
    assert 'style="width:50.0%"' in line
    assert '<span class="job">(sito_0of4_ofr_c23)</span>' in line
    assert 'class="line d2"' in line


def test_intro_explains_the_page_and_links_out(page):
    intro = page[page.index('<section class="intro">') :]
    intro = intro[: intro.index("</section>")]
    assert "<h2>Co se tu počítá</h2>" in intro and "f57v" in intro
    assert "site/d/remotefox/remotefox_bruteforcer.html" in intro
    assert "site/d/remotefox/lamac_design.html" in intro
    assert "voynich/index.html" in intro
    assert page.index("</header>") < page.index('<section class="intro">') < page.index("<h2>Stroje</h2>")


def test_every_section_has_its_hint_right_under_the_heading(page):
    headings = re.findall(r"<h2>([^<]*)</h2>(<p class=\"hint\">)?", page)
    unhinted = [title for title, hinted in headings if not hinted and title != "Co se tu počítá"]
    assert unhinted == []
    for title in ("hrubá síla přes programy kola", "síto programů kola", "hotovo, čeká na zápis: 1"):
        assert f'<h2>{title}</h2><p class="hint">' in page


def test_bar_and_dots_legend_appears_once(page):
    assert page.count('class="legendbox"') == 1
    assert page.index('class="legendbox"') < page.index('<table class="jobs">')
    assert "zatím se neví" in page


def test_hints_do_not_break_escaping(page):
    assert "teorie_&lt;b&gt;x&lt;/b&gt;_ofr" in page
    assert "<b>x</b>" not in page
