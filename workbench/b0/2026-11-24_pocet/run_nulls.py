"""Scratch driver: count_cuts.py anchor over several matched seeds, one after another, each in a process of its own."""

import sys
import subprocess
from pathlib import Path

DATA = Path.home() / ".cache/voynich_worktrees/pocet_1124/data"
OUT = DATA / "results/2026-11-24_count_cuts"


def main() -> None:
    disc, quarters = sys.argv[1], sys.argv[2]
    for seed in sys.argv[3:]:
        args = ["timeout", "-s", "KILL", "1500", str(Path.home() / "voynich_venv/bin/python3"), "../scripts/bruteforcers/short_programs/count_cuts.py"]
        if seed != "drawn":
            args += ["--matched", seed]
        args += ["anchor", "--disc", disc, "--quarters", quarters]
        name = f"anchor_d{disc}_q{quarters}_{'drawn' if seed == 'drawn' else 'matched' + seed}_run.txt"
        with open(OUT / name, "w") as out:
            subprocess.run(args, cwd=DATA, env={"PYTHONPATH": "../scripts", "PATH": "/usr/bin:/bin"}, stdout=out, stderr=subprocess.STDOUT, check=False)


if __name__ == "__main__":
    main()
