"""
The two night runs rewritten through box.control give the numbers of their printouts, line for line in the
scripts' own format: abbreviation_law (the hands with and without rs_hook, every period text, POS and NEG) and
page_e_given_skeleton (the manuscript table, the median [min max] table of the plants, K1 to K4). Integration:
about 25 s and 160 s.

    timeout -s KILL 600 ~/voynich_venv/bin/python3 -m pytest tests/box/test_control_examples.py -q -m integration
"""

import re
import contextlib
from io import StringIO
from pathlib import Path

import pytest
import numpy as np
from box.language import word_order
from analysis.stranka import page_e_given_skeleton as pe

from box.control.examples import abbreviation_law as al_example
from box.control.examples import page_e_given_skeleton as pe_example

DATA = Path(__file__).resolve().parents[2] / "data"
TEXT = re.compile(r"^  (\S+)\s+letters rho ([-+]\d\.\d{3}) \(z ([-+][\d.]+)\)\s+syllables rho ([-+]\d\.\d{3}) \(z ([-+][\d.]+)\)$")
KEYS = ("rho", "z", "null mean", "rho2", "types", "mean", "sd", "cv")


def quiet(main, argv):
    with contextlib.redirect_stdout(StringIO()):
        return main(argv)


@pytest.mark.integration
def test_abbreviation_law_gives_its_printout():
    printout = (DATA / "abbreviation_law_run.txt").read_text().splitlines()
    run = quiet(al_example.main, ["--no-post-hoc"])
    rows = {r.name: r.values for r in run.rows if r.kind in ("manuscript", "beside")}
    for name, values in rows.items():
        line = f"  {name:28}" + "".join(f"{values[k]:>11.3f}" for k in KEYS)
        assert line in printout, line

    texts = {}
    for line in printout:
        found = TEXT.match(line)
        if found:
            texts[found.group(1)] = found.groups()[1:]
    measured = {}
    for r in run.rows:
        if r.kind == "candidate":
            unit = r.name.split(", ")[1]
            measured.setdefault(r.text, {})[unit] = (f"{r.values['rho']:+.3f}", f"{r.values['z']:+.1f}")
    assert len(texts) == 26
    assert {name: (*v["letters"], *v["syllables"]) for name, v in measured.items()} == texts

    verdict = run.verdict()
    said = {name: text for name, _, text in verdict.checks}
    assert "  POS  highest z of the Latin texts in letters -9.5 (needs < -3 on every text)  -> pass" in printout
    assert said["POS"] == "worst -9.461 of 20"
    assert "  NEG  largest |mean rho of the null| over every text 0.0037 (needs <= 0.01)  -> pass" in printout
    assert said["NEG"].startswith("worst +0.003678")
    assert verdict.word == "holds"


@pytest.mark.integration
@pytest.mark.timeout(600)
def test_page_e_given_skeleton_gives_its_printout():
    printout = (DATA / "page_e_given_skeleton_run.txt").read_text().splitlines()
    run = quiet(pe_example.main, ["--no-post-hoc"])
    for r in run.rows:
        if r.kind in ("manuscript", "beside"):
            label = r.name if "," in r.name else f"{r.name}, e"
            out = StringIO()
            with contextlib.redirect_stdout(out):
                pe.print_row(label, pe.Result(**r.values))
            assert out.getvalue().rstrip("\n") in printout, label

    candidates = list(dict.fromkeys(r.name for r in run.rows if r.kind == "candidate"))
    assert len(candidates) == 7
    for candidate in candidates:
        rows = [r.values for r in run.rows if r.name == candidate]
        assert len(rows) == 25
        line = f"  {candidate:18}" + "".join(f"{word_order.cell([r[k] for r in rows]):>24}" for k in pe.CONTROL_KEYS)
        assert line in printout, line

    verdict = run.verdict()
    said = {name: text for name, _, text in verdict.checks}
    median = float(np.nanmedian([r.values["z"] for r in run.rows if r.name == "(ii) page 0.5"]))
    assert f"  K1 (ii) per page: z {median:+.1f}  -> pass" in printout
    assert said["K1"].startswith(f"median {median:+.4g}")
    assert all(ok for _, ok, _ in verdict.checks)
    assert verdict.word == "holds"
