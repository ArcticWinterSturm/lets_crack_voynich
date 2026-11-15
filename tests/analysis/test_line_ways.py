"""
analysis.kolo.line_ways: a line of f66r as a row of ways. A bench with a gallows is an order, not a piece: the word is
its stretches in front of the bench and behind it, and the wheel is set anew at the bench.
"""

import sys
import random
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

from box.wheel import cut
from box.wheel import ways
from analysis.kolo import line_ways
from analysis.kolo.knife_sieve import Text

TURNING = (1, 2)


@pytest.fixture(scope="module")
def wired() -> ways.Wired:
    return ways.Wired(line_ways.LAYOUT, (1, 2, 2, 0), cut.Rule(cut.SIGN, cut.SKIP))


def test_a_word_with_a_bench_is_its_stretches_and_the_wheel_is_set_anew_there(wired):
    line = line_ways.read(wired, Text.of(["f66r"], benches=True), "f66r.52", 3, TURNING)

    assert line.words[-2:] == ["chckhy:ch", "chckhy:y"] and line.benches[-2:] == ["", "ckh"]
    assert "cthdy:dy" in line.words and line.benches[line.words.index("cthdy:dy")] == "cth", "a bench at the start of a word: nothing in front of it"
    assert line.breaks[-1] and all(line.rows[index] for index in (-2, -1))
    shown = line_ways.describe_line(wired, line, 3)
    assert "[ckh] chckhy:y" in shown and "chckhy:ch  ch = before r3 chety[e]" in shown
    assert "f66r.52  [ckh]  chckhy:ch 1>1   |   chckhy:y" in line_ways.describe_benches(wired, line, 3)


def test_without_benches_a_word_with_one_has_no_way(wired):
    line = line_ways.read(wired, Text.of(["f66r"]), "f66r.52", 3, TURNING)

    assert "chckhy" in line.words and line.rows[line.words.index("chckhy")] == [] and not any(line.benches)


def test_line_5_reads_the_same_with_benches_as_orders(wired):
    line = line_ways.read(wired, Text.of(["f66r"], benches=True), "f66r.54", 3, TURNING)

    assert [sum(stand is not None for stand in kept) for kept in line.kept[:6]] == [1, 1, 1, 7, 1, 1]
    assert line_ways.stretched(("ch", "ckh", "y")) == [("ch",), ("y",)] and line_ways.stretched(("cth", "d", "y")) == [(), ("d", "y")]
    with pytest.raises(ValueError, match="no line"):
        line_ways.read(wired, Text.of(["f66r"]), "f66r.999", 3, TURNING)


def test_set_anew_breaks_the_row_and_unbinds_the_neighbours(wired):
    rows = [wired.ways(tuple(word)) for word in ("qokeody", "qokar", "qokeeody")]
    bound, breaks = ways.left(rows)
    free, broken = ways.left(rows, anew=frozenset({1}))

    assert breaks == [True, False, False] and broken == [True, True, False]
    assert sum(stand is not None for stand in bound[1]) < sum(stand is not None for stand in free[1]) + 1
    assert all(stand is not None for stand in free[0])


def test_misses_say_what_would_write_a_word_no_way_writes(wired):
    line = line_ways.read(wired, Text.of(["f66r"], benches=True), "f66r.50", 3, TURNING)
    shown = line_ways.describe_misses(wired, [line], 3)

    assert shown.startswith("4 members no way of at most 3 pieces writes")
    assert "chefchy          without an inner f; without an inner ch" in shown
    assert "cholpchd         nothing of these" in shown
    assert "pdaiin" not in shown, "a word a way writes is no miss"


def test_a_head_stands_at_its_own_standing_and_is_bound_to_the_rest_like_a_word(wired):
    text = Text.of(["f85r1"], benches=True)
    plain = line_ways.read(wired, text, "f85r1.8", 3, TURNING)
    headed = line_ways.read(wired, text, "f85r1.8", 3, TURNING, frozenset({"q", "ch"}))
    rest = headed.words.index("qotchdy:otchdy")

    assert plain.rows[plain.words.index("qotchdy")] == [] and not any(plain.parted)
    assert headed.words[rest - 1] == "qotchdy:q" and headed.parted[rest] and not headed.parted[rest - 1]
    assert len(headed.rows[rest - 1]) == 1 and headed.rows[rest] and not headed.breaks[rest]
    assert "qotchdy:q 1>1   |   qotchdy:otchdy 1>1   disc that turned: 1" in line_ways.describe_heads(wired, headed, 3)
    assert line_ways.headed((("q", "o"), ("q", "a")), frozenset({"q"})) == "q" and line_ways.headed((("q",),), frozenset({"q"})) == ""
    assert len(headed.words) - len(plain.words) == sum(headed.parted), "a word a way writes is not parted"


