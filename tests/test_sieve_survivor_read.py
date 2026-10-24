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


def plant2(**kw):
    p = {"gain": 0.3, "key": 0.9, "ceiling": 1.0, "dl": 1.8, "surface": 2.5, "held": 4.6, "clean": 3.9, "null_dl": [3.8, 3.9, 4.0], "nulls": [0.4, 0.1, 0.1, 0.1, 0.2]}
    return {**p, **kw}


def test_parse_hand_groups_keeps_the_hand_of_every_group():
    groups = ssr.parse_hand_groups("1:144/letter.inside.update.prefix_o_next.line_first.state/castilian/0.32,2:6480/group.seamword.update.prefix_o_next.word_first.state/castilian/0.41")
    assert [(g["hand"], g["i"], g["f"]) for g in groups] == [("1", 144, 0.32), ("2", 6480, 0.41)]


def test_plant_reads2_needs_dl_below_every_far_machine_and_the_surface():
    assert ssr.plant_reads2(plant2())[0]
    assert not ssr.plant_reads2(plant2(null_dl=[1.7, 3.9]))[0]
    assert not ssr.plant_reads2(plant2(surface=1.7))[0]
    assert not ssr.plant_reads2(plant2(key=0.3))[0]
    assert not ssr.plant_reads2(plant2(gain=-0.01))[0]


def test_hand_verdict2_compares_the_gain_with_the_machines_own_plants():
    plants = {"latin": plant2(gain=0.3), "oldczech": plant2(gain=0.4)}
    pool = [3.0, 3.1, 3.2, 3.05, 3.15]
    hand = {"dl": 2.0, "surface": 2.6, "gain": 0.2}
    assert ssr.hand_verdict2(hand, plants, pool)[0] == "reads"
    assert ssr.hand_verdict2({**hand, "gain": 0.1}, plants, pool)[0] == "does not read"
    assert ssr.hand_verdict2({**hand, "dl": 2.7}, plants, pool)[0] == "does not read"
    assert ssr.hand_verdict2(hand, {**plants, "latin": plant2(key=0.1)}, pool)[0] == "undecidable"


def test_old_verdict_takes_the_first_four_far_gains_of_a_version_2_plant():
    plants = {"latin": plant2(gain=0.3, nulls=[0.1, 0.1, 0.1, 0.1, 0.9])}
    assert ssr.old_verdict({"gain": 0.5}, plants, [0.1, 0.2, 0.1, 0.15]) == "reads"
    plants = {"latin": plant2(gain=0.3, nulls=[0.9, 0.1, 0.1, 0.1])}
    assert ssr.old_verdict({"gain": 0.5}, plants, [0.1, 0.2, 0.1]) == "undecidable"


def test_text_stats_surface_is_low_on_a_repeating_text():
    line = [("o", "k"), ("e", "e", "y")] * 5
    stats = ssr.text_stats([[line, line], [line, line]])
    assert stats["units_odd"] == 50
    assert stats["surface"] < stats["h_unit"]


def test_null_target_without_nulls_is_the_version_1_trigram():
    import numpy as np
    import hand2_survivor_read as hr

    model = hr.Trigram(["abcab", "bcaab", "cab"])
    m = np.array([model.index[c] for c in "abc"] + [model.boundary])
    streams = [[0, 1, 2, 0, 1], [1, 2, 0]]
    tri = hr.triples(streams, 3)
    u = np.array([3.0, 3.0, 2.0])
    events = sum(map(len, streams)) + len(streams)
    v1 = hr.code_bits(model, m, tri, u, 3) * events
    zero = np.zeros(3)
    labels, viterbi = ssr.nt_viterbi(model, m, streams, 1e-9, zero, zero)
    assert all(all(x) for x in labels)
    assert abs(viterbi - v1) < 1e-6
    assert abs(ssr.nt_forward(model, m, streams, 1e-9, zero, zero) - v1) < 1e-6
