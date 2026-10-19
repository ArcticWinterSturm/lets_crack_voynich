import sys
import pickle
import random
from pathlib import Path
from collections import Counter

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import kostra  # noqa: E402
import kostra_gate  # noqa: E402
import fingerprints as fp  # noqa: E402
import wheel_part_gate as part_gate  # noqa: E402
import canon_alphabet as canon  # noqa: E402

SH_NINE = {
    ("e", "s", "e"),
    ("e", "e", "s"),
    ("s", "e", "e"),
    ("e", "r", "e"),
    ("e", "e", "r"),
    ("r", "e", "e"),
    ("e", "d", "e"),
    ("e", "e", "d"),
    ("d", "e", "e"),
}
WRITTEN_BENCH = {"s": "sh", "r": "sh", "d": "sh", "k": "ckh", "t": "cth", "p": "cph", "f": "cfh"}


def test_a_bench_holds_its_glyph_between_or_beside_two_e():
    assert canon.bench_with("x") == (("x", "e", "e"), ("e", "x", "e"), ("e", "e", "x"))
    assert canon.bench_with("x", ("tee",)) == (("x", "e", "e"),)


def test_sh_is_a_bench_with_s_r_or_d_in_nine_readings():
    readings = fp.readings(("sh",))
    assert len(readings) == 9
    assert set(readings) == SH_NINE
    assert readings[0] == ("s", "e", "e")


def test_sh_as_a_glyph_and_in_a_fixed_order_repeat_the_old_reading():
    assert fp.readings(("sh",), "glyph", "fixed") == (("sh",),)
    assert fp.readings(("sh",), "bench", "fixed") == (("s", "e", "e"), ("r", "e", "e"), ("d", "e", "e"))
    word = ("q", "o", "cth", "sh", "y")
    assert fp.readings(word, "glyph", "fixed") == (fp.to_alphabet(word),)


def test_a_bench_gallows_has_three_orders_and_keeps_its_letter():
    assert set(fp.readings(("ckh",))) == {("k", "e", "e"), ("e", "k", "e"), ("e", "e", "k")}
    assert set(fp.readings(("cth",))) == {("t", "e", "e"), ("e", "t", "e"), ("e", "e", "t")}
    assert fp.readings(("ch",)) == (("e", "e"),)


def test_a_word_with_two_benches_has_every_combination():
    readings = fp.readings(("o", "sh", "ckh", "y"))
    assert len(readings) == 27
    assert readings[0] == ("o", "s", "e", "e", "k", "e", "e", "y")
    assert ("o", "e", "d", "e", "e", "e", "k", "y") in readings
    assert len(fp.readings(("sh", "o", "sh"))) == 81
    assert len(fp.readings(("sh", "sh", "ckh"))) == fp.MOST_READINGS


def test_a_reading_is_its_canonical_word_but_not_equal_to_the_written_one():
    word = fp.read_word(("sh", "o"))
    assert isinstance(word, fp.Reading)
    assert tuple(word) == ("s", "e", "e", "o")
    assert word != ("s", "e", "e", "o")
    assert len(Counter([word, ("s", "e", "e", "o")])) == 2
    assert pickle.loads(pickle.dumps(word)).alts == word.alts
    assert fp.read_word(("o", "k")) == ("o", "k")


def test_the_parser_gets_a_variant_for_every_reading():
    sk = kostra.Skeleton()
    line = [fp.read_word(("sh", "o")), ("d", "y")]
    cores = {v.core for v in kostra.variants(line, 0, sk, kostra.seam_tables())}
    assert cores == {r + ("o",) for r in SH_NINE}


def test_q_and_folds_go_through_every_reading():
    word = kostra.manuscript_word(fp.read_word(("q", "o", "sh", "s")), "strip", kostra.fold_of("asis", "merge"))
    assert ("o", "e", "r", "e", "r") in word.alts
    assert all(a[0] == "o" for a in word.alts)


def test_a_device_reads_the_wheel_sh_as_a_bench_too():
    device = kostra.Device(kostra.Skeleton(2, "23", "copy", 3, "whole", "vword", 1, reach="nearest"))
    old = kostra.Device(kostra.Skeleton(2, "23", "copy", 3, "whole", "vword", 1, reach="nearest", sh="glyph", bench_order="fixed"))
    pieces = {p for table in device.readings for item in table if item for p in item}
    assert SH_NINE <= pieces
    assert ("sh",) in {p for table in old.readings for item in table if item for p in item}
    assert all(len(item) == 1 for table in old.readings for item in table if item)