def test_dealt_keeps_the_words_of_a_page_and_the_lengths_of_its_lines():
    text = Text.of(["f66r", "f58r"], benches=True)
    mixed = line_ways.dealt(text, random.Random(7))

    assert [len(line) for line in mixed.lines] == [len(line) for line in text.lines] and mixed.lines != text.lines
    for page in ("f66r", "f58r"):
        there = [index for index, name in enumerate(text.names) if name.startswith(page + ".")]
        assert sorted(token for index in there for token in mixed.lines[index]) == sorted(token for index in there for token in text.lines[index])
    assert text.lines == Text.of(["f66r", "f58r"], benches=True).lines, "the text itself is not touched"


def test_moved_names_the_ring_of_the_one_piece_two_neighbours_differ_in(wired):
    def spelled(word: str) -> tuple[tuple[str, ...], ...]:
        return (tuple(word),)

    assert line_ways.moved(wired, spelled("qokeeody"), spelled("qokeody"), 3, TURNING) == {(4, True)}, "line 5 of f66r: the mark one sign on along oteeody of ring 4"
    assert line_ways.moved(wired, spelled("qokeody"), spelled("qokeody"), 3, TURNING) == set(), "the same word differs in no piece"
    assert line_ways.pairs_of(["# source", "first\tsecond", "dal\tdol"]) == [{"first": "dal", "second": "dol"}]


def test_an_order_sign_leaves_the_rest_of_its_word_up_to_the_first_bench(wired):
    spelled = [("q", "o", "k", "a", "l"), ("o", "k", "a", "r"), ("q",), ("q", "o", "ckh", "y"), ("d", "a", "l")]
    text = Text(["qokal", "okar", "q", "qockhy", "dal"], ["x.1"], [[0, 1, 2, 3, 4]], [(one,) for one in spelled], [0, 1, 2, 3, 4])
    rests, others = line_ways.behind(text, "q")
    shown = line_ways.describe_orders(wired, text, "q", 3, [random.Random(1), random.Random(2)], 3)

    assert rests == [(0, (("o", "k", "a", "l"),)), (3, (("o",),))], "a bare q has no rest; behind a bench the wheel is set anew"
    assert others == [(("o", "k", "a", "r"),), (("d", "a", "l"),)]
    assert shown.startswith("order q: 2 words begin with it and go on; the rest is written at some standing 2; 386 dials")
    assert "the dials on the items that have q:" in shown and "qokar[0]=q" in shown
    assert shown == line_ways.describe_orders(wired, text, "q", 3, [random.Random(1), random.Random(2)], 3)


def test_the_key_of_a_word_is_a_sign_of_the_word_before_it_in_the_line(wired):
    spelled = [("d", "a", "l"), ("q", "o", "k", "a", "l"), ("o", "k", "a", "r"), ("q", "o", "ckh", "y"), ("q", "o", "l")]
    text = Text(["dal", "qokal", "okar", "qockhy", "qol"], ["x.1", "x.2"], [[0, 1, 2, 3], [4]], [(one,) for one in spelled], [0, 1, 2, 3, 4])
    rngs = lambda: [random.Random(1), random.Random(2)]
    shown = line_ways.describe_autokey(wired, text, "q", "last", 3, rngs())

    assert line_ways.keyed(text, "q", "last") == [
        line_ways.Keyed("x.1", "dal", "qokal", frozenset({"l"}), (("o", "k", "a", "l"),)),
        line_ways.Keyed("x.1", "okar", "qockhy", frozenset({"r"}), (("o",),)),
    ], "the first word of a line has no key; behind a bench the wheel is set anew"
    assert [pair.keys for pair in line_ways.keyed(text, "q", "first")] == [frozenset({"d"}), frozenset({"o"})]
    assert [pair.word for pair in line_ways.keyed(text, "", "last")] == ["qokal", "okar", "qockhy"] and line_ways.keyed(text, "", "last")[0].rest == (("q", "o", "k", "a", "l"),)
    assert shown.startswith("autokey: order q, key the last sign of the word before: 2 words with a word before them in the line; written at some standing 2")
    assert shown.count("the mark of disc") == 4 and shown == line_ways.describe_autokey(wired, text, "q", "last", 3, rngs())


