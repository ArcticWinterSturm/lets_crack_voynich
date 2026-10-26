import os
import sys
import subprocess

import pytest

from box import sources
from box.sources import f66r
from box.sources import paths
from box.sources.provenance import file_source


def test_every_door_hands_out_its_source():
    found = {
        "pages": sources.pages("zl", hands="1"),
        "page": sources.page("f66r"),
        "words": sources.words(page="f66r"),
        "lines": sources.lines(only=frozenset({"f49v"})),
        "rings": [item for items in sources.wheel.rings().values() for item in items],
        "row": sources.wheel.row(),
        "geometry": sources.wheel.geometry(),
        "centre": sources.wheel.centre(),
        "f66r lines": f66r.lines("paper"),
        "f66r column": f66r.column(),
        "f66r blocks": f66r.blocks(),
        "corpora": [text.source for text in sources.corpora.texts("latin")],
    }
    for name, thing in found.items():
        assert sources.banner(thing).startswith("box.sources: "), name


def test_the_banner_names_the_file_and_its_hash_and_the_alphabet():
    line = sources.banner(sources.page("f66r"))
    assert f"remotefox/cteni/f66r.txt {file_source(paths.READINGS / 'f66r.txt', 'remotefox').sha256[:12]}" in line
    assert "alphabet: units" in line and "\n" not in line


def test_a_thing_without_a_source_has_no_banner():
    with pytest.raises(ValueError, match="no source"):
        sources.banner(object())


def test_the_paths_do_not_depend_on_the_working_directory():
    assert paths.ZL.is_file() and paths.TOKENS.is_file() and paths.RINGS.is_file() and paths.PAPER.is_file()
    assert (paths.READINGS / "f66r.txt").is_file() and paths.PERIOD.is_dir()


def test_the_paper_notation_reads_into_the_notation_of_cteni():
    assert f66r.as_cteni("|p|(ch)ol(cth)y k{a/(ch)}ody") == "p{ee}ol{tee|ete|eet}y k{a|{ee}}ody"
    assert f66r.as_cteni("(sh)") == "{e[s|r|d]e}" and f66r.as_cteni("169") == "(169)"
    assert f66r.paper_eva("ykees,(ch)eg") == "ykees,cheg" and f66r.paper_eva("172") == "@172;"


def test_the_three_forms_of_f66r_compare():
    found = f66r.forms()
    assert all(d.forms in ("cteni/paper", "paper/page") for d in found)
    assert len(f66r.paper_lines()) == len(f66r.lines()) == 32


def run_cli(*args, cwd):
    env = dict(os.environ, PYTHONPATH=str(paths.SCRIPTS))
    return subprocess.run([sys.executable, "-m", "box.sources", *args], cwd=cwd, env=env, capture_output=True, text=True, timeout=60, check=True).stdout.splitlines()


def test_the_command_line_prints_the_banner_first_from_anywhere():
    for cwd in (paths.ROOT, paths.DATA, paths.ROOT / "tests"):
        out = run_cli("words", "f66r", cwd=cwd)
        assert out[0].startswith("box.sources: remotefox/cteni/f66r.txt ")
        assert out[3].startswith("f66r.50")
