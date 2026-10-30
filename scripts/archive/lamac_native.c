/*
 * The annealing loop of the wheel breakers in native code: lamac_kolo.WheelJob.anneal_wheel (key moves and the
 * scan of the seventeen turns per state or per page) and lamac.Job.anneal with one state, scored as
 * lamac.Scorer (trigram bits of the touched letters, drops, cells). lamac_native.py builds the tables and owns
 * every buffer; this file allocates nothing and calls nothing, so the shared object has no undefined symbols and
 * loads under any glibc. Built by scripts/build_native.py for aarch64 and x86_64 with -ffp-contract=off and its
 * own exp(), so both architectures give the same chain bit for bit.
 *
 * Text model: position i (a sign occurrence) writes the key string of its current output symbol cur_sym[i]; the
 * letters of all positions in order are one stream. The output symbol of i at turn t is out_sym[i * TURNS + t].
 * Symbol n_symbols is the void one (a device output that writes nothing): length 0 forever, never in the key, so
 * never proposed and without a cell price; its positions pay the drop price as an empty output does in Python.
 * The alphabet, the symbols and the trigram table are data from the caller, of any size.
 */
#include <stdint.h>
#include <stddef.h>

#define NS_ABI 1
#define TURNS 17
#define MAXLEN 3
#define EXPORT __attribute__((visibility("default")))

typedef struct {
    double drop_cost;
    double cell_unit;
    double swap_share;
    double total_bits;
    double best_bits;
    const int32_t *out_sym;
    const int32_t *state_start;
    const int32_t *state_pos;
    const int32_t *page_start;
    const int32_t *page_state;
    const int32_t *page_turn;
    const uint8_t *big;
    const double *logp;
    const double *letter_cum;
    int32_t *turns;
    int32_t *cur_sym;
    int8_t *key_len;
    int8_t *key_ch;
    int32_t *occ;
    uint32_t *stamp;
    int32_t *buf_pos;
    int32_t *buf_sym;
    int32_t *buf_list;
    int8_t *best_len;
    int8_t *best_ch;
    int32_t *best_turns;
    uint64_t rng[4];
    int32_t n;
    int32_t n_states;
    int32_t n_symbols;
    int32_t n_letters;
    int32_t n_prop_letters;
    int32_t n_pages;
    int32_t cap;
    int32_t best_on_accept;
    int32_t has_best;
    uint32_t stamp_gen;
} Ctx;

static inline uint64_t rotl(uint64_t x, int k) { return (x << k) | (x >> (64 - k)); }

/* xoshiro256** */
static uint64_t next_u64(Ctx *c) {
    uint64_t *s = c->rng;
    const uint64_t result = rotl(s[1] * 5, 7) * 9;
    const uint64_t t = s[1] << 17;
    s[2] ^= s[0];
    s[3] ^= s[1];
    s[1] ^= s[2];
    s[0] ^= s[3];
    s[2] ^= t;
    s[3] = rotl(s[3], 45);
    return result;
}

static double rnd(Ctx *c) { return (double)(next_u64(c) >> 11) * (1.0 / 9007199254740992.0); }

static int32_t randrange(Ctx *c, int32_t n) { return (int32_t)(next_u64(c) % (uint64_t)n); }

/* exp(x) for the acceptance test, x <= 0 in practice: range reduction by ln 2 (fdlibm split) and a degree-13
 * Taylor polynomial, |error| ~ 1e-16 relative; the same operations on both architectures. */
