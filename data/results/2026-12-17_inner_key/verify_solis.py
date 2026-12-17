"""Compare the standalone reader with every VM2 row for key 52 and all odd homes."""

from solis import CONTACTS, turn, trace
from inner_keys import ODD, ROOT, LETTERS, inner, read, move, plant

key = read(ROOT, "keys.tsv")[51]["units"].split()
assert "".join(c for c, w, p, r in CONTACTS) == LETTERS
assert [w for c, w, p, r in CONTACTS] == key
n = 0
for h in ODD:
    for s in ODD:
        for k, (c, w, p, r) in enumerate(CONTACTS):
            assert inner(h)[k][w] == [(p - 1, r)]
            a, b, d, f = move(h, key, s, k)
            row = turn(s + 1, c, h + 1)
            assert row[3] == (s + p - 1 - h) % 68 + 1
            assert row[4:] == (b + 1, d, a, f + 1)
            n += 1
plain = plant(1200)
for h in (7, 19):
    for s in ODD:
        enc = list(trace(plain, False, h, s + 1))
        text = "".join(r[6] for r in enc)
        assert list(trace(text, True, h, s + 1)) == enc
print("VM2 transitions", n, "Latin round trips", 2 * len(ODD), "letters each", len(plain))
