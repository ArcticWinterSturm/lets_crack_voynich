"""
Cost of floor 3 (kostra_alphabet) per silent set, from the local checkpoints read one at a time (the store is not
asked): for every reach-nearest row of data/kostra_p3v2_jobs.txt (one language, the shard counted once), what its
floor 2 v2 checkpoint (whole or joined parts) leaves standing: configurations and seam variants (one control
each); and the same for the rows of reach next / read over4 after floor 1, devices with state only.

Run from data/: PYTHONPATH=../scripts python kostra_p3v2/estimate_cost.py > kostra_p3v2/estimate_cost_run.txt
Writes kostra_p3v2/ready_<shard list>.txt: the shards whose floor 2 v2 is finished here.
"""

import sys
import shlex
from pathlib import Path

import kostra
import kostra_alphabet as ka
import kostra_fingerprints as p1

SECONDS_PER_CONFIG = 136


def main() -> None:
    ka.lamac.pull_checkpoint = lambda path: None
    nearest_rows = [line for line in Path("kostra_p3v2_jobs.txt").read_text().splitlines() if line.startswith("kostra_p3:") and " --check" not in line and " --lang latin " in line]
    ready, pending = [], []
    configs = seams = 0
    for line in nearest_rows:
        args = parsed(line)
        standing = standing_or_none(args)
        shard = args.job.removeprefix("kostra_p3v2_latin_")
        if standing is None:
            pending.append(shard)
            continue
        ready.append(shard)
        configs += sum(len(cells) for cells in standing.values())
        seams += len({(key, cell.split("|")[1].split("_")[2]) for key, cells in standing.items() for cell in cells})
    Path("kostra_p3v2/ready_shards.txt").write_text("\n".join(ready) + "\n")
    report("nearest after floor 2 v2", len(nearest_rows), len(ready), len(pending), configs, seams)

    rest_configs = rest_seams = missing = shards = close_configs = 0
    for row in p1.job_lines():
        if " --ring 2 " not in row or " --reach " not in row and " --read " not in row:
            continue
        if " --reach nearest" in row and " --read " not in row or ka.is_stateless(ka.row_branch(row)):
            continue
        shards += 1
        args = parsed(row.replace("kostra_p1:", "kostra_p3:", 1) + " --after 1 --turns vword --empties no")
        standing = standing_or_none(args)
        if standing is None:
            missing += 1
            continue
        cells = standing.get("vword_e0", set())
        rest_configs += len(cells)
        rest_seams += len({cell.split("|")[1].split("_")[2] for cell in cells})
        close_configs += sum(len(names) for (key, _), names in ka.p2.floor1_standing(kostra.from_args(args), close_only=True).items() if key == "vword_e0")
    report("next / over4 after floor 1, with state", shards, shards - missing, missing, rest_configs, rest_seams)
    report("   of them close at floor 1 (the rest: far under a failed floor 1 control)", shards, shards - missing, missing, close_configs, rest_seams)


def parsed(line: str):
    sys.argv = ["kostra_alphabet.py", *shlex.split(line.split(":", 1)[1])]
    return ka.parse_args()


def standing_or_none(args) -> dict | None:
    """What the lower floor left standing for the row, None while its checkpoint is missing or unfinished here."""
    try:
        return ka.standing_after(kostra.from_args(args), args.after, args.floor2, args.floor2_parts, args.turns, args.empties)
    except SystemExit:
        return None
    except ValueError as error:
        print(f"   {args.job}: {error}")
        return None


def report(what: str, shards: int, ready: int, pending: int, configs: int, seams: int) -> None:
    hours = configs * SECONDS_PER_CONFIG / 3600
    print(f"{what}: shards {shards}, lower floor finished {ready}, not yet {pending}")
    print(f"   over the finished: configurations standing {configs}, seam variants (controls) {seams}")
    print(f"   per silent set and language: {hours:.1f} core-h on the Pi at {SECONDS_PER_CONFIG} s; x {len(ka.LANGS)} languages {hours * len(ka.LANGS):.1f} core-h (x86 about 2-3x faster)")
    if ready and pending:
        print(f"   extrapolated to all {shards} shards: {hours * len(ka.LANGS) * shards / ready:.1f} core-h per silent set")


if __name__ == "__main__":
    main()
