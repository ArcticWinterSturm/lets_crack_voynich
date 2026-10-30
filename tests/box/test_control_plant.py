"""
box.control's plant: only local scribal errors and foreign units as they fall, plant W bit for bit as
word_order_operations writes it, the nulls keep the shape, the negatives are written in the plant's frame.
"""

import random
import dataclasses
from collections import Counter

import pytest
import core_vocabulary as cv
from box.language import word_order

from box import control
from box import sources
from box.control.plant import scribe
from box.control.plant import READ_LIMIT

UNITS = [*"eoydkltqrsfpmnicgh", "aiin", "ar", "al", "ain", "am", "air", "an", "aiir", "aiiin", "aiiir", "or", "ol"]


def synthetic_hands(seed: int = 5, pages: int = 30, lines: int = 10, words: int = 8) -> dict[str, control.Written]:
    rng = random.Random(seed)
    out = {}
    for hand in ("1", "2", "3"):
        text, page_of, paragraph_of = [], [], []
        for p in range(pages):
            for k in range(lines):
                text.append([tuple(rng.choice(UNITS) for _ in range(rng.randint(1, 5))) for _ in range(words)])
                page_of.append(f"f{hand}.{p}")
                paragraph_of.append(f"f{hand}.{p}:{k // 5}")
        out[f"hand {hand}"] = control.Written(f"hand {hand}", text, page_of, paragraph_of)
    return out


def test_only_local_errors_and_any_foreign():
    with pytest.raises(ValueError, match="only local errors"):
        control.PlantSpec(error_kind="mixed")
    with pytest.raises(ValueError, match="I199"):
        control.PlantSpec(foreign_draw="avoid")
    with pytest.raises(ValueError, match="out of"):
        control.PlantSpec(errors=1.5)


def test_plant_w_is_word_order_operations_bit_for_bit():
    hands = synthetic_hands()
    lines = [line for hand in hands.values() for line in hand.lines]
    pooled = cv.Lines("pooled", lines, [p for hand in hands.values() for p in hand.pages])
    seam = cv.SeamTable.of(pooled)
    units = [u for u, _ in Counter(u for w in pooled.tokens() for u in w).most_common(30)]
    rng = random.Random(7)
    book = word_order.BookWords.of(pooled, rng)
    name = sources.corpora.texts("latin")[0].name
    words = control.plain_words(name, "latin", READ_LIMIT)
    cipher = word_order.Cipher.of([tuple(w) for w in words], seam, units, rng)
    old = word_order.build("0 base", words, [], {"text": cipher}, hands["hand 2"], seam, units, book, rng)

    rng = random.Random(7)
    new_book = control.Book.of(hands, rng)
    plant = next(control.plants(control.PlantSpec(stride=100), new_book, hands, rng))
    assert plant.name == name
    assert (plant.base.lines, plant.base.pages, plant.base.paragraphs) == (old.lines, old.pages, old.paragraphs)


def test_a_scribal_error_stays_in_its_word():
    hands = synthetic_hands()
    book = control.Book.of(hands, random.Random(1))
    spec = control.PlantSpec(errors=0.999)
    rng = random.Random(3)
    core = ("k", "e", "e", "d", "y")
    seen = Counter()
    for _ in range(600):
        word = scribe(("q", "o"), core, book, spec, rng)
        body = word[2:]
        if word[:2] == ("q", "o") and len(body) == len(core) and sum(a != b for a, b in zip(body, core)) <= 1:
            seen["miswritten"] += 1
        elif word[:2] == ("q", "o") and any(body == core[:k] + core[k + 1 :] for k in range(len(core))):
            seen["left out"] += 1
        else:
            assert word[len(word) - len(core) :] == core
            seen["start"] += 1
    assert all(120 < n < 280 for n in seen.values()) and len(seen) == 3, seen


def test_an_empty_word_takes_no_miswriting():
    hands = synthetic_hands()
    book = control.Book.of(hands, random.Random(1))
    spec = control.PlantSpec(errors=0.999, foreign=0.0)
    rng = random.Random(3)
    written = [scribe((), (), book, spec, rng) for _ in range(300)]
    assert sum(w == () for w in written) > 50
    assert all(w == () or 0 < len(w) <= 3 for w in written)


def test_foreign_units_are_their_share_of_the_output():
    hands = synthetic_hands()
    book = control.Book.of(hands, random.Random(1))
    spec = control.PlantSpec(errors=0.0, foreign=0.4)
    rng = random.Random(4)
    core = ("x",) * 10
    written = [scribe((), core, book, spec, rng) for _ in range(500)]
    share = sum(len(w) - 10 for w in written) / sum(len(w) for w in written)
    assert share == pytest.approx(0.4, abs=0.02)


def test_nulls_keep_the_shape():
    text = synthetic_hands()["hand 1"]
    rng = random.Random(2)
    for kind in control.NULL_KINDS:
        null = control.null_text(text, kind, rng)
        assert [len(line) for line in null.lines] == [len(line) for line in text.lines], kind
        assert Counter(u for w in null.tokens() for u in w) == Counter(u for w in text.tokens() for u in w), kind
        if kind != "units" and kind != "units in text":
            assert Counter(null.tokens()) == Counter(text.tokens()), kind
    with pytest.raises(ValueError):
        control.null_text(text, "letters", rng)


def test_negatives_are_written_in_the_plant_frame():
    hands = synthetic_hands()
    rng = random.Random(9)
    book = control.Book.of(hands, rng)
    spec = control.PlantSpec(stride=100, size=600)
    plant = next(control.plants(spec, book, hands, rng))
    for name in control.NEGATIVES:
        text = control.negative(name, plant, book, spec, rng)
        assert [len(line) for line in text.lines] == [len(line) for line in plant.base.lines], name
        assert text.pages == plant.base.pages, name
    blind = control.negative("blind", plant, book, dataclasses.replace(spec, errors=0.0, phi=0.0), rng)
    assert {u for w in blind.tokens() for u in w} == {"o"}
    assert [len(w) for w in blind.tokens()] == [len(w) for w in plant.plain]

