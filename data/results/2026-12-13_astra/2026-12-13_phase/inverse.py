"""Look for distinct inputs giving identical text with known movement and endpoints."""

from collision import Discs, Split, cut, emit, example, layout


def alternatives(r, x, moves, start, end, fixed=True):
    dp = {(0, *start): (1, ())}
    for i, (base, k) in enumerate(moves):
        nxt = {}
        for (j, a, b, l), (count, path) in dp.items():
            if j == len(x):
                continue
            s = ((b - a) % 68, (l - a) % 68)
            for w, t, rel, da, h in r.options[s, x[j]]:
                if fixed and k != h:
                    continue
                if not x.startswith(w, j):
                    continue
                p = (a + rel) % 68
                u = (a + da) % 68
                z = (j + len(w), u, (t[0] + u) % 68, (t[1] + u) % 68)
                old, prior = nxt.get(z, (0, ()))
                dif = path + ((i, p, h),) if (p, h) != (base, k) else path
                if any(m % 17 != moves[n][0] % 17 for n, m, d in prior):
                    dif = prior
                nxt[z] = (count + old, dif)
        dp = nxt
    return dp.get((len(x), *end), (0, ()))


def main():
    r = Split(layout(Discs.drawn(), cut.UNIT, True), (43, 52))
    x, _end, _text = example()[0]
    state = (0, 0, 0)
    for i, j in [(0, 5), (5, 23), (23, 28), (28, 38), (38, 45), (0, 45)]:
        if i == 0:
            state = (0, 0, 0)
        t, w = emit(r, state, x[i:j])
        for fixed in [True, False]:
            n, d = alternatives(r, "".join(w), x[i:j], state, t, fixed)
            print(i, j, fixed, n, d[:5], flush=True)
        state = t


if __name__ == "__main__":
    main()