def test_layouts_reads_the_lines_under_every_wiring_of_every_layout_and_rule(wired):
    text = Text.of(["f66r"], benches=True)
    shown = list(line_ways.layouts_of(text, ["f66r.54"], ["12|3|4", "1|23|4"], [cut.SKIP], 3, TURNING, frozenset(), 1))
    line = line_ways.read(wired, text, "f66r.54", 3, TURNING)

    assert len(shown) == 32
    assert "12|3|4 skip    " + line_ways.describe_wiring((1, 2, 2, 0), [line]) in shown


def test_never_lists_the_members_no_combination_writes_with_what_would_write_them(wired):
    text = Text.of(["f66r"], benches=True)
    shown = line_ways.describe_never(text, ["f66r.54", "f66r.61"], ["12|3|4"], [cut.SKIP, cut.BOTH], 3, 1)
    lines = [line_ways.read(wired, text, name, 3, TURNING) for name in ("f66r.54", "f66r.61")]
    missed = [word for line in lines for word, row, spellings in zip(line.words, line.rows, line.spelled) if spellings and not row]

    assert shown.startswith("32 combinations of layout, rule and wiring; ")
    assert "qokeeody" not in shown.split("the members no combination writes")[1], "line 5 is written"
    listed = [row.split()[0] for row in shown.split("the members no combination writes")[1].splitlines()[1:]]
    assert set(listed) <= set(missed), "what no combination writes, the one wiring of the fixture does not write either"
    assert line_ways.helps_of((("q", "o"),), lambda letters, pieces: letters == ("o",), 3) == ["without the first q"]


def test_a_word_is_parted_at_the_first_such_sign_behind_its_start(wired):
    spelled = [("o", "k", "ch", "d", "y"), ("ch", "o", "l"), ("ch", "o", "k", "ch", "y"), ("o", "ckh", "ch", "y"), ("o", "l", "sh")]
    text = Text(["okchdy", "chol", "chokchy", "ockhchy", "olsh"], ["x.1"], [[0, 1, 2, 3, 4]], [(one,) for one in spelled], [0, 1, 2, 3, 4])
    rngs = lambda: [random.Random(1), random.Random(2)]
    shown = line_ways.describe_stepped(wired, text, ("ch", "sh"), False, 3, rngs(), 3)

    assert line_ways.parted(text, ("ch", "sh"), False) == [
        line_ways.Parted("x.1", "okchdy", "ch", (("o", "k"),), (("d", "y"),)),
        line_ways.Parted("x.1", "chokchy", "ch", (("ch", "o", "k"),), (("y",),)),
    ], "a sign at the start does not part; a word with a bench or with nothing behind the sign is left out"
    assert [one.back for one in line_ways.parted(text, ("ch", "sh"), True)] == [(("ch", "d", "y"),), (("ch", "y"),), (("sh",),)]
    assert shown.startswith("stepped at ch, sh inside a word (the sign is not written from the wheel): 2 words; both stretches written, each at some standing: 2")
    assert shown.count("disc ") == 3 and shown == line_ways.describe_stepped(wired, text, ("ch", "sh"), False, 3, rngs(), 3)


def test_left_out_counts_the_words_a_way_writes_once_a_sign_inside_is_gone(wired):
    spelled = [("o", "k", "ch", "d", "y"), ("o", "k", "e", "d", "y"), ("ch", "o", "l")]
    text = Text(["okchdy", "okedy", "chol"], ["x.1"], [[0, 1, 2]], [(one,) for one in spelled], [0, 1, 2])
    shown = line_ways.describe_left_out(wired, text, ["ch", "e"], [("e", "e")], 3, 3).splitlines()

    assert shown[0].endswith("| read as e+e")
    assert shown[1].startswith("   ch      1 words:    0 (  0 %) |    1 (100 %)"), "okchdy has no way, okdy has"
    assert shown[2] == "        written only without it: ok[ch]dy"
    assert shown[3].startswith("   e       1 words:    1 (100 %)") and shown[4].endswith(": -")


def test_taken_says_where_the_wheel_turned_in_a_word_and_what_the_sign_is_copied_from(wired):
    spelled = [("o", "k", "ch", "d", "y"), ("o", "k", "e", "d", "y"), ("ch", "o", "l")]
    text = Text(["okchdy", "okedy", "chol"], ["x.1"], [[0, 1, 2]], [(one,) for one in spelled], [0, 1, 2])
    shown = line_ways.describe_taken(wired, text, ["ch", "e"], 3, 3).splitlines()

    assert shown[1].startswith("   ch      1 words:    0 (  0 %) |    0 (  0 %) |    0 (  0 %) |    1 (100 %)"), "okchdy is ok + chdy and okch + dy"
    assert shown[2].endswith(": -") and "in 1 of 1 words the sign comes only by itself" in shown[3] and "ch = before r3 chety 1" in shown[3] and "ch = before r3 chedaiin 1" in shown[3]
    assert shown[5].strip() == "ok|chdy" and shown[8].strip() == "okch|dy"
    assert shown[9].startswith("   e       1 words:    1 (100 %)")


