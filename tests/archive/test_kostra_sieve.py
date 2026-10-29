import sys
import json
import random
from pathlib import Path
from collections import Counter
from dataclasses import replace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import kostra_sieve as sieve  # noqa: E402

kostra = sieve.kostra


def unwound(items: list[int], parsed_share: float = 1.0) -> kostra.Unwound:
    """One page: one word per letter, its candidate set the single item; the last words unparsed by the share."""
    parsed = round(len(items) * parsed_share)
    lines = [[((x,),) for x in items[:parsed]] + [None] * (len(items) - parsed)]
    return kostra.Unwound([0], lines, len(items), parsed)


def shifted_pages(n_items: int, n_settings: int, truths: list[int], seed: int = 1) -> list[list[kostra.Unwound]]:
    """Pages of one skewed item text whose items read right only at their own setting (shifted round the ring elsewhere)."""
    rng = random.Random(seed)
    out = []
    for t in truths:
        text = [min(int(rng.expovariate(1.0)), n_items - 1) for _ in range(60)]
        out.append([unwound([(x + s - t) % n_items for x in text]) for s in range(n_settings)])
    return out


def test_align_pages_finds_the_own_setting_of_every_page_and_beats_the_common_one():
    truths = [0, 3, 5, 1, 4, 2]
    a = kostra.align_pages(shifted_pages(6, 6, truths), 6, 3 * 3.0)
    offsets = {(s - t) % 6 for s, t in zip(a.settings, truths)}
    assert len(offsets) == 1
    assert a.bits < a.common_bits and a.own == sum(s != a.common for s in a.settings)


def test_align_pages_stays_on_the_common_setting_when_pages_have_nothing_of_their_own():
    # every common setting only renames the items, so any one will do; no page leaves it
    a = kostra.align_pages(shifted_pages(8, 6, [2] * 6), 8, 9.0)
    assert len(set(a.settings)) == 1 and a.own == 0 and a.bits == a.common_bits


def test_align_pages_is_never_longer_than_the_best_common_setting():
    rng = random.Random(3)
    per = [[unwound([rng.randrange(6) for _ in range(30)], rng.choice((0.5, 0.8, 1.0))) for _ in range(5)] for _ in range(7)]
    a = kostra.align_pages(per, 6, 6.0)
    commons = [kostra.align_pages([[row[s]] for row in per], 6, 6.0).bits for s in range(5)]
    assert a.bits <= a.common_bits <= min(commons) + 1e-6


def test_an_uncut_word_costs_the_group_mean_at_log2_items():
    assert kostra.uncut_word_bits("2-4", 32) == 15.0


def test_sieve_takes_only_the_best_step_below_every_null():
    m = lambda bits: {"bits": bits, "common_bits": bits, "coverage": 0.5, "own": 0}  # noqa: E731
    nulls = [m(10.0), m(10.2), m(9.9)]
    out = sieve.sieve({0: (m(9.8), nulls), 3: (m(9.0), nulls), 17: (m(10.1), nulls)})
    assert [out[k]["below"] for k in (0, 3, 17)] == [True, True, False]
    assert [out[k]["stands_out"] for k in (0, 3, 17)] == [False, True, False]
    assert out[3]["rank"] == 1 and out[3]["p"] == 0.25 and out[3]["margin"] == -1.0
    alone = sieve.sieve({3: (m(10.0), nulls)})[3]
    assert not alone["below"] and not alone["stands_out"] and alone["p"] == 0.75


def test_scribe_makes_no_error_at_share_0_and_every_error_at_share_1():
    clean = sieve.Scribe(0.0, random.Random(1), [1, 2, 3])
    assert clean.item(2) == 2 and clean.writes_word() and clean.turn(5) == 5 and not clean.drawn
    sloppy = sieve.Scribe(0.9999, random.Random(1), [1, 2, 3])
    assert sloppy.item(2) in (1, 3) and not sloppy.writes_word() and sloppy.turn(5) in (4, 6)
    assert sloppy.drawn == Counter({"wrong piece": 1, "word left out": 1, "slipped turn": 1})


