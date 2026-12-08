/*
 * The inner loop of box.battery.many_to_one_groups: many_to_one_native.c with the channel of homophones kept per
 * GROUP of symbols (that file is left as it is: finished runs carry its print). The gain of moving one symbol of a
 * many-to-one key to another letter, annealing by single moves and coordinate ascent. Freestanding (box.native): no libc, the tables of x log2 x and of
 * exponential variates come from the caller.
 *
 * symbols   the stream, every chain behind two pads; the pad is the symbol `size`, key[size] is the start letter
 * tri       (LETTERS + 1)^3 log2 probabilities, the start letter last
 * xlog      x log2 x for x = 0 .. the number of letters of the stream
 * wstart, w for every symbol the ends of the trigrams it stands in (CSR)
 * totals    per group and letter the tokens of the group's symbols with that letter; kept in step with key
 * offset    per symbol where the seventeen totals of its group start
 */

#define EXPORT __attribute__((visibility("default")))
#define LETTERS 17
#define SIDE 18

typedef unsigned long long u64;

EXPORT int m21g_abi(void) { return 1; }

static u64 next(u64 *state)
{
    u64 x = *state;
    x ^= x >> 12;
    x ^= x << 25;
    x ^= x >> 27;
    *state = x;
    return x * 0x2545F4914F6CDD1DULL;
}

static double gain(const int *symbols, const double *tri, const double *xlog, const int *counts, const int *wstart,
                   const int *w, const int *key, const int *all_totals, const int *offset, int symbol, int letter)
{
    const int *totals = all_totals + offset[symbol];
    int had = key[symbol];
    if (letter == had)
        return 0.0;

    double out = 0.0;
    for (int k = wstart[symbol]; k < wstart[symbol + 1]; k++) {
        int end = w[k];
        int s0 = symbols[end - 2], s1 = symbols[end - 1], s2 = symbols[end];
        int a = key[s0], b = key[s1], c = key[s2];
        out -= tri[(a * SIDE + b) * SIDE + c];
        if (s0 == symbol)
            a = letter;
        if (s1 == symbol)
            b = letter;
        if (s2 == symbol)
            c = letter;
        out += tri[(a * SIDE + b) * SIDE + c];
    }
    int count = counts[symbol];
    out -= xlog[totals[had] - count] + xlog[totals[letter] + count] - xlog[totals[had]] - xlog[totals[letter]];
    return out;
}

EXPORT double m21g_gain(const int *symbols, const double *tri, const double *xlog, const int *counts,
                        const int *wstart, const int *w, const int *key, const int *totals, const int *offset,
                        int symbol, int letter)
{
    return gain(symbols, tri, xlog, counts, wstart, w, key, totals, offset, symbol, letter);
}

static void move(const int *counts, int *key, int *all_totals, const int *offset, int symbol, int letter)
{
    int *totals = all_totals + offset[symbol];
    totals[key[symbol]] -= counts[symbol];
    totals[letter] += counts[symbol];
    key[symbol] = letter;
}

/*
 * heats[n_heats]: per heat `moves` proposals (a random symbol to a random letter), taken when
 * gain >= -heat * expo[random], expo being draws of -log2(uniform). Then up to `sweeps` sweeps in which every
 * symbol takes its best letter. Returns the number of sweeps of the ascent.
 */
EXPORT int m21g_search(const int *symbols, int size, const double *tri, const double *xlog, const int *counts,
                       const int *wstart, const int *w, int *key, int *totals, const int *offset,
                       const double *heats, int n_heats, int moves, const double *expo, int n_expo, int sweeps,
                       u64 *state)
{
    for (int h = 0; h < n_heats; h++) {
        for (int m = 0; m < moves; m++) {
            int symbol = (int)(next(state) % (u64)size);
            int letter = (int)(next(state) % (u64)LETTERS);
            if (!counts[symbol] || letter == key[symbol])
                continue;
            double found = gain(symbols, tri, xlog, counts, wstart, w, key, totals, offset, symbol, letter);
            if (found >= -heats[h] * expo[next(state) % (u64)n_expo])
                move(counts, key, totals, offset, symbol, letter);
        }
    }

    int done = 0;
    for (; done < sweeps; done++) {
        int changed = 0;
        int first = (int)(next(state) % (u64)size);
        for (int k = 0; k < size; k++) {
            int symbol = (first + k) % size;
            if (!counts[symbol])
                continue;
            int best = key[symbol];
            double most = 1e-9;
            for (int letter = 0; letter < LETTERS; letter++) {
                double found = gain(symbols, tri, xlog, counts, wstart, w, key, totals, offset, symbol, letter);
                if (found > most) {
                    most = found;
                    best = letter;
                }
            }
            if (best != key[symbol]) {
                move(counts, key, totals, offset, symbol, best);
                changed = 1;
            }
        }
        if (!changed)
            break;
    }
    return done;
}
