"""
The tests of tests/test_move_pool_outputs.py that ran archived modules, moved out in phase 1b of the refactor (frozen, not collected).
"""

import sys
import lamac_api
import pool_outputs
import verify_collect


def test_collect_output_is_saved_in_the_pool_and_verify_collect_finds_a_bare_name(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    path = lamac_api.save_collect_output(["hruba_0of100_x: saved 5 records, acked"])
    assert path.parent == pool_outputs.POOL and path.name.startswith("collect_")
    lamac_api.save_collect_output(["try_x: output saved to try/try_x.txt, acked"])
    assert len(path.read_text().splitlines()) == 2

    monkeypatch.setattr(sys, "argv", ["verify_collect.py", path.name])
    assert verify_collect.main()
    assert "skipped (not sieve_pool jobs): 1 ['hruba_0of100_x']" in capsys.readouterr().out
