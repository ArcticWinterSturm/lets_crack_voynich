import numpy as np
from box.wheel import readback
import geo_readback_floor as fl


def test_readable_mask_leaves_out_the_glyph_machines():
    mask = fl.readable()
    assert mask.sum() == sum(1 for m in readback.MACHINES if m.batch.piece != "glyph")
    assert all(m.batch.piece != "glyph" for m, keep in zip(readback.MACHINES, mask) if keep)


def test_measure_scores_the_true_machine_and_the_floor():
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
    values = fl.measure((found, truth, 10.0, 50.0), None)
    assert values["true rank"] == 1 and values["first in unit"] == 1 and values["same but unit"] == 1
    assert values["best"] == truth.describe()
    assert abs(values["above floor"] - (values["excess"] - 60.0)) < 1e-9
    beside = fl.measure_unreadable((found, None, 0.0, 0.0), None)
    assert beside["G"] > 900
