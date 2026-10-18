import pytest
import random
from gen_e import BEST
from gen_e import generate
from facts import score
from lines import GLYPHS
from lines import voynich_paragraphs
from lm_gain import read_text
from repeats import covered
from word_parts import split
from substitution_solver import Model
from substitution_solver import solve


def test_bench_with_plume_is_one_glyph():
    assert GLYPHS.findall("shedy") == ["sh", "e", "d", "y"]
    assert GLYPHS.findall("qokaiin") == ["q", "o", "k", "a", "ii", "n"]
    assert GLYPHS.findall("cthy") == ["cth", "y"]


def test_split_knows_the_raw_spelling_of_aiin():
    assert split(tuple(GLYPHS.findall("qokaiin"))) == (("q", "o"), ("k",), ("a", "ii", "n"))
    assert split(tuple(GLYPHS.findall("chedy"))) == ((), ("ch",), ("e", "d", "y"))


def test_covered_counts_positions_inside_repeated_runs():
    words = "a b c x a b c y z".split()
    assert covered(words, 3) == 1000 * 6 / 9
    assert covered(words, 4) == 0


@pytest.mark.integration
def test_solver_recovers_a_simple_substitution_from_a_random_start():
    rng = random.Random(1)
    words = read_text("latin_platearius_practica")
    half = len(words) // 2
    letters = sorted(set("".join(words[:half])))
    rng.shuffle(letters)
    model = Model(words[:half], letters)
    plain = [w for w in words[half : half + 2000] if all(c in model.index for c in w)]
    key = dict(zip(letters, rng.sample(range(100, 200), len(letters))))
    cipher = [tuple(str(key[c]) for c in word) for word in plain]
    _, found = solve(model, cipher, rng)
    recovered = sum(found[str(key[c])] == c for word in plain for c in word) / sum(map(len, plain))
    assert recovered >= 0.95


@pytest.mark.integration
def test_recipe_without_content_passes_most_facts():
    text = generate(voynich_paragraphs("B"), random.Random(7), *BEST)
    passed = sum(ok for _, ok in score(text).values())
    assert passed >= 18
