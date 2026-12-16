"""I544. Two reversible hypothetical bench programs on a counted copy of row 2."""
import re
from functools import cache
from itertools import product

from box.sources import wheel
from box.wheel.programs import Program

N = 17
MODES = ("RESET", "CARRY")
BENCH = re.compile(r"c([ktpf])h")


@cache
def bands():
    """Short wheel programs supply pieces. Their arrangement is a hypothesis."""
    device = wheel.device()

    def read(r, i, cut="whole"):
        piece = device.run(Program(r, (), cut), i, 0)
        if not piece:
            raise ValueError((r, i, cut))
        return piece

    def item(word, cut="whole"):
        return read(*device.text_index[word][0], cut)

    o, l, d, r, k, m, f, t, s, y, e, p = (
        read(2, j) for j in (0, 1, 2, 3, 6, 7, 8, 10, 11, 14, 15, 42)
    )
    qo = item("qokar", "first2")
    ring, i = device.text_index["chety"][0]
    ch = device.glyphs[ring][i][0]
    sh, a, aiin = map(item, ("sh", "a", "aiin"))
    dy, ody = item("dshdy", "last2"), item("karody", "last3")
    aiir = item("daiir").removeprefix(d)
    return (
        (o, l, d, r, qo, ch, k, m, f, p, t, s, sh, aiin, y, e, a),
        (e+f, l, e+k, r, e+t, ch, k, e+p, f, p, t, s, sh, e+ch, e+sh, e+l, e+r),
        (o, a+l, dy, a+r, ody, e+ody, e+e+ody, a+m, o+r, o+l, aiin, aiir,
         e+y, e+e+y, y, e+dy, e+e+dy),
    )


ROLES = {2: (0, 2), 3: (0, 1, 2), 4: (0, 1, 1, 2)}


@cache
def vocabulary():
    """Invert the unmarked spelling without knowing the state or the length."""
    table = {}
    rows = bands()
    for n, roles in ROLES.items():
        for path in product(range(N), repeat=n):
            word = "".join(rows[b][j] for b, j in zip(roles, path))
            if word in table:
                raise ValueError((word, table[word], path))
            table[word] = path
    return table


def path_of(word):
    return vocabulary().get(BENCH.sub(r"\1", word))


@cache
def step(mode, s, band, j):
    piece = bands()[band][j]
    if j < s and piece[-1] in "ktpf":
        return piece[:-1] + "c" + piece[-1] + "h", 0 if mode == "RESET" else j
    return piece, j


def encode(letters, s, mode):
    """Letters are positions in the secret key order, all positions zero based."""
    if mode not in MODES or s not in range(N) or len(letters) not in ROLES:
        raise ValueError((mode, s, len(letters)))
    out = []
    for band, offset in zip(ROLES[len(letters)], letters):
        if offset not in range(N):
            raise ValueError(offset)
        piece, s = step(mode, s, band, (s + offset) % N)
        out.append(piece)
    return "".join(out), s


def project(word, s, mode):
    """Follow observed marks for diagnosis alone. Also count mark contradictions."""
    if mode not in MODES or s not in range(N):
        raise ValueError((mode, s))
    path = path_of(word)
    if path is None:
        raise ValueError(word)
    offsets, errors, at = [], 0, 0
    for band, j in zip(ROLES[len(path)], path):
        offsets.append((j - s) % N)
        bare = bands()[band][j]
        expected, _ = step(mode, s, band, j)
        if word.startswith(bare, at):
            actual, s = bare, j
        else:
            actual = bare[:-1] + "c" + bare[-1] + "h"
            if bare[-1] not in "ktpf" or not word.startswith(actual, at):
                raise ValueError(word)
            s = 0 if mode == "RESET" else j
        errors += actual != expected
        at += len(actual)
    if at != len(word):
        raise ValueError(word)
    return tuple(offsets), s, errors


def decode(word, s, mode):
    letters, end, errors = project(word, s, mode)
    if errors:
        raise ValueError(f"{word} has {errors} illegal gallows markings")
    return letters, end
