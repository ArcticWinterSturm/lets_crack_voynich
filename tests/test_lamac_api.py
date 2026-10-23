import lamac_api

HRUBA = "hruba: --shard 3 --shards 480 --lang ofr"
SITO_12 = "sito: --shard 7 --shards 600 --lang ofr --cuts 23+12 --tag v2"
SITO_34 = "sito: --shard 8 --shards 600 --lang ofr --cuts 23+34 --tag v2"
SITO_23 = "sito: --shard 9 --shards 600 --lang ofr --cuts 23 --tag v2"
STATEFUL = "sito: --shard 1 --shards 10 --lang ofr --cuts 23 --tag stateful"


class FakeQueue:
    """The job queue in memory: messages are visible or in flight; peek reads, take_batch and take_all take, ack deletes any."""

    def __init__(self, messages: list[tuple[str, str, bool]], skip: list[str] = ()):
        self.messages = {f"r{i}": {"topic": topic, "line": line, "in_flight": in_flight} for i, (topic, line, in_flight) in enumerate(messages)}
        self.skip = list(skip)
        self.taken, self.acked, self.put_backs = [], [], []

    def clone(self):
        return self

    def stats(self):
        return {"topics": {m["topic"]: {} for m in self.messages.values()}}

    def priority(self):
        return {"topics": ["sito"], "pomalu": [], "skip": self.skip}

    def peek(self, amount, topic=None):
        return [{"receipt": r, "topic": m["topic"], "content_str": m["line"]} for r, m in self.messages.items() if not m["in_flight"] and m["topic"] == topic][:amount]

    def take_batch(self, topic, amount=50):
        return self.take_all(topic)[:amount]

    def take_all(self, topic):
        taken = [(r, m["line"]) for r, m in self.messages.items() if not m["in_flight"] and m["topic"] == topic]
        for r, _ in taken:
            self.messages[r]["in_flight"] = True
            self.taken.append(r)
        return taken

    def put_back(self, receipt):
        self.messages[receipt]["in_flight"] = False
        self.put_backs.append(receipt)
        return True

    def ack(self, receipt):
        self.acked.append(receipt)
        return self.messages.pop(receipt, None) is not None

    def lines(self):
        return sorted((m["topic"], m["line"], m["in_flight"]) for m in self.messages.values())


def queue() -> FakeQueue:
    return FakeQueue(
        [
            ("skipped", HRUBA, False),
            ("skipped", SITO_12, False),
            ("sito", SITO_34, False),
            ("sito", SITO_23, False),
            ("sito", STATEFUL, False),
            ("sito", "sito: --shard 5 --shards 600 --lang ofr --cuts 23+12 --tag v2", True),
            ("test", "hruba: --shard 4 --shards 480 --lang ofr", False),
        ],
        skip=["hruba_", "sito_7of600_ofr_c23-", "sito_1of10"],
    )


PATTERNS = ["hruba_", r"re:^sito_\d+of600_ofr_c23-(12|34)_v2"]


def test_purge_deletes_only_the_matching_waiting_jobs_and_puts_the_rest_back(capsys):
    api = queue()
    lamac_api.show_purge(api, PATTERNS, None, delete=True)

    assert api.lines() == sorted(
        [
            ("sito", STATEFUL, False),
            ("sito", SITO_23, False),
            ("sito", "sito: --shard 5 --shards 600 --lang ofr --cuts 23+12 --tag v2", True),
            ("test", "hruba: --shard 4 --shards 480 --lang ofr", False),
        ]
    )
    assert sorted(api.put_backs) == ["r3", "r4"]
    out = capsys.readouterr().out
    assert "deleted 3, put back 2" in out
    assert "scripts/lamac_api.py priority --skip hruba_ sito_1of10\n" in out


def test_a_job_in_flight_is_never_taken_nor_acked():
    api = queue()
    lamac_api.show_purge(api, PATTERNS, None, delete=True)

    assert "r5" not in api.taken and "r5" not in api.acked


