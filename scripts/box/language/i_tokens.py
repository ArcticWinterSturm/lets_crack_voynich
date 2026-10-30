"""
The number of i of the a family as a token per word (i_state_mark: tokens_of, FAMILY). Taken verbatim from
i_state_mark.py in phase 1b of the refactor.
"""

from __future__ import annotations

import re

from box.language import e_state

FAMILY = re.compile(r"ai+n")


def tokens_of(text) -> list[e_state.Token]:
    out = []
    for page in text:
        for p, paragraph in enumerate(page.paragraphs):
            for k, line in enumerate(paragraph):
                rank = 0
                for n, w in enumerate(line):
                    if "?" in w.written:
                        continue
                    m = FAMILY.search(w.written)
                    if m is None:
                        continue
                    key = f"{w.written[: m.start() + 1]}·{w.written[m.end() - 1 :]}"
                    out.append(e_state.Token(page.name, key, m.end() - m.start() - 2, k == 0, (page.name, p, k), rank, 0 < n < len(line) - 1))
                    rank += 1
    return out
