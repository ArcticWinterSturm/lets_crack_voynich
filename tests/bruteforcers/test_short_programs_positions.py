import random

import pytest
import numpy as np

from vm2 import core
from box.wheel import angle_rings
from bruteforcers.short_programs import spans as sp
from bruteforcers.short_programs import steps as st
from bruteforcers.short_programs import sieves as sv
from bruteforcers.short_programs import reading as rd
from bruteforcers.short_programs import positions as ps


@pytest.fixture(scope="module")
def lab():
    return ps.Lab()


@pytest.fixture(scope="module")
def line():
    """The first paragraph of f66r as a text of one section."""
    text = ps.manuscript_text("f66r:paragraph")
    return ps.Text("test", text.sections[:1], text.lines[:1], text.written[:1])


def test_the_centre_is_two_rings_of_its_inscriptions():
    centre = angle_rings.centre()
    arcs, rays = centre[angle_rings.CENTRE_ARCS], centre[angle_rings.CENTRE_RAYS]
    assert arcs.texts == ("otodaram", "oparairdly", "olkeedal", "otardaly")
    assert rays.texts == ("aralarar", "okeely", "ocfhor", "okear", "arkaldy")
    assert arcs.item[angle_rings.to_cell(57.0)] == 0
    assert arcs.item[angle_rings.to_cell(90.0)] == -1
    assert (rays.sign == -1).all()
    assert rays.item[angle_rings.to_cell(225.0)] == 3
    assert rays.item[angle_rings.to_cell(200.0)] == 2


def test_a_wheel_with_the_centre_writes_the_old_books_and_the_centre_turns_with_ring_4():
    plain, centre = st.Wheel(fixed_cuts=True), st.Wheel(fixed_cuts=True, centre=True)
    for program in (
        st.Program("q1", ("thread3",), "after"),
        st.Program("any", ("thread1",), "item"),
    ):
        old = st.Composer(plain).codebook(program, "none")
        new = st.Composer(centre).codebook(program, "none")
        name_old = {v: k for k, v in plain.universe.items()}
        name_new = {v: k for k, v in centre.universe.items()}
        assert [name_old.get(x) for x in old.reshape(-1)] == [
            name_new.get(x) for x in new.reshape(-1)
        ]
    assert np.array_equal(centre.shift[:, 0], centre.shift[:, 4])
    assert np.array_equal(centre.shift[:, 6], centre.shift[:, 4])
    with pytest.raises(ValueError):
        st.Composer(plain).codebook(st.Program("any", ("thread0",), "item"), "none")


def test_the_blocks_reader_of_one_block_is_the_old_reader(lab, line):
    book = lab.book(
        ps.Config("R1", (("thread3", "after"),), "one", "letter", "letter")
    )[[5, 40, 100]]
    page = lab.page(line, 0)
    old = core.sections(
        core.Machine(rd.compiled(3, 12), lab.universe.world(book)),
        page.built.lattice,
        page.text,
    )
    new = core.sections(
        core.Machine(
            rd.blocks_reader(3, 1, 4, 3, "one", "letter", "letter"),
            lab.universe.world(book),
        ),
        page.built.lattice,
        page.text,
    )
    assert np.allclose(old.section_value, new.section_value)
    assert old.letters == new.letters


def test_the_ring_reader_of_one_ring_is_the_copies_reader():
    wheel = st.Wheel()
    wheel.add_spans()
    universe = rd.Universe.of(wheel)
    book = st.Composer(wheel).span_book(
        st.Program("any", ("thread4",), "arc_item"), "none"
    )[[5, 40, 100]]
    sections = rd.manuscript_sections("f66r")[:1]
    page = rd.page_of(universe, [sections[0][:12]])
    old = core.sections(
        core.Machine(sp.copies_reader(3, False, 4), universe.world(book)),
        page.built.lattice,
        page.text,
    )
    new = core.sections(
        core.Machine(
            sp.ring_copies_reader(3, 4, 1, 1, "one", "letter", "letter"),
            universe.world(book),
        ),
        page.built.lattice,
        page.text,
    )
    assert np.allclose(old.section_value, new.section_value)


