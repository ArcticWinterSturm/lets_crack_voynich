"""
Repeat the checks and the manuscript of neighbour_swap_steps under salts 1 to 5 of box.control.streams.

One line per salt in the columns of neighbour_swap_steps_salts.txt: POS and NEG with the shift of the largest
excess and z step (the first deciding number, given up), then z kappa of POS, NEG and the manuscript (the deciding
number), the manuscript's z step and its z of the H deficit. --script replays an earlier revision of the analysis
(a file taken from git) so that a change of the script can be told from a change of the readings.

Run from data/:
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 results/2026-10-31_neighbour_swap_steps/salts.py --alphabet sh_bench+ch_bench+bench=split > salts.txt
"""

import io
import sys
import argparse
import contextlib
import importlib.util
from pathlib import Path
from types import ModuleType

from box import sources
from box.control import streams

SALTS = (1, 2, 3, 4, 5)
DEFAULT_SCRIPT = Path(__file__).resolve().parents[3] / "scripts/analysis/slovo/neighbour_swap_steps.py"


def main() -> None:
    args = parse_args()
    analysis = load_analysis(args.script)
    setting = sources.using(args.transcription, args.alphabet)

    for salt in SALTS:
        print(salt_line(analysis, setting, salt), flush=True)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--transcription", choices=sources.TRANSCRIPTIONS, default="remotefox")
    parser.add_argument("--alphabet", default="canon", help="an alphabet profile name (box.sources.alphabet.named)")
    parser.add_argument(
        "--script", type=Path, default=DEFAULT_SCRIPT, help="the revision of neighbour_swap_steps.py to run"
    )
    return parser.parse_args()


def load_analysis(path: Path) -> ModuleType:
    """
    Import neighbour_swap_steps from a file, so that a revision kept outside the package can be replayed.

    Raises:
        ValueError: The file cannot be loaded as a module.
    """
    spec = importlib.util.spec_from_file_location("neighbour_swap_steps_replayed", path)
    if spec is None or spec.loader is None:
        raise ValueError(f"{path} is not a Python module")

    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def salt_line(analysis: ModuleType, setting: sources.Sources, salt: int) -> str:
    with streams.salted(salt), contextlib.redirect_stdout(io.StringIO()):
        found = analysis.analyse(setting)

    pos, neg, book = found["pos"], found["neg"], found["book"]
    return (
        f"{salt} POS step {pos['step']} z {round(pos['z step'], 2)} NEG step {neg['step']} z {round(neg['z step'], 2)} "
        f"POS kappa {round(pos['z kappa'], 2)} NEG kappa {round(neg['z kappa'], 2)} book kappa {round(book['z kappa'], 2)} "
        f"book step z {round(book['z step'], 2)} zH {round(book['z H'], 2)}"
    )


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(error, file=sys.stderr)
        sys.exit(1)