def test_plant_without_errors_and_nulls_is_the_v3_plant(monkeypatch):
    monkeypatch.setattr(sieve, "CONTROL_PAGES", 3)
    monkeypatch.setattr(sieve.uw, "CONTROL_PAGES", 3)
    branch = kostra.Skeleton(2, "23", "copy", 4, "whole", "vword", 0, group="2-4", reach="nearest")
    plant, pages, settings, drawn = sieve.plant_pages(branch, [0, 1, 2, 17], 0.0, 0.0)
    v3_plant, v3_pages, v3_settings, _, _ = sieve.uw.plant_v3(branch, 0.0, [0, 1, 2, 17])
    assert plant == v3_plant and settings == v3_settings and drawn == Counter({"nulls": 0})
    assert [p.paragraphs for p in pages] == [p.paragraphs for p in v3_pages]

    plant, pages, settings, drawn = sieve.plant_pages(branch, [0, 1, 2, 17], 0.0, 0.05)
    assert drawn["wrong piece"] and drawn["word left out"] and drawn["slipped turn"]
    assert [p.paragraphs for p in pages] != [p.paragraphs for p in v3_pages]
    assert sieve.plant_pages(branch, [0, 1, 2, 17], 0.0, 0.05, plant_step=0)[0].step == 0


def parsed(monkeypatch, extra: str):
    device = "--ring 2 --cut 23 --family copy --out 4 --emit whole --group 2-4 --form B"
    monkeypatch.setattr(sys, "argv", ["kostra_sieve.py", *device.split(), *extra.split()])
    return sieve.parse_args()


def test_job_names_carry_what_differs_from_the_default_run(monkeypatch):
    assert parsed(monkeypatch, "--job kostra_p2v4_x").plant_nulls == sieve.PLANT_NULLS
    assert parsed(monkeypatch, "--job kostra_p2v4_x_tsh --text shuffled").text == "shuffled"
    assert parsed(monkeypatch, "--job kostra_p2v4_x_nul10 --plant-nulls 0.1").plant_nulls == 0.1
    assert parsed(monkeypatch, "--job kostra_p2v4_x_err0 --plant-errors 0").plant_errors == 0
    for bad in (
        "--job kostra_p2v3_x",
        "--job kostra_p2v4_x --text shuffled",
        "--job kostra_p2v4_x_tsh",
        "--job kostra_p2v4_x --plant-nulls 0.1",
        "--job kostra_p2v4_x --nulls 0",
        "--job kostra_p2v4_x_err100 --plant-errors 1",
    ):
        with pytest.raises(ValueError):
            parsed(monkeypatch, bad)


def test_a_part_is_one_seam_and_one_block_of_wheels():
    seams, wheels = ["a", "b", "c", "d", "e"], list(range(20))
    assert sieve.part_of("1/15", seams, wheels) == (["a"], list(range(6)))
    assert sieve.part_of("3/15", seams, wheels) == (["a"], list(range(13, 20)))
    assert sieve.part_of("4/15", seams, wheels) == (["b"], list(range(6)))
    assert sieve.part_of("2/5", seams, wheels) == (["b"], wheels)
    covered = [(tuple(x), w) for i in range(1, 16) for x, ws in [sieve.part_of(f"{i}/15", seams, wheels)] for w in ws]
    assert sorted(covered) == sorted(((s_,), w) for s_ in seams for w in wheels)
    for bad in ("1/7", "0/15", "16/15"):
        with pytest.raises(ValueError):
            sieve.part_of(bad, seams, wheels)


def m(bits: float) -> dict:
    return {"bits": bits, "common_bits": bits, "coverage": 0.5, "own": 0}


def part(measures: dict, controls: dict, nulls: int = 2) -> dict:
    return {"finished": True, "measure": "v4", "nulls": nulls, "branches": {"vword_e0": {"measures": measures, "control_measures": controls}}}


def control_measures(k0: int, rows: dict, wheels: list[int]) -> dict:
    return {
        "k0": k0,
        "plant_nulls": 0.25,
        "plant_errors": 0.05,
        "drawn": {},
        "shuffled": False,
        "coverage_true_settings": 0.5,
        "wheels": [str(w) for w in wheels],
        "steps": {str(k): {str(w): m(row[w]) for w in wheels} for k, row in rows.items()},
    }


