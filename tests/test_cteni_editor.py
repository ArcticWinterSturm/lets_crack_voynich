import json
import shutil
import threading
import urllib.error
import urllib.request
from pathlib import Path
from http.server import HTTPServer

import pytest

import page_readings
from tools import cteni_editor
from tools.cteni_notation import sha256
from tools.cteni_notation import to_file
from tools.cteni_notation import to_display
from tools.cteni_notation import ReadingFile

READINGS = Path(page_readings.READINGS_DIR)
PAGES = ("f49v", "f58r", "f66r", "f85r1", "f85r2")


@pytest.mark.parametrize("page", PAGES)
def test_a_file_comes_back_byte_for_byte_through_the_editor(page):
    raw = (READINGS / f"{page}.txt").read_bytes()
    reading = ReadingFile.parse(raw.decode("utf-8"))
    for line in reading.lines:
        line.body = to_file(to_display(line.body).strip())
        line.note = line.note.strip()

    assert reading.render().encode("utf-8") == raw
    assert all(to_file(to_display(line.body)) == line.found_body for line in reading.lines)


@pytest.mark.parametrize("page", PAGES)
def test_a_file_comes_back_byte_for_byte_through_the_text_view(page):
    raw = (READINGS / f"{page}.txt").read_bytes()
    reading = ReadingFile.parse(raw.decode("utf-8"))
    header, body = reading.text_box()
    assert header.startswith("# ") and not body.startswith("#")
    for locus, fields in reading.edited_from_text_box(body).items():
        line = reading.line(locus)
        line.body, line.note = to_file(fields["text"]), fields["note"]

    assert reading.render().encode("utf-8") == raw


def body_lines(page):
    return ReadingFile.parse((READINGS / f"{page}.txt").read_text(encoding="utf-8")).text_box()[1].split("\n")


def test_a_text_view_with_a_lost_or_moved_locus_or_blank_line_is_refused():
    reading = ReadingFile.parse((READINGS / "f49v.txt").read_text(encoding="utf-8"))
    lines = body_lines("f49v")
    blank = lines.index("")
    deleted = lines[:3] + lines[4:]
    swapped = lines[:3] + [lines[4], lines[3]] + lines[5:]
    no_blank = lines[:blank] + lines[blank + 1 :]
    for broken, number in ((deleted, 4), (swapped, 4), (no_blank, blank + 1)):
        with pytest.raises(ValueError, match=f"^line {number}:"):
            reading.edited_from_text_box("\n".join(broken))


def test_bench_forms_show_as_eva_and_go_back():
    body = "k{e[s|r|d]e}or {pee|epe|eep}ok{ee}ol {ee}{fee|efe|eef}ey {kee|eke|eek}y {tee|ete|eet}ol"
    shown = to_display(body)
    assert shown == "k{sh}or {cph}ok{ch}ol {ch}{cfh}ey {ckh}y {cth}ol"
    assert to_file(shown) == body


def test_nested_and_other_braces_stay_as_written():
    assert to_display("k{a|{ee}}ody ok{ee|{ee}}y lke{ee}{{ee}|_}") == "k{a|{ch}}ody ok{ee|{ch}}y lke{ch}{{ch}|_}"
    assert to_display("q{sa|so|a}k {et|tee|ete|eet}y {r|s}eees? daiin,dol / ee") == (
        "q{sa|so|a}k {et|tee|ete|eet}y {r|s}eees? daiin,dol / ee"
    )


def test_eva_typed_in_the_editor_is_written_as_the_bench():
    assert to_file("{ch}ol") == "{ee}ol"
    assert to_file("chol shey ckhy cthy") == "{ee}ol {e[s|r|d]e}ey {kee|eke|eek}y {tee|ete|eet}y"
    assert to_file("{sh|ch}") == "{{e[s|r|d]e}|{ee}}"
    assert to_file("{xyz}ee") == "{xyz}ee"


def test_a_body_that_could_not_come_back_is_refused():
    with pytest.raises(ValueError):
        to_display("{ch}ol")
    with pytest.raises(ValueError):
        to_display("chol")


def test_an_edited_line_keeps_the_header_the_blank_lines_and_the_notes():
    text = "# head\n\nf1.1\tqo{ee}y\t# note one\nf1.2\tdaiin\n\nf1.3\tol\t# third\n"
    reading = ReadingFile.parse(text)
    reading.line("f1.2").body = to_file("{ch}ey")
    reading.line("f1.3").note = "mine"
    assert reading.render() == "# head\n\nf1.1\tqo{ee}y\t# note one\nf1.2\t{ee}ey\n\nf1.3\tol\t# mine\n"


@pytest.fixture
def server(tmp_path):
    readings = tmp_path / "cteni"
    shutil.copytree(READINGS, readings)
    editor = cteni_editor.Editor(readings, Path("line_boxes"), Path("scans"))
    httpd = HTTPServer(("127.0.0.1", 0), cteni_editor.make_handler(editor))
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    yield f"http://127.0.0.1:{httpd.server_address[1]}", readings
    httpd.shutdown()


def call(url, body=None):
    data = None if body is None else json.dumps(body).encode()
    try:
        with urllib.request.urlopen(urllib.request.Request(url, data=data), timeout=30) as answer:
            return answer.status, json.loads(answer.read())
    except urllib.error.HTTPError as error:
        return error.code, json.loads(error.read())


