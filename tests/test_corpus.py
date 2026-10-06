import os
import pytest
import corpus
from lines import voynich_paragraphs


@pytest.mark.parametrize("language", ["A", "B"])
def test_corpus_as_written_is_the_text_the_old_reader_gives(language):
    assert corpus.paragraphs(("unreadable", "merged"), language=language) == voynich_paragraphs(language)


def test_layers_only_take_words_away_or_cut_them():
    for token in corpus.tokens():
        assert "".join(token.careful.split()) == token.written
        assert "".join(token.loose.split()) == token.written
        assert token.written.endswith(token.stem)


def test_the_ends_layer_replaces_only_the_final_m_of_the_last_word_of_a_line():
    marked = [token for token in corpus.tokens() if token.end != "-"]
    assert marked
    for token in corpus.tokens():
        assert "".join(token.careful_restored.split()) == token.restored
        assert "".join(token.loose_restored.split()) == token.restored
        if token.end == "-":
            assert token.restored == token.written

    for token in marked:
        mark, glyphs = token.end.split(">")
        assert mark == corpus.END and token.written.endswith(mark)
        assert token.kind == "P" and token.place == token.length and token.noise == "-" and token.letter == "-"
        assert sorted(glyphs) in (sorted(corpus.STANDS_FOR), ["l"], ["r"])
        assert token.restored == token.written[: -len(mark)] + (glyphs if len(glyphs) == 1 else mark)


def test_the_ends_layer_keeps_every_other_word_and_the_other_layers_do_not_see_it():
    for layers in ((), ("noise", "letters"), ("noise", "letters", "careful"), ("noise", "letters", "loose")):
        changed = 0
        for token in corpus.tokens():
            plain, restored = corpus.words_of(token, layers), corpus.words_of(token, layers + ("ends",))
            if plain == restored:
                continue

            changed += 1
            assert corpus.decided(token)
            assert "".join("".join(word) for word in plain)[:-1] == "".join("".join(word) for word in restored)[:-1]
        assert changed == sum(corpus.decided(token) for token in corpus.tokens())


def test_the_end_is_decided_only_by_a_one_sided_family():
    inside = corpus.Counter({"okar": 60, "okal": 3, "dar": 40, "dal": 30, "otam": 9, "otar": 50, "sor": 2, "sol": 2})
    assert corpus.end_of("okam", inside) == "r"
    assert corpus.end_of("dam", inside) == "rl"
    assert corpus.end_of("otam", inside) is None
    assert corpus.end_of("som", inside) is None
    assert corpus.end_of("okar", inside) is None


def test_the_cuts_to_the_end_only_cut_and_the_written_word_reads_back():
    for token in corpus.tokens():
        for column in ("pieces", "standing"):
            assert "".join(getattr(token, column).split()) == token.written
            assert "".join(getattr(token, f"{column}_stem").split()) == token.stem


def test_a_word_of_the_pattern_is_never_cut_and_the_cut_to_the_end_leaves_words_of_the_pattern():
    cut = 0
    for token in corpus.tokens():
        if token.noise != "-":
            continue

        whole = corpus.glyphs_of(token.stem, True)
        parts = corpus.words_of(token, ("noise", "letters", "pieces", "merged"))
        if corpus.fits(whole):
            assert parts == [whole]
            assert corpus.words_of(token, ("noise", "letters", "standing", "merged")) == [whole]
        else:
            cut += len(parts) > 1
            assert len(parts) > 1 or len(whole) == 1
            assert all(corpus.fits(part) or len(part) == 1 for part in parts)
    assert cut > 8000


def test_the_cautious_cut_cuts_only_into_words_standing_alone_and_no_more_than_the_cut_to_the_end():
    text = [token for token in corpus.tokens() if token.kind == "P" and token.noise == "-"]
    alone = corpus.standing_alone([corpus.glyphs_of(token.stem, True) for token in text])
    cut = 0
    for token in corpus.tokens():
        if token.noise != "-":
            continue

        parts = corpus.words_of(token, ("noise", "letters", "standing", "merged"))
        if len(parts) > 1:
            cut += 1
            assert all(part in alone for part in parts)
            assert len(corpus.words_of(token, ("noise", "letters", "pieces", "merged"))) > 1
    assert 3000 < cut < sum(" " in token.pieces_stem for token in corpus.tokens())


def test_the_cut_to_the_end_is_the_cut_of_the_study_of_words_written_once():
    import words_once

    book = words_once.Manuscript()
    alone = {word for word, n in book.clean.items() if n >= words_once.COMMON}
    for row in book.text_rows:
        assert tuple(corpus.words_of(row.token, ("noise", "letters", "pieces", "merged"))) == book.cutter.to_the_end(row.whole)
        assert tuple(corpus.words_of(row.token, ("noise", "letters", "standing", "merged"))) == book.cutter.into_words(row.whole, alone)