def two_parts() -> list[dict]:
    """Seam s1 split by wheels {0, 1} and {2}: step 3 is the best below both null wheels; its control passes."""
    cells = {"0|asis_asis_s1_keep": [9.5, 10.0, 9.8], "3|asis_asis_s1_keep": [9.0, 10.0, 9.9], "17|asis_asis_s1_keep": [10.5, 10.0, 10.1]}
    plant = {3: [8.0, 9.0, 9.1], 0: [8.9, 9.0, 9.2]}
    first = part({c: {str(w): m(v[w]) for w in (0, 1)} for c, v in cells.items()}, {"s1": control_measures(3, plant, [0, 1])})
    second = part({c: {"2": m(v[2])} for c, v in cells.items()}, {"s1": control_measures(3, plant, [2])})
    return [first, second]


def test_merged_joins_the_wheels_of_the_parts_into_one_verdict():
    joined = sieve.merged(two_parts())
    configs = joined["configs"]
    assert [configs[f"{k}|asis_asis_s1_keep"]["below"] for k in (0, 3, 17)] == [True, True, False]
    assert [configs[f"{k}|asis_asis_s1_keep"]["stands_out"] for k in (0, 3, 17)] == [False, True, False]
    c = joined["controls"]["s1"]
    assert c["passed"] and c["power"] == 1.0 and c["wrong_below"] == 1 and c["true"]["null_bits"] == [9.0, 9.1]
    assert sieve.standing_cells(two_parts()) == {"vword_e0": {"3|asis_asis_s1_keep"}}
    with pytest.raises(ValueError):
        sieve.merged(two_parts()[:1])


def test_progress_head_is_read_by_the_dashboard(monkeypatch):
    import lamac_view

    heads = []
    monkeypatch.setattr(sieve.lamac, "put_status", lambda name, text, status_dir, force=False: heads.append(text))
    progress = sieve.Progress("kostra_p2v4_x", Path("."))
    progress.expect(40)
    progress.advance(10, "wheel 3/19 0|asis_asis_seamnone_keep")
    m = lamac_view.PROGRESS.search(heads[-1])
    assert m and m.group(1) == "kostra_p2v4" and (m.group(2), m.group(3), m.group(5)) == ("10", "40", "25")
    progress.finish()
    assert lamac_view.PROGRESS.search(heads[-1]).group(5) == "100"


def test_jobs_take_new_names_registered_and_parts_by_seam(monkeypatch, tmp_path):
    class FakeDevice:
        def __init__(self, sk):
            self.sk = sk
            self.stateful = sk.emit != "sign"

    monkeypatch.setattr(kostra, "Device", FakeDevice)
    monkeypatch.setattr(sieve.p1, "impossible_why", lambda d: "no" if d.sk.emit == "first1" else None)
    monkeypatch.setattr(sieve, "JOBS", tmp_path / "v4.txt")
    sieve.write_jobs(15)

    rows = (tmp_path / "v4.txt").read_text().splitlines()[1:]
    names = [r.split()[2] for r in rows]
    assert names[:15] == [f"kostra_p2v4_check_s8_{i}of15" for i in range(1, 16)] and all(" --check " in r and r.endswith(f"--part {i}/15") for i, r in enumerate(rows[:15], 1))
    assert rows[0].startswith("kostra_p2v4: ")
    assert len(set(names)) == len(names) and not any(" --emit sign " in r for r in rows)
    assert not any("first1" in n for n in names) and not any("signs4sign" in n for n in names)
    assert [n for n in names if n.startswith("kostra_p2v4_k2c23copy4wholernearest_g2-4_B_")] == [f"kostra_p2v4_k2c23copy4wholernearest_g2-4_B_s8_{i}of15" for i in range(1, 16)]
    assert all("--nulls 19" in r for r in rows)
    for row in rows[15:]:
        assert sieve.uw.p1_row_options(row.split(" --steps")[0]).job == row.split()[2]
    families = __import__("lamac_dashboard")
    assert {families.family_of_name(n) for n in names[15:]} == {"kostra_p2v4_s8_g24"}
    assert {families.family_of_name(n) for n in names[:15]} == {"kostra_p2v4_check"}
    queue = __import__("lamac_queue")
    assert queue.SCRIPTS["kostra_p2v4:"] == "kostra_sieve.py" and queue.job_name(rows[15].split()) == names[15]


