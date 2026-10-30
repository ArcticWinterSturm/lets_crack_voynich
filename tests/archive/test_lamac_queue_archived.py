"""
The tests of tests/test_lamac_queue.py that ran archived modules, moved out in phase 1b of the refactor (frozen, not collected).
"""

import time


def test_hruba_status_is_the_shards_progress_not_the_programs(tmp_path, monkeypatch):
    import argparse
    import lamac_view
    import lamac_hruba
    monkeypatch.setenv("VOYNICH_OFFLINE", "1")
    args = argparse.Namespace(checkpoint=tmp_path / "hruba_0of4_latin.json", status_dir=tmp_path)
    records = [{"program": "k1 below sign", "gain": -0.5, "vs_single": -1.2}, {"program": "k2 next whole", "skipped": "málo kusů"}]
    lamac_hruba.write_status(args, 7000, 27964, "k1 above half1", time.time() - 600, 10, records)
    text = (tmp_path / "hruba_0of4_latin.txt").read_text()
    row = lamac_view.Row("hruba_0of4_latin")
    lamac_view.read_progress(row, text)
    assert row.phase_text == "hruba 7001/27964 · k1 above half1"
    assert row.pct == 25.0
    assert 20000 < row.left < 22000
    assert "best so far k1 below sign" in text and row.sieve_meaning.startswith("best so far k1 below sign")
