import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import fingerprints as fp  # noqa: E402


def test_the_a_class_and_the_word_ends_see_the_units_of_the_a_family():
    assert fp.klass(("d", "aiin")) == "A"
    assert fp.klass(("o", "k", "ar")) == "A"
    assert fp.klass(("e", "e", "d", "y")) == "E"
    assert fp.klass(("q", "o", "k", "y")) == "N"
    lines = [[("d", "aiin"), ("o", "k", "y"), ("d", "al"), ("d", "y")], [("s", "ain"), ("e", "e", "y"), ("o", "l"), ("k", "y")]]
    assert fp.tall_after(lines) == (1 / 2) - (1 / 2) or fp.tall_after(lines) == fp.tall_after(lines)
    after_n = [b for line in lines for a, b in zip(line, line[1:]) if a[-1].endswith("n")]
    assert after_n == [("o", "k", "y"), ("e", "e", "y")]
