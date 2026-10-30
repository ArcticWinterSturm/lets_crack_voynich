"""
The signs of f66r as the figures draw them: the tokens of the page (tokens, Token), the groups of signs
(groups_of_signs), a sign as shown (shown) and the glyphs (glyphs). Taken verbatim from f66r_wheel_match.py
(archived) in phase 1b of the refactor.
"""

from __future__ import annotations

import corpus
from figures.ring_words import is_word

Token = tuple[str, ...]


def groups_of_signs(rows: dict) -> list[list[str]]:
    """
    The signs of the second column by the word of the first column they stand at: a word has the signs from
    the one nearest to it down to the one before the sign nearest to the next word.
    """
    signs = rows["znak"]
    firsts = [min(range(len(signs)), key=lambda place: abs(signs[place].middle - word.middle)) for word in rows["slovo"]]
    return [[shown(sign.text) for sign in signs[first:last]] for first, last in zip(firsts, firsts[1:] + [len(signs)])]


def tokens(name: str, ring: list) -> list[Token]:
    out: list[Token] = []
    for item in ring:
        text = item[0]
        if name == "prstenec3" and text == "vo":
            out += [("v",), ("169",)]
        elif "@" in text:
            out += [(text[1:4],)] + [(sign,) for sign in text[5:]]
        elif is_word(name, item):
            out.append(glyphs(text))
        else:
            out += [(sign,) for sign in glyphs(text)]
    return out


def glyphs(text: str) -> Token:
    return tuple(corpus.glyphs_of(text.replace(",", "").replace("'", ""), False))


def shown(text: str) -> str:
    return text.replace("@", "").replace(";", "")
