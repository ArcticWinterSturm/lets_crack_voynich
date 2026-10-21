import sys
import random
from types import SimpleNamespace
from pathlib import Path
from collections import Counter

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import lamac_queue  # noqa: E402
import lamac_ramstav as rs  # noqa: E402


def cut(word: str, **kw) -> tuple[str, tuple[str, ...], str]:
    p = rs.parse_word(word, rs.Reading(**kw))
    return p.front, p.cores, p.back


def test_ring_three_words_are_frame_core_frame():
    assert cut("okeeod") == ("o", ("kee",), "od")
    assert cut("lkeeol") == ("l", ("kee",), "ol")
    assert cut("dkedar") == ("d", ("ke",), "dar")
    assert cut("rkedam") == ("r", ("ke",), "dam")


def test_k_and_t_apart_q_kept_unless_stripped():
    assert cut("qotedy") == ("qo", ("te",), "dy")
    assert cut("qotedy", strip_q=True) == ("o", ("te",), "dy")
    assert cut("qokedy")[1] == ("ke",)


def test_benches_read_as_e_runs_and_bench_gallows_in_every_order():
    assert cut("chedy") == ("", ("eee",), "dy")
    assert cut("ckhy") == ("", ("kee", "eke", "eek"), "y")
    assert cut("ckhy", core="h")[1] == ("kee", "eke", "eek")
    assert cut("cheky", core="h") == ("eee", ("k",), "y")


def test_sh_is_a_bench_with_s_r_or_d_and_bears_a_core():
    front, cores, back = cut("shey")
    assert (front, back) == ("", "y")
    assert len(cores) == 9 and cores[0] == "seee"
    assert cut("shey", sh_core=False) == ("see", ("e",), "y")


def test_word_without_core_is_its_front_frame():
    assert cut("daiin") == ("daiin", (rs.EMPTY,), "")
    assert cut("chol", no_high="empty") == ("eeol", (rs.EMPTY,), "")
    assert cut("chol") == ("", ("ee",), "ol")


def test_ambiguous_core_takes_the_reading_the_plain_words_write_most():
    parsed = [rs.parse_word(w, rs.Reading()) for w in ("ckhy", "okeey", "okeey", "ekey")]
    assert rs.choose_cores(parsed) == ["kee", "kee", "kee", "eke"]


def lines_for_null() -> list[rs.Line]:
    rng = random.Random(3)
    fronts = ["o", "qo", "", "l"]
    cores = ["k", "kee", "t", "eee", rs.EMPTY]
    return [rs.Line(f"p{i % 3}", "2" if i % 2 else "3", [rng.choice(fronts) for _ in range(8)], [rng.choice(cores) for _ in range(8)], ["dy"] * 8) for i in range(60)]


def test_null_keeps_frames_empties_and_counts_within_groups():
    text = lines_for_null()
    out, moved = rs.shuffled_cores(text, random.Random(1), 4)
    assert 0 < moved < 1
    for a, b in zip(text, out):
        assert a.fronts == b.fronts and a.backs == b.backs
        assert [c == rs.EMPTY for c in a.cores] == [c == rs.EMPTY for c in b.cores]
    group = lambda t: Counter((line.hand, f, min(j, 4), c) for line in t for j, (f, c) in enumerate(zip(line.fronts, line.cores)))  # noqa: E731
    assert group(out) == group(text)


def test_plant_keeps_frames_and_writes_the_key():
    text = lines_for_null()
    lang = SimpleNamespace(group="toy", held_out=["abcab"] * 200)
    out, key = rs.planted_lines(text, lang, 0.0, random.Random(5))
    assert set(key) == set("abc") and len(set(key.values())) == 3
    for a, b in zip(text, out):
        assert a.fronts == b.fronts
        assert [c == rs.EMPTY for c in a.cores] == [c == rs.EMPTY for c in b.cores]
    written = Counter(c for line in out for c in line.cores if c != rs.EMPTY)
    assert sum(written[c] for c in key.values()) == sum(written.values())


def test_core_items_states_by_front_class():
    text = [rs.Line("p", "2", ["o", "x", "qo"], ["k", "zzz", rs.EMPTY], ["", "", ""])]
    items = rs.core_items(text, ["k"], ["o", "qo"])
    assert items == [[(1, ["k"]), (0, [rs.RARE]), (2, [rs.EMPTY])]]


def test_the_queue_runs_the_script_under_the_jobs_name():
    assert lamac_queue.SCRIPTS["ramstav:"] == "lamac_ramstav.py"
    assert lamac_queue.job_name(["ramstav:", "--variant", "cap2", "--lang", "me", "--job", "ramstav_cap2_me"]) == "ramstav_cap2_me"
