import sys
import json
import math
import random
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import kostra_unwind  # noqa: E402
import kostra_p2v2_join  # noqa: E402


def word(first: str, last: str) -> list[tuple[str, ...]]:
    return [(first,), (last,)]


def test_continuity_too_few_pairs_is_undetermined():
    lines = [[word("a", "b"), word("c", "d")] for _ in range(10)]
    assert kostra_unwind.continuity(lines, random.Random(1)) == 0.0


def test_continuity_short_shuffles_left_out_of_the_null():
    # 60 pairs as unwound, but a shuffle that moves the unparsed word into the middle loses the pair: most shuffles fall under 50
    rng = random.Random(2)
    lines = [[word(rng.choice("ab"), rng.choice("ab")), word(rng.choice("ab"), rng.choice("ab")), None] for _ in range(60)]
    z = kostra_unwind.continuity(lines, random.Random(3))
    assert math.isfinite(z)


def test_continuity_running_text_stands_above_shuffles():
    rng = random.Random(4)
    lines = []
    for _ in range(80):
        letters = [rng.choice("abcd") for _ in range(7)]
        lines.append([word(letters[i], letters[i + 1]) for i in range(6)])
    assert kostra_unwind.continuity(lines, random.Random(5)) > 3


def floor1_data() -> dict:
    return {
        "finished": True,
        "branches": {
            "vword_e0": {
                "controls": {"seams": {"s1": {"passed": False}, "s2": {"passed": True}}},
                "steps": {
                    "3": {"pf_rs_s1_strip": {"close": True}, "pf_rs_s1_keep": {"close": False}, "pf_rs_s2_strip": {"close": False}, "pf_rs_s2_keep": {"close": True}},
                    "4": {"impossible": "no"},
                },
            }
        },
    }


def test_p1_only_splits_what_floor_1_left_standing_into_close_and_weak():
    data = floor1_data()
    every = kostra_unwind.standing_of(data)
    close = kostra_unwind.standing_of(data, "close")
    weak = kostra_unwind.standing_of(data, "weak")
    assert every == {("vword_e0", "3"): {"pf_rs_s1_strip", "pf_rs_s1_keep", "pf_rs_s2_keep"}}
    assert close == {("vword_e0", "3"): {"pf_rs_s1_strip", "pf_rs_s2_keep"}}
    assert weak == {("vword_e0", "3"): {"pf_rs_s1_keep"}}
    assert close[("vword_e0", "3")] | weak[("vword_e0", "3")] == every[("vword_e0", "3")]


def test_p1_only_rejects_an_unknown_selection():
    with pytest.raises(ValueError):
        kostra_unwind.standing_of(floor1_data(), "far")


def test_close_only_is_p1_only_close(monkeypatch):
    device = "--ring 2 --cut 23 --family copy --out 4 --emit whole --group 2-4 --form B"
    monkeypatch.setattr(sys, "argv", ["kostra_unwind.py", *device.split(), "--close-only"])
    assert kostra_unwind.parse_args().p1_only == "close"
    monkeypatch.setattr(sys, "argv", ["kostra_unwind.py", *device.split()])
    assert kostra_unwind.parse_args().p1_only == "all"
    monkeypatch.setattr(sys, "argv", ["kostra_unwind.py", *device.split(), "--close-only", "--p1-only", "weak"])
    with pytest.raises(ValueError):
        kostra_unwind.parse_args()


def test_join_reads_the_selection_of_a_part_row():
    rest = " --ring 2 --cut 23 --family copy --out 4 --emit whole --reach next --group 2-4 --form B --turns vword --empties no --measure v2"
    weak = kostra_p2v2_join.parse_row(f"kostra_p2: --job kostra_p2v2_weak_x_1of2{rest} --p1-only weak --part 1/2")
    old = kostra_p2v2_join.parse_row(f"kostra_p2: --job kostra_p2v2e1_x_1of2{rest} --close-only --part 1/2")
    plain = kostra_p2v2_join.parse_row(f"kostra_p2: --job kostra_p2v2_x_1of2{rest} --part 1/2")
    assert (weak.p1_only, old.p1_only, plain.p1_only) == ("weak", "close", "all")