static double ns_exp(double x) {
    if (x < -708.0)
        return 0.0;
    if (x > 709.0)
        x = 709.0;
    double kf = x * 1.44269504088896338700e+00;
    int64_t k = (int64_t)(kf < 0 ? kf - 0.5 : kf + 0.5);
    double r = (x - (double)k * 6.93147180369123816490e-01) - (double)k * 1.90821492927058770002e-10;
    double p = 1.0 / 6227020800.0;
    p = p * r + 1.0 / 479001600.0;
    p = p * r + 1.0 / 39916800.0;
    p = p * r + 1.0 / 3628800.0;
    p = p * r + 1.0 / 362880.0;
    p = p * r + 1.0 / 40320.0;
    p = p * r + 1.0 / 5040.0;
    p = p * r + 1.0 / 720.0;
    p = p * r + 1.0 / 120.0;
    p = p * r + 1.0 / 24.0;
    p = p * r + 1.0 / 6.0;
    p = p * r + 0.5;
    p = p * r + 1.0;
    p = p * r + 1.0;
    union {
        double d;
        uint64_t u;
    } scale;
    scale.u = (uint64_t)(k + 1023) << 52;
    return p * scale.d;
}

static inline int sym_len(const Ctx *c, int32_t i) { return c->key_len[c->cur_sym[i]]; }

static inline int sym_ch(const Ctx *c, int32_t i, int k) { return c->key_ch[MAXLEN * c->cur_sym[i] + k]; }

/* lamac.Scorer.term: -log2 p(letter k of position i | the two letters before it, none where the text begins). */
static double term(const Ctx *c, int32_t i, int k) {
    const int32_t none = c->n_letters;
    int32_t near = none, far = none, got = 0, j = i, upto = k;
    for (;;) {
        for (int q = upto - 1; q >= 0; --q) {
            if (got == 0) {
                near = sym_ch(c, j, q);
                got = 1;
            } else {
                far = sym_ch(c, j, q);
                got = 2;
                break;
            }
        }
        if (got == 2 || --j < 0)
            break;
        upto = sym_len(c, j);
    }
    return c->logp[((size_t)far * (size_t)(none + 1) + (size_t)near) * (size_t)none + (size_t)sym_ch(c, i, k)];
}

static uint32_t next_gen(Ctx *c) {
    if (++c->stamp_gen == 0) {
        for (size_t s = 0; s < (size_t)c->n * MAXLEN; ++s)
            c->stamp[s] = 0;
        c->stamp_gen = 1;
    }
    return c->stamp_gen;
}

static inline double mark(Ctx *c, uint32_t gen, int32_t i, int k) {
    size_t s = (size_t)i * MAXLEN + (size_t)k;
    if (c->stamp[s] == gen)
        return 0.0;
    c->stamp[s] = gen;
    return term(c, i, k);
}

static inline int32_t next_full(const Ctx *c, int32_t j) {
    while (j < c->n && sym_len(c, j) == 0)
        ++j;
    return j;
}

/* lamac.Scorer.touched summed: the letters of the positions and the first two letters after each, once each. */
static double touched_bits(Ctx *c, const int32_t *pos, int32_t np) {
    uint32_t gen = next_gen(c);
    double total = 0.0;
    for (int32_t p = 0; p < np; ++p) {
        int32_t i = pos[p];
        int len = sym_len(c, i);
        for (int k = 0; k < len; ++k)
            total += mark(c, gen, i, k);
        int32_t j = next_full(c, i + 1);
        if (j >= c->n)
            continue;
        total += mark(c, gen, j, 0);
        if (sym_len(c, j) > 1) {
            total += mark(c, gen, j, 1);
            continue;
        }
        int32_t j2 = next_full(c, j + 1);
        if (j2 < c->n)
            total += mark(c, gen, j2, 0);
    }
    return total;
}

static int32_t count_empty(const Ctx *c, const int32_t *pos, int32_t np) {
    int32_t e = 0;
    for (int32_t p = 0; p < np; ++p)
        e += sym_len(c, pos[p]) == 0;
    return e;
}

static double cell_cost(const Ctx *c, int len) { return c->cell_unit * (len == 0 ? 1 : len - 1); }

