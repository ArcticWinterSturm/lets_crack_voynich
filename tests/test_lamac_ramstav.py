import sys
import random
from types import SimpleNamespace
from pathlib import Path
from collections import Counter

import numpy as np
import pytest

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


def test_shift_cycle_follows_the_sign_places_of_the_row_and_of_ring_three():
    row, end = rs.sign_places("row", rs.Reading())
    assert (row["k"], row["p"], row["f"], row["t"], row["e"], end) == (6, 8, 8, 10, 15, 17)
    assert "s" not in row
    ring, end = rs.sign_places("ring3", rs.Reading())
    assert (ring["t"], ring["f"], ring["p"], ring["s"], ring["k"], ring["e"], end) == (1, 2, 2, 3, 6, 15, 31)
    lines = [rs.Line("p", "2", [""] * 6, ["see", "t", "ee", "kee", "k", "eek"], [""] * 6)]
    assert rs.shift_cycle(lines, 6, "row", rs.Reading()) == ["k", "kee", "eek", "t", "ee", "see"]
    assert rs.shift_cycle(lines, 6, "ring3", rs.Reading()) == ["t", "see", "k", "kee", "eek", "ee"]


def test_ring_three_is_the_wheels_table_as_read():
    import csv
    import f57v_reading

    path = Path(__file__).resolve().parents[1] / "data" / "f57v_prstence.tsv"
    with path.open() as f:
        items = [(r["text"], float(r["uhel_zacatku"]), float(r["uhel_konce"])) for r in csv.DictReader(f, delimiter="\t") if r["prstenec"] == "3"]
    read = [w.replace("ch'", "sh") for w, _, _ in f57v_reading.joined({"prstenec3": items})["prstenec3"]]
    assert tuple(read) == rs.RING3


def shift_lines_for_plant(n_lines: int = 300) -> list[rs.Line]:
    rng = random.Random(4)
    fronts = ["", "qo", "o", "l"]
    cores = ["k", "kee", "t", "eee", "ee", "see", rs.EMPTY]
    return [rs.Line(f"p{i % 5}", "2", [rng.choice(fronts) for _ in range(8)], [rng.choice(cores) for _ in range(8)], ["dy"] * 8) for i in range(n_lines)]


def test_shift_plant_writes_the_letters_cell_turned_by_its_class(monkeypatch):
    monkeypatch.setattr(rs, "WRONG_CORE", 0.0)
    monkeypatch.setattr(rs, "SKIPPED_LETTER", 0.0)
    lines = shift_lines_for_plant()
    cycle = ["k", "kee", "t", "eee", "ee", "see"]
    classes = ["", "qo", "o"]
    lang = SimpleNamespace(group="toy", held_out=["abcab"] * 2000)
    out, plant = rs.planted_shift(lines, lang, 0.0, random.Random(5), rs.cycle_geometry(cycle, "row", Counter()), classes, 1)
    state = {f: i + 1 for i, f in enumerate(classes)}
    assert all(len(cells) == 1 for cells in plant["owners"].values()) and set(plant["owners"]) == set("abc")
    for li, (a, b) in enumerate(zip(lines, out)):
        assert a.fronts == b.fronts and [c == rs.EMPTY for c in a.cores] == [c == rs.EMPTY for c in b.cores]
        for j, (front, core) in enumerate(zip(b.fronts, b.cores)):
            if core != rs.EMPTY:
                letter = plant["letters"][(li, j)]
                assert core == cycle[(plant["owners"][letter][0] + plant["shifts"][state.get(front, 0)]) % len(cycle)]


def test_shift_filler_draws_the_books_cores_the_keys_among_them():
    lines = shift_lines_for_plant()
    lang = SimpleNamespace(group="toy", held_out=["abcab"] * 2000)
    out, plant = rs.planted_shift(lines, lang, 1.0, random.Random(5), rs.cycle_geometry(["k", "kee", "t"], "row", Counter()), ["", "qo"], 1)
    assert not plant["letters"]
    written = Counter(c for line in out for c in line.cores if c != rs.EMPTY)
    assert {"k", "kee", "t", "eee", "ee", "see"} == set(written)


def test_aligned_and_turned_back_cells_give_the_planted_cells(monkeypatch):
    monkeypatch.setattr(rs, "WRONG_CORE", 0.0)
    monkeypatch.setattr(rs, "SKIPPED_LETTER", 0.0)
    lines = shift_lines_for_plant(600)
    cycle = ["k", "kee", "t", "eee", "ee", "see"]
    classes = ["", "qo", "o"]
    held = "".join(random.Random(2).choices("abcdef", weights=[30, 20, 12, 8, 5, 2], k=20000))
    lang = SimpleNamespace(group="toy", held_out=[held])
    geom = rs.cycle_geometry(cycle, "row", Counter())
    text, plant = rs.planted_shift(lines, lang, 0.0, random.Random(5), geom, classes, 1)
    stream = rs.shift_stream(text, geom, classes)
    found = rs.aligned_shifts(stream, len(classes) + 1, geom)
    ref = int(np.argmax(np.bincount(stream.states)))
    assert [(k - found[ref]) % 6 for k in found] == [(k - plant["shifts"][ref]) % 6 for k in plant["shifts"]]
    turned = rs.turned_items(text, stream, np.array(plant["shifts"]), geom)
    owner = {cells[0]: a for a, cells in plant["owners"].items()}
    read = [owner[int(sign[0][1:])] for row in turned for _, sign in row]
    assert read == [plant["letters"][w] for w in stream.where]


