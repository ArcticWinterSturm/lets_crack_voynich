import json
import itertools
import lamac_prehled as prehled
import wheel_programs as wp
import lamac_hruba_resplit as resplit
from lamac_hruba import shard_programs
from argparse import Namespace


class FakeApi:
    """The store, the in-flight records and the queue in memory; `stop` turns a running job into a visible
    message, as the runner does after the job saved."""

    def __init__(self, checkpoints: dict[str, dict], running: dict[str, str], others: list[str] = ()):
        self.store = {name: json.dumps(state).encode() for name, state in checkpoints.items()}
        self.running = {name: {"receipt": f"r-{name}", "host": "staging", "started": "2026-10-15T13:00:00", "line": line} for name, line in running.items()}
        self.visible = [(f"o{i}", line) for i, line in enumerate(others)]
        self.acked, self.added, self.stops, self.put_backs, self.forgotten = [], [], [], [], []

    def checkpoint_jobs(self):
        return list(self.store)

    def fetch_checkpoint(self, job):
        return self.store.get(job)

    def put_checkpoint_bytes(self, job, data):
        self.store[job] = data

    def inflight(self):
        return {name: dict(info) for name, info in self.running.items()}

    def kv_get(self, key):
        return None

    def send_command(self, host, command, job):
        self.stops.append((host, job))
        info = self.running.pop(job)
        self.visible.append((info["receipt"], info["line"]))

    def take_job(self, topic):
        return self.visible.pop(0) if self.visible else None

    def ack(self, receipt):
        self.acked.append(receipt)

    def put_back(self, receipt):
        self.put_backs.append(receipt)

    def add_jobs(self, lines, topic):
        self.added += lines

    def forget_jobs(self, jobs):
        for job in jobs:
            self.forgotten.append(job)
            self.store.pop(job, None)


def programs_list(path, n):
    programs = list(itertools.islice((wp.Program(s, (m,), e) for s in (1, 2, 3, 4) for m in wp.MOVES for e in wp.EMITS), n))
    path.write_text("".join(json.dumps({"program": str(p), "start": p.start, "path1": p.path1, "emit1": p.emit1, "path2": None, "emit2": None}) + "\n" for p in programs))
    return [str(p) for p in programs]


def test_records_go_to_the_fine_shard_of_their_line_and_lines_keep_their_arguments(tmp_path, monkeypatch):
    monkeypatch.setattr(prehled, "DATA", tmp_path)
    monkeypatch.setattr(resplit, "SWEEP_SECONDS", 0)
    (tmp_path / "checkpoints").mkdir()
    names = programs_list(tmp_path / "list.jsonl", 24)
    index = resplit.program_index(tmp_path / "list.jsonl")
    assert [index[n] for n in names] == list(range(24))

    coarse0 = [{"program": names[i]} for i in (0, 2, 4, 6, 10, 14, 22)]
    coarse1 = [{"program": names[i]} for i in (1, 7, 13, 19)]
    api = FakeApi(
        {"hruba_0of2_xx": {"records": coarse0, "finished": False}, "hruba_1of2_xx": {"records": coarse1 + [coarse1[0]], "finished": False}},
        {"hruba_0of2_xx": "hruba: --shard 0 --shards 2 --lang xx --moves 500", "hruba_1of2_xx": "hruba: --shard 1 --shards 2 --lang xx --moves 500"},
        others=["hruba: --shard 3 --shards 12 --lang ofr"],
    )
    coarse = resplit.coarse_names(api, "xx", 6)
    assert coarse == ["hruba_0of2_xx", "hruba_1of2_xx"]

    templates = resplit.retire_coarse(api, {"xx": coarse})
    assert templates == {"xx": "hruba: --shard 0 --shards 2 --lang xx --moves 500"}
    assert sorted(api.acked) == ["r-hruba_0of2_xx", "r-hruba_1of2_xx"]
    assert api.put_backs == ["o0"]

    resplit.resplit_language(api, "xx", coarse, index, 6, templates["xx"], queue=True)
    fine = {k: json.loads(api.store[f"hruba_{k}of6_xx"]) for k in range(6)}
    assert [r["program"] for r in fine[0]["records"]] == [names[0], names[6]]
    assert [r["program"] for r in fine[1]["records"]] == [names[1], names[7], names[13], names[19]]
    assert [r["program"] for r in fine[4]["records"]] == [names[4], names[10], names[22]]
    assert fine[1]["finished"] and not fine[0]["finished"] and not fine[3]["finished"]
    assert json.loads((tmp_path / "checkpoints" / "hruba_1of6_xx.json").read_text()) == fine[1]
    assert api.added[0] == "hruba: --shard 0 --shards 6 --lang xx --moves 500"
    assert api.added[5] == "hruba: --shard 5 --shards 6 --lang xx --moves 500"
    assert len(api.added) == 6
    assert sorted(api.forgotten) == coarse
    assert (tmp_path / "checkpoints" / "zpracovano" / "resplit_hruba_0of2_xx.json").exists()
    assert not (tmp_path / "checkpoints" / "zpracovano" / "hruba_0of2_xx.json").exists()


