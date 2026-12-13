"""Can the e/o pair on neighbouring lines be two spellings of the same input?"""

from seam_link import Chain, Discs, Split, close, cut, fragments, layout


def main():
    book = {loc: w for loc, w in fragments() if loc in {f"f83r.{i}" for i in [1, 2, 3, 4, 6]}}
    r = Split(layout(Discs.drawn(), cut.UNIT, False), (52, 52))
    tied(r, book, True)


def tied(r, book, verbose):
    fixed = None
    _, pairs = close(r, book["f83r.4"])
    chain = Chain(r, [book[f"f83r.{i}"] for i in (1, 2, 3, 4, 6)])
    for q, k in sorted({(q, k) for ch, q, k in pairs}):
        chs = {ch: 1 for ch, b, i in pairs if (b, i) == (q, k)}
        domains = {"chedy": chs, "qekaiin": {q: 1 << k}, "qokaiin": {q: 1 << k}}
        chain.visits = 0
        ans = chain.solve(chain.rows, domains)
        if verbose:
            print(q, k, "visits", chain.visits, flush=True)
        if ans:
            fixed = {
                w: tuple((k + bits.bit_length() - 1) % 17 for k in shape)
                for w, choices in ans.items()
                for shape, bits in choices.items()
            }
            if verbose:
                print(
                    "example",
                    sorted(
                        (w, next(iter(choices)), next(iter(choices.values())).bit_length() - 1)
                        for w, choices in ans.items()
                    ),
                    flush=True,
                )
        else:
            if verbose:
                print("impossible", flush=True)
    return fixed


if __name__ == "__main__":
    main()
