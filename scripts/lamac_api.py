"""
The breaker machines' client of rfox_api (api.rfox.eu, RemoteFox's personal REST API): the SQS-like queue that
hands out jobs, and the key-value store that holds who runs what. Credentials come from
~/.config/voynich/rfox_api.toml (url, basic_user, basic_password, token, host), written by lamac_api_setup.py;
the file never enters the synced tree.

Queue  `voynich_lamac`: one message = one job line (the arguments of the breaker, as in lamac_fronta/*.job);
       topic `hruba` for brute-force shards (only machines with the tables file ask for it), `cpu` otherwise.
       `voynich/priorita` in the store says in which order the runners ask the topics and which families are
       slow (topic `pomalu`, taken last); `lamac_api.py priorita sito cpu hruba_v2 hruba pomalu --pomalu teorie_`.
       Messages have timeout 0: a taken job never comes back by itself; the runner that took it acks it when
       the job is finished, puts it back when the job was killed (by hand, by the kernel), and any runner puts
       back a job whose heartbeat in the store is gone (the machine died).
Results `voynich_lamac_vysledky`: every finished job lands here (name, line, host, time, final status); the
       assistant reads the queue now and then, verifies the result, writes it up (FAKTA, EXPERIMENTY, ZMENY) and
       acks the message; the runner that finished it already took the next job, nothing waits for the write-up.
DLQ    `voynich_lamac_dlq`: a job that died on a traceback goes here as JSON (job line, name, host, time, exit
       code, tail of its .err) and leaves the main queue, so a bug does not loop through the machines; the
       assistant reads it with `lamac_api.py dlq` now and then, fixes the cause and `dlq-retry <receipt>` sends
       the job back into the queue.
Store  `voynich/inflight/<job>` = {"receipt", "host", "pid", "started"} while a job runs somewhere;
       `voynich/heartbeat/<job>` = time, with a TTL, refreshed by the runner every round;
       `voynich/status/<job>` = {"host", "time", "text"}: the job's status file, TTL a day, so the overview
       reads it without a synced folder or ssh;
       `voynich/machine/<host>` = {"time", "slots", "running", "available_mb"}, TTL two minutes: which machines
       are alive right now, so the overview shows an idle machine and misses a dead one;
       `voynich/checkpoint/<job>` = the checkpoint gzipped, TTL 30 days, refreshed with every save: a machine
       that takes a job over starts from it, and what nobody touches for a month disappears by itself. The
       jobs write their status and their checkpoints HERE, not to local files (RemoteFox 14 Oct: the API is
       atomic, two processes never overwrite each other there, and the machines' disks are spared); a local
       checkpoint file is written only when a phase ends, and the run output stays local.
Control `voynich/command/<host>` = {"id", "command", "job", "time"}: one pending order for that machine's runner,
       which reads it every round and answers in `voynich/command_ack/<host>` (RemoteFox 14 Oct: "abys mohla
       prostě poslat t14, že se má drainnout, restartovat a načíst novej kód"). Commands: `drain` (stop every
       job cleanly, put the messages back, leave the pool), `restart` (the runner re-executes itself with the
       same arguments, so it runs the code the synced tree holds now; its jobs go on and are adopted), `stop <job>`
       (SIGTERM to that job: checkpoint saved, message back into the queue).

Run from anywhere; a quick check:
python scripts/lamac_api.py stats
python scripts/lamac_api.py add "teorie: --open 2 --out 13 --state pageline --lang ofr --sample 6 --moves 300000"
python scripts/lamac_api.py add --file jobs.txt
python scripts/lamac_api.py list-inflight
python scripts/lamac_api.py dlq            (what died on a traceback)
python scripts/lamac_api.py dlq-retry <receipt>
python scripts/lamac_api.py vysledky        (finished jobs waiting to be verified and written up)
python scripts/lamac_api.py vysledek-hotovo <receipt>
python scripts/lamac_api.py command t14 restart        (also: drain, stop <job>)
python scripts/lamac_api.py commands                   (pending orders and the last answers)
"""

