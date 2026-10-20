import math
import pytest
import random
from pathlib import Path
from language_model import ioc
from collections import Counter
from language_model import WORD
from language_model import FOLDS
from language_model import HELD_OUT
from language_model import Language
from language_model import strip_diacritics

CORPUS = {
    "grp_a.txt": "Vita brevis, ars longa;\r\noccasio praeceps 12 experimentum\npericulosum, iudicium difficile.\n\nae ae ae\n",
    "grp_b.txt": "Pátý žluťoučký kůň úpěl ďábelské ódy\nvita brevis vita brevis\nI\nx_y z9z ars ars longa\n",
    "grp_c.txt": "experimentum periculosum ars longa vita brevis\nae io u\nmagna magna est veritas et praevalet",
    "other_z.txt": "nihil ad rem\n",
}


class OldLanguage(Language):
    """The loader before streaming: the whole group as a list of words and one list of symbols (the reference)."""

    def __init__(self, group, fold="none", min_word=1, max_word=12, held_out_from=None, silent="none"):
        self.group = group
        self.fold = FOLDS[fold] if isinstance(fold, str) else dict(fold)
        self.fold_name = fold if isinstance(fold, str) else "custom"
        self.held_out_from = held_out_from
        self.silent_name = silent
        self.silent = frozenset()
        self.silent = self._silent_set(silent, held_out_from)
        self._control_bits = {}
        words = self._words(exclude=held_out_from)
        if not words:
            raise ValueError(f"no words for group {group!r} in period/")
        if held_out_from:
            train, self.held_out = words, self._words(only=held_out_from)
            if not self.held_out:
                raise ValueError(f"no words in period/{held_out_from}.txt")
        else:
            cut = int(len(words) * (1 - HELD_OUT))
            train, self.held_out = words[:cut], words[cut:]
        self.lexicon = Counter(w for w in train if min_word <= len(w) <= max_word)
        self.lexicon = Counter({w: c for w, c in self.lexicon.items() if c >= 2})
        self._lex_total = sum(self.lexicon.values())
        self._lex_bits = {w: -math.log2(c / self._lex_total) for w, c in self.lexicon.items()}
        self._max_word = max((len(w) for w in self.lexicon), default=1)
        stream = [s for w in train for s in w]
        self.alphabet = sorted(set(stream))
        self.uni = Counter(stream)
        self.bi = Counter(zip(stream, stream[1:]))
        self.tri = Counter(zip(stream, stream[1:], stream[2:]))
        self.n_uni = len(stream)
        self._bi_ctx = Counter(stream[:-1])
        self._tri_ctx = Counter(zip(stream, stream[1:]))
        self.ioc = ioc(stream)
        self.train_symbols = self.n_uni

    def _silent_set(self, silent, exclude):
        if silent == "none":
            return frozenset()
        if silent == "vowels":
            return frozenset("aeiouy")
        counts = Counter(c for w in self._words(exclude=exclude) for c in w)
        if exclude:
            counts.update(c for w in self._words(only=exclude) for c in w)
        ranked = sorted(counts, key=lambda c: (-counts[c], c))
        return frozenset(ranked[: int(silent.removeprefix("top"))])

    def _words(self, exclude=None, only=None):
        words = []
        paths = [Path("period") / f"{only}.txt"] if only else sorted(Path("period").glob(f"{self.group}_*.txt"))
        for path in paths:
            if exclude and path.stem == exclude:
                continue
            text = strip_diacritics(path.read_text(encoding="utf-8", errors="replace").lower())
            for raw in WORD.findall(text):
                w = self.written(raw)
                if w:
                    words.append(w)
        return words


@pytest.fixture
def corpus(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    period = tmp_path / "period"
    period.mkdir()
    for name, text in CORPUS.items():
        (period / name).write_bytes(text.encode())
    monkeypatch.chdir(tmp_path)
    return period


@pytest.mark.parametrize(
    "kwargs",
    [
        {},
        {"fold": "medieval"},
        {"fold": "medieval", "silent": "vowels"},
        {"fold": "medieval", "silent": "top2"},
        {"fold": "medieval", "held_out_from": "grp_b"},
        {"fold": "medieval", "held_out_from": "grp_c", "silent": "top3"},
        {"fold": {"v": "u", "h": ""}, "min_word": 3, "max_word": 5},
    ],
)
def test_streaming_loader_matches_the_whole_corpus_loader(corpus: Path, kwargs: dict) -> None:
    old = OldLanguage("grp", **kwargs)
    new = Language("grp", **kwargs)

    assert vars(new).keys() == vars(old).keys()
    for name, value in vars(old).items():
        assert getattr(new, name) == value, name
        if isinstance(value, dict):
            assert list(getattr(new, name).items()) == list(value.items()), name
    assert new._words() == old._words()


def test_streaming_loader_cuts_inside_a_line(corpus: Path) -> None:
    lang = Language("grp", "medieval")
    line_ends = []
    for words in lang._written_words_by_line():
        line_ends.append(len(words) + (line_ends[-1] if line_ends else 0))
    cut = int(line_ends[-1] * (1 - HELD_OUT))

    assert cut not in line_ends
    assert len(lang.held_out) == line_ends[-1] - cut
    assert lang.n_uni == sum(len(w) for w in lang._words()[:cut])


@pytest.mark.parametrize("kwargs", [{}, {"fold": "medieval"}, {"fold": "medieval", "silent": "vowels"}, {"fold": "medieval", "silent": "top2"}])
def test_training_text_is_the_models_training_words(corpus: Path, kwargs: dict) -> None:
    model = OldLanguage("grp", **kwargs)
    words = model._words()

    assert Language.training_text("grp", **kwargs) == "".join(words[: len(words) - len(model.held_out)])


def test_control_bits_are_the_bits_of_the_control_kept_per_arguments(corpus: Path) -> None:
    lang = Language("grp", "medieval")
    bits = lang.bits(lang.control(7, random.Random(3)))

    assert lang.control_bits(7, 3) == bits
    assert lang._control_bits == {(7, 3): bits}
    assert lang.control(10**6, random.Random(3)) == [s for w in lang.held_out for s in w]


def test_streaming_loader_fails_on_an_empty_held_out_file(corpus: Path) -> None:
    (corpus / "grp_d.txt").write_text("123 456\n")
    with pytest.raises(ValueError):
        Language("grp", held_out_from="grp_d")
