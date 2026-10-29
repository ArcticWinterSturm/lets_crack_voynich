"""
wheel_vm_power: the plain text comes from what the Latin model never read, a draw reads when the winner clears 0.3
and twice chance, every job line runs wheel_vm_power under its own name, the search resumes from its checkpoint, and
the merge counts the power per phase and refuses checkpoints of another rule.
"""

import json
import shlex
import random
from pathlib import Path

import numpy as np
import pytest

import lamac_queue
import wheel_vm as vm
from box.plaintext import latin17
from box.wheel import readback
import wheel_vm_power as power
import wheel_vm_power_merge as merge
from box import report
from box import control


class Flat:
    def p(self, unit: str) -> float:
        return 0.05


@pytest.fixture(scope="module")
def world():
    rng = np.random.default_rng(4)
    bigram = rng.random((17, 17)) + 0.05
    bigram /= bigram.sum(1, keepdims=True)
    unigram = rng.random(17) + 0.05
    unigram /= unigram.sum()
    lm = latin17.LatinModel(np.log2(unigram), np.log2(bigram), ((1, 0.2), (2, 0.3), (3, 0.3), (5, 0.2)), 1000, 1)
    return readback.World(lm, Flat(), readback.WheelTable.real(), None)


def test_the_lines_after_the_model_stopped_reading():
    lines = [[0, 1], [2, 3], [4, 5], [6, 7, 8]]
    assert power.lines_after(lines, 5) == [[6, 7, 8]]
    assert power.lines_after(lines, 4) == [[4, 5], [6, 7, 8]]
    assert power.lines_after(lines, 100) == []


def test_a_draw_reads_over_the_share_and_twice_chance():
    assert power.reads(0.3, 0.15)
    assert not power.reads(0.3, 0.16)
    assert not power.reads(0.29, 0.0)
    assert power.moved_plain([(1,), (2,), (3,), (4,), (5,), (6,), (7,), (8,)]) == [(8,), (1,), (2,), (3,), (4,), (5,), (6,), (7,)]


def test_every_job_line_runs_wheel_vm_power_under_its_own_name():
    lines = (Path(__file__).resolve().parent.parent / "data" / "wheel_vm_power_jobs.txt").read_text().splitlines()
    assert lines == power.job_lines()
    names = []
    for line in lines:
        job = shlex.split(line)
        assert lamac_queue.SCRIPTS[job[0]] == "wheel_vm_power.py"
        names.append(lamac_queue.job_name(job))
        assert names[-1] == job[job.index("--job") + 1]
    assert len(names) == len(set(names)) == len(power.SEEDS) * sum(power.SHARDS.values())


def test_the_seeds_of_the_phases_differ():
    seeds = {power.draw_seed(phase, seed) for phase in power.PHASE_LIST for seed in power.SEEDS}
    assert len(seeds) == len(power.SEEDS) * len(power.PHASE_LIST)


def row(phase: str, seed: int, back: float, chance: float, ceiling: float = 0.4, z: float = 9.0) -> dict:
    return {"phase": phase, "seed": seed, "text": "t", "changed": "-", "live": 9720, "true rank": 1, "raw rank": 2, "ties": 0, "programs": 3, "winner is true": 1, "twin": 0, "distance": 0, "winner back": back, "chance": chance, "reads": int(power.reads(back, chance)), "true back": back, "start right": 1, "ceiling": ceiling, "ceiling chance": 0.05, "winner z far": z, "redraws": 0}


def test_the_merge_counts_the_power_per_phase():
    rows = [row("A", 1, 0.5, 0.1), row("A", 2, 0.1, 0.1, z=1.0), row("B", 1, 0.35, 0.2)]
    text = "\n".join(merge.summary(rows))
    assert "phase A: 2 draws" in text and "POWER 1/2 = 0.50" in text and "guard: the winner's z over the far programs >= sqrt(2 ln N) of the whole phase in 1/2" in text
    assert "phase B: 1 draws" in text and "POWER 0/1 = 0.00" in text
    assert "phase all: 3 draws" in text and "POWER 1/3 = 0.33" in text
    lo, hi = merge.wilson(0, 20)
    assert lo == 0.0 and 0.1 < hi < 0.2


