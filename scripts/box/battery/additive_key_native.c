/*
 * The inner loop of box.battery.additive_key: a key in which every class of words is a short list of parameters, the
 * place of the class on the row of seventeen is the sum of their values mod 17 and the letter is the letter the
 * alphabet has at that place. The gain of a move (one parameter to another value, two places of the alphabet
 * swapped), annealing by single moves and coordinate ascent. Freestanding (box.native): no libc, the tables of
 * x log2 x and of exponential variates come from the caller.
 *
 * stream    the classes of the words, every chain behind two pads; the pad is the class n_classes, its letter the
 *           start letter (clet[n_classes] = LETTERS)
 * ends      the positions of the stream that are not pads
 * tri       (LETTERS + 1)^3 log2 probabilities, the start letter last
 * xlog      x log2 x for x = 0 .. the number of words of the stream
 * parts     per class its n_parts parameters
 * pc        per parameter the classes it is a part of (CSR by pc_start)
 * pw        per parameter the ends of the trigrams a word of one of its classes stands in (CSR by pw_start)
 * span      per parameter the reach of its value: -span .. span mod 17 (8: every value; negative: the parameter
 *           is frozen, no move touches it)
 * theta     the value of every parameter, 0 .. 16
 * sigma     the letter at every place of the row
 * clet      the letter of every class, kept in step with theta and sigma
 * totals    per letter the words of its classes, kept in step
 */

#define EXPORT __attribute__((visibility("default")))
#define LETTERS 17
#define SIDE 18

typedef unsigned long long u64;

typedef struct {
    const int *stream;
    const int *ends;
    const double *tri;
    const double *xlog;
    const int *counts;
    const int *parts;
    const int *pc_start;
    const int *pc;
    const int *pw_start;
    const int *pw;
    const int *span;
    int *theta;
    int *sigma;
    int *clet;
    int *totals;
    int n_ends;
    int n_parts;
    int n_classes;
    int n_params;
} Ctx;

EXPORT int ak_abi(void) { return 3; }

static u64 next(u64 *state)
{
    u64 x = *state;
    x ^= x >> 12;
    x ^= x << 25;
    x ^= x >> 27;
    *state = x;
    return x * 0x2545F4914F6CDD1DULL;
}

static double bits_at(const Ctx *c, int end)
{
    int a = c->clet[c->stream[end - 2]], b = c->clet[c->stream[end - 1]], d = c->clet[c->stream[end]];
    return c->tri[(a * SIDE + b) * SIDE + d];
}

static double window_bits(const Ctx *c, int param)
{
    double out = 0.0;
    for (int k = c->pw_start[param]; k < c->pw_start[param + 1]; k++)
        out += bits_at(c, c->pw[k]);
    return out;
}

static double all_bits(const Ctx *c)
{
    double out = 0.0;
    for (int k = 0; k < c->n_ends; k++)
        out += bits_at(c, c->ends[k]);
    return out;
}

static double crowd(const Ctx *c)
{
    double out = 0.0;
    for (int letter = 0; letter < LETTERS; letter++)
        out += c->xlog[c->totals[letter]];
    return out;
}

static void relabel(const Ctx *c, int cls)
{
    int sum = 0;
    for (int k = 0; k < c->n_parts; k++)
        sum += c->theta[c->parts[cls * c->n_parts + k]];
    int letter = c->sigma[sum % LETTERS];
    c->totals[c->clet[cls]] -= c->counts[cls];
    c->totals[letter] += c->counts[cls];
    c->clet[cls] = letter;
}

static void set_param(const Ctx *c, int param, int value)
{
    c->theta[param] = value;
    for (int k = c->pc_start[param]; k < c->pc_start[param + 1]; k++)
        relabel(c, c->pc[k]);
}

static void swap_places(const Ctx *c, int i, int j)
{
    int had = c->sigma[i];
    c->sigma[i] = c->sigma[j];
    c->sigma[j] = had;
    for (int cls = 0; cls < c->n_classes; cls++)
        relabel(c, cls);
}

