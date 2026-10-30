"""
The memory of a pool job: its peak measured from /proc, its family (the jobs that take about the same memory) and
the estimate a runner admits it with (lamac_queue.Runner.need_mb; README.md beside this file).

    tree_memory_mb(pid)     (VmRSS, VmHWM) of a job's process tree in MB: what it holds now, its high-water mark
    family(name)            the job's memory family: shard and piece starred (`geo_readback3d_3aq_power_qq_05` ->
                            `geo_readback3d_3aq_power_qq_N`)
    relative_key(family)    the same program and role in any wave (`geo_readback3*_3aq_power_qq_N`)
    inherited_mb(family, stored)
                            the largest peak among the stored families of its relatives
    estimate(...)           what the runner admits a job with

Until 30 Oct 2026 a wave job's family was its whole name with the shard (`_05`), so every shard was a new family
and started at MEM_DEFAULT_MB (600 MB) while the waves' jobs held 160 to 2760 MB (the store on 30 Oct: 4578 wave
families, the power of 3d up to 2764 MB); a new wave started on its default and was stopped on the 4 GB machines.
Now the shard is starred, and a family not yet trusted inherits its relatives' peak times RELATIVE_MARGIN: the same
role of the same program in another wave took a median 1.11 and at the 90th percentile 1.41 times its relative's
peak (324 roles seen in two waves or more, 30 Oct). Relatives are only the same role of the same program: never
another family's peak otherwise (20 Oct 2026: the brute force's memory followed its language's corpus, 155 MB
latin to 1150 MB castilian, and one peak of the program made every unseen family count castilian's).
"""

from __future__ import annotations

import re
from pathlib import Path

MEM_DEFAULT_MB = 600
# A sieve family not yet trusted: 1.3x the sieve's peak of 19 Oct 2026 (323 MB, sito_Nof15_latin_c23_m3, 544 samples);
# each language x reading is its own family, so most pieces start untrusted.
MEM_UNTRUSTED_FAMILY_MB = {"sito_": 420}
MEM_MIN_SAMPLES = 30
MEM_MIN_JOBS = 3
MEMNEED_GROWTH = 1.5
RELATIVE_MARGIN = 1.25
PIECE_TAIL = re.compile(r"_(?:kontrola|rukopis)-[a-z0-9]+(?:_s\d+)?$")
SHARD_TAIL = re.compile(r"_\d+$")
WAVE_TAG = r"(?:[a-z][a-z0-9]*)?"


def job_family(name: str) -> str:
    """The job name with its shard number starred: `sito_12of600_ofr_c23-12_v2` -> `sito_*of600_ofr_c23-12_v2`."""
    return re.sub(r"\d+of(\d+)", r"*of\1", name)


def family(name: str) -> str:
    """
    The jobs that take about the same memory: a skeleton job by its floor (`kostra_p2v2_k2c23_g2-4_A` ->
    `kostra_p2v2`: its shards carry no NofM), any other by job_family with a piece's phase and seed and a trailing
    shard number starred too, `*` as `N` (a store key).
    """
    if name.startswith("kostra_"):
        return "_".join(name.split("_")[:2])
    if name.startswith("sieve_pool_") and not re.search(r"\d+of\d+", name):
        # l2xd jobs are named by class or shard block (`sieve_pool_l2xd_cut_c104_105_0`), not NofM: one family a space x mode
        return "_".join(name.split("_")[:4])
    return SHARD_TAIL.sub("_*", PIECE_TAIL.sub("_*", job_family(name))).replace("*", "N")


def program_of(family_name: str, programs: tuple[str, ...]) -> tuple[str, str, str] | None:
    """
    (program, wave tag, role) of a family whose name is a program of `programs` with a wave tag of letters and
    digits starting with a letter (`geo_readback3d_...` -> geo_readback3, d; `geo_readback_f66r_...` -> geo_readback,
    no tag); None for a family of no such program. The longest program wins.
    """
    for program in sorted(programs, key=len, reverse=True):
        found = re.match(re.escape(program) + f"({WAVE_TAG})_(.+)$", family_name)
        if found:
            return program, found.group(1), found.group(2)
    return None