from __future__ import annotations

import os
import sys
import json
import time
import gzip
import base64
import socket
import tomllib
import argparse
import threading
import http.client
import urllib.error
import urllib.parse
from pathlib import Path
from dataclasses import field
from dataclasses import dataclass

QUEUE = "voynich_lamac"
DLQ = "voynich_lamac_dlq"
RESULTS = "voynich_lamac_vysledky"
CONFIG = Path.home() / ".config" / "voynich" / "rfox_api.toml"
HEARTBEAT_TTL = 900
REQUEST_TIMEOUT = 60
DEFAULT_TOPICS = ["cpu", "hruba", "hruba_v2", "sito", "pomalu"]
MACHINE_TTL = 120
STATUS_TTL = 86400
CHECKPOINT_TTL = 30 * 86400
COMMAND_TTL = 86400
COMMANDS = ("drain", "restart", "stop")


def main() -> None:
    args = parse_args()
    api = Api.from_config()
    if args.command == "stats":
        print(json.dumps(api.stats(), ensure_ascii=False))
    elif args.command == "add":
        lines = [line.strip() for line in Path(args.file).read_text().splitlines()] if args.file else [args.line]
        lines = [line for line in lines if line and not line.startswith("#")]
        receipts = api.add_jobs(lines, args.topic)
        for line, receipt in zip(lines, receipts):
            print(f"{receipt}  {line}")
    elif args.command == "list-inflight":
        for job, info in sorted(api.inflight().items()):
            beat = api.heartbeat(job)
            print(f"{job:40} {info.get('host', '?'):12} od {info.get('started', '?')}  tep {'před ' + str(round((time.time() - beat) / 60)) + ' min' if beat else 'žádný'}")
    elif args.command == "create-queue":
        print(api.create_queue())
    elif args.command == "dlq":
        dead = api.dead_letters()
        print(f"v DLQ {len(dead)} úloh" + ("" if dead else ", nic k opravě"))
        for receipt, info in dead:
            print(f"\n{receipt}  {info.get('name', '?')} @{info.get('host', '?')} {info.get('time', '?')}  kód {info.get('code', '?')}\n   {info.get('line', '')}\n   " + "\n   ".join(info.get("traceback", "").strip().splitlines()[-6:]))
    elif args.command == "dlq-retry":
        print(api.retry_dead_letter(args.receipt))
    elif args.command == "vysledky":
        done = api.results()
        print(f"hotových úloh k zápisu {len(done)}" + ("" if done else ", nic nového"))
        for receipt, info in done:
            print(f"\n{receipt}  {info.get('name', '?')} @{info.get('host', '?')} {info.get('time', '?')}\n   {info.get('line', '')}\n   " + "\n   ".join(info.get("status", "").strip().splitlines()[-4:]))
    elif args.command == "vysledek-hotovo":
        api.result_done(args.receipt)
        print("odškrtnuto")
    elif args.command == "priorita":
        if args.topics:
            api.set_priority(args.topics, args.pomalu)
        pr = api.priority()
        print("pořadí topiců: " + ", ".join(pr["topics"]) + (f"   pomalu (až když nic jiného není): {', '.join(pr['pomalu'])}" if pr.get("pomalu") else "   pomalu: nic"))
    elif args.command == "command":
        order = api.send_command(args.host, args.order, args.job)
        print(f"{args.host}: {describe_order(order)} sent ({order['id']}); the runner answers within a round, see `commands`")
    elif args.command == "commands":
        pending, acks = api.commands(), api.command_acks()
        for host in sorted(set(pending) | set(acks)):
            if host in pending:
                print(f"{host:12} pending: {describe_order(pending[host])} since {pending[host].get('time', '?')}")
            if host in acks:
                print(f"{host:12} answered: {describe_order(acks[host])} at {acks[host].get('time', '?')}: {acks[host].get('text', '')}")
        if not pending and not acks:
            print("no orders pending, no answers kept")