def test_unwinder_aligns_by_description_never_worse_than_one_common_setting():
    sk = kostra.Skeleton(2, "23", "copy", 4, "whole", "vword", 3, group="2-4", reach="nearest")
    branch = replace(sk, step=3)
    plant, pages, settings, _ = sieve.plant_pages(branch, [3], 0.0, 0.0)
    unwinder = kostra.Unwinder(kostra.Device(plant), plant, align="description")
    unwinder.unwind_aligned(pages[:4])
    a = unwinder.alignment
    assert unwinder.aligned[0] == a.settings and a.bits <= a.common_bits
    offsets = {(c - t) % kostra.Device(plant).n_settings for c, t in zip(a.settings, settings[:4])}
    assert len(offsets) == 1


def test_floor_3_reads_what_the_joined_parts_of_p2v4_left_standing(monkeypatch, tmp_path):
    import kostra_alphabet

    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(kostra_alphabet.lamac, "pull_checkpoint", lambda path: None)
    (tmp_path / "checkpoints").mkdir()
    shard = "k2c23copy4wholernearest_g2-4_B_s8"
    for i, data in enumerate(two_parts(), start=1):
        (tmp_path / "checkpoints" / f"kostra_p2v4_{shard}_{i}of2.json").write_text(json.dumps(data))
    base = kostra.Skeleton(2, "23", "copy", 4, "whole", "vword", 0, group="2-4", reach="nearest")
    assert kostra_alphabet.floor2_standing(base, "kostra_p2v4", 2) == {"vword_e0": {"3|asis_asis_s1_keep"}}
    (tmp_path / "checkpoints" / f"kostra_p2v4_{shard}_2of2.json").unlink()
    with pytest.raises(SystemExit):
        kostra_alphabet.floor2_standing(base, "kostra_p2v4", 2)


def test_floor_3_rows_after_p2v4_read_every_ring_2_shard(monkeypatch, tmp_path):
    import kostra_alphabet

    jobs = tmp_path / "v4.txt"
    grid = "--steps 0 3 --seams seamnone --nulls 19"
    jobs.write_text(
        "# header\nkostra_p2v4: --job kostra_p2v4_check_s8 --ring 2 --cut 23 --family copy --out 4 --emit whole --reach nearest --group 2-4 --form B --check "
        + grid
        + "\n"
        + "".join(
            f"kostra_p2v4: --job kostra_p2v4_k2c23copy3wholernearest_g2-4_A_s8_{i}of2 --ring 2 --cut 23 --family copy --out 3 --emit whole --reach nearest --group 2-4 --form A {grid} --part {i}/2\n"
            for i in (1, 2)
        )
        + f"kostra_p2v4: --job kostra_p2v4_k4c23copy3wholernearest_g2-4_A_s8_1of2 --ring 4 --cut 23 --family copy --out 3 --emit whole --reach nearest --group 2-4 --form A {grid} --part 1/2\n"
    )
    monkeypatch.setattr(sieve, "JOBS", jobs)
    monkeypatch.setattr(kostra_alphabet, "V4_JOBS", tmp_path / "p3v4.txt")
    kostra_alphabet.write_v4_jobs()

    rows = (tmp_path / "p3v4.txt").read_text().splitlines()[1:]
    assert rows[0].split()[2] == "kostra_p3v4_check_nearest_s8" and " --check " in rows[0]
    assert len(rows) == 1 + len(kostra_alphabet.LANGS)
    copy = [r for r in rows if "copy3whole" in r]
    assert all(" --floor2 kostra_p2v4 --floor2-parts 2 " in r and r.endswith("--align description") for r in copy)
    assert copy[0].split()[2] == "kostra_p3v4_latin_k2c23copy3wholernearest_g2-4_A_s8" and " --form A " in copy[0]
    assert not any(" --part " in r or " --steps" in r for r in rows)
    families = __import__("lamac_dashboard")
    assert {families.family_of_name(r.split()[2]) for r in rows[1:]} == {"kostra_p3v4_s8_g24"}
    assert families.family_of_name(rows[0].split()[2]) == "kostra_p3v4_check"
