import page_readings as pr
from box import sources
from box.sources import paths


def word_at(locus, written):
    return next(w for w in sources.page(locus.split(".")[0]).words() if w.locus == locus and w.written == written)


def test_every_variant_he_wrote_is_kept_not_only_the_first():
    kept = 0
    for name in sources.read_pages():
        with paths.in_data():
            his = [w for line in pr.load(name, "remotefox") if line.kind == "P" for w in line.words]
        mine = sources.page(name).words()
        assert [w.variants for w in mine] == [w.variants for w in his], name
        kept += sum(len(w.variants) > 1 for w in mine)
    assert kept > 10


def test_both_spellings_of_an_alternative_are_readings_of_the_word():
    word = word_at("f66r.53", "kolar")
    assert word.variants == ("kolar", "kalar")
    assert {"".join(r) for r in word.readings()} == {"kolar", "kalar"}


def test_alternatives_that_cut_into_other_units_keep_both_cuts():
    word = word_at("f66r.67", "dair")
    assert word.variants == ("dair", "dais")
    assert ("d", "air") in word.readings() and ("d", "a", "i", "s") in word.readings()
    assert [len(units) for units in word.alternatives] == [2, 4]


def test_the_canonical_reading_comes_first():
    word = word_at("f66r.53", "kolar")
    assert word.readings()[0] == ("k", "o", "l", "ar") and word.canonical() == "kolar"


def test_a_word_with_two_benches_has_their_product_cut_as_fingerprints_cuts_it():
    word = next(w for w in sources.pages("zl", hands="1", alphabet=sources.BENCH_BEFORE_7NOV).words() if w.written.count("sh") == 2)
    assert len(word.readings()) == 144 == sources.BENCH_BEFORE_7NOV.most_readings
    assert len(word.readings(limit=5)) == 5