def test_a_chain_is_stretches_each_keyed_by_the_sign_written_before_it(wired):
    spelled = [("o", "k", "ch", "d", "y"), ("o", "k", "e", "d", "y"), ("ch", "o", "l"), ("o", "ckh", "y")]
    text = Text(["okchdy", "okedy", "chol", "ockhy"], ["x.1"], [[0, 1, 2, 3]], [(one,) for one in spelled], [0, 1, 2, 3])
    signs = sorted({sign for letters in spelled[:3] for sign in letters})
    same = {sign: sign for sign in signs}
    rngs = [random.Random(draw) for draw in range(3)]
    shown = line_ways.describe_chain(wired, text, "last", 1, 3, rngs).splitlines()

    assert [word for word, _ in line_ways.unbenched(text)] == ["okchdy", "okedy", "chol"], "a word with a bench is left out"
    assert not line_ways.chained(wired, spelled[1], 2, {sign: "q" for sign in signs}, "last", 1, 3), "the row has no q to set the mark on"
    assert line_ways.chained(wired, spelled[1], 2, same, "last", 1, 3) == any(
        wired.ways(spelled[1][:first], 1)
        and ways.set_at(wired.ways(spelled[1][first:second], 1), wired.dial_of(2, spelled[1][first - 1]))
        and (second == 5 or ways.set_at(wired.ways(spelled[1][second:], 1), wired.dial_of(2, spelled[1][second - 1])))
        for first in range(1, 5)
        for second in range(first + 1, 6)
    )
    assert shown[1] == "3 words without a bench; 1 no way of 3 pieces writes at one standing, 2 some way writes"
    assert len(shown) == 3 + 2 * 4 and shown[3].startswith("   ring 1:") and " of 1 | " in shown[3] and " of 2 | " in shown[3]


def test_turns_count_the_words_two_stretches_write_at_every_turn_of_a_disc(wired):
    spelled = [("o", "k", "ch", "d", "y"), ("o", "k", "e", "d", "y")]
    text = Text(["okchdy", "okedy"], ["x.1"], [[0, 1]], [(one,) for one in spelled], [0, 1])
    shown = line_ways.describe_turns(wired, text, 3, 3, [random.Random(1)]).splitlines()

    assert shown[0].startswith("turns: 1 words no way of 3 pieces writes at one standing")
    assert sum(line.startswith("   disc ") for line in shown) == 3 and sum("signs of the row" in line for line in shown) == 3 * 8
    assert all("the best turn writes 1" in line for line in shown if line.startswith("   disc ")), "okchdy is ok + chdy with any one disc turned"


def test_marks_say_what_every_mark_lies_on_when_the_standings_left_agree(wired):
    text = Text.of(["f66r"])
    lines = [line_ways.read(wired, text, "f66r.54", 3, TURNING)]
    shown = line_ways.describe_marks(wired, lines, 3, []).splitlines()
    (way,) = wired.ways(tuple("qokeeody"))

    assert wired.pointing([way.stand])[(1, 1)] == {"a"} and wired.pointing([way.stand])[(1, 2)] == {"d"} and wired.pointing([way.stand])[(0, 4)] == {"t"}
    assert shown[0].startswith("f66r.54  qokeeody: d0>r3:l d0>r4:t d1>r1:a d1>r2:d d2>r2:t  |  qokeody: d0>r3:l d0>r4:e d1>r1:a d1>r2:d")
    assert "// okedy: ?" in shown[0], "a member with ways left that agree on no sign"
    assert sum(line.startswith("   d") for line in shown) == 8, "three marks, each on the rings of the two other discs"
    assert next(line for line in shown if line.startswith("   d1>r2:")).split("|")[1].strip().startswith("5 of   5")


