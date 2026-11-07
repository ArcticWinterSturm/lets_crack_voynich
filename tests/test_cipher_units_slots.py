import random
import numpy as np
import cipher_units_slots as slots
from pathlib import Path


def word(units: str, cut: list[str]) -> slots.Word:
    return slots.Word(tuple(units), tuple(tuple(piece) for piece in cut))


def test_slots_of_pieces_and_units():
    qokeedy = word("qokeedy", ["qok", "eedy"])
    assert slots.slots(qokeedy, "pieces") == ((tuple("qok"), None, tuple("eedy")), (tuple("qok"), tuple("eedy")))
    assert slots.slots(qokeedy, "units2") == ((tuple("qo"), tuple("kee"), tuple("dy")), (tuple("qo"), tuple("dy")))
    assert slots.slots(qokeedy, "units1")[0] == (tuple("q"), tuple("okeed"), tuple("y"))

    whole = word("da", ["da"])
    mi, targets = slots.slots(whole, "pieces")
    assert mi == (None, None, None)
    assert targets[0] == targets[1] == ("whole", "d", "a")
    assert slots.slots(whole, "units2") == ((tuple("da"), (), ()), (tuple("da"), ()))
    assert slots.slots(word("dee", ["d", "e", "e"]), "pieces")[0] == (("d",), ("e",), ("e",))


def test_mi_bits_independent_and_copied():
    rng = np.random.default_rng(1)
    x = rng.integers(0, 4, 20000)
    y = rng.integers(0, 4, 20000)
    assert abs(slots.mi_bits(x, y)[0]) < 0.01
    mi, hx, hy = slots.mi_bits(x, x)
    assert abs(mi - 2.0) < 0.01 and abs(hx - hy) < 1e-9


def test_excess_mi_normed_near_one_for_a_copy_and_zero_for_noise():
    rng = random.Random(2)
    pairs = [(a, a) for a in (rng.randrange(6) for _ in range(3000))]
    assert slots.excess_mi(pairs, 10, np.random.default_rng(3)).value > 0.95
    noise = [(rng.randrange(6), rng.randrange(6)) for _ in range(3000)]
    assert abs(slots.excess_mi(noise, 10, np.random.default_rng(3)).value) < 0.02


def test_heldout_gain_of_a_deciding_and_a_blind_driver():
    rng = np.random.default_rng(4)
    d = rng.integers(0, 5, 4000)
    test = np.arange(4000) % 2 == 1
    plain, gain = slots.heldout_gain(d.copy(), d, test)
    assert gain / plain > 0.9
    plain, gain = slots.heldout_gain(rng.integers(0, 5, 4000), d, test)
    assert abs(gain / plain) < 0.02


def test_shuffles_keep_words_in_their_line_and_lines_in_their_page():
    words = [[word(f"a{n}{i}", [f"a{n}{i}"]) for i in range(n % 4 + 1)] for n in range(12)]
    meta = [slots.LineMeta(page, n, n == 0) for page in ("a", "b") for n in range(6)]
    table = slots.TokenTable.of(words, meta, set())
    nrng = np.random.default_rng(5)
    order = table.shuffled_in_lines(nrng)
    assert sorted(order.tolist()) == list(range(len(order)))
    assert (table.line[order] == table.line).all()
    on_page, first = table.shuffled_lines(nrng)
    for page in (0, 1):
        members = table.page == page
        assert sorted(on_page[members].tolist()) == sorted(table.line_on_page[members].tolist())
        assert first[members].sum() == 1
    seam = table.drivers(np.arange(len(order)), table.line_on_page, table.paragraph_first, ("seam unit", "word index"))
    assert (seam["seam unit"][table.pos == 0] == table.parts["last unit"].max() + 1).all()
    assert (seam["seam unit"][1] == table.parts["last unit"][0]) == (table.pos[1] == 1)


