from box.sources import CANON
from box.sources import BENCH_BEFORE_9NOV
from box.language.reading_units import unit_kind


def test_a_bench_gallows_is_a_high_unit_as_written_and_as_split():
    assert unit_kind(CANON.units("cth")[0]) == "high"
    assert unit_kind(CANON.units("ctol")[0]) == "high"
    assert unit_kind(BENCH_BEFORE_9NOV.units("cth")[0]) == "high"
    assert unit_kind(CANON.units("ch")[0]) == "other"
    assert unit_kind(CANON.units("e")[0]) == "e"
