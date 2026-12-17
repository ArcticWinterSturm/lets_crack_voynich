from pathlib import Path

from tools import ai_digest

ROOT = Path(__file__).resolve().parents[2]


def test_fact_sentence_prefers_veta_then_linked_title_then_claim():
    claim = "[Title of the row](../data/results/2026-01-01_x/README.md): long explanation"
    assert ai_digest.fact_sentence({"fakt": claim, "veta": "One `sentence`."}) == "One `sentence`."
    assert ai_digest.fact_sentence({"fakt": claim}) == "Title of the row"
    assert ai_digest.fact_sentence({"fakt": "Plain [claim](x.md) here"}) == "Plain claim here"


def test_result_folder_is_found_in_any_cell():
    fact = {"fakt": "no link", "cisla": "", "kontrola": "`data/results/2026-12-17_unwritten/plan.md`"}
    assert ai_digest.result_folder(fact) == "2026-12-17_unwritten"
    assert ai_digest.result_folder({"fakt": "nothing"}) == ""


def test_first_sentence_cuts_at_the_first_full_stop_or_the_limit():
    assert ai_digest.first_sentence("One. Two.") == "One."
    assert ai_digest.first_sentence("No stop here") == "No stop here"
    cut = ai_digest.first_sentence("word " * 100)
    assert cut.endswith(" …") and len(cut) <= ai_digest.SENTENCE_LIMIT + 2


def test_every_fact_has_a_short_sentence():
    for line in (ROOT / ai_digest.DIGESTS / "facts.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        code, _, _, sentence, _ = line.split("\t")
        assert sentence, code
        assert len(sentence) <= 800, code
