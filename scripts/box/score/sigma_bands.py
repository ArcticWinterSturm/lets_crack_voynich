"""
The bands of sigma of the number of e and i per word on a page (wheel_e_inverse): the tokens and sigmas of the
manuscript's hands (manuscript_tokens, manuscript_sigmas, hand_lengths, HANDS), the sigmas of a grid of wheel
settings (grid_sigmas, latin_stream) and whether a value lies in the manuscript's band (in_band). Taken verbatim
from wheel_e_inverse.py in phase 1b of the refactor.
"""

from __future__ import annotations

import math
from box.language import e_words
from box.language import i_tokens
from box.score import page_sigma
from dataclasses import dataclass

from box import sources
from box.plaintext import latin17

BAND = (0.5, 2.0)
HANDS = ("2", "3")
MIN_PAGE_E = page_sigma.MIN_PAGE_ITEMS["e"]
MIN_PAGE_I = page_sigma.MIN_PAGE_ITEMS["i"]


@dataclass(frozen=True)
class Token:
    page: object
    key: object
    value: int


def latin_stream(letters: int) -> list[int]:
    """Folded Latin letters from the period's Latin texts in order, long enough for every chunk."""
    out: list[int] = []
    for text in sources.corpora.texts("latin"):
        out += latin17.LatinModel.letters_of(text.name, 80_000)
        if len(out) >= letters:
            return out[:letters]
    raise ValueError(f"the Latin texts hold {len(out)} letters, {letters} needed")


def canonical_length(word) -> int:
    return len(min(word.readings(), key=lambda r: (len(r), r)))


def hand_lengths(setting: sources.Sources | None = None) -> list[int]:
    """The canonical lengths of the words of hands 1 to 3; setting = the battery's sources (None: sources.pages as always)."""
    return [canonical_length(w) for h in HANDS for page in hand_text(h, setting) for para in page.paragraphs for line in para for w in line if "?" not in w.written]


def hand_text(hand: str, setting: sources.Sources | None) -> sources.Text:
    return sources.pages(hands=hand) if setting is None else setting.pages(hands=hand)


def e_value(written: str) -> tuple[object, int]:
    p = e_words.parse(written)
    return p.skeleton, p.total


def i_value(written: str) -> tuple[object, int] | None:
    return page_sigma.i_item(written)


def i_raw(written: str) -> int:
    found = i_tokens.FAMILY.search(written)
    return found.end() - found.start() - 2 if found else 0


def sigma_of(tokens: list[Token], min_items: int) -> float:
    """f66r_column_e.page_sigma; NaN with fewer than two pages that hold enough items."""
    pages = {t.page for t in tokens}
    counts = {p: 0 for p in pages}
    for t in tokens:
        counts[t.page] += 1
    if sum(n >= min_items for n in counts.values()) < 2:
        return math.nan
    return page_sigma.page_sigma(tokens, min_items)[0]


def tokens_of_pages(pages: dict[object, list[str]]) -> tuple[list[Token], list[Token], list[Token], list[Token]]:
    e_tok, e_raw, i_tok, i_all = [], [], [], []
    for page, words in pages.items():
        for w in words:
            key, value = e_value(w)
            e_tok.append(Token(page, key, value))
            e_raw.append(Token(page, 0, value))
            found = i_value(w)
            if found is not None:
                i_tok.append(Token(page, *found))
            i_all.append(Token(page, 0, i_raw(w)))
    return e_tok, e_raw, i_tok, i_all


def grid_sigmas(pages: dict[object, list[str]]) -> dict[str, float]:
    e_tok, e_raw, i_tok, i_all = tokens_of_pages(pages)
    return {"e": sigma_of(e_tok, MIN_PAGE_E), "e raw": sigma_of(e_raw, MIN_PAGE_E), "i": sigma_of(i_tok, MIN_PAGE_I), "i raw": sigma_of(i_all, MIN_PAGE_E)}


def manuscript_tokens(hand: str, setting: sources.Sources | None = None) -> dict[str, list]:
    text = hand_text(hand, setting)
    e = e_words.tokens_all(e_words.words_of(text))
    i = i_tokens.tokens_of(text)
    raw_i = [Token(w.page, 0, i_raw(w.written)) for page in text for para in page.paragraphs for line in para for w in line if "?" not in w.written]
    return {
        "e": [Token(t.page, t.key, t.value) for t in e],
        "e raw": [Token(t.page, 0, t.value) for t in e],
        "i": [Token(t.page, t.key, t.value) for t in i],
        "i raw": raw_i,
        "e rs": [Token(t.page, e_words.rs_merged(w.parsed), w.parsed.total) for t, w in zip(e, e_words.words_of(text))],
    }


def manuscript_sigmas(tokens: dict[str, list]) -> dict[str, float]:
    return {k: sigma_of(v, MIN_PAGE_I if k == "i" else MIN_PAGE_E) for k, v in tokens.items()}


def in_band(value: float, reference: float) -> str:
    if math.isnan(value):
        return "nan"
    ratio = value / reference
    return "under" if ratio < BAND[0] else "over" if ratio > BAND[1] else "in"