class ToyLanguage:
    """A language whose letters follow abcd in a ring: c after b with probability 0.9."""

    def __init__(self):
        self.uni = Counter("abcd" * 100)
        self.n_uni = 400

    def prob(self, a, b, c):
        if b is None:
            return 0.25
        return 0.9 if "abcd".index(c) == ("abcd".index(b) + 1) % 4 else 0.1 / 3


def test_refined_shifts_put_a_wrong_class_back():
    table = rs.TrigramTable(ToyLanguage(), 2.0)
    n_cells = 4
    states = np.array([i % 3 for i in range(300)])
    planted = np.array([0, 1, 3])
    letters = np.array([i % 4 for i in range(300)])
    stream = rs.Stream(states, (letters + planted[states]) % n_cells, [(0, i) for i in range(300)])
    key = {rs.CELL % c: "abcd"[c] for c in range(n_cells)}
    wrong = planted.copy()
    wrong[2] = 0
    geom = rs.cycle_geometry(list("wxyz"), "row", Counter())
    assert list(rs.refined_shifts(stream, key, wrong, geom, table)) == list(planted)


def test_shift_arguments_name_the_job_and_refuse_the_other_controls_parts(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["x", "--variant", "shift", "--check", "--check-part", "plant85", "--lang", "me"])
    args = rs.parse_args()
    assert (args.job, args.classes, args.cap, args.order) == ("ramstav_check_shift_row_me_plant85", 17, 1, "row")
    monkeypatch.setattr(sys, "argv", ["x", "--variant", "shift", "--pages", "f66r,f49v", "--order", "ring3"])
    assert rs.parse_args().job == "ramstav_shift_ring3_pf49v-f66r_latin"
    monkeypatch.setattr(sys, "argv", ["x", "--variant", "cap1", "--check", "--check-part", "plant85"])
    with pytest.raises(SystemExit):
        rs.parse_args()


def test_mixture_score_sees_the_key_in_order_and_not_once_shuffled():
    score = rs.MixtureScore(ToyLanguage())
    n_cells = 4
    letters = np.array([i % 4 for i in range(400)])
    states = np.zeros(400, dtype=np.int64)
    key = {rs.CELL % c: "abcd"[c] for c in range(n_cells)}
    geom = rs.cycle_geometry(list("wxyz"), "row", Counter())
    in_order = score.bits(rs.Stream(states, letters, []), key, np.zeros(1, dtype=np.int64), geom)
    mixed = score.bits(rs.Stream(states, np.array(random.Random(1).sample(list(letters), 400)), []), key, np.zeros(1, dtype=np.int64), geom)
    assert in_order[0] < 1.0 < mixed[0]
    assert in_order[1] == min(rs.FOREIGN_GRID) and mixed[1] > in_order[1]


def test_lattice_cells_are_sign_by_e_and_a_turn_moves_the_sign_only():
    lines = [rs.Line("p", "2", [""] * 9, ["k", "kee", "eek", "t", "tee", "ee", "eee", "see", "seee"], [""] * 9)]
    lang = SimpleNamespace(uni=Counter("abc" * 10), n_uni=30)
    geom = rs.make_geometry(lines, lang, "lattice", rs.Reading())
    assert geom.n_turns == 4 and geom.names[:3] == ["k0", "k1", "k2"]
    assert geom.cell_of["kee"] == geom.cell_of["eek"] == geom.names.index("k2")
    assert geom.names[geom.forward(1, geom.names.index("k2"))] == "t2"
    assert geom.names[geom.forward(3, geom.names.index("k2"))] == "s2"
    assert geom.writes[geom.names.index("k2")] in ("kee", "eek")
    assert not geom.writable(geom.names.index("k0")) and geom.writable(geom.names.index("k2"))


def test_shuffled_plant_order_draws_the_same_cells_in_another_order():
    lines = shift_lines_for_plant()
    lang = SimpleNamespace(uni=Counter("abcdefghijklmnopqrst"), n_uni=20)
    same = rs.make_geometry(lines, lang, "row", rs.Reading())
    other = rs.make_geometry(lines, lang, "row", rs.Reading(), random.Random(rs.ORDER_SEED))
    assert sorted(same.names) == sorted(other.names) and same.names != other.names


def test_fixed_order_is_one_key_without_a_turn():
    lines = shift_lines_for_plant()
    lang = SimpleNamespace(uni=Counter("abcdefghijklmnopqrst"), n_uni=20)
    geom = rs.make_geometry(lines, lang, "fixed", rs.Reading())
    assert geom.n_turns == 1 and geom.names == rs.make_geometry(lines, lang, "row", rs.Reading()).names
    stream = rs.shift_stream(lines, geom, ["", "qo"])
    assert list(rs.aligned_shifts(stream, 3, geom)) == [0, 0, 0]
    assert all(geom.forward(0, c) == c for c in range(geom.n_cells))
