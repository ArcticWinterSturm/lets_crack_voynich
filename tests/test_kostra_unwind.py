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


def tiny_plant():
    kostra = kostra_unwind.kostra
    sk = kostra.Skeleton(2, "23", "copy", 4, "whole", "vword", 3, group="2-4", reach="nearest")
    rng = random.Random(7)
    device = kostra.Device(sk)
    layout = kostra.shape(kostra.manuscript("B", "keep", "asis", "asis")[:2])
    words = sum(sum(sum(p) for p in page) for page in layout)
    letters = kostra.plain_letters(kostra.plain_language(), words * 4 + 10, rng)
    key = kostra.random_key(device, letters, rng)
    settings = [rng.randrange(device.n_settings) for _ in layout]
    pages, _ = kostra.encipher(device, sk, key, letters, layout, settings, rng)
    return sk, device, pages


def test_measure_v2_is_unchanged_bit_for_bit():
    sk, device, pages = tiny_plant()
    real = kostra_unwind.measure_v2(device, sk, pages)
    null = kostra_unwind.measure_v2(kostra_unwind.kostra.shuffled_device(sk, 1), sk, pages)
    assert real == (4.057031265902272, 1.0)
    assert null == (4.287128135507563, 1.0)
    assert kostra_unwind.verdict_v2(real, [null]) == {"bits": 4.057, "coverage": 1.0, "measured": True, "null_bits": [4.2871], "null_coverage": [1.0], "stands_out": True}


def parsed(monkeypatch, extra: str):
    device = "--ring 2 --cut 23 --family copy --out 4 --emit whole --group 2-4 --form B"
    monkeypatch.setattr(sys, "argv", ["kostra_unwind.py", *device.split(), *extra.split()])
    return kostra_unwind.parse_args()


def test_v3_runs_only_under_its_own_job_names(monkeypatch):
    assert parsed(monkeypatch, "--job kostra_p2v3_x --measure v3").measure == "v3"
    assert parsed(monkeypatch, "--job kostra_p2v3_x_nul25 --measure v3 --plant-nulls 0.25").plant_nulls == 0.25
    assert parsed(monkeypatch, "--job kostra_p2v3_x_tsh --measure v3 --text shuffled").text == "shuffled"
    assert parsed(monkeypatch, "--job kostra_p2v2_x --measure v2").measure == "v2"
    for bad in (
        "--job kostra_p2v2_x --measure v3",
        "--job kostra_p2v3_x --measure v2",
        "--job kostra_p2v3_x --measure v3 --plant-nulls 0.25",
        "--job kostra_p2v3_x_nul30 --measure v3 --plant-nulls 0.25",
        "--job kostra_p2v3_x_nul25 --measure v3",
        "--job kostra_p2v3_x --measure v3 --text shuffled",
        "--job kostra_p2v3_x_tsh --measure v3",
        "--job kostra_p2v2_x --measure v2 --plant-nulls 0.25",
        "--job kostra_p2v3_x_nul100 --measure v3 --plant-nulls 1",
    ):
        with pytest.raises(ValueError):
            parsed(monkeypatch, bad)


def test_write_modes_skip_the_v3_job_name_rules(monkeypatch):
    for mode in ("--write-v3-jobs 5 --plant-nulls 0.25", "--write-v3-jobs 5", "--write-jobs", "--write-nx-jobs", "--write-e1-jobs"):
        monkeypatch.setattr(sys, "argv", ["kostra_unwind.py", *mode.split()])
        kostra_unwind.parse_args()
    monkeypatch.setattr(sys, "argv", ["kostra_unwind.py", "--write-v3-jobs", "5", "--plant-nulls", "1"])
    with pytest.raises(ValueError):
        kostra_unwind.parse_args()


def test_shuffled_pages_keep_the_shape_and_the_words():
    kostra = kostra_unwind.kostra
    pages = kostra.manuscript("B", "keep", "asis", "asis")[:3]
    mixed = kostra_unwind.shuffled_pages(pages, random.Random(1))
    assert kostra.shape(mixed) == kostra.shape(pages)
    flat = lambda ps: [w for p in ps for line in p.lines for w in line]  # noqa: E731
    assert sorted(map(repr, flat(mixed))) == sorted(map(repr, flat(pages)))
    assert flat(mixed) != flat(pages)
    measured, reference = kostra_unwind.texts_v3(pages, "shuffled")
    assert flat(measured) != flat(pages) and flat(reference) != flat(measured)


