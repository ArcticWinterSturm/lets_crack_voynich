"""Standalone demonstration of inner key 52. Only Python's standard library is needed."""

import argparse

# Letter, ordinary unit, primary spoke, ring. All positions are one-based.
CONTACTS = (
    ("a", "s", 35, 4),
    ("b", "al", 53, 4),
    ("c", "d", 37, 4),
    ("d", "sh", 55, 4),
    ("e", "m", 5, 4),
    ("f", "r", 23, 4),
    ("g", "y", 7, 3),
    ("h", "aiin", 59, 3),
    ("i", "e", 9, 3),
    ("l", "o", 61, 4),
    ("m", "ch", 45, 3),
    ("n", "x", 63, 4),
    ("o", "f", 13, 4),
    ("r", "l", 65, 4),
    ("s", "t", 49, 4),
    ("t", "k", 33, 3),
    ("u", "ar", 51, 3),
)
BY_LETTER = {c: (w, p, r) for c, w, p, r in CONTACTS}
BY_UNIT = {w: c for c, w, p, r in CONTACTS}


def turn(outer, letter, home):
    ordinary, p, r = BY_LETTER[letter]
    first = (outer + p - home - 1) % 68 + 1
    half = first == 19
    after = 53 if half else first
    return (
        outer,
        letter,
        p,
        first,
        (p + 33) % 68 + 1 if half else p,
        1 if after == 53 else r,
        "qo" if after == 53 else ordinary,
        after,
    )


def split(text):
    # All keys used by this demo have uniquely decodable spellings.
    prev = {0: None}
    for i in range(len(text)):
        if i not in prev:
            continue
        for w in (*BY_UNIT, "qo"):
            if text.startswith(w, i):
                assert i + len(w) not in prev
                prev[i + len(w)] = (i, w)
    if len(text) not in prev:
        raise ValueError("This spelling cannot be split into units of key 52.")
    words = []
    i = len(text)
    while i:
        i, w = prev[i]
        words.append(w)
    return words[::-1]


def trace(text, reading=False, home=7, start=53):
    if any(n % 2 != 1 or not 1 <= n <= 68 for n in (home, start)):
        raise ValueError("Start and home must be odd positions from 1 through 67.")
    s = start
    for symbol in split(text) if reading else text:
        if reading:
            if symbol == "qo":
                letter = next(c for c in BY_LETTER if turn(s, c, home)[6] == "qo")
            else:
                letter = BY_UNIT[symbol]
        else:
            letter = symbol
            if letter not in BY_LETTER:
                raise ValueError("Use only the letters " + "".join(BY_LETTER) + ".")
        step = turn(s, letter, home)
        if reading and step[6] != symbol:
            raise ValueError(f"At outer {s}, {symbol} would be replaced by {step[6]}.")
        yield step
        s = step[-1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--home", type=int, default=7)
    parser.add_argument("--start", type=int, default=53)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--encode")
    group.add_argument("--decode")
    args = parser.parse_args()
    reading = args.decode is not None
    text = args.decode if reading else (args.encode if args.encode is not None else "solis")
    try:
        table = list(trace(text, reading, args.home, args.start))
    except ValueError as exc:
        parser.error(str(exc))
    plain = "".join(row[1] for row in table)
    cipher = "".join(row[6] for row in table)
    assert list(trace(cipher, True, args.home, args.start)) == table
    assert list(trace(plain, False, args.home, args.start)) == table
    print("before input primary first_outer actual_spoke ring unit after")
    for row in table:
        print(*row)
    print("input", plain, "joined", cipher)


if __name__ == "__main__":
    main()
