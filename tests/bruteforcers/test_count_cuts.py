import pytest

from box.wheel import dialing
from bruteforcers.short_programs import count_cuts as cc

CONSTANT = "r3.18|r4.14|Pr3.18.first3.1|Mr3.18.last4.4|Zr3.18.last4.4|q1234"
ON_THE_ROW = "r3.18|r4.14|Pr3.18.firstrow.1|Mr3.18.lastrow.4|Zr3.18.lastrow.4|q1234"


def test_a_member_name_reads_back_and_a_wrong_one_does_not():
    member = cc.Member.named(CONSTANT)

    assert member.name == CONSTANT and member.quarters == (1, 2, 3, 4)
    assert member.counting() == "count/count/count" and cc.Member.named(ON_THE_ROW).counting() == "row/row/row"
    with pytest.raises(ValueError):
        cc.Member.named("r3.18|r4.14|Pr3.18.first3.1|Zr3.18.last4.4|q4")
    with pytest.raises(ValueError):
        cc.Member.named("r3.18|r4.14|Pr3.18.middle.1|Mr3.18.last4.4|Zr3.18.last4.4|q4")


def test_the_thread_counterpart_cuts_head_first_tail_last_and_keeps_the_knives():
    thread = cc.Member.named("r3.18|r4.14|Pr3.18.droplast2.1|Mr3.18.first2.4|Zr3.18.lastrow.4|q4").threaded()

    assert (thread.first, thread.middle, thread.last) == (f"r3.18.{dialing.HEAD}.1", f"r3.18.{dialing.HEAD}.4", f"r3.18.{dialing.TAIL}.4")
    assert cc.Member.named(CONSTANT.replace("last4.4|Z", "whole.4|Z")).threaded().middle == "r3.18.whole.4"


@pytest.mark.parametrize("name", [CONSTANT, ON_THE_ROW])
def test_the_members_write_both_words_of_the_anchor_at_one_turn(name):
    member = cc.Member.named(name)
    turns = cc.anchor_turns(member)

    assert turns
    turn = (turns & -turns).bit_length() - 1
    for word in cc.ANCHOR:
        ways = member.ways(word, turn)
        assert ways and all("".join(piece for _, piece, _ in way) == word for way in ways)
        assert all(way[0][0] == "P" and way[-1][0] == "Z" for way in ways)


def test_the_anchored_members_of_a_dial_all_write_the_anchor():
    members = cc.anchored_members("r3.18", "r4.14", (1, 2, 3, 4))

    assert cc.Member.named(CONSTANT) in members and cc.Member.named(ON_THE_ROW) in members
    assert all(cc.anchor_turns(member) for member in members[:: max(1, len(members) // 40)])


def test_a_word_split_has_two_to_four_pieces():
    found = cc.splits("abcd")

    assert ("a", "bcd") in found and ("a", "b", "c", "d") in found and ("abcd",) not in found
    assert cc.ending_of("qokeeody") == "eody" and cc.ending_of("qokeedy") == "edy" and cc.ending_of("qokar") is None


def test_a_letter_is_told_with_its_place_its_item_and_what_the_thread_cuts():
    member = cc.Member.named(ON_THE_ROW)
    turns = cc.anchor_turns(member)
    turn = (turns & -turns).bit_length() - 1
    way = member.ways("qokeody", turn)[0]
    told = [member.tell(role, piece, place, turn) for role, piece, place in way]

    assert "qokar r1:39" in told[0] and "of quarter 4" in told[0]
    assert "oteeody r4:32" in told[-1]
    assert all("thread" in one for one in told)
