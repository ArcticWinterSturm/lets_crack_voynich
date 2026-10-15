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

    def kv_values(self, prefix):
        return {}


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


def honeycomb_view() -> StoreView:
    now = time.time()
    machines = {
        "rpi5": {"running": 3, "slots": 3, "available_mb": 2048, "time": now, "cores": 4},
        "vps": {"running": 0, "slots": 2, "available_mb": 1024, "time": now, "state": "paused"},
    }
    counts = {"ceka": 0, "bezi": 0, "vysledky": 0, "dlq": 0}
    return StoreView(api=NoMetricsApi(), counts=counts, statuses={}, machines=machines, inflight={}, heartbeats={}, waiting=[], in_flight=[])


def honeycomb_rows() -> list[Row]:
    return [
        Row("teorie_o2_v1_line_ofr", host="rpi5", order=0, pct=100.0, left=1.0),
        Row("teorie_<b>y</b>_ofr", host="rpi5", order=0, pct=50.0),
        Row("slovo_ofr", host="rpi5", order=0, pct=0.0, left=40.0),
    ]


@pytest.fixture
def honeycomb(monkeypatch) -> str:
    view = honeycomb_view()
    monkeypatch.setattr(lamac_prehled, "store", lambda: view)
    monkeypatch.setattr(lamac_prehled, "KNOWN_MACHINES", ("rpi5", "vps"))
    svg = lamac_dashboard.honeycomb_svg(lamac_dashboard.pool_hosts(view), view.machines, honeycomb_rows())
    return svg


def hexes(svg: str) -> list[str]:
    return re.findall(r"<use [^>]*>.*?</use>", svg)


def test_honeycomb_has_one_hexagon_per_core(honeycomb):
    assert len(hexes(honeycomb)) == 6
    assert honeycomb.count('<path id="hx"') == 1


def test_honeycomb_colours_progress_green_to_yellow(honeycomb):
    by_title = {re.search("<title>(.*)</title>", h).group(1): h for h in hexes(honeycomb)}
    done = next(h for t, h in by_title.items() if "100 %" in t)
    fresh = next(h for t, h in by_title.items() if " 0 %" in t)
    fill = re.compile(r'fill="([^"]+)"')
    assert fill.search(done).group(1) == lamac_dashboard.progress_fill(100) != fill.search(fresh).group(1)
    assert fill.search(fresh).group(1) == lamac_dashboard.progress_fill(0)
    assert f"--hex-start: {lamac_dashboard.progress_fill(0)};" in lamac_dashboard.CSS
    assert f"--hex-end: {lamac_dashboard.progress_fill(100)};" in lamac_dashboard.CSS


def test_honeycomb_idle_and_paused(honeycomb):
    vps = [h for h in hexes(honeycomb) if "<title>vps:" in h]
    assert len(vps) == 2
    assert all('class="idle paused"' in h and "volné místo" in h for h in vps)
    assert not any("paused" in h for h in hexes(honeycomb) if "<title>rpi5" in h)


def test_honeycomb_titles_name_percent_and_escape(honeycomb):
    titles = re.findall("<title>(.*?)</title>", honeycomb)
    assert any(lamac_prehled.human_name("teorie_o2_v1_line_ofr") in t and "100 %" in t and "zbývá 1 min" in t for t in titles)
    assert any("50 %" in t for t in titles)
    assert "<b>y</b>" not in honeycomb and "&lt;b&gt;y&lt;/b&gt;" in honeycomb


def test_honeycomb_order_is_stable(monkeypatch):
    view = honeycomb_view()
    monkeypatch.setattr(lamac_prehled, "store", lambda: view)
    rows = honeycomb_rows()
    assert lamac_dashboard.honeycomb_svg(["rpi5"], view.machines, rows) == lamac_dashboard.honeycomb_svg(["rpi5"], view.machines, rows[::-1])


def test_silent_machine_is_one_dotted_hexagon():
    svg = lamac_dashboard.honeycomb_svg(["t14"], {}, [])
    assert len(hexes(svg)) == 1 and 'class="silent"' in svg