def lines_of(page):
    return {line["locus"]: {"text": line["text"], "note": line["note"]} for line in page["lines"]}


def test_the_page_carries_eva_zl_and_the_places_on_the_scan(server):
    url, _ = server
    status, page = call(f"{url}/api/page/f49v")
    assert status == 200
    line = {line["locus"]: line for line in page["lines"]}["f49v.2"]
    assert line["text"].startswith("k{sh}or")
    assert line["zl"].startswith("k{sh}or")
    assert line["polygons"]
    assert page["scan"]["url"] == "/scan/f49v.jpg"
    assert page["pages"] == sorted(PAGES)


def test_saving_without_an_edit_writes_nothing(server):
    url, readings = server
    before = (readings / "f49v.txt").stat().st_mtime_ns
    _, page = call(f"{url}/api/page/f49v")
    status, answer = call(f"{url}/api/page/f49v", {"hash": page["hash"], "lines": lines_of(page)})
    assert (status, answer["written"]) == (200, False)
    assert (readings / "f49v.txt").stat().st_mtime_ns == before


def test_saving_an_edit_writes_the_bench_and_only_that_line(server):
    url, readings = server
    original = (readings / "f58r.txt").read_text(encoding="utf-8")
    _, page = call(f"{url}/api/page/f58r")
    lines = lines_of(page)
    first = page["lines"][0]["locus"]
    lines[first]["text"] = "{ch}ol daiin"
    status, answer = call(f"{url}/api/page/f58r", {"hash": page["hash"], "lines": lines})
    assert (status, answer["written"]) == (200, True)

    written = (readings / "f58r.txt").read_text(encoding="utf-8")
    changed = [(a, b) for a, b in zip(original.splitlines(), written.splitlines()) if a != b]
    assert len(written.splitlines()) == len(original.splitlines())
    assert len(changed) == 1 and changed[0][1].startswith(f"{first}\t{{ee}}ol daiin")
    assert answer["hash"] == sha256(written)


def test_a_line_out_of_the_notation_writes_nothing(server):
    url, readings = server
    original = (readings / "f58r.txt").read_bytes()
    _, page = call(f"{url}/api/page/f58r")
    lines = lines_of(page)
    first = page["lines"][0]["locus"]
    lines[first]["text"] = "qo{ee y"
    status, answer = call(f"{url}/api/page/f58r", {"hash": page["hash"], "lines": lines})
    assert status == 400 and first in answer["loci"]
    assert (readings / "f58r.txt").read_bytes() == original


def test_a_file_changed_on_disk_is_not_overwritten(server):
    url, readings = server
    _, page = call(f"{url}/api/page/f58r")
    (readings / "f58r.txt").write_text((readings / "f58r.txt").read_text(encoding="utf-8") + "\n", encoding="utf-8")
    status, _ = call(f"{url}/api/page/f58r", {"hash": page["hash"], "lines": lines_of(page)})
    assert status == 409


def test_f66r_is_read_only(server):
    url, readings = server
    original = (readings / "f66r.txt").read_bytes()
    _, page = call(f"{url}/api/page/f66r")
    assert page["read_only"]
    status, _ = call(f"{url}/api/page/f66r", {"hash": page["hash"], "lines": lines_of(page)})
    assert status == 403
    assert (readings / "f66r.txt").read_bytes() == original


def test_saving_the_text_view_without_an_edit_writes_nothing(server):
    url, readings = server
    before = (readings / "f49v.txt").stat().st_mtime_ns
    _, page = call(f"{url}/api/page/f49v")
    status, answer = call(f"{url}/api/page/f49v", {"hash": page["hash"], "body": page["body"]})
    assert (status, answer["written"]) == (200, False)
    assert (readings / "f49v.txt").stat().st_mtime_ns == before


def test_saving_an_edit_in_the_text_view_changes_only_that_line(server):
    url, readings = server
    original = (readings / "f49v.txt").read_text(encoding="utf-8")
    _, page = call(f"{url}/api/page/f49v")
    lines = page["body"].split("\n")
    number = next(i for i, line in enumerate(lines) if line.startswith("f49v.4\t"))
    lines[number] = "f49v.4\t{ch}ol daiin\t# mine"
    status, answer = call(f"{url}/api/page/f49v", {"hash": page["hash"], "body": "\n".join(lines) + "\n"})
    assert (status, answer["written"]) == (200, True)

    written = (readings / "f49v.txt").read_text(encoding="utf-8")
    changed = [(a, b) for a, b in zip(original.splitlines(), written.splitlines()) if a != b]
    assert len(written.splitlines()) == len(original.splitlines())
    assert changed and len(changed) == 1 and changed[0][1] == "f49v.4\t{ee}ol daiin\t# mine"


def test_a_text_view_without_a_locus_writes_nothing(server):
    url, readings = server
    original = (readings / "f49v.txt").read_bytes()
    _, page = call(f"{url}/api/page/f49v")
    lines = page["body"].split("\n")
    status, answer = call(f"{url}/api/page/f49v", {"hash": page["hash"], "body": "\n".join(lines[:2] + lines[3:])})
    assert status == 400 and "line 3:" in answer["error"]
    assert (readings / "f49v.txt").read_bytes() == original
