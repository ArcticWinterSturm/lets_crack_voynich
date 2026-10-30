import json
import math
import base64

import numpy as np
import pytest

from box import sources
from box.score import floor
from box.wheel import readback
from bruteforcers.geo_readback import geo_readback_floor as fl


def test_readable_mask_leaves_out_the_glyph_machines():
    mask = floor.readable()
    assert mask.sum() == sum(1 for m in readback.MACHINES if m.batch.piece != "glyph")
    assert all(m.batch.piece != "glyph" for m, keep in zip(readback.MACHINES, mask) if keep)


def test_measure_readable_scores_the_true_machine_and_the_floor():
    n = len(readback.MACHINES)
    rng = np.random.default_rng(1)
    nulls = rng.normal(0, 1, (4, n))
    real = rng.normal(0, 1, n)
    truth = fl.TRUE_MACHINES["plant"]
    k = readback.MACHINES.index(truth)
    real[k] += 100
    glyph = next(i for i, m in enumerate(readback.MACHINES) if m.batch.piece == "glyph")
    real[glyph] += 1000
    found = {"real": real, "wheel": nulls}
    values = floor.measure_readable((found, truth, 10.0, 50.0, False), None)
    assert values["true rank"] == 1 and values["first in unit"] == 1 and values["same but unit"] == 1
    assert values["best"] == truth.describe()
    assert abs(values["above floor"] - (values["excess"] - 60.0)) < 1e-9
    beside = floor.measure_unreadable((found, None, 0.0, 0.0, False), None)
    assert beside["G"] > 900


def test_statistic_takes_the_floor_off_the_real_excess_and_holds_each_draw_out():
    nulls = np.array([[0.0, 0.0, 0.0], [1.0, 0.0, 0.0], [0.0, 2.0, 0.0], [0.0, 0.0, 3.0]])
    real = np.array([10.0, 1.0, 1.0])
    stats = floor.statistic(real, nulls, floor=np.array([4.0, 0.0, 0.0]))
    assert stats["G"] == pytest.approx(10.0 - 0.25 - 4.0)
    assert stats["best"] == 0
    assert stats["null G max"] == pytest.approx(3.0)
    assert stats["margin"] == pytest.approx(stats["G"] - 3.0)
    assert stats["rank"] == 1
    assert math.isnan(floor.statistic(real, nulls[:2])["null G max"])


def test_class_power_counts_plants_above_the_threshold_after_their_floor():
    plants = [{"class": 0, "machine": 0, "excess": 100.0}, {"class": 0, "machine": 1, "excess": 100.0}, {"class": 1, "machine": 2, "excess": 10.0}]
    power = floor.class_power(plants, 50.0, np.array([0.0, 60.0, 0.0]))
    assert power == {0: 0.5, 1: 0.0}
    assert math.isnan(floor.floor_at(np.array([1.0]), 5))
    assert [floor.class_word(h, 0.9, 0.8) for h in (True, False, None)] == ["candidate", "no", "?"]
    assert floor.class_word(False, 0.5, 0.8) == "below"


def test_require_sources_refuses_a_checkpoint_of_other_sources():
    floor.require_sources("now.json", sources.fingerprint())
    with pytest.raises(ValueError, match="other sources"):
        floor.require_sources("old.json", dict(sources.fingerprint(), sha256="0" * 64))
    with pytest.raises(ValueError, match="none recorded"):
        floor.require_sources("none.json", None)


def encoded(values, dtype=np.float32) -> str:
    return base64.b64encode(np.asarray(values, dtype=dtype).tobytes()).decode()


def shard(path, batches, real, read, draws):
    searches = {"real": {"scores": encoded(real), "read": encoded(read, np.uint8)}}
    searches |= {f"wheel:{k}": {"scores": encoded(d)} for k, d in enumerate(draws, 1)}
    path.write_text(json.dumps({"batches": batches, "searches": searches}))
    return str(path)


def toy_space(size: int = 4) -> floor.Space:
    return floor.Space(
        name="toy",
        label="toy",
        used_size=lambda limit: size,
        shard_machines=lambda batches: np.array([m for b in batches for m in (2 * b, 2 * b + 1)]),
        machine_at=lambda k: k,
        machine_index=lambda m: m,
        decode=None,
        null_wheel=None,
        timm_data=lambda found, timm_floor: (found, timm_floor),
    )


def test_assemble_joins_shards_into_whole_vectors(tmp_path):
    a = shard(tmp_path / "a.json", [0], [1.0, 2.0], [255, 0], [[0.0, 0.0], [1.0, 1.0], [2.0, 2.0]])
    b = shard(tmp_path / "b.json", [1], [3.0, 4.0], [0, 255], [[0.0, 0.0], [1.0, 1.0], [2.0, 2.0]])
    by_search = {search: {(0, 2, 0): a, (1, 2, 0): b} for search in ("real", "wheel:1", "wheel:2", "wheel:3")}
    found = floor.assemble(toy_space(), "plant", by_search, 0)
    assert found["real"].tolist() == [1.0, 2.0, 3.0, 4.0]
    assert found["read"].tolist() == [1.0, 0.0, 0.0, 1.0]
    assert found["wheel"].shape == (3, 4) and found["wheel"][2].tolist() == [2.0] * 4


def test_assemble_says_none_when_a_shard_is_missing(tmp_path, capsys):
    a = shard(tmp_path / "a.json", [0], [1.0, 2.0], [0, 0], [[0.0, 0.0]] * 3)
    assert floor.assemble(toy_space(), "plant", {"real": {(0, 2, 0): a}}, 0) is None
    assert "toy plant real: 2 machines missing" in capsys.readouterr().out


class Recorder:
    """A box.control.Control stand-in: rows measured by the wave's measure, here only the null G of the wheel family."""

    def candidate(self, name, text, data):
        found, timm_floor = data
        stats = floor.statistic(found["real"], found["wheel"], timm_floor)
        return type("Row", (), {"values": {"G": stats["G"], "null G max wheel": stats["null G max"], "excess": stats["margin"], "above floor": stats["margin"] - 50}})()


def test_anchor_floor_is_the_largest_timm_excess_and_holds_every_seed_out(tmp_path, capsys):
    draws = [[0.0, 0.0], [1.0, 1.0], [2.0, 2.0]]
    timms = {"timm": 0, "timm2": 1}
    searches = {}
    for name, real in (("timm", [5.0, 1.0]), ("timm2", [1.0, 9.0])):
        a = shard(tmp_path / f"{name}_a.json", [0], real, [0, 0], draws)
        b = shard(tmp_path / f"{name}_b.json", [1], real, [0, 0], draws)
        searches[name] = {search: {(0, 2, 0): a, (1, 2, 0): b} for search in ("real", "wheel:1", "wheel:2", "wheel:3")}
    timm_floor, null_max = floor.anchor_floor(Recorder(), toy_space(), searches, 0, timms)
    assert timm_floor.tolist() == [4.0, 8.0, 4.0, 8.0]
    assert len(null_max) == 2
    out = capsys.readouterr().out
    assert "toy timm held out against the other four seeds' floor" in out
    with pytest.raises(ValueError, match="timm3 of toy"):
        floor.anchor_floor(Recorder(), toy_space(), searches, 0, {"timm3": 2})