def describe_order(order: dict) -> str:
    return order.get("command", "?") + (f" {order['job']}" if order.get("job") else "")


def machine_name(path: Path = CONFIG) -> str:
    """How this machine calls itself in heartbeats, in-flight records and the statuses of its jobs: `host` of the
    config, the hostname only without one (15 Oct 2026: a borrowed box called itself debian)."""
    if path.exists():
        host = tomllib.loads(path.read_text()).get("host")
        if host:
            return host
    return socket.gethostname()


@dataclass(frozen=True)
class Api:
    url: str
    basic: str
    token: str
    host: str
    link: list = field(default_factory=list, compare=False, repr=False)

    @classmethod
    def from_config_or_none(cls, path: Path = CONFIG) -> Api | None:
        """The client when this machine has credentials, else None: jobs run the same without the store.
        VOYNICH_OFFLINE=1 (the tests) means None as well."""
        if os.environ.get("VOYNICH_OFFLINE") or not path.exists():
            return None
        return cls.from_config(path)

    @classmethod
    def from_config(cls, path: Path = CONFIG) -> Api:
        if not path.exists():
            raise FileNotFoundError(f"{path}: run scripts/lamac_api_setup.py first")
        cfg = tomllib.loads(path.read_text())
        basic = base64.b64encode(f"{cfg['basic_user']}:{cfg['basic_password']}".encode()).decode()
        return cls(cfg["url"].rstrip("/"), basic, cfg["token"], machine_name(path))

    def call(self, method: str, path: str, body: dict | list | bytes | None = None, content_type: str = "application/json") -> object:
        data = body if isinstance(body, bytes) or body is None else json.dumps(body, ensure_ascii=False).encode()
        text = self.request(method, path, data, content_type).decode()
        return json.loads(text) if text else None

    def request(self, method: str, path: str, body: bytes | None = None, content_type: str = "application/json") -> bytes:
        """
        One request over a connection kept open between calls: a TLS handshake per call was most of what the
        API's server did (15 Oct 2026, 87 requests a second from the breakers). A connection the server closed
        meanwhile is opened again and the request repeated once, for the idempotent methods only. An answer of
        400 and up raises HTTPError as urllib did, so the callers' 404 handling stays.
        """
        headers = {"Authorization": f"Basic {self.basic}", "X-API-Key": self.token, "Content-Type": content_type}
        base = urllib.parse.urlsplit(self.url)
        for attempt in (1, 2):
            connection = self.connection(base)
            try:
                connection.request(method, base.path + path, body=body, headers=headers)
                response = connection.getresponse()
                data = response.read()
            except (http.client.HTTPException, OSError):
                self.link.clear()
                if attempt == 2 or method == "POST":
                    raise
                continue
            if response.status >= 400:
                raise urllib.error.HTTPError(self.url + path, response.status, response.reason, response.headers, None)
            return data
        raise AssertionError("unreachable")

    def connection(self, base: urllib.parse.SplitResult) -> http.client.HTTPConnection:
        """The open connection of this client (one per Api instance; a thread takes its own instance)."""
        if not self.link:
            make = http.client.HTTPSConnection if base.scheme == "https" else http.client.HTTPConnection
            self.link.append(make(base.hostname, base.port, timeout=REQUEST_TIMEOUT))
        return self.link[0]

    def create_queue(self) -> object:
        existing = self.call("GET", "/queue/sqs/")
        made = []
        for name in (QUEUE, DLQ, RESULTS):
            if name not in existing:
                made.append(self.call("POST", "/queue/sqs/", {"name": name, "default_timeout": 0}))
        return made or {"existed": [QUEUE, DLQ]}

    def stats(self) -> dict:
        return self.call("GET", f"/queue/sqs/{QUEUE}/stats")

    def queue_counts(self) -> dict[str, int]:
        """{"ceka", "bezi", "vysledky", "dlq"}: what waits, what runs, what is finished and unread, what died."""
        q = self.call("GET", f"/queue/sqs/{QUEUE}/stats")
        return {"ceka": q["visible"], "bezi": q["in_flight"], "vysledky": self.call("GET", f"/queue/sqs/{RESULTS}/stats")["visible"], "dlq": self.call("GET", f"/queue/sqs/{DLQ}/stats")["visible"]}

    def add_jobs(self, lines: list[str], topic: str | None = None) -> list[str]:
        messages = [{"content": line, "topic": (topic or topic_of(line)), "timeout": 0} for line in lines]
        return self.call("POST", f"/queue/sqs/{QUEUE}/messages", messages)["receipts"]

    def take_job(self, topic: str) -> tuple[str, str] | None:
        """(receipt, job line) of the next visible job of the topic, or None."""
        msg = self.call("GET", f"/queue/sqs/{QUEUE}/message?topic={topic}")
        if not msg:
            return None
        return msg["receipt"], msg["content_str"].strip()

    def ack(self, receipt: str) -> bool:
        """False when the queue no longer holds the receipt (already acked or put back): nothing to do."""
        return self._settle("DELETE", f"/queue/sqs/{QUEUE}/message/{receipt}")

    def put_back(self, receipt: str) -> bool:
        return self._settle("POST", f"/queue/sqs/{QUEUE}/message/{receipt}/put_back")

    def _settle(self, method: str, path: str) -> bool:
        try:
            self.call(method, path)
        except urllib.error.HTTPError as error:
            if error.code == 404:
                return False
            raise
        return True

    def dead_letter(self, name: str, line: str, code: int, traceback: str) -> str:
        """The job into the DLQ with everything needed to read why; returns the DLQ receipt."""
        body = {"name": name, "line": line, "host": self.host, "time": time.strftime("%Y-%m-%dT%H:%M:%S"), "code": code, "traceback": traceback[-4000:]}
        return self.call("POST", f"/queue/sqs/{DLQ}/messages", [{"content": json.dumps(body, ensure_ascii=False), "topic": topic_of(line), "timeout": 0}])["receipts"][0]

    def post_result(self, name: str, line: str, status: str) -> str:
        """A finished job into the results queue: the assistant reads these, verifies, writes up, then acks."""
        body = {"name": name, "line": line, "host": self.host, "time": time.strftime("%Y-%m-%dT%H:%M:%S"), "status": status[-3000:]}
        return self.call("POST", f"/queue/sqs/{RESULTS}/messages", [{"content": json.dumps(body, ensure_ascii=False), "topic": "", "timeout": 0}])["receipts"][0]

    def results(self) -> list[tuple[str, dict]]:
        """Every message of the results queue, read and put straight back."""
        return self._read_all(RESULTS)

    def result_done(self, receipt: str) -> None:
        """A result written up: its message leaves the results queue."""
        self._read_all(RESULTS, keep=False)
        self.call("DELETE", f"/queue/sqs/{RESULTS}/message/{receipt}")

    def _read_all(self, queue: str, keep: bool = True) -> list[tuple[str, dict]]:
        taken = []
        while True:
            msgs = self.call("GET", f"/queue/sqs/{queue}/messages?amount=50") or []
            if not msgs:
                break
            taken.extend(msgs)
        if keep:
            for msg in taken:
                self.call("POST", f"/queue/sqs/{queue}/message/{msg['receipt']}/put_back")
        return [(m["receipt"], json.loads(m["content_str"])) for m in taken]

    def dead_letters(self) -> list[tuple[str, dict]]:
        """Every message of the DLQ, read and put straight back, so reading changes nothing."""
        taken = []
        while True:
            msgs = self.call("GET", f"/queue/sqs/{DLQ}/messages?amount=50") or []
            if not msgs:
                break
            taken.extend(msgs)
        for msg in taken:
            self.put_back_dlq(msg["receipt"])
        return [(m["receipt"], json.loads(m["content_str"])) for m in taken]

    def put_back_dlq(self, receipt: str) -> None:
        self.call("POST", f"/queue/sqs/{DLQ}/message/{receipt}/put_back")

    def retry_dead_letter(self, receipt: str) -> str:
        """The job of a DLQ message back into the queue; the DLQ message is gone, the others go back."""
        taken = self._read_all(DLQ, keep=False)
        target = next((info for r, info in taken if r == receipt), None)
        for r, _ in taken:
            if r != receipt:
                self.put_back_dlq(r)
        if target is None:
            raise ValueError(f"receipt {receipt} v DLQ není")
        new = self.add_jobs([target["line"]])[0]
        self.call("DELETE", f"/queue/sqs/{DLQ}/message/{receipt}")
        return f"{target['name']} znovu ve frontě ({new})"

    def kv_get(self, key: str) -> object:
        try:
            return self.call("GET", f"/kv/{key}")
        except urllib.error.HTTPError as error:
            if error.code == 404:
                return None
            raise

    def kv_get_bytes(self, key: str) -> bytes | None:
        try:
            return self.request("GET", f"/kv/{key}")
        except urllib.error.HTTPError as error:
            if error.code == 404:
                return None
            raise

    def kv_put_bytes(self, key: str, data: bytes, content_type: str, ttl: int | None = None) -> None:
        query = f"?ttl={ttl}" if ttl else ""
        self.call("PUT", f"/kv/{key}{query}", data, content_type)

    def kv_put(self, key: str, value: object, ttl: int | None = None) -> None:
        query = f"?ttl={ttl}" if ttl else ""
        self.call("PUT", f"/kv/{key}{query}", json.dumps(value, ensure_ascii=False).encode(), "application/json")

    def kv_delete(self, key: str) -> None:
        try:
            self.call("DELETE", f"/kv/{key}")
        except urllib.error.HTTPError as error:
            if error.code != 404:
                raise

    def kv_keys(self, prefix: str) -> list[str]:
        return self.call("GET", f"/kv/?prefix={prefix}")

    def mark_inflight(self, job: str, receipt: str, pid: int, started: str) -> None:
        self.kv_put(f"voynich/inflight/{job}", {"receipt": receipt, "host": self.host, "pid": pid, "started": started})
        self.beat(job)

    def priority(self) -> dict:
        """{"topics": [...], "pomalu": [family prefixes]}: in which order every runner asks the queue, and which
        families go to the topic `pomalu` that runners take only when nothing else is there. Set with
        `lamac_api.py priorita`; the default when nothing is set."""
        value = self.kv_get("voynich/priorita")
        return value if isinstance(value, dict) and "topics" in value else {"topics": DEFAULT_TOPICS, "pomalu": []}

    def set_priority(self, topics: list[str], pomalu: list[str]) -> None:
        self.kv_put("voynich/priorita", {"topics": topics, "pomalu": pomalu, "time": time.strftime("%Y-%m-%dT%H:%M:%S")})

    def requeue_as(self, receipt: str, line: str, topic: str) -> str:
        """The job line under another topic; the message held under `receipt` leaves the queue."""
        new = self.call("POST", f"/queue/sqs/{QUEUE}/messages", [{"content": line, "topic": topic, "timeout": 0}])["receipts"][0]
        self.ack(receipt)
        return new

    def machine_beat(self, slots: int, running: int, available_mb: int, all_cores: bool) -> None:
        """Every runner, every round: the machine is alive, how many jobs it runs and how much memory it has."""
        self.kv_put(f"voynich/machine/{self.host}", {"time": time.time(), "slots": slots, "running": running, "available_mb": available_mb, "all_cores": all_cores}, ttl=MACHINE_TTL)

    def machines(self) -> dict[str, dict]:
        prefix = "voynich/machine/"
        return {key[len(prefix):]: self.kv_get(key) for key in self.kv_keys(prefix)}

    def beat(self, job: str) -> None:
        self.kv_put(f"voynich/heartbeat/{job}", time.time(), ttl=HEARTBEAT_TTL)

    def heartbeat(self, job: str) -> float | None:
        value = self.kv_get(f"voynich/heartbeat/{job}")
        return float(value) if value is not None else None

    def inflight(self) -> dict[str, dict]:
        """Jobs some runner holds; a key that vanished between the listing and the read is left out."""
        prefix = "voynich/inflight/"
        found = {}
        for key in self.kv_keys(prefix):
            info = self.kv_get(key)
            if isinstance(info, dict) and "receipt" in info:
                found[key[len(prefix):]] = info
        return found

    def clear_inflight(self, job: str) -> None:
        self.kv_delete(f"voynich/inflight/{job}")
        self.kv_delete(f"voynich/heartbeat/{job}")

    def put_status(self, job: str, text: str) -> None:
        self.kv_put(f"voynich/status/{job}", {"host": self.host, "time": time.time(), "text": text}, ttl=STATUS_TTL)

    def statuses(self) -> dict[str, dict]:
        prefix = "voynich/status/"
        return {key[len(prefix):]: self.kv_get(key) for key in self.kv_keys(prefix)}

    def put_checkpoint(self, job: str, path: Path) -> None:
        self.put_checkpoint_bytes(job, path.read_bytes())

    def put_checkpoint_bytes(self, job: str, data: bytes) -> None:
        self.kv_put_bytes(f"voynich/checkpoint/{job}", gzip.compress(data), "application/gzip", ttl=CHECKPOINT_TTL)

    def checkpoint_state(self, job: str) -> dict | None:
        data = self.fetch_checkpoint(job)
        if data is None:
            return None
        try:
            return json.loads(data)
        except ValueError:
            return None

    def checkpoint_finished(self, job: str) -> bool:
        state = self.checkpoint_state(job)
        return bool(state and state.get("finished"))

    def held_by_me(self, job: str, started_at: str) -> tuple[str, str, str] | None:
        """(host, pid, started) of another live holder of the job that started before `started_at`, else None:
        the job itself asks this before every save and gives up when there is one."""
        info = self.kv_get(f"voynich/inflight/{job}")
        if not isinstance(info, dict) or (info.get("host") == self.host and str(info.get("pid")) == str(os.getpid())):
            return None
        if self.heartbeat(job) is None or not info.get("started") or info["started"] >= started_at:
            return None
        return info.get("host", "?"), str(info.get("pid", "?")), info["started"]

    def fetch_checkpoint(self, job: str) -> bytes | None:
        data = self.kv_get_bytes(f"voynich/checkpoint/{job}")
        return gzip.decompress(data) if data else None

    def checkpoint_jobs(self) -> list[str]:
        prefix = "voynich/checkpoint/"
        return [key[len(prefix):] for key in self.kv_keys(prefix)]

    def sync_checkpoints_to(self, folder: Path, skip: set[str] = frozenset()) -> list[str]:
        """Every checkpoint of the store that got further than the local file (or has none) is written into
        the folder; the names written are returned. The overview runs this, so it needs no synced folder."""
        written = []
        for job in self.checkpoint_jobs():
            if job in skip:
                continue
            remote = self.fetch_checkpoint(job)
            if remote is None:
                continue
            path = folder / f"{job}.json"
            try:
                local = json.loads(path.read_text()) if path.exists() else None
                remote_state = json.loads(remote)
            except ValueError:
                continue
            if local is None or checkpoint_progress(remote_state) > checkpoint_progress(local):
                tmp = path.with_suffix(".tmp")
                tmp.write_bytes(remote)
                tmp.replace(path)
                written.append(job)
        return written

    def send_command(self, host: str, command: str, job: str | None = None) -> dict:
        """One pending order for the runner of `host`; a newer order replaces an older unanswered one."""
        if command not in COMMANDS:
            raise ValueError(f"unknown command {command!r}; one of {', '.join(COMMANDS)}")
        if (command == "stop") != bool(job):
            raise ValueError("`stop` needs the job name, the other commands take none")
        order = {"id": f"{host}-{int(time.time())}", "command": command, "job": job, "time": time.strftime("%Y-%m-%dT%H:%M:%S")}
        self.kv_put(f"voynich/command/{host}", order, ttl=COMMAND_TTL)
        return order

    def command(self) -> dict | None:
        """The order pending for this machine, if any."""
        value = self.kv_get(f"voynich/command/{self.host}")
        return value if isinstance(value, dict) and "command" in value else None

    def ack_command(self, order: dict, text: str) -> None:
        """The order is done (or refused): the answer stays a day, the order goes."""
        self.kv_put(f"voynich/command_ack/{self.host}", {**order, "text": text, "time": time.strftime("%Y-%m-%dT%H:%M:%S")}, ttl=COMMAND_TTL)
        self.kv_delete(f"voynich/command/{self.host}")

    def commands(self) -> dict[str, dict]:
        prefix = "voynich/command/"
        return {key[len(prefix):]: self.kv_get(key) for key in self.kv_keys(prefix)}

    def command_acks(self) -> dict[str, dict]:
        prefix = "voynich/command_ack/"
        return {key[len(prefix):]: self.kv_get(key) for key in self.kv_keys(prefix)}

    def forget_job(self, job: str) -> None:
        """Written up and put aside: nothing of it stays in the store."""
        for key in (f"voynich/checkpoint/{job}", f"voynich/status/{job}", f"voynich/inflight/{job}", f"voynich/heartbeat/{job}"):
            self.kv_delete(key)