def test_min_cut_is_300_or_five_percent():
    kostra = kostra_unwind.kostra
    page = lambda n: kostra.Page("p", [[[("e",)] * n]])  # noqa: E731
    assert kostra_unwind.min_cut([page(1000)]) == 300
    assert kostra_unwind.min_cut([page(20000)]) == 1000


def test_verdict_v3_needs_the_minimum_cut_and_every_null_wheel_beaten():
    m = lambda bits, sh, cut: {"bits": bits, "bits_shuffled": sh, "cut": cut, "cut_shuffled": cut, "words": 1000}  # noqa: E731
    nulls = [m(4.0, 4.0, 500), m(4.0, 3.9, 500), m(math.nan, math.nan, 0)]
    out = kostra_unwind.verdict_v3(m(3.5, 4.0, 400), nulls, 300)
    assert out["d"] == -0.5 and out["measured"] and out["stands_out"]
    assert out["null_d"] == [0.0, 0.1, None] and out["coverage"] == 0.4
    assert not kostra_unwind.verdict_v3(m(3.5, 4.0, 299), nulls, 300)["stands_out"]
    assert not kostra_unwind.verdict_v3(m(3.5, 4.0, 400), [m(3.0, 4.0, 500)], 300)["stands_out"]
    assert not kostra_unwind.verdict_v3(m(math.nan, 4.0, 0), nulls, 0)["measured"]


def test_plant_v3_without_nulls_parses_whole_and_nulls_cut_its_coverage(monkeypatch):
    kostra = kostra_unwind.kostra
    monkeypatch.setattr(kostra_unwind, "CONTROL_PAGES", 3)
    branch = kostra.Skeleton(2, "23", "copy", 4, "whole", "vword", 0, group="2-4", reach="nearest")
    plant, pages, settings, nulls, wrong = kostra_unwind.plant_v3(branch, 0.0, [0, 1, 2, 17])
    assert plant.step in (1, 2, 17) and sorted(wrong + [plant.step]) == [0, 1, 2, 17] and nulls.count == 0
    source = kostra.manuscript("B", "keep", "asis", "asis")[:3]
    assert kostra.shape(pages) == kostra.shape(source)
    device = kostra.Device(plant)
    assert kostra.Unwinder(device, plant).unwind(pages, settings).coverage == 1.0

    plant, pages, settings, nulls, _ = kostra_unwind.plant_v3(branch, 0.3, [0, 1, 2, 17])
    assert nulls.count > 0
    assert kostra.Unwinder(device, plant).unwind(pages, settings).coverage < 0.8
    chunk = nulls.chunk(2, settings[0])
    assert not kostra.parse_word(device, kostra.Variant(chunk), settings[0], 0, 1, len(chunk))


def test_v3_jobs_take_new_names_registered_and_parts_by_seam(monkeypatch, tmp_path):
    kostra = kostra_unwind.kostra

    class FakeDevice:
        def __init__(self, sk):
            self.sk = sk
            self.stateful = sk.emit != "sign"

    monkeypatch.setattr(kostra, "Device", FakeDevice)
    monkeypatch.setattr(kostra_unwind.p1, "impossible_why", lambda d: "no" if d.sk.emit == "first1" else None)
    monkeypatch.setattr(kostra_unwind, "V3_JOBS", tmp_path / "v3.txt")
    kostra_unwind.write_v3_jobs(4, 0.25)

    rows = (tmp_path / "v3.txt").read_text().splitlines()[1:]
    names = [r.split()[2] for r in rows]
    assert names[0] == "kostra_p2v3_check_s8_nul25" and rows[0].endswith("--plant-nulls 0.25") and " --check " in rows[0]
    assert len(set(names)) == len(names) and all(n.startswith("kostra_p2v3_") for n in names)
    assert not any("first1" in n for n in names)
    stateful = [n for n in names if n.startswith("kostra_p2v3_k2c23copy4wholernearest_g2-4_B_")]
    assert stateful == [f"kostra_p2v3_k2c23copy4wholernearest_g2-4_B_s8_nul25_{i}of4" for i in range(1, 5)]
    assert not any("signs4sign" in n for n in names)
    assert all("--measure v3" in r and "--part" in r for r in rows if r.split()[2].endswith("of4"))
    for row in rows[1:]:
        args = kostra_unwind.p1_row_options(row.split(" --turns")[0])
        assert args.job == row.split()[2]
    families = __import__("lamac_dashboard")
    assert {families.family_of_name(n) for n in names[1:]} == {"kostra_p2v3_s8_g24"}
    assert families.family_of_name(names[0]) == "kostra_p2v3_check"