def test_honeycomb_sits_above_the_legend_in_running_section(page):
    running = page[page.index("<h2>Běží</h2>") :]
    assert running.index("<h3>plást jader</h3>") < running.index('<svg class="honeycomb"') < running.index('class="legendbox"')
    assert "0 % … 100 % hotovo" in running


def test_charts_stretch_to_the_section_width(honeycomb):
    hours = [3600.0 * i for i in range(24)]
    cores = lamac_dashboard.cores_chart_svg({"rpi5": [1.0] * 24}, hours, {"rpi5": 0})
    queue = lamac_dashboard.queue_chart_svg({"sito": [2.0] * 24}, [1.0] * 24, hours, {"sito": 0})
    tags = [re.match(r"<svg [^>]*>", svg).group(0) for svg in (cores, queue, honeycomb)]
    assert all("viewBox=" in tag and not re.search(r"\swidth=", tag) for tag in tags)
    assert "svg.chart { display: block; width: 100%;" in lamac_dashboard.CSS


class OrdersApi(NoMetricsApi):
    def kv_values(self, prefix):
        assert prefix == "voynich/command"
        return {
            "voynich/command/vps": {"command": "nice", "value": 15, "time": "2026-10-15T21:10:00"},
            "voynich/command_ack/rpi5": {"command": "pause", "time": "2026-10-15T21:03:41", "text": "ok"},
            "voynich/command_ack/vps": {"command": "deploy", "version": "20261015T185258Z-380215da", "time": "2026-10-15T20:53:00", "text": "ok"},
        }


def flow_view() -> StoreView:
    view = fake_view()
    view.api = OrdersApi()
    view.counts = {"ceka": 3, "bezi": 2, "vysledky": 4, "dlq": 1}
    view.waiting = [
        {"content_str": "sito: --shard 0 --shards 4 --lang ofr", "topic": "sito"},
        {"content_str": "sito: --shard 1 --shards 4 --lang ofr", "topic": "sito"},
        {"content_str": "hruba: --shard 1 --shards 12 --lang ofr", "topic": "hruba"},
    ]
    return view


@pytest.fixture
def flow_page(monkeypatch) -> str:
    view = flow_view()
    monkeypatch.setattr(lamac_prehled, "store", lambda: view)
    monkeypatch.setattr(lamac_prehled, "put_aside_shards", lambda family: [])
    lamac_prehled.pool_core_time.cache_clear()
    return lamac_dashboard.render_page(fake_rows(), store_up=True)


def flow_svg_of(page: str) -> str:
    return re.search(r'<svg class="flow".*?</svg>(?=</div></section>)', page, re.DOTALL).group(0)


def test_flow_sits_between_the_intro_and_the_machines(flow_page):
    assert flow_page.index("</header>") < flow_page.index('<section class="intro">') < flow_page.index("<h2>Jak to teče</h2>") < flow_page.index("<h2>Stroje</h2>")
    assert '<h2>Jak to teče</h2><p class="hint">' in flow_page


def test_flow_has_one_box_per_machine_in_table_order(flow_page):
    svg = flow_svg_of(flow_page)
    hosts = lamac_dashboard.pool_hosts(flow_view())
    boxes = re.findall(r'<g class="machine (\w+)"[^>]*><title>([^<]*)</title>', svg)
    assert [title.split()[0] for _, title in boxes] == hosts
    assert {title.split()[0]: state for state, title in boxes}["rpi5"] == "running"
    assert "běží 3/4" in svg and svg.count("nehlásí se</text>") == len(hosts) - 1
    rpi5 = svg[svg.index('<g class="machine running"') :]
    rpi5 = rpi5[: rpi5.index("</g></g>")]
    assert len(re.findall(r'<use href="#fl-hx"', rpi5)) == 4 and 'fill="hsl(' in rpi5


