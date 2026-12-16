"""Find unambiguous repair candidates, keeping the positions of intervening words."""

from __future__ import annotations

import argparse
import re
from collections import Counter
from pathlib import Path

from box import sources
from edits import inventory, options, save

ACTIONS = ("alone", "same", "o", "e", "k", "d", "t", "ch")


def sample(name: str, parts: dict) -> tuple:
    book = sources.pages(name)
    print(sources.banner(book))
    markers, edges = [], []
    memo = {}
    tokens = 0
    for line in book.lines():
        w = line[0]
        if w.page in ("f57v", "f66r"):
            continue
        fold = 0 if w.page == "fRos" else int(re.match(r"f(\d+)", w.page).group(1)) % 5
        prev = None
        count = 0
        step = 0
        for i, word in enumerate(line):
            tokens += 1
            if word.written not in memo:
                memo[word.written] = options(word.written, parts)
            ways = memo[word.written]
            if len(ways) == 1 and (action := next(iter(ways))) in ACTIONS:
                idx = len(markers)
                markers.append(
                    dict(
                        sample=name,
                        idx=idx,
                        fold=fold,
                        page=w.page,
                        locus=w.locus,
                        word=i + 1,
                        units_before=count,
                        step=step,
                        form=word.written,
                        action=action,
                        example=ways[action],
                    )
                )
                if prev is not None:
                    j = prev["word"] - 1
                    plain = (
                        all(x.before == " " for x in line[j + 1 : i + 1])
                        and (j == 0 or line[j].before == " ")
                        and (i + 1 == len(line) or line[i + 1].before == " ")
                        and all(not x.uncertain and "?" not in x.written for x in line[j : i + 1])
                    )
                    edges.append(
                        dict(
                            sample=name,
                            locus=w.locus,
                            fold=fold,
                            first=prev["idx"],
                            second=idx,
                            a=prev["action"],
                            b=action,
                            words=i - j,
                            units=count - prev["units_before"],
                            events=1,
                            plain=int(plain),
                            span=" ".join(x.written for x in line[j : i + 1]),
                        )
                    )
                prev = markers[-1]
                step += 1
            count += len(word.readings(1)[0])
    print(name, tokens, "tokens", len(markers), "markers", Counter(m["action"] for m in markers))
    print(
        name,
        len(edges),
        "pairs",
        sum(e["a"] != e["b"] for e in edges),
        "different",
        sum(e["plain"] for e in edges),
        "plain",
    )
    return markers, edges


def main(root: Path) -> None:
    root.mkdir(exist_ok=True, parents=True)
    parts, _ = inventory("unit")
    rows = [sample(name, parts) for name in ("zl", "it")]
    save(root / "markers.tsv", rows[0][0] + rows[1][0])
    save(root / "pairs.tsv", rows[0][1] + rows[1][1])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    main(parser.parse_args().out)