def test_layers_that_cut_do_not_go_together():
    token = corpus.tokens()[0]
    with pytest.raises(ValueError):
        corpus.words_of(token, ("careful", "pieces"))
    with pytest.raises(ValueError):
        corpus.words_of(token, ("pieces", "ends"))
    with pytest.raises(ValueError):
        corpus.words_of(token, ("noise", "standing", "bucket"))
    with pytest.raises(ValueError):
        corpus.words_of(token, ("noise", "bucket", "ends"))


def test_the_bucket_layer_needs_the_noise_layer():
    token = corpus.tokens()[0]
    with pytest.raises(ValueError):
        corpus.words_of(token, ("letters", "bucket"))


def test_the_bucket_layer_only_moves_spaces_inside_a_piece_of_writing():
    kept = [token for token in corpus.tokens() if token.noise == "-"]
    emptied = 0
    for part in corpus.writing(kept):
        assert "".join("".join(token.bucket_stem.split()) for token in part) == "".join(token.stem for token in part)
        assert "".join("".join(token.bucket.split()) for token in part) == "".join(token.written for token in part)
        emptied += sum(not token.bucket_stem for token in part)
    assert emptied > 1500
    for token in corpus.tokens():
        if token.noise != "-":
            assert (token.bucket, token.bucket_stem) == (token.standing, token.standing_stem)


def test_the_bucket_layer_glues_every_piece_of_the_cut_into_standing_words_to_a_neighbour():
    kept = [token for token in corpus.tokens() if token.noise == "-"]
    pieces = corpus.pieces_of(corpus.glued_ahead(corpus.stems_of(corpus.writing([token for token in kept if token.kind == "P"]))))
    names = {"".join(piece) for piece in pieces}
    assert names >= {"l", "r", "ol", "al"}
    assert not names & {"or", "ar", "dy", "dain", "che", "cho"}
    assert all(corpus.without_core(piece) for piece in pieces)

    layers = ("noise", "letters", "bucket", "merged")
    for part in corpus.writing(kept):
        units = [corpus.glyphs_of(unit, True) for token in part for unit in token.standing_stem.split()]
        hosts = ["".join(unit) for unit in units if unit not in pieces]
        buckets = ["".join(word) for token in part for word in corpus.words_of(token, layers)]
        assert len(buckets) == max(len(hosts), 1)
        assert all(bucket.endswith(host) for bucket, host in zip(buckets[:-1], hosts[:-1]))
        assert not hosts or hosts[-1] in buckets[-1]


def test_pieces_go_ahead_and_at_the_end_of_a_piece_of_writing_back():
    pieces = frozenset({("l",), ("o", "l")})
    assert corpus.into_buckets([["chedy"], ["l"], ["ol"], ["qokal"], ["or"]], pieces) == [["chedy"], [], [], ["lolqokal"], ["or"]]
    assert corpus.into_buckets([["chedy", "qokal"], ["l"]], pieces) == [["chedy", "qokall"], []]
    assert corpus.into_buckets([["ol", "chedy"], ["dar"]], pieces) == [["olchedy"], ["dar"]]
    assert corpus.into_buckets([["l"], ["ol"]], pieces) == [["lol"], []]


def test_the_place_in_the_piece_of_writing_follows_the_breaks_by_a_drawing():
    lines: dict[tuple[str, str], list[corpus.Token]] = {}
    for token in corpus.tokens():
        lines.setdefault((token.page, token.locus), []).append(token)

    broken = 0
    for line in lines.values():
        breaks = sum(token.after == corpus.BREAK for token in line[:-1])
        broken += bool(breaks)
        assert {token.broken for token in line} == {int(bool(breaks))}
        assert line[-1].part == breaks + 1
        assert sum(token.part_place == 1 for token in line) == breaks + 1
        assert sum(token.part_place == token.part_length for token in line) == breaks + 1
        for before, token in zip([None, *line], line):
            starts = before is None or before.after == corpus.BREAK
            assert (token.part_place == 1) == starts
            if not starts:
                assert (token.part, token.part_place, token.part_length) == (before.part, before.part_place + 1, before.part_length)
    assert broken > 500


def test_the_lines_with_and_without_a_drawing_are_all_the_lines():
    for language in "AB":
        whole = [line for paragraph in corpus.paragraphs(("noise",), language=language) for line in paragraph]
        apart = [line for flag in (True, False) for paragraph in corpus.paragraphs(("noise",), language=language, broken=flag) for line in paragraph]
        assert sorted(whole) == sorted(apart)
        assert corpus.paragraphs(("noise",), language=language, broken=True)
