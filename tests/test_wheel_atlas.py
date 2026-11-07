import pytest
from box.wheel.atlas import Word
from box.wheel.atlas import Path_
from box.wheel.atlas import Place
from box.wheel.atlas import RINGS
from box.wheel.atlas import render
from box.wheel.atlas import relation
from box.wheel.atlas import PieceIndex
from box.wheel.atlas import RING_ORDER
from box.wheel.atlas import load_wheel
from analysis.kolo import wheel_atlas as atlas


@pytest.fixture(scope="module")
def wheel():
    return load_wheel()


@pytest.fixture(scope="module")
def index(wheel):
    return PieceIndex(wheel)


def word(eva: str) -> Word:
    return Word(eva, (eva,), eva, "")


def first(eva: str, index, run: str = atlas.FORWARD) -> Path_:
    return atlas.atlas_of(word(eva), index).runs[run].kept[0]


def test_wheel_items_in_remotefox_reading(wheel):
    rings = {ring: [i.text for i in wheel.items if i.ring == ring] for ring in RING_ORDER}
    assert [len(rings[r]) for r in RINGS] == [51, 68, 31, 36]
    assert rings["1"][1] == "saly" and rings["1"][-1] == "saiin" and "dydas" in rings["1"]
    assert rings["2"][15] == "e" and rings["3"][22] == "sh" and "aralarar" in rings["střed"]
    assert {"ocfhor", "okear"} <= set(rings["střed"]) and rings["vně"] == ["dairal"]


def test_daiin_is_a_whole_item(index):
    path = first("daiin", index)
    assert len(path.pieces) == 1 and path.chosen[0].kind == "whole" and path.chosen[0].item.text == "daiin"


def test_qokal_is_q_of_qokar_and_whole_okal(index):
    found = atlas.atlas_of(word("qokal"), index).runs[atlas.FORWARD]
    assert found.best == (0, 2)
    minimal = {tuple((render(p), c.item.text, c.kind) for p, c in zip(path.pieces, path.chosen)) for path in found.kept if len(path.pieces) == 2}
    assert (("q", "qokar", "start"), ("okal", "okal", "whole")) in minimal


def test_chedy_from_the_start_of_chedaiin_and_y(index):
    found = atlas.atlas_of(word("chedy"), index).runs[atlas.FORWARD]
    assert found.best == (0, 2)
    cuts = {tuple(render(p) for p in path.pieces) for path in found.kept if len(path.pieces) == 2}
    assert ("ched", "y") in cuts


def test_backwards_only_in_its_own_run(index):
    forward = atlas.atlas_of(word("aldoto"), index)
    assert forward.runs[atlas.FORWARD].best[1] > 1
    back = forward.runs[atlas.BACKWARD].kept[0]
    assert len(back.pieces) == 1 and back.chosen[0].backward and back.chosen[0].item.text == "otodal"


def test_a_sign_the_wheel_lacks_is_a_gap(index):
    path = first("oni", index)
    assert path.gaps >= 1 and None in path.chosen


def test_sh_is_one_sign_and_reads_as_the_wheel_writes_it(index):
    path = first("shes", index)
    assert len(path.pieces) == 1 and path.chosen[0].item.text == "shes"
    place = path.chosen[0]
    assert not any(note.startswith("sh→") for note in path.reading.notes)
    assert render(path.reading.units) == render(place.item.readings[place.reading][0])
    assert atlas.atlas_of(word("shes"), index).runs[atlas.FORWARD].exact == 1


def test_relation_of_neighbours_and_same_ray(wheel):
    items = {i.id: i for i in wheel.items}
    place = lambda item_id: Place(items[item_id], 0, 0, 1, False)
    neighbours = relation(place("P1#40"), place("P1#41"), wheel)
    assert neighbours["same_ring"] and neighbours["delta_items"] == 1 and not neighbours["same_ray"]
    ray = relation(place("P1#1"), place("P4#2"), wheel)
    assert ray["same_ray"] and abs(ray["delta_degrees"]) < 3 and ray["delta_items"] is None


def test_f66r_words_come_from_his_reading():
    words = {w.eva: w for w in atlas.f66r_words()}
    assert "sals" in words and words["saly"].block == "d sh" and words["raral"].block == "p d"
    assert any(w.note for w in words.values())
