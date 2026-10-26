"""
The period corpora of data/period/*.txt: a language is the prefix of the file name (latin_..., oldczech_...).

Tokenizer "metrics" (the default until the canonical tokenization is decided, controller 26 Oct 2026): as
metrics.language_words, the first LANGUAGE_BYTES bytes of a text, lower case, diacritics off (NFD), the first
LANGUAGE_WORDS words; one list per text. "model": as language_model.Language reads its training text (diacritics off
by NFKD, language_model.WORD, no fold), one list per line of a text, streamed; lower case after NFKD, not before as
language_model does, since a compatibility sign decomposes to capitals (the TRADE MARK SIGN in six texts gives TM).
The tokenization of period_battery (letters by language, the whole folder sampled at once) is not offered: it holds
every text in memory.
"""

from __future__ import annotations

import metrics
import language_model
from pathlib import Path
from typing import Literal
from dataclasses import dataclass
from collections.abc import Iterator

from box.sources import paths
from box.sources.provenance import Source
from box.sources.provenance import file_source

Tokenizer = Literal["metrics", "model"]


def languages() -> list[str]:
    return sorted({path.name.split("_", 1)[0] for path in paths.PERIOD.glob("*.txt")})


def texts(language: str) -> list[CorpusText]:
    """
    The texts of a language in name order.

    Raises:
        ValueError: When the language has no text.
    """
    found = [CorpusText(path.stem, path) for path in sorted(paths.PERIOD.glob(f"{language}_*.txt"))]
    if not found:
        raise ValueError(f"no text of {language!r} in {paths.relative(paths.PERIOD)}")
    return found


def words(language: str, *, tokenizer: Tokenizer = "metrics", only: str | None = None, held_out: str | None = None) -> Iterator[list[str]]:
    """
    The words of a language (or of its one text `only`), text after text; held_out leaves one text out.

    Raises:
        ValueError: An unknown tokenizer, or a text `only` that is not of the language.
    """
    if tokenizer not in ("metrics", "model"):
        raise ValueError(f"unknown tokenizer {tokenizer!r}: metrics or model")

    chosen = [text for text in texts(language) if (only is None or text.name == only) and text.name != held_out]
    if only is not None and not chosen:
        raise ValueError(f"{only!r} is not a text of {language!r}")
    for text in chosen:
        if tokenizer == "metrics":
            yield ["".join(word) for word in metrics.language_words(text.path)]
            continue

        with text.path.open(encoding="utf-8", errors="replace") as lines:
            for line in lines:
                found = language_model.WORD.findall(language_model.strip_diacritics(line).lower())
                if found:
                    yield found


@dataclass(frozen=True, slots=True)
class CorpusText:
    name: str
    path: Path

    @property
    def source(self) -> Source:
        return file_source(self.path, "period")
