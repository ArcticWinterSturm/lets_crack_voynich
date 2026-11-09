"""
label_state on box.sources against the loader it replaced (box.sources.labels.read, ZL read by itself, and
canon_alphabet with sh as s, r or d): under ZL with that alphabet the labels (page, section, kind, key) and the
distribution of the text's words are the same.
"""

import pytest
from canon_alphabet import unit_readings

from box import sources
from box.sources import paths
from box.sources.labels import read
from box.sources.labels import MINIMUM
from box.sources.alphabet import Alphabet
from box.sources.alphabet import SH_BEFORE_26OCT
from analysis.popisky import label_state as ls

OLD = sources.using("zl", Alphabet(sh_bench=True, ch_bench=True, sh_letters=SH_BEFORE_26OCT, bench="split"))


def old_key(written: str, rs_hook: bool) -> tuple:
    readings = unit_readings(written, rs_hook=rs_hook, sh_bench=True, ch_bench=True, bench_split=True)
    return tuple(frozenset(unit) for unit in readings), "".join("".join(unit[0]) for unit in readings)


@pytest.fixture(scope="module")
def pages():
    with paths.in_data():
        return read()


@pytest.mark.parametrize("rs_hook", [False, True])
def test_labels_under_zl_are_the_old_labels(pages, rs_hook):
    old = []
    for page in pages.values():
        for line in page.lines:
            if line.kind.startswith("L"):
                old += [(page.name, page.section, ls.KINDS.get(line.kind, "other"), *old_key("".join(w), rs_hook)) for w in line.words if len(w) >= MINIMUM]
    setting = OLD.hooked() if rs_hook else OLD
    new = ls.read_labels(setting.pages(kind="L", layers=("unreadable",)), setting.alphabet)
    assert [(label.page, label.section, label.kind, label.key, label.shown) for label in new] == old


def test_the_text_distribution_under_zl_is_the_old_one(pages):
    counts: dict = {}
    for page in pages.values():
        for line in page.lines:
            if not line.kind.startswith("L"):
                for w in line.words:
                    if len(w) >= MINIMUM:
                        key = old_key("".join(w), False)[0]
                        counts[key] = counts.get(key, 0) + 1
    words, _, units = ls.text_distribution(OLD.pages(kind="PCR", layers=("unreadable",)), OLD.alphabet)
    assert words == list(counts)
    assert units == sorted({unit for word in counts for unit in word}, key=sorted)