/* Both leave the move done; the caller undoes it by the same call with the old value (the same two places). */
static double moved_param(const Ctx *c, int param, int value)
{
    double before = window_bits(c, param) - crowd(c);
    set_param(c, param, value);
    return window_bits(c, param) - crowd(c) - before;
}

static double moved_swap(const Ctx *c, int i, int j)
{
    double before = all_bits(c) - crowd(c);
    swap_places(c, i, j);
    return all_bits(c) - crowd(c) - before;
}

static int value_in_reach(const Ctx *c, int param, u64 *state)
{
    int span = c->span[param];
    if (span >= LETTERS / 2)
        return (int)(next(state) % (u64)LETTERS);
    return ((int)(next(state) % (u64)(2 * span + 1)) - span + LETTERS) % LETTERS;
}

static int reaches(const Ctx *c, int param, int value)
{
    int span = c->span[param];
    return span >= 0 && (span >= LETTERS / 2 || value <= span || value >= LETTERS - span);
}

/* kind 0: parameter a to the value b; kind 1: the places a and b swapped. The state is left as it was. */
EXPORT double ak_gain(const Ctx *c, int kind, int a, int b)
{
    double out;
    if (kind == 0) {
        int had = c->theta[a];
        out = moved_param(c, a, b);
        set_param(c, a, had);
    } else {
        out = moved_swap(c, a, b);
        swap_places(c, a, b);
    }
    return out;
}

/*
 * heats[n_heats]: per heat `moves` proposals, a random parameter to a random value in its reach or (LETTERS in
 * n_params + LETTERS of them) two places swapped, taken when gain >= -heat * expo[random], expo being draws of
 * -log2(uniform). Then up to `sweeps` sweeps in which every parameter takes its best value in reach and every swap
 * that gains is taken. With swaps = 0 the order of the alphabet is left as it is. Returns the number of sweeps of
 * the ascent.
 */
EXPORT int ak_search(const Ctx *c, const double *heats, int n_heats, int moves, const double *expo, int n_expo,
                     int sweeps, int swaps, u64 *state)
{
    for (int h = 0; h < n_heats; h++) {
        for (int m = 0; m < moves; m++) {
            int pick = (int)(next(state) % (u64)(c->n_params + LETTERS));
            double bound = -heats[h] * expo[next(state) % (u64)n_expo];
            if (pick < c->n_params) {
                if (c->span[pick] < 0 || c->pc_start[pick] == c->pc_start[pick + 1])
                    continue;
                int had = c->theta[pick];
                int value = value_in_reach(c, pick, state);
                if (value == had)
                    continue;
                if (moved_param(c, pick, value) < bound)
                    set_param(c, pick, had);
            } else {
                int i = pick - c->n_params;
                int j = (int)(next(state) % (u64)LETTERS);
                if (i == j || !swaps)
                    continue;
                if (moved_swap(c, i, j) < bound)
                    swap_places(c, i, j);
            }
        }
    }

    int done = 0;
    for (; done < sweeps; done++) {
        int changed = 0;
        int first = (int)(next(state) % (u64)c->n_params);
        for (int k = 0; k < c->n_params; k++) {
            int param = (first + k) % c->n_params;
            if (c->pc_start[param] == c->pc_start[param + 1])
                continue;
            int had = c->theta[param];
            int best = had;
            double most = 1e-9;
            for (int value = 0; value < LETTERS; value++) {
                if (value == had || !reaches(c, param, value))
                    continue;
                double found = moved_param(c, param, value);
                set_param(c, param, had);
                if (found > most) {
                    most = found;
                    best = value;
                }
            }
            if (best != had) {
                set_param(c, param, best);
                changed = 1;
            }
        }
        for (int i = 0; swaps && i < LETTERS; i++) {
            for (int j = i + 1; j < LETTERS; j++) {
                if (moved_swap(c, i, j) > 1e-9)
                    changed = 1;
                else
                    swap_places(c, i, j);
            }
        }
        if (!changed)
            break;
    }
    return done;
}

