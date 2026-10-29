import sys
import random
from pathlib import Path
from collections import Counter
from dataclasses import fields

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import wheel_assembly as wa  # noqa: E402


@pytest.fixture(scope="module")
def tables():
    return wa.Tables.learn()


def test_a_mutation_changes_exactly_one_parameter_inside_its_domain():
    rng = random.Random(3)
    for _ in range(50):
        before = wa.random_program(rng)
        after = wa.mutated(before, rng)
        changed = [f.name for f in fields(wa.Program) if getattr(before, f.name) != getattr(after, f.name)]
        assert len(changed) == 1
        assert getattr(after, changed[0]) in wa.DOMAINS[changed[0]]


@pytest.mark.parametrize("program", [wa.Program(), wa.Program(group=3, prefix_from="letter", ending_from="counter", homophone=1, silent=0.2, burst=0.1), wa.Program(group=1, prefix_from="line", ending_from="page", cores=10), wa.Program(steer="walk", choices=1, step=1, home=0.4, page_shift=1, unit="word"), wa.Program(steer="walk", choices=4, step=0, home=0.0, cores=100)])
def test_the_machine_writes_only_what_its_tables_hold(tables, program):
    text = wa.encipher(program, tables, random.Random(1))
    words = Counter(w for paragraph in text for line in paragraph for w in line)
    assert sum(words.values()) > 2000
    assert wa.coverage(program, tables, words) == 1.0


def test_the_lines_follow_the_layout_of_the_book(tables):
    text = wa.encipher(wa.Program(silent=0.0, burst=0.0), tables, random.Random(2))
    sizes = [len(line) for paragraph in text for line in paragraph]
    layout = [size for paragraph in wa.metrics.shape_of_b() for size in paragraph]
    assert all(size <= wanted for size, wanted in zip(sizes, layout))
    assert sum(sizes[:-1]) >= 0.9 * sum(layout[: len(sizes) - 1])


def test_shuffled_glyphs_keep_the_lengths():
    text = [[[("q", "o", "k", "y"), ("d", "a", "i", "n")]]]
    out = wa.glyphs_shuffled(text, random.Random(5))
    assert [len(w) for w in out[0][0]] == [4, 4]
    assert sorted(out[0][0][0]) == sorted(("q", "o", "k", "y"))


def test_a_walk_with_one_choice_carries_no_content(tables):
    """choices=1 leaves the plain unit nothing to choose; choices=4 lets it use all four moves."""
    rng = random.Random(7)
    units = wa.plain_words(300, rng)
    key = wa.key_by_rank(units, 50, len(tables.endings), len(tables.prefixes))
    one = wa.Program(steer="walk", choices=1, unit="word")
    four = wa.Program(steer="walk", choices=4, unit="word")
    assert {wa.choice_of(u, key, one) for u in units} == {0}
    assert {wa.choice_of(u, key, four) for u in units} == {0, 1, 2, 3}
    assert wa.bits_per_word(one) == 0.0
    assert wa.bits_per_word(four) == 2.0


def test_the_canon_reading_spells_benches_and_sh_as_e_sign_e():
    assert wa.read_word(("sh", "o", "l"), "r", "ete") == ("e", "r", "e", "o", "l")
    assert wa.read_word(("sh", "o", "l"), "d", "tee") == ("d", "e", "e", "o", "l")
    assert wa.read_word(("ch", "cth", "y"), "s", "eet") == ("e", "e", "e", "e", "k", "y")
    assert wa.read_word(("q", "o", "t", "ii", "n"), "s", "tee") == ("q", "o", "k", "i", "n")