static int same_string(const Ctx *c, int32_t z, int len, const int8_t *ch) {
    if (c->key_len[z] != len)
        return 0;
    for (int k = 0; k < len; ++k)
        if (c->key_ch[MAXLEN * z + k] != ch[k])
            return 0;
    return 1;
}

static void set_key(Ctx *c, int32_t z, int len, const int8_t *ch) {
    c->key_len[z] = (int8_t)len;
    for (int k = 0; k < len; ++k)
        c->key_ch[MAXLEN * z + k] = ch[k];
}

static int32_t occurring_list(Ctx *c) {
    int32_t k = 0;
    for (int32_t z = 0; z < c->n_symbols; ++z)
        if (c->occ[z] > 0)
            c->buf_list[k++] = z;
    return k;
}

static int8_t weighted_letter(Ctx *c) {
    double u = rnd(c) * c->letter_cum[c->n_prop_letters - 1];
    int32_t i = 0;
    while (i < c->n_prop_letters - 1 && !(u < c->letter_cum[i]))
        ++i;
    return (int8_t)i;
}

/* lamac.Job.proposal: one letter changed, one added or taken away, dropped or brought back; 0 when no change. */
static int proposal(Ctx *c, int32_t z, int8_t *out, int *out_len) {
    int max_len = c->big[z] ? 3 : 1;
    int len = c->key_len[z];
    const int8_t *cur = c->key_ch + MAXLEN * z;
    for (int k = 0; k < len; ++k)
        out[k] = cur[k];
    int new_len = len;
    double r = rnd(c);
    if (r < 0.5 && len) {
        int k = randrange(c, len);
        out[k] = weighted_letter(c);
    } else if (r < 0.75) {
        if (len && (len == max_len || rnd(c) < 0.5))
            new_len = len - 1;
        else
            out[new_len++] = weighted_letter(c);
    } else {
        if (len)
            new_len = 0;
        else
            out[new_len++] = weighted_letter(c);
    }
    if (new_len > max_len || same_string(c, z, new_len, out))
        return 0;
    *out_len = new_len;
    return 1;
}

/* lamac.allowed over the occurring symbols in buf_list[0:nocc]. */
static int allowed(const Ctx *c, int32_t z, int len, const int8_t *ch, int32_t nocc) {
    if (len == 0) {
        int32_t empty = 0;
        for (int32_t q = 0; q < nocc; ++q) {
            int32_t y = c->buf_list[q];
            empty += y != z && c->key_len[y] == 0;
        }
        int32_t quarter = nocc / 4;
        return empty + 1 <= (quarter > 1 ? quarter : 1);
    }
    int32_t same = 0;
    for (int32_t q = 0; q < nocc; ++q) {
        int32_t y = c->buf_list[q];
        same += y != z && same_string(c, y, len, ch);
    }
    return len > 1 ? same == 0 : same < c->cap;
}

static int32_t positions_of(Ctx *c, int32_t z, int32_t z2) {
    int32_t np = 0;
    for (int32_t i = 0; i < c->n; ++i)
        if (c->cur_sym[i] == z || c->cur_sym[i] == z2)
            c->buf_pos[np++] = i;
    return np;
}

/* The new total when the key entries of syms get the given strings (try_positions / try_changes); kept when
 * `accept`, else rolled back. */
