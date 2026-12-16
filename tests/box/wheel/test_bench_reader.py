"""Counted examples for the I544 hand-built codebook."""
import pytest
from box.wheel import bench_reader as b


def test_shape():
    assert len(b.vocabulary()) == sum(17**n for n in (2, 3, 4))
    assert b.path_of("qokain") is None
    assert b.path_of("qokaiin") == (4, 6, 10)


@pytest.mark.parametrize("mode", b.MODES)
def test_f26r(mode):
    assert b.decode("qokeedy", 0, mode) == ((4, 2, 10), 16)
    assert b.decode("qokedy", 16, mode) == ((5, 2, 9), 15)
    with pytest.raises(ValueError):
        b.decode("cthey", 0, mode)


def test_two_inverses():
    assert b.decode("checkhy", 3, "RESET") == ((2, 14, 14), 14)
    assert b.decode("checkhy", 3, "CARRY") == ((2, 14, 12), 14)
    assert b.encode((2, 14, 14), 3, "CARRY") == ("checkheedy", 16)
    with pytest.raises(ValueError):
        b.decode("cheky", 3, "RESET")


def test_second_crossing():
    # 12 -> 6 -> 2 -> 14. A second crossing only after carrying the 6.
    assert b.encode((12, 11, 2, 12), 0, "RESET") == ("shckheky", 14)
    assert b.encode((12, 11, 13, 12), 0, "CARRY") == ("shckheckhy", 14)
    with pytest.raises(ValueError):
        b.decode("shckheky", 0, "CARRY")