def test_flow_queue_box_prints_the_header_totals(flow_page):
    header = flow_page[: flow_page.index("</header>")]
    families = re.search(r"fronta: čeká 3 \(([^)]*)\)", header).group(1)
    assert families == "síto 2, hrubá síla 1"
    svg = flow_svg_of(flow_page)
    for text in ("čeká 3", families, "v letu 2 · k vyzvednutí 4", "pády (DLQ) 1"):
        assert f">{text}</text>" in svg
    assert ">k vyzvednutí 4</text>" in svg and ">v letu 2</text>" in svg


def test_flow_kv_and_control_plane_read_the_orders(flow_page):
    svg = flow_svg_of(flow_page)
    assert ">čekajících rozkazů 1</text>" in svg
    assert ">naposled pause</text>" in svg and ">→ rpi5 21:03</text>" in svg
    assert ">hodinová kontrola</text>" in svg and re.search(r">obnoveno \d\d:\d\d:\d\d</text>", svg)


def test_flow_long_order_argument_is_cut():
    lines = lamac_dashboard.last_order_lines(({}, {"vps": {"command": "deploy", "version": "20261015T185258Z-380215da", "time": "2026-10-15T20:53:00"}}))
    assert lines == ["naposled deploy 20261015T185258…", "→ vps 20:53"]
    assert lamac_dashboard.last_order_lines(None) == ["add · deploy · pause", "nice · slots · drain"]


def test_flow_icons_are_embedded_once_and_nothing_points_out(flow_page):
    svg = flow_svg_of(flow_page)
    symbols = re.findall(r'<symbol id="([^"]+)"', svg)
    assert len(symbols) == len(set(symbols)) == len(lamac_dashboard.FLOW_ICONS)
    assert svg.count("data:image/svg+xml;base64,") == len(lamac_dashboard.FLOW_ICONS)
    hrefs = re.findall(r'href="([^"]*)"', svg)
    assert hrefs and all(h.startswith(("#", "data:image/svg+xml;base64,")) for h in hrefs)
    ids = re.findall(r' id="([^"]+)"', flow_page)
    assert len(ids) == len(set(ids))


def test_flow_grows_the_page_by_less_than_120_kb(flow_page, monkeypatch):
    monkeypatch.setattr(lamac_dashboard, "flow_html", lambda rows, generated: "")
    without = lamac_dashboard.render_page(fake_rows(), store_up=True)
    assert 0 < len(flow_page.encode()) - len(without.encode()) < 120_000


def test_flow_last_round_sums_the_runners_points():
    ticks = [(1000.0, 7.0), (1003.0, 6.0), (1600.0, 3.0), (1605.0, 14.0), (1620.0, 8.0)]
    assert lamac_dashboard.last_round(ticks) == (1620.0, 25.0)


def test_flow_is_absent_without_the_store(monkeypatch):
    monkeypatch.setattr(lamac_prehled, "store", lambda: None)
    monkeypatch.setattr(lamac_prehled, "put_aside_shards", lambda family: [])
    assert "Jak to teče" not in lamac_dashboard.render_page(fake_rows(), store_up=False)


def test_cores_left_out_of_the_pool_come_last_as_outlines():
    beat = {"running": 2, "slots": 3, "cores": 4, "time": time.time()}
    jobs = [Row("teorie_o2_v1_line_ofr", host="vps", order=0, pct=10.0), Row("slovo_ofr", host="vps", order=0, pct=60.0)]
    cells = lamac_dashboard.core_cells("vps", beat, jobs)
    assert [classes for classes, _, _ in cells] == ["", "", "idle", "unused"]
    assert cells[-1] == ("unused", "", "vps: jádro mimo pool")
    assert [c for c, _, _ in lamac_dashboard.core_cells("vps", {"running": 0, "slots": 3}, [])] == ["idle"] * 3
    svg = lamac_dashboard.honeycomb_svg(["vps"], {"vps": beat}, jobs)
    assert len(hexes(svg)) == 4 and 'class="unused"' in svg


def test_legend_and_css_know_the_unused_core(page):
    assert "mimo pool</span>" in page and 'class="unused"' in lamac_dashboard.honeycomb_legend()
    assert "use.unused { fill: var(--muted); fill-opacity: .6;" in lamac_dashboard.CSS
