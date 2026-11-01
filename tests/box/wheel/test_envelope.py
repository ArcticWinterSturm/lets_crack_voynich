import ast
import dataclasses
from pathlib import Path

import pytest
from box import sources
from box.sources import f66r
from box.wheel import envelope

PAGES_IN = {
    "f49v": lambda: sources.page("f49v").words(),
    "f58r": lambda: sources.page("f58r").words(),
    "f85r1": lambda: sources.page("f85r1").words(),
    "f66r": lambda: [word for line in f66r.lines("paper") for word in line],
}


def word_at(page: str, locus: str, written: str) -> envelope.Envelope:
    return next(word for word in envelope.catalog(page).words() if word.locus == locus and word.written == written)


def places(locations) -> set[tuple[int, int]]:
    return {(location.ring, location.place) for location in locations}


def test_ytaipom_takes_yt_from_yty_and_ai_only_as_an_a_family_cut() -> None:
    word = word_at("f58r", "f58r.34", "ytaipom")

    found = word.decompositions()

    with_yt = [decomposition for _, decomposition in found if decomposition.pieces[0].text == "yt"]
    assert with_yt
    yt = with_yt[0].pieces[0].locations
    assert [(location.ring, location.place, location.item, location.whole) for location in yt] == [
        (1, 21, "yty", False)
    ]
    assert 89 <= yt[0].angle_start < yt[0].angle_end <= 95
    for _, decomposition in found:
        for piece in decomposition.pieces:
            if "p" in piece.letters:
                assert places(piece.locations) <= {(2, 42), (2, 59), (1, 29), (1, 32)}
                assert {location.item for location in piece.locations if location.ring == 1} <= {"pchchy", "opaiin"}
            if piece.text == "ai":
                assert all(location.a_cut for location in piece.locations)


def test_daiin_is_a_whole_item_of_ring_3_and_d_plus_aiin() -> None:
    variant = envelope.decompose_spellings(("daiin",))[0]

    found = {decomposition.text: decomposition for decomposition in variant.decompositions()}

    whole = [location for location in found["daiin"].pieces[0].locations if location.whole]
    assert places(whole) == {(3, 0), (3, 26)}
    aiin = found["d+aiin"].pieces[1]
    assert {(3, 27), (4, 5)} <= places(location for location in aiin.locations if location.whole)
    assert found["d+aiin"].a_cuts == 0


def test_ain_is_no_item_and_rain_comes_only_through_a_cut() -> None:
    assert not envelope.index().locations(tuple("ain"))

    found = envelope.decompose_spellings(("rain",))[0].decompositions()

    assert found
    assert all(decomposition.cuts > 0 and decomposition.a_cuts > 0 for decomposition in found)


def test_two_sh_and_dar_are_three_whole_items() -> None:
    word = word_at("f85r1", "f85r1.26", "shshdar")

    whole = [
        decomposition
        for _, decomposition in word.decompositions()
        if decomposition.size == 3 and decomposition.wholes == 3
    ]

    assert any(
        decomposition.pieces[2].text == "dar"
        and (4, 27) in places(location for location in decomposition.pieces[2].locations if location.whole)
        for decomposition in whole
    )
    sh_items = {(1, 17), (3, 22)}
    assert any(
        sh_items <= places(location for location in decomposition.pieces[0].locations if location.whole)
        for decomposition in whole
    )


def test_f_stands_in_quarters_1_and_2_and_p_in_3_and_4_and_never_meet() -> None:
    for piece, found in envelope.index().items():
        if "f" in piece:
            assert {location.quarter for location in found} <= {1, 2}, piece
            assert all("f" in location.item for location in found)
        if "p" in piece:
            assert {location.quarter for location in found} <= {3, 4}, piece
            assert all("p" in location.item for location in found)
    assert len(envelope.index().locations(("f",))) == 9
    assert len(envelope.index().locations(("p",))) == 4


def test_q_stands_once_on_the_wheel_in_qokar() -> None:
    found = envelope.index().locations(("q",))

    assert [(location.ring, location.place, location.item) for location in found] == [(1, 39, "qokar")]


@pytest.mark.parametrize("page", envelope.PAGES)
def test_every_word_of_the_page_is_decomposed_or_listed(page: str) -> None:
    catalog = envelope.catalog(page)

    expected = [(word.locus, word.index, word.written) for word in PAGES_IN[page]()]

    assert [(word.locus, word.index, word.written) for word in catalog.words()] == expected
    for word in catalog.words():
        assert word.decomposable or all(variant.fewest() is None for variant in word.variants)
        assert word.count() == sum(variant.count() for variant in word.variants)


def test_pieces_spell_their_variant_on_a_whole_page() -> None:
    for word in envelope.catalog("f49v").words():
        for variant in word.variants:
            found = variant.decompositions()
            assert len(found) == variant.count()
            for decomposition in found:
                assert tuple(letter for piece in decomposition.pieces for letter in piece.letters) == variant.letters
                assert all(piece.locations for piece in decomposition.pieces)


def test_decompositions_go_cheapest_first() -> None:
    found = envelope.decompose_spellings(("qokeedy",))[0].decompositions()

    costs = [decomposition.cost for decomposition in found]
    assert costs == sorted(costs)


def test_no_grouping_of_rings_into_discs() -> None:
    tree = ast.parse(Path(envelope.__file__).read_text(encoding="utf-8"))
    imported = {node.module for node in ast.walk(tree) if isinstance(node, ast.ImportFrom)} | {
        alias.name for node in ast.walk(tree) if isinstance(node, ast.Import) for alias in node.names
    }

    assert not {name for name in imported if name and (name.startswith("box.wheel.") or name == "box.wheel")}
    assert not [
        field.name for field in dataclasses.fields(envelope.Location) if "disc" in field.name or "turn" in field.name
    ]
