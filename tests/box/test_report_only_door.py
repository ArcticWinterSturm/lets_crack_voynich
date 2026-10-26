"""
The ratchet of box.report: a script of scripts/ that reports its progress itself, with its own `class Progress` or
its own call of put_status (lamac.put_status, api.put_status, a helper of its own), fails this test, unless it stands
in report_allowlist.txt with its reason and date. The list may only shrink: a line whose script no longer does it
fails too, and goes. A new script does not go on the list; it reports through box.report (scripts/box/report/README.md).
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = ROOT / "scripts"
ALLOWLIST = Path(__file__).with_name("report_allowlist.txt")
OWN = {
    "class Progress": re.compile(r"^class Progress\b", re.MULTILINE),
    "put_status": re.compile(r"(?<!def )\bput_status\("),
}
DATE = re.compile(r"\d{4}-\d\d-\d\d")


def violations() -> set[tuple[str, str]]:
    """Every (script, kind) of scripts/*.py; scripts/box/ is a folder and not globbed."""
    found = set()
    for path in sorted(SCRIPTS.glob("*.py")):
        text = path.read_text(encoding="utf-8", errors="replace")
        found |= {(path.name, kind) for kind, pattern in OWN.items() if pattern.search(text)}
    return found


def allowlist() -> dict[tuple[str, str], tuple[str, str]]:
    out = {}
    for raw in ALLOWLIST.read_text(encoding="utf-8").splitlines():
        if raw and not raw.startswith("#"):
            script, kind, since, reason = raw.split("\t")
            out[(script, kind)] = (since, reason)
    return out


def test_no_script_reports_its_progress_outside_box_report():
    new = sorted(violations() - set(allowlist()))
    assert not new, "report the progress through box.report (scripts/box/report/README.md), not by hand: " + ", ".join(f"{script} -> {kind}" for script, kind in new)


def test_the_allowlist_only_shrinks():
    gone = sorted(set(allowlist()) - violations())
    assert not gone, "these report through box.report now: delete their lines from tests/box/report_allowlist.txt: " + ", ".join(f"{script} -> {kind}" for script, kind in gone)


def test_every_exception_has_a_date_and_a_reason():
    for (script, kind), (since, reason) in allowlist().items():
        assert kind in OWN, (script, kind)
        assert DATE.fullmatch(since), (script, since)
        assert len(reason) > 20, (script, reason)


def test_the_patterns_catch_the_ways_scripts_report():
    assert OWN["class Progress"].search("x = 1\nclass Progress:\n")
    assert not OWN["class Progress"].search("progress = report.Progress(name, total=3)")
    for line in ('lamac.put_status(name, head + "\\n", STATUS_DIR)', "api.put_status(name, text)", "put_status(name, n + 1, len(files), what, started)"):
        assert OWN["put_status"].search(line), line
    assert not OWN["put_status"].search("    def put_status(self, job: str, text: str) -> None:")