static double key_change(Ctx *c, int n_changes, const int32_t *syms, const int *lens, const int8_t *chs, int32_t np,
                         int accept) {
    int8_t old_ch[2 * MAXLEN];
    int old_len[2];
    double cell_delta = 0.0;
    for (int q = 0; q < n_changes; ++q)
        cell_delta += cell_cost(c, lens[q]) - cell_cost(c, c->key_len[syms[q]]);
    double old_bits = touched_bits(c, c->buf_pos, np);
    int32_t old_drops = count_empty(c, c->buf_pos, np);
    for (int q = 0; q < n_changes; ++q) {
        old_len[q] = c->key_len[syms[q]];
        for (int k = 0; k < MAXLEN; ++k)
            old_ch[MAXLEN * q + k] = c->key_ch[MAXLEN * syms[q] + k];
    }
    for (int q = 0; q < n_changes; ++q)
        set_key(c, syms[q], lens[q], chs + MAXLEN * q);
    double new_bits = touched_bits(c, c->buf_pos, np);
    int32_t new_drops = count_empty(c, c->buf_pos, np);
    double bits = c->total_bits - old_bits + new_bits + c->drop_cost * (double)(new_drops - old_drops) + cell_delta;
    if (!accept)
        for (int q = n_changes - 1; q >= 0; --q)
            set_key(c, syms[q], old_len[q], old_ch + MAXLEN * q);
    return bits;
}

/* Turn changes write cur_sym of the positions in buf_pos from the turn of their state; buf_sym keeps the old. */
static double turn_trial(Ctx *c, int32_t np, const int32_t *new_sym) {
    double old_bits = touched_bits(c, c->buf_pos, np);
    int32_t old_drops = count_empty(c, c->buf_pos, np);
    for (int32_t p = 0; p < np; ++p) {
        int32_t i = c->buf_pos[p];
        c->buf_sym[p] = c->cur_sym[i];
        c->cur_sym[i] = new_sym[p];
    }
    double new_bits = touched_bits(c, c->buf_pos, np);
    int32_t new_drops = count_empty(c, c->buf_pos, np);
    for (int32_t p = 0; p < np; ++p)
        c->cur_sym[c->buf_pos[p]] = c->buf_sym[p];
    return c->total_bits - old_bits + new_bits + c->drop_cost * (double)(new_drops - old_drops);
}

static void turn_commit(Ctx *c, int32_t np, const int32_t *new_sym) {
    for (int32_t p = 0; p < np; ++p) {
        int32_t i = c->buf_pos[p];
        c->occ[c->cur_sym[i]]--;
        c->cur_sym[i] = new_sym[p];
        c->occ[new_sym[p]]++;
    }
}

static void save_best(Ctx *c) {
    c->best_bits = c->total_bits / c->n;
    for (int32_t z = 0; z < c->n_symbols; ++z) {
        c->best_len[z] = c->key_len[z];
        for (int k = 0; k < MAXLEN; ++k)
            c->best_ch[MAXLEN * z + k] = c->key_ch[MAXLEN * z + k];
    }
    for (int32_t s = 0; s < c->n_states; ++s)
        c->best_turns[s] = c->turns[s];
    c->has_best = 1;
}

static int accepted(Ctx *c, double bits, double t, int32_t np) {
    double d = (bits - c->total_bits) / c->n;
    return d <= 0 || rnd(c) < ns_exp(-d * c->n / (t * 3 * (np > 1 ? np : 1)));
}

/* A key move: returns 0 for a move the Python loop `continue`s past, 1 otherwise; *took tells acceptance. */
static int key_move(Ctx *c, double t, int *took) {
    int32_t nocc = occurring_list(c);
    if (nocc == 0)
        return 0;
    int32_t syms[2];
    int lens[2];
    int8_t chs[2 * MAXLEN] = {0};
    int n_changes;
    int32_t z = c->buf_list[randrange(c, nocc)];
    if (rnd(c) < c->swap_share && (c->best_on_accept == 0 || nocc > 1)) {
        int32_t other = c->buf_list[randrange(c, nocc)];
        int la = c->key_len[z], lb = c->key_len[other];
        if (z == other || same_string(c, other, la, c->key_ch + MAXLEN * z) || la > (c->big[other] ? 3 : 1) ||
            lb > (c->big[z] ? 3 : 1))
            return 0;
        syms[0] = z;
        lens[0] = lb;
        syms[1] = other;
        lens[1] = la;
        for (int k = 0; k < MAXLEN; ++k) {
            chs[k] = c->key_ch[MAXLEN * other + k];
            chs[MAXLEN + k] = c->key_ch[MAXLEN * z + k];
        }
        n_changes = 2;
    } else {
        int len;
        if (!proposal(c, z, chs, &len) || !allowed(c, z, len, chs, nocc))
            return 0;
        syms[0] = z;
        lens[0] = len;
        n_changes = 1;
    }
    int32_t np = positions_of(c, syms[0], n_changes == 2 ? syms[1] : -1);
    double bits = key_change(c, n_changes, syms, lens, chs, np, 0);
    *took = accepted(c, bits, t, np);
    if (*took) {
        for (int q = 0; q < n_changes; ++q)
            set_key(c, syms[q], lens[q], chs + MAXLEN * q);
        c->total_bits = bits;
    }
    return 1;
}

