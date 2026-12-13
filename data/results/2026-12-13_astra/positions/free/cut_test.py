from blind import *
import experiment
from data_astra import get_lines

sys.path.extend(str(p) for p in sorted(Path("../workbench/b0").glob("2026-*"), reverse=True))
from unit_common import cut_after_l


def clean_lines(hand):
    return [
        (n, loc, [("".join(piece), piece) for _, x in seq for piece in cut_after_l(x)])
        for n, loc, seq in get_lines(hand)
    ]


experiment.get_lines = clean_lines
from test_blind import study

if __name__ == "__main__":
    for hand in sys.argv[1:]:
        study(hand)
