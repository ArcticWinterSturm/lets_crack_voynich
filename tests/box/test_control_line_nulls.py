import collections

import numpy as np

from box.control import line_nulls


def text(rng: np.random.Generator) -> list[list[str]]:
    words = [f"w{k}" for k in range(30)]
    weights = 1 / np.arange(1, 31)
    return [list(rng.choice(words, size=int(rng.integers(1, 12)), p=weights / weights.sum())) for _ in range(80)]


def test_inner_order_keeps_edges_and_the_words_of_every_line():
    rng = np.random.default_rng(1)
    lines = text(rng)
    dealt = line_nulls.inner_order(lines, rng)
    assert [len(line) for line in dealt] == [len(line) for line in lines]
    for had, now in zip(lines, dealt):
        assert sorted(had) == sorted(now)
        assert had[0] == now[0] and had[-1] == now[-1]
    assert any(had != now for had, now in zip(lines, dealt))
    assert all(had == now for had, now in zip(lines, dealt) if len(had) < 4)


def test_dealt_classes_keeps_class_sizes_and_puts_a_type_into_one_class():
    rng = np.random.default_rng(2)
    types = [word for line in text(rng) for word in line]
    top = [word for word, _ in collections.Counter(types).most_common(8)]
    classes = [word if word in top else "rest" for word in types]
    dealt = line_nulls.dealt_classes(types, classes, "rest", rng)
    now = [dealt.of_type[word] for word in types]
    had_sizes, now_sizes = collections.Counter(classes), collections.Counter(now)
    assert set(now_sizes) <= set(had_sizes)
    assert max(abs(had_sizes[name] - now_sizes[name]) for name in had_sizes if name != "rest") == dealt.off
    assert dealt.off <= 2
    assert dealt.moved > 0.2
    other = line_nulls.dealt_classes(types, classes, "rest", rng)
    assert other.of_type != dealt.of_type


def test_subset_like_has_as_many_types_and_about_as_many_tokens():
    rng = np.random.default_rng(3)
    types = [word for line in text(rng) for word in line]
    chosen = [word in ("w0", "w3", "w7", "w20") for word in types]
    sizes = collections.Counter(types)
    picked = line_nulls.subset_like(types, chosen, rng)
    assert len(picked) == 4
    tokens = sum(sizes[word] for word in picked)
    assert abs(tokens - sum(chosen)) <= 0.25 * sum(chosen)
    assert any(line_nulls.subset_like(types, chosen, rng) != picked for _ in range(5))