def test_dry_run_takes_and_deletes_nothing(capsys):
    api = queue()
    before = api.lines()
    lamac_api.show_purge(api, PATTERNS, None, delete=False)

    assert api.lines() == before and api.taken == [] and api.acked == []
    out = capsys.readouterr().out
    assert "3 waiting jobs match (dry run" in out
    assert "hruba_*of480_ofr (topic skipped)" in out
    assert "sito_*of600_ofr_c23-34_v2_m3 (topic sito)" in out


def test_regex_matches_from_the_start_and_prefix_is_a_prefix():
    matches = lamac_api.name_matcher(PATTERNS)

    assert matches("sito_7of600_ofr_c23-12_v2") and matches("sito_8of600_ofr_c23-34_v2")
    assert not matches("sito_9of600_ofr_c23_v2")
    assert not matches("sito_1of10_ofr_c23_stateful")
    assert not matches("xsito_7of600_ofr_c23-12_v2")
    assert matches("hruba_3of480_ofr") and not matches("solver_hruba_")


def test_a_topic_given_by_hand_takes_any_message_in_it():
    api = queue()
    lamac_api.show_purge(api, ["hruba_"], ["test"], delete=True)

    assert [line for _, line, _ in api.lines() if line.startswith("hruba")] == [HRUBA]


class FakeKv:
    """The store's keys in memory, for the deploy's counter and its pruning; tarballs are never read."""

    def __init__(self, kv: dict, machines: dict | None = None, commands: dict | None = None):
        self.kv, self._machines, self._commands = kv, machines or {}, commands or {}
        self.read, self.deleted = [], []

    def kv_get(self, key):
        self.read.append(key)
        return self.kv.get(key)

    def kv_put(self, key, value, ttl=None):
        self.kv[key] = value

    def kv_keys(self, prefix):
        return [key for key in self.kv if key.startswith(prefix)]

    def kv_delete(self, key):
        self.deleted.append(key)
        self.kv.pop(key, None)

    def machines(self):
        return self._machines

    def commands(self):
        return self._commands


def test_every_deploy_takes_the_next_number():
    api = FakeKv({})
    assert [lamac_api.Api.next_seq(api) for _ in range(3)] == [1, 2, 3]
    assert api.kv["voynich/code/seq"] == 3


def test_bundles_to_drop_keeps_the_newest_by_number_and_the_protected():
    seqs = {"20261017T100000Z-a": 1, "20261017T110000Z-b": 2, "20261017T120000Z-c": 3, "20261017T130000Z-d": 4, "20261015T000000Z-old": None, "20261016T000000Z-older": None}
    assert lamac_api.bundles_to_drop(seqs, set()) == ["20261017T100000Z-a", "20261016T000000Z-older", "20261015T000000Z-old"]
    assert lamac_api.bundles_to_drop(seqs, {"20261017T100000Z-a", "20261015T000000Z-old"}) == ["20261016T000000Z-older"]
    assert lamac_api.bundles_to_drop({"x": None, "y": None}, set()) == []


def test_prune_deletes_old_bundles_key_by_key_and_spares_what_machines_still_name():
    kv = {"voynich/code/current": "v5", "voynich/code/seq": 5}
    for n in range(1, 6):
        kv[f"voynich/code/v{n}"] = b"tarball"
        kv[f"voynich/code/v{n}/manifest"] = {"version": f"v{n}", "seq": n}
    api = FakeKv(kv, machines={"t14": {"version": "v1"}}, commands={"vps": {"command": "deploy", "version": "v2"}, "rpi5": {"command": "pause"}})
    assert lamac_api.prune_bundles(api) == []
    assert sorted(api.kv) == sorted(kv)
    api = FakeKv(kv, machines={"t14": {"version": "v1"}})
    assert lamac_api.prune_bundles(api) == ["v2"]
    assert api.deleted == ["voynich/code/v2", "voynich/code/v2/manifest"]
    assert "voynich/code/current" in api.kv and "voynich/code/seq" in api.kv
    assert not any(key.endswith(("v1", "v2", "v3", "v4", "v5")) for key in api.read)
