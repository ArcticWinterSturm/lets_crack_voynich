"""
Verify the sieve checkpoints a collect-results run fetched: is each one the finished work of its job line?

For every "<job>: saved N records, acked" line of a collect output the job line is looked up by its --job name in
the job files (sieve_pool_*_jobs.txt), and checkpoints/<job>.json must be finished, of the line's space, measure,
alphabet, key and work (--l2x-shards of --shards, --units, or --shard of --shards), carry no top-level error key and
hold as many records as were saved and as the line asks for: one a class unit (--units), one a core of the named
shards (sieve_pool.Space.shard; l2u over 11 263 shards has 107 or 108 cores a shard, so l2u3 cut jobs of 3 shards
hold 323 or 324 records, merge jobs of 4 shards 431 or 432, the last job of a single shard 108). The n<k> at the end
of the name must be the count of shards or units of its line. Names that are not sieve_pool jobs are skipped.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/verify_collect.py pool/collect_1026_0927.txt
(a bare collect_1026_0927.txt is looked up in pool/ too)
"""

from __future__ import annotations

import re
import sys
import json
import shlex
import argparse
import collections
from pathlib import Path
from dataclasses import field
from dataclasses import dataclass

sys.path.insert(0, str(Path(__file__).resolve().parent))

import pool_outputs
import sieve_axes as sx
import sieve_pool as sp

SAVED = re.compile(r"^(\S+): saved (\d+) records, acked$")
JOB_NAME = re.compile(r"--job (\S+)\s*$")
FAMILY = re.compile(r"^(.*?)_(?:[a-z]\d[\d_]*(?:n\d+)?|\d+of\d+)$")
CHECKPOINT_DEFAULTS = {"measure": 1, "alphabet": "fold", "key": "drawn", "space": "l2xd"}


def main() -> bool:
    p = argparse.ArgumentParser(description="Verify the sieve checkpoints fetched by collect-results against their job lines.")
    p.add_argument("collect", type=Path, help="collect-results output (pool/collect_*.txt)")
    p.add_argument("--jobs", nargs="+", type=Path, default=None, help="job files (default: sieve_pool_*_jobs.txt here)")
    p.add_argument("--checkpoints", type=Path, default=Path("checkpoints"))
    args = p.parse_args()

    saved, skipped = read_collect(args.collect if args.collect.exists() else pool_outputs.find(args.collect.name))
    jobs = find_job_lines(args.jobs or sorted(Path().glob("sieve_pool_*_jobs.txt")), set(saved))
    verdicts = [verify(name, n, jobs.get(name), args.checkpoints) for name, n in saved.items()]
    print_report(verdicts, skipped)
    return all(not v.problems for v in verdicts)


def read_collect(path: Path) -> tuple[dict[str, int], list[str]]:
    """The sieve_pool jobs of a collect output with their saved record counts, and the other names saved."""
    saved: dict[str, int] = {}
    skipped: list[str] = []
    for line in path.read_text().splitlines():
        m = SAVED.match(line.strip())
        if not m:
            continue
        if m[1].startswith("sieve_pool_"):
            saved[m[1]] = int(m[2])
        else:
            skipped.append(m[1])
    return saved, skipped


@dataclass(frozen=True)
class JobLine:
    space: str
    measure: int
    alphabet: str
    key: str
    shards: int
    shard: int
    l2x_shards: str | None
    units: str | None

    @property
    def mode(self) -> str:
        if self.units:
            return "units"
        return "l2x-shards" if self.l2x_shards else "shard"

    def count(self) -> int:
        """Shards or units of the line: what the n<k> at the end of the job name counts."""
        if self.units:
            return len(self.units.split(","))
        return len(self.l2x_shards.split(",")) if self.l2x_shards else 1

    def expected_records(self) -> int:
        """sieve_pool.run_l2xd: one record a unit or a core of the shards; run: one a core of the shard."""
        if self.units:
            return self.count()
        space = sp.space_of(self.space)
        shards = [int(s) for s in self.l2x_shards.split(",")] if self.l2x_shards else [self.shard]
        return sum(len(space.shard(s, self.shards)) for s in shards)

    def work_problems(self, checkpoint: dict) -> list[str]:
        """Where the work the checkpoint was made for differs from the line's."""
        if self.units:
            wanted = {"units": self.units}
        elif self.l2x_shards:
            wanted = {"l2x_shards": self.l2x_shards, "shards": self.shards}
        else:
            wanted = {"shard": self.shard, "shards": self.shards}
        wanted |= {"space": self.space, "measure": self.measure, "alphabet": self.alphabet, "key": self.key}
        got = {k: checkpoint.get(k, CHECKPOINT_DEFAULTS.get(k)) for k in wanted}
        return [f"{k} {got[k]!r} != line {wanted[k]!r}" for k in wanted if got[k] != wanted[k]]