/*
 * The fit of an additive key to wished letters: rows[n_rows * n_parts] are rows of parameters, letters[] the letter
 * wished of each and weight[] its words. From `tries` random starts (the values of the parameters used[] in their
 * reach, a random order of the alphabet) exact single moves until a sweep changes nothing: every parameter takes the
 * value in reach under which most words agree, two places of the alphabet are swapped when that gains. The best
 * start is left in theta (other parameters untouched) and sigma; work has room for n_params numbers. Returns the
 * words that agree. ur holds per used parameter its rows (CSR by ur_start).
 */
EXPORT int ak_fit(const int *rows, const int *letters, const int *weight, int n_rows, int n_parts, const int *span,
                  const int *used, int n_used, const int *ur_start, const int *ur, int tries, int *theta, int *sigma,
                  int *work, int n_params, u64 *state)
{
    int best = -1;
    int cur[LETTERS], inv[LETTERS], table[LETTERS][LETTERS], gains[LETTERS];
    Ctx reach = {.span = span};

    for (int k = 0; k < n_params; k++)
        work[k] = theta[k];
    for (int t = 0; t < tries; t++) {
        for (int k = 0; k < n_used; k++)
            work[used[k]] = value_in_reach(&reach, used[k], state);
        for (int k = 0; k < LETTERS; k++)
            cur[k] = k;
        for (int k = LETTERS - 1; k > 0; k--) {
            int j = (int)(next(state) % (u64)(k + 1));
            int had = cur[k];
            cur[k] = cur[j];
            cur[j] = had;
        }

        int agreed = 0;
        for (int sweep = 0; sweep < 100; sweep++) {
            int changed = 0;
            for (int k = 0; k < LETTERS; k++)
                inv[cur[k]] = k;
            for (int u = 0; u < n_used; u++) {
                int param = used[u];
                for (int v = 0; v < LETTERS; v++)
                    gains[v] = 0;
                for (int k = ur_start[u]; k < ur_start[u + 1]; k++) {
                    int row = ur[k];
                    int rest = -work[param];
                    for (int p = 0; p < n_parts; p++)
                        rest += work[rows[row * n_parts + p]];
                    gains[((inv[letters[row]] - rest) % LETTERS + LETTERS) % LETTERS] += weight[row];
                }
                int value = work[param];
                for (int v = 0; v < LETTERS; v++)
                    if (reaches(&reach, param, v) && gains[v] > gains[value])
                        value = v;
                if (value != work[param]) {
                    work[param] = value;
                    changed = 1;
                }
            }

            for (int i = 0; i < LETTERS; i++)
                for (int j = 0; j < LETTERS; j++)
                    table[i][j] = 0;
            for (int row = 0; row < n_rows; row++) {
                int place = 0;
                for (int p = 0; p < n_parts; p++)
                    place += work[rows[row * n_parts + p]];
                table[place % LETTERS][letters[row]] += weight[row];
            }
            for (int i = 0; i < LETTERS; i++) {
                for (int j = i + 1; j < LETTERS; j++) {
                    if (table[i][cur[j]] + table[j][cur[i]] > table[i][cur[i]] + table[j][cur[j]]) {
                        int had = cur[i];
                        cur[i] = cur[j];
                        cur[j] = had;
                        changed = 1;
                    }
                }
            }
            agreed = 0;
            for (int i = 0; i < LETTERS; i++)
                agreed += table[i][cur[i]];
            if (!changed)
                break;
        }

        if (agreed > best) {
            best = agreed;
            for (int k = 0; k < n_used; k++)
                theta[used[k]] = work[used[k]];
            for (int k = 0; k < LETTERS; k++)
                sigma[k] = cur[k];
        }
    }
    return best;
}
