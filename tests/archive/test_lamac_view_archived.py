"""
The tests of tests/test_lamac_view.py that ran archived modules, moved out in phase 1b of the refactor (frozen, not collected).
"""

import lamac_hruba_rank as rank


def test_rank_histogram_and_verdicts():
    assert rank.histogram([-1.3, -1.2, -0.4, 0.0]).startswith("−1 │█")
    assert rank.verdict({"gain": 0.5, "vs_single": 0.35}) == "velmi dobrý"
    assert rank.verdict({"gain": 0.5, "vs_single": -0.5}) == "špatný"
    assert rank.overall_verdict([], []) == "zatím nic prožíháno"
    bad = [{"gain": 0.3, "vs_single": -0.5}]
    assert rank.overall_verdict(bad, []).startswith("žádná naděje")
    good = [{"gain": 0.5, "vs_single": 0.4}]
    assert rank.overall_verdict(good, good).startswith("JE CO ČÍST")
    weak = [{"gain": 0.1, "vs_single": 0.05}]
    assert rank.overall_verdict(weak, weak).startswith("slabé")


def test_rank_shard_state_and_host_come_from_the_store_statuses():
    import time
    fresh = {"time": time.time() - 60, "text": "hruba_0of4_latin @rpi5  hruba 1/2 x  0%"}
    old = {"time": time.time() - 3600, "text": "hruba_1of4_latin @rfoxstaging  hruba 1/2 x  0%"}
    assert rank.shard_state({"finished": True}, None) == "hotovo"
    assert rank.shard_state({}, fresh) == "běží"
    assert rank.shard_state({}, old) == "stojí"
    assert rank.shard_state({}, None) == "stojí"
    assert rank.shard_host(fresh) == "rpi5"
    assert rank.shard_host(None) == ""
