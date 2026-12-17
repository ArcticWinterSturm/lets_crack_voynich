"""A small reversible example for key 999 and home 32. Letters are already folded."""

import argparse
from writer17 import LETTERS, key, inverse, encode, decode, segment

ALPHABET = "aiin al am ar ch d e f k l o q r s sh t y".split()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start", type=int, default=1)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--encode", metavar="LETTERS")
    group.add_argument("--decode", metavar="EVA")
    args = parser.parse_args()
    if not 1 <= args.start <= 68:
        parser.error("Choose a start between 1 and 68.")
    table = key(ALPHABET, 31)
    inv = inverse(table)
    start = args.start - 1
    if args.encode is not None:
        if set(args.encode) - set(LETTERS):
            parser.error("Choose letters from " + LETTERS)
        units = encode(table, start, args.encode)
    else:
        text = args.decode if args.decode is not None else "qotkks"
        try:
            units = segment(ALPHABET, text)
        except ValueError as exc:
            parser.error(str(exc))
    plain = decode(inv, start, units)
    assert encode(table, start, plain) == units
    print("letters", plain, "joined", "".join(units))
    print("before input spoke ring unit after")
    s = start
    for letter in plain:
        w, j, p, ring = table[s][letter]
        print(s + 1, letter, p + 1, ring, w, j + 1)
        s = j
    if args.encode is None and args.decode is None:
        readings = [decode(inv, s, units) for s in range(68)]
        assert {w[1:] for w in readings} == {"astra"}
        print("all starts", len(readings), "distinct readings", len(set(readings)), "common suffix astra")


if __name__ == "__main__":
    main()
