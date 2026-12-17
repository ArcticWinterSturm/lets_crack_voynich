"""Known-key demonstration of writer 57. Encode and decode with no spaces."""

import argparse
from itertools import permutations
from os.path import commonprefix
from writer_test import LETTERS, ROOT, Path, build, encode, decode, save, side, ambiguity

TABLE = build(True, 1, 4, False, "inner")


def lookahead():
    records = []
    for s, row in TABLE.items():
        for a, b in permutations(row, 2):
            x, j, _, _ = row[a]
            y = row[b][0]
            if not y.startswith(x):
                continue
            tail = y[len(x) :]
            assert tail
            words = [w for w, *_ in TABLE[j].values()]
            assert not any(w.startswith(tail) or tail.startswith(w) for w in words)
            more = max(len(commonprefix([w, tail])) for w in words) + 1
            records.append(dict(state=s + 1, a=a, b=b, short=x, long=y, tail=tail, after_short=j + 1, lookahead=more))
    return records


def run(root):
    assert ambiguity(TABLE)[-1] is None
    records = lookahead()
    print("prefix pairs", len(records), "maximum extra characters", max(r["lookahead"] for r in records))
    save(root / "prefix.tsv", records)
    rows = []
    for s, row in TABLE.items():
        assert len(row) == 17
        for c, (w, j, p, r) in row.items():
            assert "v" not in w and w.isalpha()
            rows.append(
                dict(
                    start=s + 1,
                    letter=c,
                    spoke=p + 1,
                    outer=j + 1,
                    inner=r or "copy",
                    shared=side(p, r) if r else 0,
                    output=w,
                )
            )
    save(root / "demo.tsv", rows)
    for start, message in [(2, "g"), (2, "h"), (7, "l"), (7, "m"), (2, "ghlm"), (2, "astra")]:
        words = encode(TABLE, start - 1, message)
        recovered = decode(TABLE, start - 1, "".join(words))
        assert recovered == [message]
        print(start, message, " ".join(words), "".join(words), recovered[0])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start", type=int, default=2)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--out", type=Path)
    group.add_argument("--encode", help="Message over " + LETTERS)
    group.add_argument("--decode", help="Joined ciphertext")
    args = parser.parse_args()
    if args.start - 1 not in TABLE:
        parser.error("Choose an eligible start in demo.tsv")
    if args.out:
        run(args.out)
    elif args.encode is not None:
        if set(args.encode) - set(LETTERS):
            parser.error("Use only letters in " + LETTERS)
        print("".join(encode(TABLE, args.start - 1, args.encode)))
    else:
        plain = decode(TABLE, args.start - 1, args.decode)
        if not plain:
            parser.error("No reading at this start")
        print(plain[0])