def relative_key(family_name: str, programs: tuple[str, ...]) -> str | None:
    """The family's role in any wave of its program (`geo_readback3*_3aq_power_qq_N`); None outside `programs`."""
    parts = program_of(family_name, programs)
    if parts is None:
        return None
    program, _, role = parts
    return f"{program}*_{role}"


def inherited_mb(family_name: str, stored: dict[str, object], programs: tuple[str, ...]) -> int:
    """
    The largest peak among the stored families (`stored`: {store family: {peak_mb, ...}}) of the family's relatives:
    the same role of the same program in another wave, or this family's own shards stored before the shard was
    starred. 0 when it has none.
    """
    key = relative_key(family_name, programs)
    if key is None:
        return 0
    peaks = [int(value.get("peak_mb", 0)) for name, value in stored.items() if isinstance(value, dict) and name != family_name and relative_key(family(name), programs) == key]
    return max(peaks, default=0)


def trusted(samples: int, jobs: int) -> bool:
    """A family is trusted after MEM_MIN_SAMPLES samples or MEM_MIN_JOBS measured jobs that ended well."""
    return samples >= MEM_MIN_SAMPLES or jobs >= MEM_MIN_JOBS


def estimate(name: str, peak_mb: int, is_trusted: bool, inherited: int = 0, flagged_mb: int = 0) -> int:
    """
    The memory a job is expected to take at its peak: its family's once that is trusted; else its relatives' peak
    times RELATIVE_MARGIN when it has relatives, else its MEM_UNTRUSTED_FAMILY_MB entry or MEM_DEFAULT_MB; never
    below what the family has shown so far; and for a job flagged after a memory stop MEMNEED_GROWTH times what it
    held then (it was still growing).
    """
    if is_trusted:
        expected = peak_mb
    elif inherited:
        expected = max(peak_mb, round(inherited * RELATIVE_MARGIN))
    else:
        expected = max(peak_mb, next((mb for prefix, mb in MEM_UNTRUSTED_FAMILY_MB.items() if name.startswith(prefix)), MEM_DEFAULT_MB))
    return max(expected, round(flagged_mb * MEMNEED_GROWTH))


def tree_memory_mb(pid: int) -> tuple[int, int] | None:
    """
    (VmRSS, VmHWM) of the process and its descendants in MB (a try runs under `timeout`, a job may fork): what the
    tree holds now and the sum of each process's high-water mark. None when the process is gone.
    """
    rss_kb, hwm_kb, todo, seen = 0, 0, [pid], set()
    while todo:
        p = todo.pop()
        if p in seen:
            continue
        seen.add(p)
        try:
            status = Path(f"/proc/{p}/status").read_text()
        except OSError:
            if p == pid:
                return None
            continue
        fields = dict(line.split(":", 1) for line in status.splitlines() if line.startswith(("VmRSS:", "VmHWM:")))
        rss_kb += int(fields.get("VmRSS", "0 kB").split()[0])
        hwm_kb += int(fields.get("VmHWM", "0 kB").split()[0])
        for children in Path(f"/proc/{p}/task").glob("*/children"):
            try:
                todo.extend(int(c) for c in children.read_text().split())
            except OSError:
                continue
    return rss_kb // 1024, hwm_kb // 1024


def available_mb() -> int:
    """
    MemAvailable of /proc/meminfo in MB (inside a container it is the container's figure).

    Raises:
        ValueError: MemAvailable missing.
    """
    for line in Path("/proc/meminfo").read_text().splitlines():
        if line.startswith("MemAvailable:"):
            return int(line.split()[1]) // 1024
    raise ValueError("MemAvailable missing in /proc/meminfo")
