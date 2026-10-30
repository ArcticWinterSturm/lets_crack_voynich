import math
import random
from analysis.lavice import bench_neighbours as bn


WORDS = ["cthy", "qokaiin", "shol", "sor", "daiin", "ckhey", "kchedy", "chcthol", "dar"]


def test_occurrences_find_benched_and_plain_signs_with_what_follows():
    high, plume = bn.occurrences(WORDS)
    assert [(o.sign, o.benched, o.after) for o in high] == [("t", True, "y"), ("k", False, "aiin"), ("k", True, "ey"), ("k", False, "chedy"), ("t", True, "ol")]
    assert [(o.sign, o.benched) for o in plume][:3] == [("s", True), ("s", False), ("r", False)]
    assert high[0].row_only and high[0].at_edge and not high[1].row_only
    assert high[4].steps() == [(1 - 11) % 17, 1]


def test_dealt_keeps_the_number_of_benches_per_sign():
    high, _ = bn.occurrences(WORDS)
    other = bn.dealt(high, random.Random(1))
    for sign in "kt":
        assert sum(o.benched for o in other if o.sign == sign) == sum(o.benched for o in high if o.sign == sign)


def test_rebench_keeps_the_counts_and_reads_back_as_words():
    words = WORDS * 20
    out = bn.rebench(words, 0.4, random.Random(2))
    high0, plume0 = bn.occurrences(words)
    high1, plume1 = bn.occurrences(out)
    assert len(high1) == len(high0) and sum(o.benched for o in high1) == sum(o.benched for o in high0)
    assert len(plume1) == len(plume0) and sum(o.benched for o in plume1) == sum(o.benched for o in plume0)


def test_measure_returns_the_registered_keys():
    values = bn.measure(WORDS * 30, random.Random(3))
    for key in ("value", "z", "first", "first z", "step4", "step4 z", "plume", "plume z", "null sd", "excess", "benched"):
        assert key in values
    assert not math.isnan(values["value"])