def test_brute_force_shard_reads_the_programs_list_by_the_same_split(tmp_path):
    names = programs_list(tmp_path / "list.jsonl", 10)
    args = Namespace(tables=None, programs=str(tmp_path / "list.jsonl"), shard=1, shards=4)
    mine, total = shard_programs(args)
    assert total == 10
    assert [str(p) for p, key in mine] == [names[1], names[5], names[9]]
    assert all(key is None for _, key in mine)


def test_fine_line_adds_missing_shard_arguments():
    assert resplit.fine_line("hruba: --lang latin", 7, 480) == "hruba: --lang latin --shard 7 --shards 480"


def test_fresh_acks_coarse_messages_adds_fine_lines_and_archives_without_seeding(tmp_path, monkeypatch):
    monkeypatch.setattr(prehled, "DATA", tmp_path)
    aside = tmp_path / "checkpoints" / "zpracovano"
    aside.mkdir(parents=True)
    (aside / "hruba_0of2_ofr.json").write_text(json.dumps({"records": [{"program": "k1 · whole"}], "finished": True}))
    (tmp_path / "checkpoints" / "hruba_1of2_ofr.json").write_text(json.dumps({"records": [{"program": "k2 · whole"}], "finished": True}))
    api = FakeApi(
        {"hruba_0of2_xx": {"records": [{"program": "k1 · whole"}], "finished": False}},
        {},
        others=["hruba: --shard 0 --shards 2 --lang xx --moves 500", "hruba: --shard 3 --shards 12 --lang yy", "hruba: --shard 1 --shards 2 --lang xx --moves 500"],
    )
    coarse = {lang: resplit.coarse_names(api, lang, 6) for lang in ("xx", "ofr")}
    assert coarse == {"xx": ["hruba_0of2_xx"], "ofr": ["hruba_0of2_ofr", "hruba_1of2_ofr"]}

    resplit.start_fresh(api, coarse, 6, queue=True)
    assert api.acked == ["o0", "o2"]
    assert api.put_backs == ["o1"]
    assert api.added[:6] == [f"hruba: --shard {k} --shards 6 --lang xx --moves 500" for k in range(6)]
    assert api.added[6:] == [f"hruba: --shard {k} --shards 6 --lang ofr" for k in range(6)]
    assert not any("of6_" in name for name in api.store)
    assert not list((tmp_path / "checkpoints").glob("hruba_*of6_*.json"))
    assert sorted(p.name for p in aside.iterdir()) == ["resplit_hruba_0of2_ofr.json", "resplit_hruba_0of2_xx.json", "resplit_hruba_1of2_ofr.json"]
    assert sorted(api.forgotten) == ["hruba_0of2_ofr", "hruba_0of2_xx", "hruba_1of2_ofr"]


def test_fresh_dry_run_touches_nothing(tmp_path, monkeypatch):
    monkeypatch.setattr(prehled, "DATA", tmp_path)
    (tmp_path / "checkpoints").mkdir()
    api = FakeApi({"hruba_0of2_xx": {"records": [], "finished": False}}, {}, others=["hruba: --shard 0 --shards 2 --lang xx"])
    resplit.start_fresh(api, {"xx": ["hruba_0of2_xx"]}, 6, queue=False)
    assert api.acked == api.added == api.forgotten == []
    assert len(api.visible) == 1
