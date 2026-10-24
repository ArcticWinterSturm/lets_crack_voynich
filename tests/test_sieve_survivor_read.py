import sieve_survivor_read as ssr


def test_scribe_code_round_trip():
    text = "group null seamword state skip q prefix_o_seam marker none state"
    assert ssr.scribe_text(ssr.scribe_code(text)) == text


def test_parse_groups():
    spec = "2116143/group.seamword.skip.prefix_o_seam.none.state/italianmed/0.14,7/letter.word.update.none.line_first.pseudorandom/latin/0.5"
    groups = ssr.parse_groups(spec)
    assert [g["i"] for g in groups] == [2116143, 7]
    assert groups[0]["f"] == 0.14 and groups[1]["lang"] == "latin"
    assert groups[1]["scribe"] == "letter null word state update q none marker line_first pseudorandom"


def test_plant_reads_needs_rank_one_among_far_and_the_key():
    p = {"gain": 0.5, "nulls": [0.1, 0.2, 0.1, 0.1, 0.1, 0.2, 0.1, 0.1], "key": 0.9, "ceiling": 1.0}
    assert ssr.plant_reads(p)[0]
    assert ssr.plant_reads({**p, "nulls": [0.6] + p["nulls"][1:]})[0]
    assert not ssr.plant_reads({**p, "nulls": p["nulls"][:4] + [0.6, 0.1, 0.1, 0.1]})[0]
    assert not ssr.plant_reads({**p, "key": 0.3})[0]