def shard(seed: int, k: int, shards: int, rule: control.Rule, finished: bool = True) -> dict:
    run = control.Control("wheel_vm_power", rule, power.measure, seed=power.draw_seed("A", seed), script=power.__file__)
    return {
        "registration": run.sha,
        "rule sha256": json.dumps(rule.as_dict(), sort_keys=True),
        "script sha256": run.registration["script sha256"],
        "measure sha256": run.registration["measure sha256"],
        "header": run.header(),
        "phase": "A",
        "seed": seed,
        "shard": k,
        "shards": shards,
        "programs": 4,
        "fingerprint": "f",
        "ranked": {str(i): [float(i), 0, 0, [0, 0, 0, 0], []] for i in range(k, 4, shards)},
        "finished": finished,
    }


def test_the_merge_puts_the_shards_of_a_draw_together_and_refuses_another_rule(tmp_path):
    paths = []
    for seed, k, shards, finished in ((1, 0, 2, True), (1, 1, 2, True), (2, 0, 2, True), (3, 0, 1, False)):
        paths.append(tmp_path / f"{seed}_{k}.json")
        paths[-1].write_text(json.dumps(shard(seed, k, shards, power.RULE, finished)))
    draws, skipped, _ = merge.load([str(p) for p in paths])
    assert list(draws) == [("A", 1)]
    assert sorted(k for s in draws[("A", 1)] for k in s["ranked"]) == ["0", "1", "2", "3"]
    assert len(skipped) == 2 and any("unfinished" in x for x in skipped) and any("shards [0] of 2" in x for x in skipped)

    printout = tmp_path / "try.txt"
    record = shard(1, 0, 2, power.RULE)
    printout.write_text(record.pop("header") + "\n" + power.RECORD + json.dumps(record) + "\n")
    assert merge.read_record(printout)["ranked"] == record["ranked"]

    other = control.Rule(holds="reads >= 1", checks=(), power=None, show=power.RULE.show, prediction="another")
    paths[1].write_text(json.dumps(shard(1, 1, 2, other)))
    with pytest.raises(ValueError, match="rule sha256"):
        merge.load([str(p) for p in paths])


@pytest.mark.integration
def test_the_plain_text_is_what_the_latin_model_never_read():
    seen = 0
    for text in power.sources.corpora.texts("latin"):
        whole = sum(len(latin17.fold("".join(w))) for w in power.sources.corpora.words("latin", tokenizer="model", only=text.name))
        if text.name != latin17.PLANT_TEXT:
            seen += whole - sum(map(len, power.unseen_lines(text.name)))
    assert seen == latin17.LatinModel.trained(latin17.PLANT_TEXT).letters

    name, line, plain = power.draw_plain(random.Random(3))
    assert len(plain) == power.PLAIN_LETTERS
    assert plain == [c for x in power.unseen_lines(name)[line:] for c in x][: power.PLAIN_LETTERS]


@pytest.mark.integration
def test_the_search_resumes_from_its_checkpoint_and_the_cipher_reads_back(world):
    page = readback.Page.of_f66r()
    pool = power.live_programs("A")
    rng = random.Random(5)
    axes = pool[321]
    plain = [rng.randrange(17) for _ in range(6 * page.size)]
    setting = power.Setting(rng.randrange(17), [rng.randrange(68) for _ in page.lines], [rng.randrange(1, 4) for _ in page.words])
    written, taken = power.encrypt(world, page, axes, setting, plain, rng, control.PlantSpec(phi=0.0, errors=0.0, foreign=0.0))
    programs = [axes, pool[0], pool[5000]]
    draw = power.Draw("A", "t", 0, plain, axes, setting, written, taken, programs, page.with_lines(readback.laid_out(written, page)), [])

    ranked = {"1": [-1e9, 0.0, 0.0, [0, 0, 0, 0], [0] * len(page.lines)]}
    power.search(world, draw, ranked, report.Progress(None, total=2, done=1), [1, 2])
    power.search(world, draw, ranked, report.Progress(None, total=1), [0])
    out = power.as_ranked(ranked, len(programs))
    assert len(out) == 3 and out[1].excess == -1e9 and set(ranked) == {"0", "1", "2"}
    with pytest.raises(ValueError, match="not ranked"):
        power.as_ranked({"0": ranked["0"]}, 3)

    result = power.read_back(world, draw, out)
    values = power.measure(result, random.Random(0))
    assert values["ceiling"] > 2 * values["ceiling chance"]
    assert values["programs"] == 3 and values["winner is true"] == int(result.winner == 0)
    assert result.winner == vm.by_excess(out)[0]
