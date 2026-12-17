"""A table-free version of the post-switch writer. Positions are one-based."""

from __future__ import annotations
import argparse
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "2026-12-16_return"))
from arrows import label, LETTERS


def usable(inner, outer):
    return (
        bool(label(outer - 1, 1))
        and (outer - inner) % 68 not in (11, 16, 51, 60)
        and (inner, outer) not in ((16, 13), (22, 67), (31, 62), (33, 3), (50, 13), (57, 27), (63, 60))
    )


def options(inner, outer, k):
    for change in (False, True):
        for p in range(k + 1, 69, 17):
            j = (outer + p - inner - 1) % 68 + 1
            left = label(j - 1, 1)
            target = (p, outer) if change else (inner, j)
            if not left or not usable(*target):
                continue
            right = label(p - 1, 4)
            if not right or (p == 8 and left == label(j - 2, 1)) or (p == 10 and left == label(j, 1)):
                right = label(p - 1, 3)
            if right:
                yield left + right, target, p, int(change)


def code(inner, outer):
    if not usable(inner, outer):
        raise ValueError(f"Forbidden starting pair {(inner,outer)}")
    choices = [options(inner, outer, k) for k in range(17)]
    selected = [next(g) for g in choices]
    words = [t[0] for t in selected]
    used = set(words)
    if len(used) == 17:
        return selected
    assert len(used) == 16
    for k in reversed(range(17)):
        if words.count(words[k]) == 2:
            for alternative in choices[k]:
                if alternative[0] not in used:
                    selected[k] = alternative
                    return selected
    raise AssertionError("One replacement should suffice")


def transform(state, text, decode=False):
    answer = []
    for symbol in (text.split() if decode else text.lower()):
        row = code(*state)
        if decode:
            k = [x[0] for x in row].index(symbol)
            answer.append(LETTERS[k])
        else:
            k = LETTERS.index(symbol)
            answer.append(row[k][0])
        state = row[k][1]
    return ("" if decode else " ").join(answer)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start", type=int, nargs=2, default=(1, 1), metavar=("INNER", "OUTER"), choices=range(1, 69))
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--encode")
    group.add_argument("--decode")
    args = parser.parse_args()
    print(
        transform(tuple(args.start), args.decode if args.decode is not None else args.encode, args.decode is not None)
    )
