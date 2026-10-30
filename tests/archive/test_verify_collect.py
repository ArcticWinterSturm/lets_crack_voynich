import json
from pathlib import Path

import pytest

import verify_collect as vc

JOB_FILES = [Path("sieve_pool_l2u3_cut_jobs.txt"), Path("sieve_pool_l2u3merge_cut_jobs.txt")]
EXPECTED = {
    "sieve_pool_l2u3_cut_s0n3": 323,
    "sieve_pool_l2u3_cut_s3n3": 324,
    "sieve_pool_l2u3_cut_s11262n1": 108,
    "sieve_pool_l2u3_cut_c2_97_0n3": 3,
    "sieve_pool_l2u3_cut_f28_64n60": 60,
    "sieve_pool_l2u3merge_cut_s0n4": 431,
    "sieve_pool_l2u3merge_cut_s992n4": 432,
    "sieve_pool_l2u3merge_cut_c19_94_44n8": 8,
}


@pytest.fixture(scope="module")
def jobs() -> dict[str, vc.JobLine]:
    return vc.find_job_lines(JOB_FILES, set(EXPECTED))


def test_expected_records_from_the_job_line(jobs):
    assert {name: job.expected_records() for name, job in jobs.items()} == EXPECTED


def test_real_checkpoints_verify(jobs):
    names = [n for n in EXPECTED if (Path("checkpoints") / f"{n}.json").exists()]
    if not names:
        pytest.skip("no local checkpoints")
    for name in names:
        v = vc.verify(name, EXPECTED[name], jobs[name], Path("checkpoints"))
        assert v.problems == [], name


def checkpoint_of(job: vc.JobLine, records: int, **over) -> dict:
    d = {"space": job.space, "l2x_shards": job.l2x_shards, "shards": job.shards, "readback": "cut", "measure": job.measure, "records": [{"i": i} for i in range(records)], "finished": True}
    return d | over


def test_wrong_checkpoints_are_bad(jobs, tmp_path):
    name = "sieve_pool_l2u3_cut_s11262n1"
    job = jobs[name]
    cases = {
        "short": (checkpoint_of(job, 107), 107, ["107 records, line asks for 108"]),
        "unsaved": (checkpoint_of(job, 108), 107, ["108 records, collect saved 107"]),
        "unfinished": (checkpoint_of(job, 108, finished=False), 108, ["finished False"]),
        "merge": (checkpoint_of(job, 108, alphabet="merge"), 108, ["alphabet 'merge' != line 'fold'"]),
        "other shard": (checkpoint_of(job, 108, l2x_shards="11261"), 108, ["l2x_shards '11261' != line '11262'"]),
        "error": (checkpoint_of(job, 108, error="boom"), 108, ["error key 'error'"]),
    }
    for case, (d, saved, problems) in cases.items():
        (tmp_path / f"{name}.json").write_text(json.dumps(d))
        assert vc.verify(name, saved, job, tmp_path).problems == problems, case


def test_name_count_and_missing_line(jobs, tmp_path):
    job = jobs["sieve_pool_l2u3_cut_s3n3"]
    assert vc.verify("sieve_pool_l2u3_cut_s3n2", 324, job, tmp_path).problems == ["name says n2, line has 3", "no checkpoint"]
    assert vc.verify("sieve_pool_l2u3_cut_s5n3", 324, None, tmp_path).problems == ["no job line"]


def test_read_collect(tmp_path):
    path = tmp_path / "collect.txt"
    path.write_text("batch ack: one by one\nsieve_pool_l2u3_cut_s0n3: saved 323 records, acked\nhruba_0of100_x: saved 5 records, acked\n")
    assert vc.read_collect(path) == ({"sieve_pool_l2u3_cut_s0n3": 323}, ["hruba_0of100_x"])


def test_family():
    assert vc.Verdict("sieve_pool_l2u3merge_cut_c19_94_44n8", "units", 8, 8).family == "sieve_pool_l2u3merge_cut"
    assert vc.Verdict("sieve_pool_l2u3_cut_s11262n1", "l2x-shards", 108, 108).family == "sieve_pool_l2u3_cut"
    assert vc.Verdict("sieve_pool_l2x_cut_12of36040", "shard", 1, 1).family == "sieve_pool_l2x_cut"