def test_old_names_keep_their_meaning_and_new_readings_are_named():
    old = kostra.Skeleton(sh="glyph", bench_order="fixed")
    assert old.name.endswith("_B")
    assert kostra.Skeleton().name.endswith("_shbench_open")
    assert "--bench-order" in kostra.Skeleton().args()


def test_the_part_gate_reads_sh_as_a_bench_from_the_level_canon():
    reading = ("bench", "open")
    assert set(part_gate.canon_readings(("sh",), reading)) == SH_NINE
    assert part_gate.canon_readings(("ckh", "o"), ("ch", "fixed")) == (canon.to_wheel(("ckh", "o")),)
    inv = part_gate.inventories({3: ["sh"]}, "canon", reading)["wheel"]
    assert part_gate.held(part_gate.at_level(("sh",), "canon", reading), inv)
    assert not part_gate.held(part_gate.at_level(("ch",), "canon", reading), inv)
    assert part_gate.held(part_gate.at_level(("ch",), "canon", part_gate.OLD_READING), part_gate.inventories({3: ["sh"]}, "canon")["wheel"])


def as_written(word: tuple[str, ...]) -> tuple[str, ...]:
    """An enciphered word written back in EVA: every e X e with X a letter that has a bench becomes that bench."""
    out, k = [], 0
    while k < len(word):
        if k + 2 < len(word) and word[k] == "e" and word[k + 2] == "e" and word[k + 1] in WRITTEN_BENCH:
            out.append(WRITTEN_BENCH[word[k + 1]])
            k += 3
            continue

        out.append(word[k])
        k += 1
    return tuple(out)


def middle_reading(readings: tuple[tuple[str, ...], ...]) -> tuple[str, ...]:
    """The reading with every bench written e X e, else the canonical one."""
    for r in readings:
        if any(r[k] == "e" and r[k + 2] == "e" and r[k + 1] in WRITTEN_BENCH for k in range(len(r) - 2)):
            return r
    return readings[0]


@pytest.mark.integration
def test_a_plant_whose_items_write_ese_is_wholly_covered_when_the_book_writes_sh():
    sk = kostra.Skeleton(2, "23", "copy", 3, "whole", "vword", 3, empty=True, reach="nearest")
    device = kostra.Device(sk)
    device.tables = [[middle_reading(item) if item else None for item in table] for table in device.readings]
    rng = random.Random(3)
    layout = kostra.shape(kostra.manuscript("B", "strip", "asis", "asis")[:4])
    letters = kostra.plain_letters(kostra.plain_language(), 5 * sum(sum(sum(p) for p in page) for page in layout), rng)
    key = kostra.random_key(device, letters, rng)
    settings = [rng.randrange(device.n_settings) for _ in layout]
    cipher, _ = kostra.encipher(device, sk, key, letters, layout, settings, rng)
    written = [[[as_written(w) for w in line] for line in paragraph] for page in cipher for paragraph in page.paragraphs]
    assert sum(w.count("sh") for paragraph in written for line in paragraph for w in line) > 20

    def read(sh: str, order: str) -> list[kostra.Page]:
        paragraphs = [[[fp.read_word(w, sh, order) for w in line] for line in paragraph] for paragraph in written]
        pages, at = [], 0
        for page in cipher:
            pages.append(kostra.Page(page.name, paragraphs[at : at + len(page.paragraphs)]))
            at += len(page.paragraphs)
        return pages

    new = kostra.Unwinder(device, sk).unwind(read("bench", "open"), settings)
    assert new.coverage == 1.0
    old_sk = kostra.Skeleton(2, "23", "copy", 3, "whole", "vword", 3, empty=True, reach="nearest", sh="glyph", bench_order="fixed")
    old = kostra.Unwinder(kostra.Device(old_sk), old_sk).unwind(read("glyph", "fixed"), settings)
    assert old.coverage < new.coverage
    words = Counter(fp.alternatives(w) for page in read("bench", "open") for line in page.lines for w in line)
    assert kostra_gate.coverage(device, words, 1, 4)[0] == 1.0
