"""Write from a hidden start, recover it from a label or a fixed opening input."""

import argparse
from itertools import product
from graph import build, ROOT, Path

from writer_test import LETTERS, decode, encode, save
from writer_test import read


def marks():
    row = next(
        r for r in read(ROOT, "labels.tsv") if r["writer"] == "57" and r["goal"] == "start" and r["split"] == "0"
    )
    return {int(a) - 1: int(b) for a, b in (x.split("/") for x in row["labels"].split())}


TABLE = build(True, 1, 4, False, "inner")
LABEL = marks()
CUE = "do"


def send(s, plain, method):
    if not plain or set(plain) - set(LETTERS) or s not in TABLE:
        raise ValueError("Choose a listed start and a nonempty message over " + LETTERS)
    if method == "label":
        return str(LABEL[s]) + "".join(encode(TABLE, s, plain))
    return "".join(encode(TABLE, s, CUE + plain))


def receive(text, method):
    candidates = []
    for s in TABLE:
        if method == "label":
            if not text.startswith(str(LABEL[s])):
                continue
            c = text[1:]
        else:
            c = text
            if not text.startswith("".join(encode(TABLE, s, CUE))):
                continue
        for plain in decode(TABLE, s, c):
            if method == "cue":
                if not plain.startswith(CUE):
                    continue
                plain = plain[len(CUE) :]
            if plain:
                candidates.append((s, plain))
    if len(candidates) != 1:
        raise ValueError("Expected one legal nonempty message")
    return candidates[0]


def check(out):
    rows = []
    for s in TABLE:
        code = "".join(encode(TABLE, s, CUE))
        rows.append(dict(start=s + 1, mark=LABEL[s], cue=code))
    assert all(not a["cue"].startswith(b["cue"]) for a, b in product(rows, repeat=2) if a != b)
    save(out / "openings.tsv", rows)
    messages = list(LETTERS) + ["astra", LETTERS, "ghlm", "ttuu"]
    for method in ("label", "cue"):
        for s, plain in product(TABLE, messages):
            written = send(s, plain, method)
            assert receive(written, method) == (s, plain)
            if (s, plain) in ((1, "b"), (55, "t"), (1, "astra")):
                print(method, s + 1, plain, written)
        print(method, "round trips", len(TABLE) * len(messages))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--method", choices=["cue", "label"], default="cue")
    parser.add_argument("--start", type=int)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--out", type=Path)
    group.add_argument("--encode")
    group.add_argument("--decode")
    args = parser.parse_args()
    try:
        if args.out:
            check(args.out)
        elif args.encode is not None:
            if args.start is None:
                parser.error("Choose --start from openings.tsv")
            print(send(args.start - 1, args.encode, args.method))
        else:
            if args.start is not None:
                parser.error("Decoding recovers the start")
            s, plain = receive(args.decode, args.method)
            print(s + 1, plain)
    except ValueError as exc:
        parser.error(str(exc))