def test_nx_jobs_take_stateful_next_and_over4_shards_close_and_weak_apart(monkeypatch, tmp_path):
    p1 = kostra_unwind.p1
    nearest = p1.device_row(p1.FAMILY, (2, "23", "copy", 4, "whole", "nearest", "angle"), "--group 2 --form B", "_g2_B")
    done = p1.device_row(p1.FAMILY, (2, "23", "copy", 4, "whole", "next", "angle"), "--group 2 --form B", "_g2_B")
    waiting = p1.device_row(p1.FAMILY, (2, "23", "copy", 3, "whole", "nearest", "over4"), "--group 2 --form B", "_g2_B")
    stateless = p1.device_row(p1.FAMILY, (2, "23", "copy", 3, "whole", "next", "angle"), "--group 2 --form B", "_g2_B")
    at = p1.device_row(p1.FAMILY, (2, "23", "copy", 3, "whole", "at", "over4"), "--group 2 --form B", "_g2_B")
    monkeypatch.setattr(p1, "job_lines", lambda: [nearest, at, done, waiting, stateless])
    monkeypatch.setattr(kostra_unwind.kostra, "Device", lambda branch: branch)
    monkeypatch.setattr(kostra_unwind.kostra, "steps", lambda branch: [0] if branch.out == 3 and branch.reach == "next" else [0, 1])
    monkeypatch.setattr(kostra_unwind, "DATA", tmp_path)
    monkeypatch.setattr(kostra_unwind, "NX_DIR", tmp_path / "nx")
    monkeypatch.setattr(kostra_unwind, "NX_JOBS", {only: tmp_path / f"{only}.txt" for only in ("close", "weak")})
    monkeypatch.setattr(kostra_unwind, "NX_SPLIT_ABOVE", 2)
    monkeypatch.setattr(kostra_unwind, "NX_PART_CONFIGS", 1)
    (tmp_path / "checkpoints").mkdir()
    shard = done.split("--job ")[1].split()[0]
    (tmp_path / "checkpoints" / f"{shard}.json").write_text(json.dumps(floor1_data()))

    kostra_unwind.write_nx_jobs()

    close = (tmp_path / "close.txt").read_text().splitlines()[1:]
    weak = (tmp_path / "weak.txt").read_text().splitlines()[1:]
    name = shard.removeprefix(f"{p1.FAMILY}_")
    assert close[0].startswith("kostra_p2: --job kostra_p2v2_close_check ") and close[0].endswith(" --check")
    assert [r.split()[2] for r in close[1:]] == [f"kostra_p2v2_close_{name}"]
    assert close[1].endswith("--turns vword --empties no --measure v2 --p1-only close")
    assert [r.split()[2] for r in weak[1:]] == [f"kostra_p2v2_weak_{name}"]
    listing = next((tmp_path / "nx").glob("parts_*.txt")).read_text()
    assert f"{name} close finished 2 1" in listing and f"{name} weak finished 1 1" in listing
    assert "rwhole" not in listing and listing.count("not_yet") == 1


def test_nx_jobs_split_a_long_shard_into_parts(monkeypatch, tmp_path):
    p1 = kostra_unwind.p1
    done = p1.device_row(p1.FAMILY, (2, "23", "copy", 4, "whole", "next", "angle"), "--group 2 --form B", "_g2_B")
    monkeypatch.setattr(p1, "job_lines", lambda: [done])
    monkeypatch.setattr(kostra_unwind.kostra, "Device", lambda branch: branch)
    monkeypatch.setattr(kostra_unwind.kostra, "steps", lambda branch: [0, 1])
    monkeypatch.setattr(kostra_unwind, "DATA", tmp_path)
    monkeypatch.setattr(kostra_unwind, "NX_DIR", tmp_path / "nx")
    monkeypatch.setattr(kostra_unwind, "NX_JOBS", {only: tmp_path / f"{only}.txt" for only in ("close", "weak")})
    monkeypatch.setattr(kostra_unwind, "NX_SPLIT_ABOVE", 1)
    monkeypatch.setattr(kostra_unwind, "NX_PART_CONFIGS", 1)
    (tmp_path / "checkpoints").mkdir()
    shard = done.split("--job ")[1].split()[0]
    (tmp_path / "checkpoints" / f"{shard}.json").write_text(json.dumps(floor1_data()))

    kostra_unwind.write_nx_jobs()

    close = (tmp_path / "close.txt").read_text().splitlines()[2:]
    name = shard.removeprefix(f"{p1.FAMILY}_")
    assert [r.split()[2] for r in close] == [f"kostra_p2v2_close_{name}_1of2", f"kostra_p2v2_close_{name}_2of2"]
    assert [r.split("--part ")[1] for r in close] == ["1/2", "2/2"]
    assert kostra_p2v2_join.queue_row(tmp_path / "close.txt", "kostra_p2v2_close", name).p1_only == "close"


def test_parts_cover_the_configurations_once_with_seams_together():
    from types import SimpleNamespace

    todo = [("vword_e1", SimpleNamespace(seam_name=f"s{j % 3}"), f"c{j}") for j in range(10)]
    parts = [kostra_unwind.part_of(todo, f"{i}/3") for i in (1, 2, 3)]
    assert sorted(name for part in parts for _, _, name in part) == sorted(name for _, _, name in todo)
    assert [len({sk.seam_name for _, sk, _ in part}) for part in parts] == [1, 2, 2]


def test_v2_stands_out_only_below_every_null():
    nulls = [(4.0 + j / 100, 0.9) for j in range(19)]
    assert kostra_unwind.verdict_v2((3.9, 1.0), nulls)["stands_out"]
    assert not kostra_unwind.verdict_v2((4.05, 1.0), nulls)["stands_out"]
    low = kostra_unwind.verdict_v2((3.9, 0.3), nulls)
    assert not low["measured"] and not low["stands_out"]


def test_max_statistic_compares_the_best_of_each_null_wheel():
    configs = [{"bits": 3.0, "null_bits": [3.5, 2.9, 3.6]}, {"bits": 3.2, "null_bits": [3.1, 3.3, 3.4]}]
    real, nulls, p = kostra_unwind.max_statistic(configs)
    assert (real, nulls) == (3.0, [3.1, 2.9, 3.4])
    assert p == 0.5
    configs[0]["coverage"] = 0.2
    assert kostra_unwind.max_statistic(configs)[0] == 3.2
    configs[1]["coverage"] = 0.1
    assert math.isnan(kostra_unwind.max_statistic(configs)[2])