@pytest.mark.parametrize(
    "config",
    [
        ps.Config("R1", (("thread3", "after"),), "one", "word", "letter"),
        ps.Config("R2", ps.BOOK_BLOCKS, "first_rest", "letter", "letter"),
        ps.Config("R2", ps.BOOK_BLOCKS, "word", "letter", "word"),
        ps.Config("R3", ps.SPAN_BLOCKS, "free", "letter", "word"),
    ],
)
def test_the_lottery_keeps_the_letters_and_the_pieces_and_obeys_the_scopes(
    lab, line, config
):
    got = ps.read_text(lab, config, line, readings=False)
    book = lab.book(config)
    width = book.shape[1] + 1
    copies = ps.QUARTERS * len(ps.POINTS)
    words = [w for w in got.words[0] if w is not None]
    assert words
    for word in words:
        for i, x in enumerate(word):
            if config.kind == "book":
                column = (x.block * ps.QUARTERS + x.quarter) * len(ps.POINTS) + x.point
                assert book[got.settings[0], x.letter, column] == x.piece
            else:
                row = x.letter * copies + x.quarter * len(ps.POINTS) + x.point
                target = (
                    width - 1
                    if i == len(word) - 1
                    else word[i + 1].letter * copies
                    + word[i + 1].quarter * len(ps.POINTS)
                    + word[i + 1].point
                )
                assert book[got.settings[0], row, x.block * width + target] == x.piece
        if config.quarter == "word":
            assert len({x.quarter for x in word}) == 1
        if config.point == "word":
            assert len({x.point for x in word}) == 1
        if config.rule == "word":
            assert len({x.block for x in word}) == 1


def test_a_plant_is_written_without_filler_and_read_back(lab):
    config = ps.Config("R1", (("thread4", "item"),), "one", "letter", "letter")
    lengths = [sv.page_lengths("f58r")[0][:30]]
    plant = ps.write_plant(lab, config, lengths, sv.latin(2000), "held", 1)
    for word, letters in zip(plant.text.written[0], plant.truth.words[0]):
        assert letters and word
    got = ps.read_text(lab, config, plant.text, readings=False)
    assert ps.statistics(got, lab.wheel)["d_coverage"] > 0.85


def test_shared_position_and_steps_on_a_small_reading():
    a = [ps.Letter(0, 0, 1, 0, 0, False), ps.Letter(3, 0, 1, 0, 0, False)]
    b = [ps.Letter(3, 0, 1, 0, 0, False)]
    c = [ps.Letter(3, 1, 1, 0, 0, False)]
    read = ps.Read(None, None, [0], [[a, b, c, None, a]])
    stats = ps.statistics(read, st.Wheel(points=st.POINTS), random.Random(0))
    assert stats["a_pairs"] == 2
    assert stats["a_shared"] == 0.5
    assert stats["b_letter_entropy"] == 0.0
    assert stats["b_word_mode"] == 0.333
    assert stats["d_coverage"] == 0.8


def test_a_rule_moves_the_offset_every_k_words_or_line():
    rule = ps.Rule(3, 17)
    assert rule.blocks([0] * 7).tolist() == [0, 0, 0, 1, 1, 1, 2]
    assert rule.go([0] * 7).tolist() == [0, 0, 0, 1, 0, 0, 1]
    assert ps.Rule("line", 1).go([0, 0, 1, 1, 2]).tolist() == [0, 0, 1, 0, 1]
    assert ps.Rule(None, 0).go([0, 1, 2]).tolist() == [0, 0, 0]
    assert ps.rule_named("4,-17") == ps.Rule(4, -17)
    assert len(ps.all_rules()) == 46


@pytest.mark.parametrize(
    "config",
    [
        ps.Config("R1", (ps.I290_BLOCK,), "one", "rule", "rule"),
        ps.Config("R2", ps.I290_PAIR, "first_rest", "rule", "rule"),
        ps.Config("R2", ps.BOOK_BLOCKS[:4], "word", "rule", "rule"),
        ps.Config("R3", ps.SPAN_BLOCKS, "word", "rule", "rule"),
    ],
)
def test_the_vm_reads_under_a_rule_as_many_words_as_the_scan_counts(lab, config):
    free = ps.Config(config.family, config.blocks, config.rule, "letter", "letter")
    lengths = [sv.page_lengths("f58r")[0][:14]]
    plant = ps.write_plant(lab, free, lengths, sv.latin(3000), "held", 3)
    sections = ps.rule_sections(lab, config, plant.text)
    for rule in (ps.Rule(None, 0), ps.Rule(4, 17), ps.Rule(2, -1)):
        scan = ps.scan_rules(config, sections, [rule])
        got = ps.read_rule(lab, config, rule, plant.text)
        read = sum(w is not None for w in got.words[0])
        assert read == round(scan.coverage[rule] * 14)
        for word in got.words[0]:
            for x in word or []:
                assert x.offset % st.PLACES == x.offset