static int32_t state_positions(Ctx *c, int32_t s, int32_t np) {
    for (int32_t q = c->state_start[s]; q < c->state_start[s + 1]; ++q)
        c->buf_pos[np++] = c->state_pos[q];
    return np;
}

/* The scan of the seventeen turns of one state; 0 when the state has no positions. */
static int state_turn_move(Ctx *c, double t, int32_t *cand_sym) {
    int32_t s = randrange(c, c->n_states);
    int32_t np = state_positions(c, s, 0);
    if (np == 0)
        return 0;
    double best_bits = 0.0;
    int32_t best_turn = -1;
    for (int32_t cand = 0; cand < TURNS; ++cand) {
        if (cand == c->turns[s])
            continue;
        for (int32_t p = 0; p < np; ++p)
            cand_sym[p] = c->out_sym[(size_t)c->buf_pos[p] * TURNS + cand];
        double bits = turn_trial(c, np, cand_sym);
        if (best_turn < 0 || bits - c->total_bits < best_bits - c->total_bits) {
            best_bits = bits;
            best_turn = cand;
        }
    }
    if (accepted(c, best_bits, t, np)) {
        for (int32_t p = 0; p < np; ++p)
            cand_sym[p] = c->out_sym[(size_t)c->buf_pos[p] * TURNS + best_turn];
        turn_commit(c, np, cand_sym);
        c->turns[s] = best_turn;
        c->total_bits = best_bits;
    }
    return 1;
}

static void page_symbols(Ctx *c, int32_t g, int32_t offset, int32_t *cand_sym) {
    int32_t p = 0;
    for (int32_t e = c->page_start[g]; e < c->page_start[g + 1]; ++e) {
        int32_t s = c->page_state[e], turn = c->page_turn[(size_t)e * TURNS + offset];
        for (int32_t q = c->state_start[s]; q < c->state_start[s + 1]; ++q, ++p)
            cand_sym[p] = c->out_sym[(size_t)c->state_pos[q] * TURNS + turn];
    }
}

/* The scan of the seventeen offsets of one page (turn of a line = the page's offset plus its line step). */
static void page_turn_move(Ctx *c, double t, int32_t *cand_sym) {
    int32_t g = randrange(c, c->n_pages);
    int32_t np = 0;
    for (int32_t e = c->page_start[g]; e < c->page_start[g + 1]; ++e)
        np = state_positions(c, c->page_state[e], np);
    if (np == 0)
        return;
    int32_t now = c->turns[c->page_state[c->page_start[g]]];
    double best_bits = 0.0;
    int32_t best_offset = -1;
    for (int32_t offset = 0; offset < TURNS; ++offset) {
        if (offset == now)
            continue;
        page_symbols(c, g, offset, cand_sym);
        double bits = turn_trial(c, np, cand_sym);
        if (best_offset < 0 || bits - c->total_bits < best_bits - c->total_bits) {
            best_bits = bits;
            best_offset = offset;
        }
    }
    if (accepted(c, best_bits, t, np)) {
        page_symbols(c, g, best_offset, cand_sym);
        turn_commit(c, np, cand_sym);
        for (int32_t e = c->page_start[g]; e < c->page_start[g + 1]; ++e)
            c->turns[c->page_state[e]] = c->page_turn[(size_t)e * TURNS + best_offset];
        c->total_bits = best_bits;
    }
}

