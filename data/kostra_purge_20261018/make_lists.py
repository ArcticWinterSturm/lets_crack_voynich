"""
Names of waiting jobs to delete from the queue (nothing is deleted here; one peek per topic, names only kept):
  p3_old.txt          every waiting job of the old floor 3 family (name starts with `kostra_p3_`; `kostra_p3v2_` does not match)
  p1_stateless.txt    every waiting floor 1 job (`kostra_p1_`) of a device without state (kostra.steps(Device) of
                      its vword e0 branch gives one step, kostra_alphabet.is_stateless)
  try_p3_silent.txt   the try `try_p3-silent-try_20261018T145622_936437`
and for each the regex batches `<list>_batchNN.re` for `lamac_api.py purge "re:$(cat …)" --topic <topic>`.
The cost of the stateless floor 1 jobs: the minutes `running N min` of the finished floor 1 jobs of stateless devices
in results_log.jsonl (read line by line).

Run from data/: PYTHONPATH=../scripts python kostra_purge_20261018/make_lists.py
"""

import re
import json
import shlex
import statistics
from pathlib import Path

import kostra_alphabet as ka
import kostra_fingerprints as p1
from lamac_api import Api
from lamac_queue import job_name

HERE = Path("kostra_purge_20261018")
TOPICS = ("test", "urgent", "skipped")
TRY_NAME = "try_p3-silent-try_20261018T145622_936437"
BATCH_CHARS = 60_000
RUNNING = re.compile(r"running (\d+) min")


def main() -> None:
    api = Api.from_config()
    stateless_rows = {name_of_row(row) for row in p1.job_lines() if ka.is_stateless(ka.row_branch(row))}
    found = {"p3_old": {}, "p1_stateless": {}, "try_p3_silent": {}}
    for topic in TOPICS:
        messages = api.peek(100_000, topic)
        if len(messages) >= 5000:
            raise ValueError(f"topic {topic}: {len(messages)} messages, the peek may be cut")
        for msg in messages:
            line = (msg["content_str"] or "").strip()
            name = job_name(shlex.split(line)) if line else ""
            if name.startswith("kostra_p3_"):
                found["p3_old"][name] = msg["topic"]
            elif name.startswith("kostra_p1_") and name in stateless_rows:
                found["p1_stateless"][name] = msg["topic"]
            elif name == TRY_NAME:
                found["try_p3_silent"][name] = msg["topic"]

    for group, names in found.items():
        by_topic: dict[str, list[str]] = {}
        for name, topic in names.items():
            by_topic.setdefault(topic, []).append(name)
        (HERE / f"{group}.txt").write_text("".join(f"{n}\n" for n in sorted(names)))
        print(f"{group}: {len(names)} waiting, by topic {{{', '.join(f'{t}: {len(v)}' for t, v in by_topic.items())}}}")
        for topic, members in sorted(by_topic.items()):
            for i, batch in enumerate(batches(sorted(members))):
                path = HERE / f"{group}_{topic}_batch{i:02}.re"
                path.write_text("^(" + "|".join(re.escape(n) for n in batch) + ")$")
                print(f'   scripts/lamac_api.py purge "re:$(cat data/{path})" --topic {topic}    # {len(batch)} names')

    minutes = finished_minutes(stateless_rows)
    if minutes:
        median = statistics.median(minutes)
        print(f"finished stateless floor 1 jobs in results_log: {len(minutes)}, running min median {median:.0f}, mean {statistics.mean(minutes):.0f}")
        print(f"   waiting stateless floor 1: {len(found['p1_stateless'])} x mean = {len(found['p1_stateless']) * statistics.mean(minutes) / 60:.0f} core-h")


def name_of_row(row: str) -> str:
    return row.split(" --job ")[1].split()[0]


def batches(names: list[str]) -> list[list[str]]:
    out, size = [[]], 0
    for name in names:
        if size + len(name) > BATCH_CHARS:
            out.append([])
            size = 0
        out[-1].append(name)
        size += len(name) + 1
    return out


def finished_minutes(names: set[str]) -> list[int]:
    """`running N min` of the last result of every finished job named in names."""
    last: dict[str, int] = {}
    with open("results_log.jsonl") as f:
        for line in f:
            if '"kostra_p1_' not in line:
                continue
            record = json.loads(line)
            m = RUNNING.search(record.get("status") or "")
            if record.get("name") in names and m:
                last[record["name"]] = int(m.group(1))
    return list(last.values())


if __name__ == "__main__":
    main()
