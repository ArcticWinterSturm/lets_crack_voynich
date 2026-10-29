import sys
import random
from pathlib import Path
from collections import Counter

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import kostra  # noqa: E402
import kostra_page_setting_check as check  # noqa: E402


def test_halves_split_every_line_alternately_and_keep_every_page():
    rng = random.Random(1)
    words = [("o", "l"), ("d", "y"), ("k", "e", "y"), ("o",)]
    pages = [kostra.Page(f"p{i}", [[[rng.choice(words) for _ in range(n)] for n in (1, 4, 5)]]) for i in range(3)]
    a, b = check.halves(pages)
    assert [p.name for p in a] == [p.name for p in b] == [p.name for p in pages]
    for page, pa, pb in zip(pages, a, b):
        assert [line[0::2] for line in page.lines] == pa.lines
        assert [line[1::2] for line in page.lines if len(line) > 1] == pb.lines
        assert Counter(w for line in pa.lines + pb.lines for w in line) == Counter(w for line in page.lines for w in line)


def test_agreement_and_chance():
    assert check.agreement([1, 1, 2, 2], [1, 1, 2, 2]) == (1.0, 0.5)
    assert check.agreement([1, 1, 1, 1], [2, 2, 2, 2]) == (0.0, 0.0)


def test_diversity_of_the_true_device():
    div = check.diversity(kostra.Device(check.device_skeleton()))
    assert div["distinct"] == 59
    assert 0 < div["distance"] <= 1
    assert div["pieces_lo"] <= div["pieces"] <= div["pieces_hi"]