def test_measure_finds_a_frame_set_by_the_word_index():
    rng = random.Random(6)
    starts = ["qo", "o", "d", "s", "l", "ch"]
    lines, meta = [], []
    for n in range(300):
        line = []
        for i in range(8):
            units = starts[min(i, 5)] + rng.choice(["ke", "te", "ka", "e", "ol"]) + rng.choice(["dy", "y", "n"])
            line.append(tuple(((u,),) for u in units))
        lines.append(line)
        meta.append(slots.LineMeta(f"p{n // 25}", n % 25, n % 25 == 0))
    doc = slots.Doc("plant", lines, meta)
    cut = slots.cu.segment(slots.cu.Text("plant", doc.lines))
    result = slots.measure(doc, cut, 8, rng)
    assert result["pred|units2|start|word index"].value > 0.5
    assert result["pred|units2|start|word index"].z > 5
    assert abs(result["pred|units2|end|word index"].value) < 0.05


def test_read_words_takes_letters_of_any_script_without_diacritics(tmp_path: Path):
    path = tmp_path / "text.txt"
    path.write_text("Ánno 1404, dixit: ﻿كتاب que\nzweite Zeile mit Wörtern\n")
    assert slots.read_words(path, 100) == ["anno", "dixit", "كتاب", "que", "zweite", "zeile", "mit", "wortern"]
    assert slots.read_words(path, 3) == ["anno", "dixit", "كتاب"]


def test_letters_doc_shapes_lines_and_pages():
    doc = slots.letters_doc([f"w{n}" for n in range(slots.LINE_WORDS * slots.PAGE_LINES + 3)])
    assert len(doc.lines) == slots.PAGE_LINES + 1
    assert doc.meta[slots.PAGE_LINES] == slots.LineMeta("p1", 0, True)
    assert len(doc.lines[-1]) == 3


def test_b_seam_machine_turns_by_the_seam():
    rng = random.Random(7)
    wheel = slots.cu.f57v_wheel()
    plaintext = ["abcdefghilmnopqrstuxyz" * 40]
    words = [[((("d",),),)] * 8 for _ in range(60)]
    shape = slots.Doc("shape", words, [slots.LineMeta(f"p{n // 20}", n % 20, n % 20 == 0) for n in range(60)])
    frames = {"start": ([("q", "o")], [1.0]), "end": ([("d", "y")], [1.0])}
    doc = slots.machine_doc("b-seam", "B-seam", None, None, shape, frames, plaintext, wheel, [("o", "l")], rng)
    assert len(doc.lines) == len(doc.meta) == 60
    hybrid = slots.machine_doc("hybrid", "hybrid", "seam unit", 0.5, shape, frames, plaintext, wheel, [("o", "l")], rng)
    words = [w for line in hybrid.lines for w in line]
    assert sum(w[:2] == ((("q",),), (("o",),)) for w in words) > 0.9 * len(words)


def test_hybrid_int_end_follows_the_core():
    rng = random.Random(8)
    wheel = slots.cu.f57v_wheel()
    plaintext = ["abcdefghilmnopqrstuxyz" * 40]
    shape = slots.Doc("shape", [[((("d",),),)] * 8 for _ in range(60)], [slots.LineMeta(f"p{n // 20}", n % 20, n % 20 == 0) for n in range(60)])
    frames = {"start": ([("q", "o"), ("s",)], [1.0, 1.0]), "end": ([("d", "y"), ("n",), ("l",), ("r",)], [1.0, 1.0, 1.0, 1.0])}
    doc = slots.machine_doc("hint", "hybrid-int", "seam unit", 0.5, shape, frames, plaintext, wheel, [("o", "l")], rng)
    cut = slots.cu.segment(slots.cu.Text("hint", doc.lines))
    result = slots.measure(doc, cut, 8, rng)
    # 0.217 while the wheel read ch as e e and sh as a bench; 0.191 with them one unit each (T139, 7 Nov 2026)
    assert result["mi|units1|core-end"].value > 0.15 and result["mi|units1|core-end"].z > 10
