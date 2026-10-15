"""
Re-split the coarse brute-force shards of a language (hruba_<j>of<M>_<lang>, days long) into fine ones
(hruba_<k>of<N>_<lang>, about an hour each) that every machine takes in parallel (RemoteFox 15 Oct 2026: hour-sized
pieces). Program i of the list belongs to fine shard i % N; since N is a multiple of every coarse M, the fine shard k
draws only from coarse shard k % M, and every record already annealed is carried over, so nothing runs twice.

--fresh   starts the brute force of the language over (15 Oct 2026: the coarse records were annealed with a defective
          drop quota and must not be carried over): no records read, no fine checkpoint written. Dry, it lists the
          coarse checkpoints it would archive and the fine lines it would add; with --queue it acks every visible
          coarse message of the language (the runners are stopped, nothing is in flight), adds the fine messages and
          archives the coarse checkpoints (store, checkpoints/, zpracovano/) as zpracovano/resplit_<name>.json.
Seeded    (without --fresh) carries the coarse records over:
Dry run   reads every coarse checkpoint of the language (the store's, or the local one when it got further), maps
          each record's program to its line in the list of programs, writes the fine checkpoints into the store and
          into data/checkpoints/, and prints what it found. The coarse jobs keep running; harmless until the fine
          messages exist.
--queue   first retires the coarse jobs: `stop` to the runner holding each (one order per machine at a time, a newer
          order would replace an unanswered one), while the queue is swept every few seconds so a message that comes
          back is acked before a runner takes it again; a coarse job relaunched elsewhere meanwhile is stopped again.
          Only then are the checkpoints read (so the records saved at the stop count), the fine checkpoints
          written, the fine messages added (the coarse line with --shard/--shards replaced, everything else kept),
          and the coarse checkpoints put aside as checkpoints/zpracovano/resplit_<name>.json, out of the globs of
          the overview and the ranking, so no record counts twice.

Run from data/:
PYTHONPATH=../scripts python ../scripts/lamac_hruba_resplit.py --lang latin italianmed ofr --fresh [--queue]
PYTHONPATH=../scripts python ../scripts/lamac_hruba_resplit.py --lang latin italianmed [--shards 480] [--queue]
"""

from __future__ import annotations

import re
import sys
import json
import time
import shlex
import argparse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lamac_sito as sito  # noqa: E402
import lamac_prehled as prehled  # noqa: E402
from lamac_api import Api  # noqa: E402
from lamac_api import checkpoint_progress  # noqa: E402

SWEEP_SECONDS = 2
RETIRE_TIMEOUT = 1200


def main() -> None:
    args = parse_args()
    api = Api.from_config()
    coarse = {lang: coarse_names(api, lang, args.shards) for lang in args.lang}
    if args.fresh:
        start_fresh(api, coarse, args.shards, args.queue)
        return

    index = program_index(sito.programs_file(args.programs))
    templates = retire_coarse(api, coarse) if args.queue else {}
    for lang in args.lang:
        resplit_language(api, lang, coarse[lang], index, args.shards, templates.get(lang), args.queue)


def start_fresh(api: Api, coarse: dict[str, list[str]], shards: int, queue: bool) -> None:
    """Every visible coarse message acked, the fine messages added, the coarse checkpoints archived; dry without
    `queue`: only what would happen is printed."""
    templates: dict[str, str] = {}
    for name, line in (sweep_queue(api, set(coarse), shards) if queue else {}).items():
        templates.setdefault(lang_of(name), line)
    for lang, names in coarse.items():
        template = templates.get(lang)
        lines = [fine_line(template or f"hruba: --shard 0 --shards {shards} --lang {lang}", k, shards) for k in range(shards)]
        print(f"{lang}: coarse checkpoints to archive {len(names)} ({', '.join(names) or 'none'})")
        if not queue:
            print(f"{lang}: would add {len(lines)} messages, e.g. {lines[0]!r} ... {lines[-1]!r} (the line of an acked coarse message serves as the template when there is one)")
            continue
        api.add_jobs(lines, "hruba")
        print(f"{lang}: added {len(lines)} messages, e.g. {lines[0]!r} ... {lines[-1]!r}" + ("" if template else " (no coarse message acked, default line used)"))
        for name in names:
            set_aside_coarse(name, api)


def program_index(path: Path) -> dict[str, int]:
    """Program name (as the job writes it into its records) -> line of the list, the order of the shard split."""
    return {str(prog): i for i, prog in enumerate(sito.read_programs(path, 0, 1))}


