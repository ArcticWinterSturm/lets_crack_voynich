"""
The MDL loader of cipher_units_slots (manuscript_docs) on box.sources against the loader it replaced (corpus
paragraph tokens through cipher_units.word_key, kept verbatim below): under ZL, with sh read as s, r or d as the old
loader read it (SH_BEFORE_26OCT), the docs are the same to the last unit and line, with and without rs_hook. The
same for word_order.manuscript_hands and the hands of cipher_units.manuscript_texts; under his reading the docs are
the old loader under corpus.use_reading("remotefox") (his first spelling there, his main spelling here).
"""

from collections import Counter

import pytest
import corpus
import cipher_units as cu
import cipher_units_slots as cus
from box import sources
from box.sources import paths
from box.language import word_order
from box.sources.alphabet import Alphabet
from box.sources.alphabet import SH_BEFORE_26OCT

OLD_ALPHABET = Alphabet(sh_bench=True, ch_bench=True, sh_letters=SH_BEFORE_26OCT, bench="split")


def old_manuscript_docs(rs_hook: bool) -> dict[str, cus.Doc]:
    out = {"five pages": old_doc_of_tokens("five pages", corpus.paragraph_tokens(pages=frozenset(cu.PAGES)), rs_hook)}
    for hand in cu.HANDS:
        out[f"hand {hand}"] = old_doc_of_tokens(f"hand {hand}", corpus.paragraph_tokens(hands=hand), rs_hook)
    return out


def old_doc_of_tokens(name: str, paragraphs, rs_hook: bool) -> cus.Doc:
    lines, meta = [], []
    on_page = Counter()
    for paragraph in paragraphs:
        first = True
        for line in paragraph:
            words = [cu.word_key(w, rs_hook) for token in line for w in corpus.words_of(token, cu.STACK)]
            if not words:
                continue

            page = line[0].page
            lines.append(words)
            meta.append(cus.LineMeta(page, on_page[page], first))
            on_page[page] += 1
            first = False
    return cus.Doc(name, lines, meta)


@pytest.fixture(scope="module")
def zl():
    with paths.in_data():
        corpus.use_reading("zl")
        yield


@pytest.mark.parametrize("rs_hook", [False, True])
def test_manuscript_docs_under_zl_are_the_old_docs(zl, rs_hook):
    setting = sources.using("zl", OLD_ALPHABET)
    new = cus.manuscript_docs(setting.hooked() if rs_hook else setting)
    old = old_manuscript_docs(rs_hook)

    assert list(new) == list(old)
    for name in old:
        assert new[name].meta == old[name].meta, name
        assert new[name].lines == old[name].lines, name


def test_manuscript_hands_cut_alike(zl):
    new = word_order.manuscript_hands(sources.using("zl", OLD_ALPHABET))
    docs = old_manuscript_docs(False)
    for name, written in new.items():
        doc = docs[name]
        cut = cu.segment(cu.Text(doc.name, doc.lines))
        lines = [[cut.best[key][0] for key in line] for line in doc.lines]
        pages = [m.page for m in doc.meta]
        assert written.lines == word_order.Written(name, lines, pages, pages).first(word_order.SIZE).lines, name


def test_cipher_units_hands_are_the_old_hands(zl):
    new = cu.manuscript_texts(sources.using("zl", OLD_ALPHABET))
    for hand in cu.HANDS:
        old = [[cu.word_key(w, False) for w in line] for paragraph in corpus.paragraphs(cu.STACK, hands=hand) for line in paragraph]
        assert new[f"hand {hand}"].lines == old, hand


def test_the_canon_reads_sh_with_y_beside_the_old_loader(zl):
    old = old_manuscript_docs(False)["hand 2"]
    new = cus.manuscript_docs(sources.using("zl", "canon"))["hand 2"]
    assert new.meta == old.meta
    differ = sum(a != b for line_a, line_b in zip(new.lines, old.lines) for a, b in zip(line_a, line_b))
    assert differ > 0


def test_manuscript_docs_under_his_reading_are_the_old_corpus_remotefox(zl):
    corpus.use_reading("remotefox")
    try:
        old = old_manuscript_docs(False)
    finally:
        corpus.use_reading("zl")
    new = cus.manuscript_docs(sources.using("remotefox", OLD_ALPHABET))
    for name in old:
        assert new[name].meta == old[name].meta, name
        assert new[name].lines == old[name].lines, name
