import sys
import random
from pathlib import Path
from collections import Counter

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import kostra  # noqa: E402
import kostra_unwind  # noqa: E402
import kostra_identity_check as check  # noqa: E402


def pages() -> list[kostra.Page]:
    words = [("o", "l"), ("d", "a", "r"), ("y",), ("k", "e", "e", "y"), ("o", "k", "y"), ("l", "o")]
    rng = random.Random(3)
    return [kostra.Page(f"p{i}", [[[rng.choice(words) for _ in range(5)] for _ in range(4)]]) for i in range(3)]


def test_in_page_shuffle_keeps_every_page_words():
    text = pages()
    mixed = check.shuffled_in_pages(text, random.Random(1))
    for a, b in zip(text, mixed):
        assert [len(line) for line in a.lines] == [len(line) for line in b.lines]
        assert Counter(w for line in a.lines for w in line) == Counter(w for line in b.lines for w in line)


def test_identity_parses_every_word_of_the_group_as_itself():
    text = pages()
    sk = kostra.Skeleton(ring=4, family="signs", out=2, emit="sign", step=0, reach="nearest", group="2-4")
    device = check.IdentityDevice(sk, check.alphabet_of(text))
    unwound = kostra.Unwinder(device, sk, align="coverage").unwind_aligned(text)
    for line, parses in zip((line for page in text for line in page.lines), unwound.lines):
        for word, parse in zip(line, parses):
            if 2 <= len(word) <= 4:
                assert parse == tuple((device.alphabet.index(g),) for g in word)
            else:
                assert parse is None


def test_identity_without_seam_gives_d_zero():
    text = pages()
    ref = kostra_unwind.shuffled_pages(text, random.Random(2))
    sk = kostra.Skeleton(ring=4, family="signs", out=2, emit="sign", step=0, reach="nearest", group="2-4")
    unwinder = kostra.Unwinder(check.IdentityDevice(sk, check.alphabet_of(text)), sk, align="coverage")
    assert kostra_unwind.bits_cut(unwinder, text)[0] == pytest.approx(kostra_unwind.bits_cut(unwinder, ref)[0], abs=1e-12)