def coarse_names(api: Api, lang: str, shards: int) -> list[str]:
    """Every untagged brute-force shard of the language split other than into `shards`, in the store, in
    checkpoints/ or put aside in zpracovano/ (a finished round, ofr)."""
    pattern = re.compile(rf"hruba_(\d+)of(\d+)_{lang}$")
    local = [*checkpoints_dir().glob(f"hruba_*_{lang}.json"), *(checkpoints_dir() / "zpracovano").glob(f"hruba_*_{lang}.json")]
    names = set(api.checkpoint_jobs()) | {p.stem for p in local}
    found = sorted((name for name in names if (m := pattern.match(name)) and int(m.group(2)) != shards), key=shard_of)
    for name in found:
        m = pattern.match(name)
        if shards % int(m.group(2)):
            raise ValueError(f"{name}: {shards} fine shards is not a multiple of {m.group(2)}")
    return found


def retire_coarse(api: Api, coarse: dict[str, list[str]]) -> dict[str, str]:
    """
    Every coarse job stopped and its message acked; returns the first acked line per language (the template of
    the fine lines). Fails loud after RETIRE_TIMEOUT, naming what is left; whatever was acked stays acked, the
    checkpoints are untouched, so a rerun goes on from there.
    """
    names = {name: lang for lang, group in coarse.items() for name in group}
    acked: dict[str, str] = {}
    asked: set[tuple[str, str, str]] = set()
    deadline = time.time() + RETIRE_TIMEOUT
    while set(acked) != set(names):
        if time.time() > deadline:
            raise ValueError(f"coarse jobs not retired in {RETIRE_TIMEOUT} s: {', '.join(sorted(set(names) - set(acked)))}")
        acked.update(sweep_queue(api, set(coarse), 0, set(names) - set(acked)))
        for job, info in sorted(api.inflight().items()):
            if job not in names or job in acked:
                continue
            holder = (job, info.get("host", "?"), info.get("started", ""))
            if holder in asked or api.kv_get(f"voynich/command/{holder[1]}") is not None:
                continue
            api.send_command(holder[1], "stop", job)
            asked.add(holder)
            print(f"{job}: stop sent to {holder[1]}", flush=True)
        time.sleep(SWEEP_SECONDS)

    templates = {}
    for name, line in acked.items():
        templates.setdefault(names[name], line)
    return templates


def sweep_queue(api: Api, langs: set[str], shards: int, wanted: set[str] | None = None) -> dict[str, str]:
    """
    Every visible `hruba` message: a coarse one is acked, any other is held until the queue gives nothing more and
    then put back, so the sweep does not see it twice. Coarse means the names in `wanted`, or without them every
    untagged shard of one of `langs` split other than into `shards` (a coarse message whose shard never wrote a
    checkpoint included). Returns {name: line} of the acked messages.
    """
    acked, held = {}, []
    while (taken := api.take_job("hruba")) is not None:
        receipt, line = taken
        name = job_name_of(line)
        m = re.match(r"hruba_\d+of(\d+)_([a-z]+)$", name)
        coarse = name in wanted if wanted is not None else bool(m and m.group(2) in langs and int(m.group(1)) != shards)
        if not coarse:
            held.append(receipt)
            continue
        api.ack(receipt)
        acked[name] = line
        print(f"{name}: message acked ({line})", flush=True)
    for receipt in held:
        api.put_back(receipt)
    return acked


def resplit_language(api: Api, lang: str, coarse: list[str], index: dict[str, int], shards: int, template: str | None, queue: bool) -> None:
    """The fine checkpoints of one language written (and with `queue` the fine messages added and the coarse
    checkpoints put aside); the summary printed."""
    if not coarse:
        print(f"{lang}: no coarse shards, nothing to re-split")
        return

    records, seen = coarse_records(api, coarse)
    fine = distribute(records, index, shards)
    finished = 0
    for k in range(shards):
        expected = len(range(k, len(index), shards))
        state = {"records": fine[k], "finished": len(fine[k]) == expected, "done": {}}
        finished += state["finished"]
        write_checkpoint(api, f"hruba_{k}of{shards}_{lang}", state)
    print(f"{lang}: coarse shards {len(coarse)} ({', '.join(coarse)}), records seen {seen}, distinct programs {len(records)}")
    print(f"{lang}: fine shards written {shards}, already finished {finished}, programs remaining {len(index) - len(records)} of {len(index)}")
    if not queue:
        return

    base = template or f"hruba: --shard 0 --shards {shards} --lang {lang}"
    lines = [fine_line(base, k, shards) for k in range(shards)]
    api.add_jobs(lines, "hruba")
    print(f"{lang}: added {len(lines)} messages, e.g. {lines[0]!r} ... {lines[-1]!r}" + ("" if template else " (no coarse message acked, default line used)"))
    for name in coarse:
        set_aside_coarse(name, api)


