import shlex
import pytest
import lamac_queue
import label_readback as lr
from pathlib import Path
from collections import Counter


def test_first_glyph_takes_ch_sh_and_numbered_signs_whole():
    assert lr.first_glyph("okedy") == "o"
    assert lr.first_glyph("chody") == "ch"
    assert lr.first_glyph("sheody") == "sh"
    assert lr.first_glyph("@169;dy") == "@169;"


def test_every_job_line_runs_label_readback_under_its_own_name():
    lines = (Path(__file__).resolve().parents[1] / "data" / "label_readback_jobs.txt").read_text().splitlines()
    names = []
    searches = Counter()
    for line in lines:
        job = shlex.split(line)
        assert lamac_queue.SCRIPTS[job[0]] == "label_readback.py" and job[1] == "run"
        names.append(lamac_queue.job_name(job))
        assert names[-1] == job[job.index("--job") + 1]
        key = (job[job.index("--hands") + 1], job[job.index("--texts") + 1])
        searches.update((key, search) for search in job[job.index("--searches") + 1 : job.index("--job")])
    planned = Counter(((hand, text), search) for hand in lr.HANDS for text, plan in lr.NULL_PLAN.items() for search in ["real"] + [f"{family}:{k}" for family, draws in plan for k in range(1, draws + 1)])
    assert len(lines) == 66 and len(set(names)) == len(names) and searches == planned


@pytest.mark.integration
def test_label_pages_are_lines_of_one_word_with_the_first_glyph_as_the_sign():
    pages = lr.label_pages("rest", ("2",), 40)
    page = pages["2"]
    assert page.size == 40 and all(len(line) == 1 for line in page.lines)
    assert page.blocks == [[k, k] for k in range(40)] and len(page.row_sign) == 40
    whole = lr.label_pages("whole", ("2",), 40)["2"]
    assert any(len(lr.gr.Page.canonical(a)) > len(lr.gr.Page.canonical(b)) for a, b in zip(whole.words, page.words))
