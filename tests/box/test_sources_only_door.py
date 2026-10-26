"""
The ratchet of box.sources: a script of scripts/ that opens a raw source itself, not through box.sources, fails
this test, unless it stands in door_allowlist.txt (today's readers, one line per script and source). The list may
only shrink: a line whose script no longer opens that source fails too, and goes. After a script has moved to
box.sources, this rewrites the list without the lines that went (it never adds one):

    PYTHONPATH=scripts ~/voynich_venv/bin/python3 tests/box/test_sources_only_door.py > tests/box/door_allowlist.txt

The list of programs (wheel_programs_list) is not watched yet: box.sources does not serve it (design, step 4).
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = ROOT / "scripts"
ALLOWLIST = Path(__file__).with_name("door_allowlist.txt")
RAW = {
    "ZL3b": re.compile(r"ZL3b"),
    "cteni": re.compile(r"remotefox/cteni|[\"']cteni[\"']"),
    "papir_prepis": re.compile(r"papir_prepis"),
    "alt_prepis": re.compile(r"alt_prepis"),
    "tokens.tsv": re.compile(r"tokens\.tsv"),
    "f57v_prstence": re.compile(r"f57v_prstence"),
    "f57v_polozky": re.compile(r"f57v_polozky"),
    "f66r_sloupce": re.compile(r"f66r_sloupce"),
    "period": re.compile(r"Path\([\"']period[\"']\)|/\s*[\"']period[\"']|[\"']period/"),
    "bundled data": re.compile(r"sources/data|glyph_angles\.tsv"),
}
HEADER = "# script<TAB>raw source it opens itself; may only shrink (tests/box/test_sources_only_door.py)"


def violations() -> set[tuple[str, str]]:
    """Every (script, source) where a script of scripts/ names a raw source; scripts/box/ is a folder and not globbed."""
    found = set()
    for path in sorted(SCRIPTS.glob("*.py")):
        text = path.read_text(encoding="utf-8", errors="replace")
        found |= {(path.name, name) for name, pattern in RAW.items() if pattern.search(text)}
    return found


def allowed() -> set[tuple[str, str]]:
    out = set()
    for raw in ALLOWLIST.read_text(encoding="utf-8").splitlines():
        if raw and not raw.startswith("#"):
            script, name = raw.split("\t")
            out.add((script, name))
    return out


def test_no_script_opens_a_raw_source_outside_box_sources():
    new = sorted(violations() - allowed())
    assert not new, "take the data from box.sources (scripts/box/sources/README.md), not from the raw file: " + ", ".join(f"{script} -> {name}" for script, name in new)


def test_the_allowlist_only_shrinks():
    gone = sorted(allowed() - violations())
    assert not gone, "these no longer open the source: delete their lines from tests/box/door_allowlist.txt: " + ", ".join(f"{script} -> {name}" for script, name in gone)


def test_every_source_of_the_allowlist_is_watched():
    assert {name for _, name in allowed()} <= set(RAW)


def test_the_patterns_catch_the_ways_scripts_open_the_files():
    caught = {
        "ZL3b": 'Path("ZL3b-n.txt")',
        "cteni": 'Path("../remotefox/cteni") / f"{page}.txt"',
        "papir_prepis": 'Path("../papir_prepis.txt")',
        "tokens.tsv": 'TABLE = Path("corpus/tokens.tsv")',
        "f57v_prstence": 'RINGS_TABLE = Path("f57v_prstence.tsv")',
        "period": 'sorted(Path("period").glob("*.txt"))',
        "bundled data": 'Path("../scripts/box/sources/data/f57v_glyph_angles.tsv")',
    }
    for name, line in caught.items():
        assert RAW[name].search(line), name
    assert RAW["period"].search('DATA / "period"') and RAW["period"].search('open(f"period/{name}.txt")')
    assert not RAW["period"].search('"a period of the text"')
    assert RAW["papir_prepis"].search('BUNDLE / "papir_prepis.json"') and RAW["bundled data"].search('"f57v_glyph_angles.tsv"')


if __name__ == "__main__":
    print(HEADER)
    for script, name in sorted(violations() & allowed()):
        print(f"{script}\t{name}")