def coarse_records(api: Api, coarse: list[str]) -> tuple[list[dict], int]:
    """The records of every coarse shard, each program once (the first record of it); and how many were seen."""
    by_program: dict[str, dict] = {}
    seen = 0
    for name in coarse:
        state = coarse_state(api, name)
        seen += len(state["records"])
        for record in state["records"]:
            by_program.setdefault(record["program"], record)
    return list(by_program.values()), seen


def coarse_state(api: Api, name: str) -> dict:
    """The coarse checkpoint that got further: the store's or the one in data/checkpoints/."""
    remote = api.fetch_checkpoint(name)
    paths = [checkpoints_dir() / f"{name}.json", checkpoints_dir() / "zpracovano" / f"{name}.json"]
    candidates = [json.loads(remote)] if remote is not None else []
    candidates += [json.loads(path.read_text()) for path in paths if path.exists()]
    if not candidates:
        raise ValueError(f"{name}: no checkpoint in the store, in checkpoints/ or in zpracovano/")
    return max(candidates, key=checkpoint_progress)


def distribute(records: list[dict], index: dict[str, int], shards: int) -> list[list[dict]]:
    """Fine shard k gets the records of the programs on lines i with i % shards == k, in the list's order."""
    unknown = [r["program"] for r in records if r["program"] not in index]
    if unknown:
        raise ValueError(f"{len(unknown)} recorded programs are not in the list of programs, e.g. {unknown[:3]}")
    fine: list[list[dict]] = [[] for _ in range(shards)]
    for record in sorted(records, key=lambda r: index[r["program"]]):
        fine[index[record["program"]] % shards].append(record)
    return fine


def write_checkpoint(api: Api, name: str, state: dict) -> None:
    data = json.dumps(state, ensure_ascii=False).encode()
    api.put_checkpoint_bytes(name, data)
    path = checkpoints_dir() / f"{name}.json"
    tmp = path.with_suffix(".tmp")
    tmp.write_bytes(data)
    tmp.replace(path)


def fine_line(line: str, shard: int, shards: int) -> str:
    """The coarse job line with --shard and --shards replaced; every other argument stays as it was."""
    words = shlex.split(line)
    for flag, value in (("--shard", shard), ("--shards", shards)):
        if flag in words:
            words[words.index(flag) + 1] = str(value)
        else:
            words += [flag, str(value)]
    return shlex.join(words)


def set_aside_coarse(name: str, api: Api) -> None:
    """The coarse checkpoint into zpracovano/ and out of the store (the overview's put-aside), renamed to
    resplit_<name>.json so the globs of the overview and the ranking (hruba_*.json) do not count it again; its
    sync-conflict echoes in checkpoints/ go too."""
    prehled.put_aside(name, api)
    aside = checkpoints_dir() / "zpracovano" / f"{name}.json"
    if aside.exists():
        aside.replace(aside.with_name(f"resplit_{name}.json"))
    for echo in checkpoints_dir().glob(f"{name}.sync-conflict-*.json"):
        echo.unlink()


def checkpoints_dir() -> Path:
    return prehled.DATA / "checkpoints"


def job_name_of(line: str) -> str:
    from lamac_queue import job_name

    return job_name(shlex.split(line))


def lang_of(name: str) -> str:
    return re.match(r"hruba_\d+of\d+_([a-z]+)$", name).group(1)


def shard_of(name: str) -> int:
    return int(re.match(r"hruba_(\d+)of", name).group(1))


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--lang", nargs="+", required=True, help="one or more languages; with --queue all are retired in one sweep")
    p.add_argument("--shards", type=int, default=480, help="fine shards per language, a multiple of every coarse split")
    p.add_argument("--programs", default=None, help="jsonl of programs; when missing here, VOYNICH_PROGRAMS or wheel_programs_list.jsonl in data/")
    p.add_argument("--fresh", action="store_true", help="start over: no record carried over; with --queue ack the coarse messages, add the fine ones, archive the coarse")
    p.add_argument("--queue", action="store_true", help="also stop the coarse jobs, ack their messages, add the fine ones and put the coarse checkpoints aside")
    return p.parse_args()


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