def checkpoint_progress(state: dict) -> tuple[int, int]:
    """How far a checkpoint got: (finished phases, move of the running one), or (programs, 0) for a brute-force
    shard; a finished one beats everything."""
    if state.get("finished"):
        return (10**9, 0)
    if "records" in state:
        return (len(state["records"]), 0)
    phase = state.get("phase") or {}
    return (len(state.get("done", {})), int(phase.get("move", 0)))


def topic_of(line: str) -> str:
    """`cpu` for everything but brute-force shards; those need a tables file: `hruba` the first-round file
    (VOYNICH_TABLES), `hruba_<tag>` the file of a tagged round (VOYNICH_TABLES_<TAG>, e.g. v2)."""
    if line.startswith("sito:"):
        return "sito"
    if not line.startswith("hruba:"):
        return "cpu"
    words = line.split()
    return f"hruba_{words[words.index('--tag') + 1]}" if "--tag" in words else "hruba"


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="command", required=True)
    sub.add_parser("stats")
    sub.add_parser("create-queue")
    sub.add_parser("list-inflight")
    sub.add_parser("dlq")
    pr = sub.add_parser("priorita", help="show or set the order of topics every runner asks in, and the families that go slow")
    pr.add_argument("topics", nargs="*", help="e.g. sito cpu hruba_v2 hruba pomalu")
    pr.add_argument("--pomalu", nargs="*", default=[], help="family prefixes taken only when nothing else waits, e.g. teorie_")
    sub.add_parser("vysledky")
    done = sub.add_parser("vysledek-hotovo")
    done.add_argument("receipt")
    retry = sub.add_parser("dlq-retry")
    retry.add_argument("receipt")
    c = sub.add_parser("command", help="an order for one machine's runner: drain, restart (re-exec with the current code), stop <job>")
    c.add_argument("host")
    c.add_argument("order", choices=list(COMMANDS))
    c.add_argument("job", nargs="?", default=None)
    sub.add_parser("commands", help="pending orders and the last answers of the runners")
    a = sub.add_parser("add")
    a.add_argument("line", nargs="?", default=None)
    a.add_argument("--file", default=None, help="one job line per file line, # comments skipped")
    a.add_argument("--topic", default=None, help="force the topic (e.g. `test`: taken first when `priorita test …` says so) instead of deriving it from the line")
    args = p.parse_args()
    if args.command == "add" and not (args.line or args.file):
        p.error("add needs a job line or --file")
    return args


if __name__ == "__main__":
    main()