EXPORT int32_t ns_abi(void) { return NS_ABI; }

EXPORT int32_t ns_ctx_size(void) { return (int32_t)sizeof(Ctx); }

EXPORT double ns_full_bits(Ctx *c) {
    double total = 0.0;
    int32_t empty = 0;
    for (int32_t i = 0; i < c->n; ++i) {
        int len = sym_len(c, i);
        empty += len == 0;
        for (int k = 0; k < len; ++k)
            total += term(c, i, k);
    }
    total += c->drop_cost * (double)empty;
    for (int32_t z = 0; z < c->n_symbols; ++z)
        total += cell_cost(c, c->key_len[z]);
    return total;
}

/* cur_sym and occ from the turns, total_bits from scratch. */
EXPORT void ns_init(Ctx *c) {
    for (int32_t z = 0; z <= c->n_symbols; ++z)
        c->occ[z] = 0;
    for (int32_t s = 0; s < c->n_states; ++s)
        for (int32_t q = c->state_start[s]; q < c->state_start[s + 1]; ++q) {
            int32_t i = c->state_pos[q];
            c->cur_sym[i] = c->out_sym[(size_t)i * TURNS + c->turns[s]];
            c->occ[c->cur_sym[i]]++;
        }
    c->total_bits = ns_full_bits(c);
}

/* For the differential test: the total after the key entries change (strings MAXLEN-strided), kept when accept. */
EXPORT double ns_try_key(Ctx *c, int32_t n_changes, const int32_t *syms, const int32_t *lens, const int8_t *chs,
                         int32_t accept) {
    int ln[2] = {lens[0], n_changes > 1 ? lens[1] : 0};
    int32_t np = positions_of(c, syms[0], n_changes > 1 ? syms[1] : -1);
    double bits = key_change(c, n_changes, syms, ln, chs, np, accept);
    if (accept)
        c->total_bits = bits;
    return bits;
}

/* For the differential test: the total after state s takes the turn, kept when accept. */
EXPORT double ns_try_turn(Ctx *c, int32_t s, int32_t turn, int32_t accept, int32_t *cand_sym) {
    int32_t np = state_positions(c, s, 0);
    for (int32_t p = 0; p < np; ++p)
        cand_sym[p] = c->out_sym[(size_t)c->buf_pos[p] * TURNS + turn];
    double bits = turn_trial(c, np, cand_sym);
    if (accept) {
        turn_commit(c, np, cand_sym);
        c->turns[s] = turn;
        c->total_bits = bits;
    }
    return bits;
}

/* Moves [m_from, m_to) of an annealing of `moves`, as WheelJob.anneal_wheel with a fixed step (best_on_accept 0)
 * or Job.anneal with one state (best_on_accept 1). cand_sym: scratch of n. */
EXPORT void ns_anneal(Ctx *c, int64_t m_from, int64_t m_to, int64_t moves, int32_t *cand_sym) {
    for (int64_t m = m_from; m < m_to; ++m) {
        double t = 0.08 * (1.0 - (double)m / (double)moves) + 0.001;
        int took = 0;
        if (c->best_on_accept) {
            if (!key_move(c, t, &took) || !took)
                continue;
        } else {
            double r = rnd(c);
            if (r < 0.025 && c->n_states > 1) {
                if (c->n_pages) {
                    page_turn_move(c, t, cand_sym);
                    continue;
                }
                if (!state_turn_move(c, t, cand_sym))
                    continue;
            } else if (!key_move(c, t, &took)) {
                continue;
            }
        }
        if (!c->has_best || c->total_bits / c->n < c->best_bits - 0.001)
            save_best(c);
    }
}