def run_line_parser() -> argparse.ArgumentParser:
    """The options of sieve_pool run that say what a job does, with sieve_pool's defaults."""
    p = argparse.ArgumentParser(add_help=False)
    p.add_argument("--space", default="l2")
    p.add_argument("--measure", type=int, default=sx.MEASURE)
    p.add_argument("--alphabet", default="fold")
    p.add_argument("--key", default="drawn")
    p.add_argument("--shards", type=int, default=1)
    p.add_argument("--shard", type=int, default=0)
    p.add_argument("--l2x-shards", default=None)
    p.add_argument("--units", default=None)
    return p


def find_job_lines(files: list[Path], wanted: set[str]) -> dict[str, JobLine]:
    """The run lines of the wanted job names, from the job files; one name with two different lines is an error."""
    parser = run_line_parser()
    found: dict[str, JobLine] = {}
    for path in files:
        with path.open() as f:
            for line in f:
                m = JOB_NAME.search(line)
                if not m or m[1] not in wanted or "sieve_pool: run " not in line:
                    continue

                a, _ = parser.parse_known_args(shlex.split(line.split("sieve_pool: run ", 1)[1]))
                job = JobLine(a.space, a.measure, a.alphabet, a.key, a.shards, a.shard, a.l2x_shards, a.units)
                if found.setdefault(m[1], job) != job:
                    raise ValueError(f"{m[1]}: two different job lines ({path})")
    return found


@dataclass
class Verdict:
    name: str
    mode: str
    records: int
    expected: int | None
    problems: list[str] = field(default_factory=list)
    record_error_keys: collections.Counter = field(default_factory=collections.Counter)

    @property
    def family(self) -> str:
        m = FAMILY.match(self.name)
        return m[1] if m else self.name


def verify(name: str, saved: int, job: JobLine | None, checkpoints: Path) -> Verdict:
    if job is None:
        return Verdict(name, "?", saved, None, ["no job line"])

    expected = job.expected_records()
    verdict = Verdict(name, job.mode, saved, expected)
    suffix = re.search(r"n(\d+)$", name)
    if suffix and int(suffix[1]) != job.count():
        verdict.problems.append(f"name says n{suffix[1]}, line has {job.count()}")

    path = checkpoints / f"{name}.json"
    if not path.exists():
        verdict.problems.append("no checkpoint")
        return verdict

    d = json.loads(path.read_text())
    records = d.get("records", [])
    verdict.records = len(records)
    if d.get("finished") is not True:
        verdict.problems.append(f"finished {d.get('finished')!r}")
    verdict.problems += job.work_problems(d)
    verdict.problems += [f"error key {k!r}" for k in d if "err" in k.lower()]
    if len(records) != saved:
        verdict.problems.append(f"{len(records)} records, collect saved {saved}")
    if len(records) != expected:
        verdict.problems.append(f"{len(records)} records, line asks for {expected}")
    for r in records:
        verdict.record_error_keys.update(k for k in r if "err" in k.lower() or "fail" in k.lower())
    return verdict


def print_report(verdicts: list[Verdict], skipped: list[str]) -> None:
    groups = collections.Counter((v.family, v.mode, v.records, not v.problems) for v in verdicts)
    for (family, mode, records, ok), n in sorted(groups.items()):
        print(f"{family}  {mode}  {records} records  {'ok' if ok else 'BAD'}: {n}")

    error_keys = sum((v.record_error_keys for v in verdicts), collections.Counter())
    print(f"record error keys: {dict(error_keys)}")
    bad = [v for v in verdicts if v.problems]
    for v in bad:
        print(f"BAD {v.name}: {'; '.join(v.problems)}")
    print(f"skipped (not sieve_pool jobs): {len(skipped)} {skipped[:10]}")
    print(f"ok {len(verdicts) - len(bad)}/{len(verdicts)}")


if __name__ == "__main__":
    try:
        sys.exit(0 if main() else 1)
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        sys.exit(1)