def test_gain_counts_the_words_a_further_kind_of_piece_writes(wired):
    spelled = [("ch", "o", "t", "ch", "y"), ("o", "k", "e", "d", "y")]
    text = Text(["chotchy", "okedy"], ["x.1"], [[0, 1]], [(one,) for one in spelled], [0, 1])
    on = ways.Wired(line_ways.LAYOUT, (1, 2, 2, 0), cut.Rule(cut.SIGN, cut.SKIP), on=True, on_signs=frozenset({"ch"}))
    shown = line_ways.describe_gain(wired, on, text, ["t", "e"], 3, 3).splitlines()

    assert shown[1].startswith("   t       1 words:    0 (  0 %) |    1 (100 %) | 0 of 1"), "chotchy is written once ch under a mark is a piece; the new piece is not the t"
    assert shown[2].strip().startswith("1x chotchy: ch = on r1 pchchy[ch]")
    assert shown[3].startswith("   e       1 words:    1 (100 %) |    1 (100 %) | 0 of 0")


def test_beaks_count_the_words_all_the_special_signs_of_a_disc_write_as_marks():
    spelled = [("o", "k", "ch", "d", "y"), ("o", "k", "e", "d", "y")]
    text = Text(["okchdy", "okedy", "okedy"], ["x.1"], [[0, 1, 2]], [(one,) for one in spelled], [0, 1, 1])
    shown = line_ways.describe_beaks(line_ways.LAYOUT, (1, 2, 2, 0), cut.Rule(cut.SIGN, cut.SKIP), text, (1, 2), 3, [random.Random(1), random.Random(2)]).splitlines()

    assert shown[0].startswith("beaks: every special sign of discs 1, 2 a mark at once (disc 1: 4, disc 2: 5); 3 words without a bench")
    assert shown[1].startswith("   one mark a disc writes 2; of the 1 it does not write, all the special signs as marks write ") and "| as many marks on other signs of the same discs " in shown[1]


def test_a_bench_read_through_is_one_member_written_whole_from_the_wheel(wired):
    text = Text.of(["f66r"], benches=True)
    plain = line_ways.read_through(text, "bare")
    line = line_ways.read(wired, plain, "f66r.52", 3, TURNING)

    assert line.words[-1] == "chckhy" and not any(line.benches) and line.rows[-1], "no stretches, no wheel set anew, and a way writes it"
    assert ("ch", "e", "k", "y") in {spelling for spellings in line_ways.read_through(text, "e+sign").types for spelling in spellings}
    assert line_ways.kind_of((("ch", "ckh", "y"),)) == line_ways.BENCH
    assert line_ways.kind_of((("o", "k", "a", "l"),)) == line_ways.BARE
    assert line_ways.kind_of((("d", "a", "i", "i", "n"),)) == line_ways.OTHER
    assert line_ways.kind_of(()) == line_ways.OFF

    kinds = [line_ways.kind_of(text.types[index]) for index in text.type_of]
    counted = line_ways.pairs_by_kind(plain, ["f66r.52"], [line], kinds)
    assert counted[(line_ways.BENCH, "words")] == 2 and counted[(line_ways.BENCH, "broken")] <= counted[(line_ways.BENCH, "pairs")]
    given = line_ways.high_sign_from(wired, plain, ["f66r.52"], [line], kinds, line_ways.BENCH)
    assert given["words"] == 2 and abs(sum(given[ring] for ring in (1, 2, 3, 4)) - 2) < 1e-9


def test_the_smallest_turn_between_the_babbling_words_of_line_5_is_under_one_sign(wired):
    first = (("q", "o", "k", "e", "e", "o", "d", "y"),)
    second = (("q", "o", "k", "e", "o", "d", "y"),)

    turn, turner = line_ways.smallest_turn(wired, first, second, 3, TURNING)
    assert abs(turn) < line_ways.ROW_SIGN and turner in TURNING
    assert line_ways.smallest_turn(wired, first, first, 3, TURNING)[0] == 0
    assert line_ways.smallest_turn(wired, first, (("x", "x", "x", "x", "x"),), 3, TURNING) is None, "a word no way writes"


def test_the_setting_read_back_from_a_babbling_word_of_line_5_by_itself(wired):
    found = {one.word: one for one in line_ways.settings_of(wired, line_ways.read_through(Text.of(["f66r"], benches=True), "bare"), ["f66r.54"], 3, 3)}

    assert found["qokeeody"].times == 2 and len(found["qokeeody"].ways) == 1
    assert found["qokeeody"].marks[(1, 1)] == "a" and found["qokeeody"].marks[(1, 2)] == "d", "qok is cut out of qokar, the mark over d of the row"
    assert found["qokeeody"].marks[(0, 4)] == "t" and found["qokeody"].marks[(0, 4)] == "e", "the two differ by one sign of oteeody"
    assert "qokeody" in line_ways.describe_settings(wired, Text.of(["f66r"], benches=True), ["f66r.54"], "bare", 3, 3)
