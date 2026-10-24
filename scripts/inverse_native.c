/*
 * The inverse sieve's core in native code (inverse_sieve.py, Reader.read_pass and link_excess): a machine reads the
 * coarse text back into cells without the key, and the link word -> next word of the reading against the in-line
 * permutation. inverse_sieve.py builds every table (codebook, places, rows, the x log2 x table) and owns every
 * buffer; this file allocates nothing and calls nothing, so the shared object has no undefined symbols and loads
 * under any glibc. Built as lamac_native.c is (build_inverse_native.py: freestanding, -ffp-contract=off), so
 * x86_64 and aarch64 give the same numbers bit for bit, and the Python fallback of inverse_sieve.py the same too:
 * the same order of every sum and comparison, logarithms only from the caller's table.
 */
#include <stdint.h>
#include <stddef.h>

#define IN_ABI 1
#define STEPS 17
#define MAXW 256
#define MAXST 512
#define EPS 1e-9
#define EXPORT __attribute__((visibility("default")))

enum { B_NONE, B_PAGE, B_LINE, B_WORD, B_LETTER, B_PREVWORD, B_INDICATOR, B_AUTOKEY, B_PREVFIRST };
enum { M_NONE, M_LINE_FIRST, M_WORD_FIRST, M_WORD_LAST };
enum { T_CHAR, T_WORD, T_LINE };

typedef struct {
    /* the text */
    const int32_t *sym;          /* units of all words */
    const int32_t *word_start;   /* n_words + 1 */
    const int32_t *line_start;   /* n_lines + 1, word indices */
    const int32_t *page_start;   /* n_pages + 1, line indices */
    /* the codebook: context ctx = turn * quarters + quarter; entries of (ctx, first symbol) in book_start */
    const int32_t *book_start;   /* STEPS * quarters * n_sym + 1 */
    const int32_t *e_off;        /* piece symbols in e_sym, length e_len */
    const int32_t *e_len;
    const int32_t *e_sym;
    const int32_t *e_cell_off;   /* cells of the entry in e_cell, e_cell_n of them, ascending */
    const int32_t *e_cell_n;
    const int32_t *e_cell;
    const int32_t *e_first_place; /* the place of the first and last unit of the piece (prevfirst, prevword), -1 */
    const int32_t *e_last_place;
    const int32_t *sym_place;    /* the place of a symbol as a unit of the input ring, -1 */
    const int32_t *sym_row;      /* the row place of a symbol that is a row sign, -1 */
    const int32_t *row_off;      /* STEPS + 1: the coarse row sign of every place in row_sym */
    const int32_t *row_sym;
    const int32_t *cell_place;
    const int32_t *succ;         /* 4 x 4 */
    const int32_t *outdeg;       /* 4 */
    const double *logp;          /* n_cells */
    /* the reading: out_len[w] cells (0 = no piece) at out_cell[word_start[w] ...]; a word has at most as many cells as units */
    int32_t *out_len;
    int32_t *out_cell;
    int32_t *tmp_len;
    int32_t *tmp_cell;
    int32_t *best_len;
    int32_t *best_cell;
    double skip;
    int32_t n_sym, n_cells, n_words, n_lines, n_pages, quarters;
    int32_t base, step, skip_every, shift, has_graph, trigger, marker, pseudo;
    int32_t skipped, units, ambiguous, words;
    int32_t overflow;           /* set when a word is longer than MAXW or a position has more than MAXST states */
} Ctx;

typedef struct {
    int32_t line_turn, turn, letter_base, letter_no, off, forced, prev_last, prev_first;
} Line;

typedef struct {
    double cost;
    int32_t skipped, back_pos, back_idx, cell, first, last, tie;
    int32_t n, prev, q;
} State;

typedef struct {
    double cost;
    int32_t skipped, ambiguous, quarter;
} Counts;

static State layer[MAXW + 1][MAXST];
static int32_t layer_n[MAXW + 1];

EXPORT int32_t in_abi(void) { return IN_ABI; }
EXPORT int32_t in_ctx_size(void) { return (int32_t)sizeof(Ctx); }

static int32_t mod17(int32_t x) { return ((x % STEPS) + STEPS) % STEPS; }

static int32_t fire(const Ctx *c, int32_t q, int32_t cell) { return c->succ[q * 4 + cell % c->outdeg[q]]; }

static int32_t current(const Ctx *c, const Line *s, int32_t prev_cell, int32_t n) {
    int32_t t;
    if (c->base == B_LETTER)
        t = s->letter_base + c->step * (s->letter_no + n);
    else if (c->base == B_AUTOKEY && prev_cell >= 0)
        t = c->cell_place[prev_cell] + c->step;
    else
        t = s->turn;
    return mod17(t + s->off);
}

static int32_t overflow;

static void relax(int32_t pos, int32_t n, int32_t prev, int32_t q, double cost, int32_t skipped, int32_t bp, int32_t bi,
                  int32_t cell, int32_t first, int32_t last, int32_t tie) {
    State *L = layer[pos];
    int32_t i;
    for (i = 0; i < layer_n[pos]; i++)
        if (L[i].n == n && L[i].prev == prev && L[i].q == q) break;
    if (i == layer_n[pos]) {
        if (i == MAXST) { overflow = 1; return; }
        layer_n[pos]++;
    } else {
        State *o = &L[i];
        if (!(cost < o->cost - EPS)) {
            double d = cost - o->cost;
            if (d < 0) d = -d;
            if (d < EPS && (o->back_pos != bp || o->back_idx != bi)) o->tie = 1;
            return;
        }
    }
    L[i].cost = cost; L[i].skipped = skipped; L[i].back_pos = bp; L[i].back_idx = bi; L[i].cell = cell;
    L[i].first = first; L[i].last = last; L[i].tie = tie; L[i].n = n; L[i].prev = prev; L[i].q = q;
}

/* the Viterbi cut of the word w[0..len): cells to out (in order), returns their number; Counts and (first, last) places */
static int32_t cut(const Ctx *c, const int32_t *w, int32_t len, const Line *s, int32_t quarter, int32_t *out, Counts *res,
                   int32_t *first_place, int32_t *last_place) {
    int32_t autokey = c->base == B_AUTOKEY, letter = c->base == B_LETTER;
    int32_t char_q = c->has_graph && c->trigger == T_CHAR, spread = autokey || char_q;
    int32_t pos, i, j, k;
    if (len > MAXW) { overflow = 1; len = MAXW; }
    for (pos = 0; pos <= len; pos++) layer_n[pos] = 0;
    relax(0, 0, -1, quarter, 0.0, 0, -1, -1, -1, -1, -1, 0);
    for (pos = 0; pos < len; pos++) {
        for (i = 0; i < layer_n[pos]; i++) {
            State st = layer[pos][i];
            relax(pos + 1, st.n, st.prev, st.q, st.cost + c->skip, st.skipped + 1, pos, i, -1, -1, -1, 0);
            int32_t turn = current(c, s, st.prev, st.n);
            int32_t ctx = turn * c->quarters + (c->quarters > 1 ? st.q : 0);
            int32_t b = (ctx * c->n_sym + w[pos]);
            for (j = c->book_start[b]; j < c->book_start[b + 1]; j++) {
                int32_t pl = c->e_len[j], e = pos + pl;
                if (e > len) continue;
                const int32_t *p = c->e_sym + c->e_off[j];
                for (k = 0; k < pl && p[k] == w[pos + k]; k++) {}
                if (k < pl) continue;
                const int32_t *cells = c->e_cell + c->e_cell_off[j];
                int32_t nc = c->e_cell_n[j];
                if (spread) {
                    for (k = 0; k < nc; k++) {
                        int32_t cell = cells[k];
                        int32_t nq = char_q ? fire(c, st.q, cell) : st.q;
                        relax(e, letter ? (st.n + 1) % STEPS : 0, autokey ? cell : -1, nq, st.cost + c->logp[cell], st.skipped,
                              pos, i, cell, c->e_first_place[j], c->e_last_place[j], 0);
                    }
                } else {
                    int32_t cell = cells[0], same = 0;
                    for (k = 1; k < nc; k++)
                        if (c->logp[cells[k]] < c->logp[cell]) cell = cells[k];
                    for (k = 0; k < nc; k++) same += c->logp[cells[k]] == c->logp[cell];
                    relax(e, letter ? (st.n + 1) % STEPS : 0, -1, st.q, st.cost + c->logp[cell], st.skipped, pos, i, cell,
                          c->e_first_place[j], c->e_last_place[j], same > 1);
                }
            }
        }
    }
    int32_t end = 0, n_best = 0, amb, n_cells = 0;
    for (i = 1; i < layer_n[len]; i++)
        if (layer[len][i].cost < layer[len][end].cost) end = i;
    for (i = 0; i < layer_n[len]; i++) {
        double d = layer[len][i].cost - layer[len][end].cost;
        if (d < 0) d = -d;
        n_best += d < EPS;
    }
    amb = n_best > 1;
    res->cost = layer[len][end].cost;
    res->skipped = layer[len][end].skipped;
    res->quarter = layer[len][end].q;
    *first_place = -1;
    *last_place = -1;
    int32_t got_last = 0;
    pos = len;
    i = end;
    while (layer[pos][i].back_pos >= 0) {
        State *st = &layer[pos][i];
        amb = amb || st->tie;
        if (st->cell >= 0) {
            out[n_cells++] = st->cell;
            *first_place = st->first;
            if (!got_last) { *last_place = st->last; got_last = 1; }
        }
        int32_t bp = st->back_pos, bi = st->back_idx;
        pos = bp;
        i = bi;
    }
    for (i = 0, j = n_cells - 1; i < j; i++, j--) { int32_t t = out[i]; out[i] = out[j]; out[j] = t; }
    res->ambiguous = amb;
    return n_cells;
}

/* one line from its turn into tmp; the cost, and the quarter after it in *quarter */
static double read_line(Ctx *c, int32_t line, int32_t line_turn, int32_t *quarter, int32_t page_start, int32_t *cnt) {
    int32_t w0 = c->line_start[line], w1 = c->line_start[line + 1], k = c->step, q = *quarter;
    int32_t first_cut = 0;
    if (c->has_graph && (c->trigger == T_CHAR || c->trigger == T_WORD || page_start)) q = 0;
    if (w1 > w0 && c->base == B_INDICATOR) {
        int32_t s0 = c->word_start[w0];
        if (c->word_start[w0 + 1] > s0 && c->sym_row[c->sym[s0]] >= 0) first_cut = 1;
    }
    if (c->marker == M_LINE_FIRST && c->pseudo && w1 > w0) {
        int32_t s0 = c->word_start[w0] + first_cut;
        if (c->word_start[w0 + 1] > s0) {
            if (c->sym_row[c->sym[s0]] >= 0) line_turn = c->sym_row[c->sym[s0]];
            first_cut++;
        }
    }
    Line s;
    s.line_turn = s.turn = s.letter_base = line_turn;
    s.letter_no = s.off = 0;
    s.forced = s.prev_last = s.prev_first = -1;
    double cost = 0.0;
    int32_t last_cell = 0;
    for (int32_t w = w0; w < w1; w++) {
        int32_t word_no = w - w0;
        int32_t a = c->word_start[w], b = c->word_start[w + 1];
        if (word_no == 0) a += first_cut;
        if (a > b) a = b;
        if (s.forced >= 0) {
            s.turn = s.letter_base = s.forced;
            s.letter_no = s.off = 0;
            s.forced = -1;
        } else if (c->marker == M_WORD_FIRST && c->pseudo && b > a) {
            int32_t r = c->sym_row[c->sym[a]];
            if (r >= 0) { s.turn = s.letter_base = r; s.letter_no = s.off = 0; }
            a++;
        } else if (c->base == B_NONE) {
            s.turn = (c->marker == M_LINE_FIRST && c->pseudo) ? s.line_turn : 0;
        } else if (c->base == B_PAGE) {
            s.turn = s.line_turn;
        } else if (c->base == B_WORD || c->base == B_INDICATOR) {
            s.turn = mod17(s.line_turn + k * word_no);
        } else if (c->base == B_AUTOKEY) {
            s.turn = s.line_turn;
        } else if (c->base == B_PREVWORD || c->base == B_PREVFIRST) {
            int32_t place = c->base == B_PREVWORD ? s.prev_last : s.prev_first;
            if (place >= 0) s.turn = mod17(place + k);
        }
        if (c->skip_every && word_no && word_no % c->skip_every == 0) s.off += c->shift;
        if ((c->marker == M_LINE_FIRST || c->marker == M_WORD_FIRST) && !c->pseudo && (c->marker == M_WORD_FIRST || word_no == 0)) {
            int32_t t = current(c, &s, -1, 0), r0 = c->row_off[t], rn = c->row_off[t + 1] - r0, j;
            if (b - a >= rn) {
                for (j = 0; j < rn && c->sym[a + j] == c->row_sym[r0 + j]; j++) {}
                if (j == rn) a += rn;
            }
        }
        if (c->marker == M_WORD_LAST && c->pseudo && b > a) {
            int32_t r = c->sym_row[c->sym[b - 1]];
            if (r >= 0) s.forced = r;
            b--;
        }
        Counts res;
        int32_t fp, lp;
        int32_t n = cut(c, c->sym + a, b - a, &s, q, c->tmp_cell + c->word_start[w], &res, &fp, &lp);
        q = res.quarter;
        cost += res.cost;
        cnt[0] += res.skipped;
        cnt[1] += b - a;
        cnt[2] += res.ambiguous;
        cnt[3] += 1;
        c->tmp_len[w] = n;
        if (n) {
            s.letter_no += n;
            s.prev_first = fp;
            s.prev_last = lp;
            last_cell = c->tmp_cell[c->word_start[w] + n - 1];
        } else if (b > a) {
            s.prev_last = c->sym_place[c->sym[b - 1]];
            s.prev_first = c->sym_place[c->sym[a]];
        }
        if (c->has_graph && c->trigger == T_WORD) q = fire(c, q, last_cell);
    }
    if (c->has_graph && c->trigger == T_LINE) q = fire(c, q, last_cell);
    *quarter = q;
    return cost;
}

static void keep(Ctx *c, int32_t l0, int32_t l1) {
    for (int32_t w = c->line_start[l0]; w < c->line_start[l1]; w++) {
        c->best_len[w] = c->tmp_len[w];
        for (int32_t j = 0; j < c->tmp_len[w]; j++) c->best_cell[c->word_start[w] + j] = c->tmp_cell[c->word_start[w] + j];
    }
}

static void emit(Ctx *c, int32_t l0, int32_t l1, const int32_t *cnt) {
    for (int32_t w = c->line_start[l0]; w < c->line_start[l1]; w++) {
        c->out_len[w] = c->best_len[w];
        for (int32_t j = 0; j < c->best_len[w]; j++) c->out_cell[c->word_start[w] + j] = c->best_cell[c->word_start[w] + j];
    }
    c->skipped += cnt[0];
    c->units += cnt[1];
    c->ambiguous += cnt[2];
    c->words += cnt[3];
}

/* one pass over the text (Reader.read_pass) */
EXPORT void in_read(Ctx *c) {
    c->skipped = c->units = c->ambiguous = c->words = 0;
    overflow = 0;
    int32_t page_block = c->base == B_PAGE || c->base == B_LINE || c->base == B_NONE;
    for (int32_t p = 0; p < c->n_pages; p++) {
        int32_t l0 = c->page_start[p], l1 = c->page_start[p + 1], quarter = 0;
        if (page_block) {
            int32_t hs = c->base == B_NONE ? 1 : STEPS, have = 0, best_cnt[4] = {0, 0, 0, 0};
            double best = 0.0;
            for (int32_t h = 0; h < hs; h++) {
                int32_t q = quarter, cnt[4] = {0, 0, 0, 0};
                double cost = 0.0;
                for (int32_t l = l0; l < l1; l++) cost += read_line(c, l, mod17(h + c->step * (l - l0)), &q, l == l0, cnt);
                if (!have || cost < best) {
                    have = 1;
                    best = cost;
                    for (int32_t j = 0; j < 4; j++) best_cnt[j] = cnt[j];
                    keep(c, l0, l1);
                }
            }
            emit(c, l0, l1, best_cnt);
            continue;
        }
        for (int32_t l = l0; l < l1; l++) {
            int32_t h0 = 0, h1 = STEPS, have = 0, best_q = 0, best_cnt[4] = {0, 0, 0, 0};
            double best = 0.0;
            if (c->base == B_INDICATOR) {
                int32_t w = c->line_start[l];
                if (c->line_start[l + 1] > w && c->word_start[w + 1] > c->word_start[w]) {
                    int32_t r = c->sym_row[c->sym[c->word_start[w]]];
                    if (r >= 0) { h0 = r; h1 = r + 1; }
                }
            }
            for (int32_t h = h0; h < h1; h++) {
                int32_t q = quarter, cnt[4] = {0, 0, 0, 0};
                double cost = read_line(c, l, h, &q, l == l0, cnt);
                if (!have || cost < best) {
                    have = 1;
                    best = cost;
                    best_q = q;
                    for (int32_t j = 0; j < 4; j++) best_cnt[j] = cnt[j];
                    keep(c, l, l + 1);
                }
            }
            emit(c, l, l + 1, best_cnt);
            quarter = best_q;
        }
    }
    c->overflow = overflow;
}

/* ---- the link word -> next word ---- */

static uint64_t rotl(uint64_t x, int k) { return (x << k) | (x >> (64 - k)); }

static uint64_t next(uint64_t *s) {
    uint64_t r = rotl(s[1] * 5, 7) * 9, t = s[1] << 17;
    s[2] ^= s[0]; s[3] ^= s[1]; s[1] ^= s[2]; s[0] ^= s[3]; s[2] ^= t; s[3] = rotl(s[3], 45);
    return r;
}

static void sift(uint64_t *a, int64_t i, int64_t n) {
    for (;;) {
        int64_t l = 2 * i + 1, m = i;
        if (l < n && a[l] > a[m]) m = l;
        if (l + 1 < n && a[l + 1] > a[m]) m = l + 1;
        if (m == i) return;
        uint64_t t = a[i]; a[i] = a[m]; a[m] = t;
        i = m;
    }
}

static void heapsort(uint64_t *a, int64_t n) {
    for (int64_t i = n / 2 - 1; i >= 0; i--) sift(a, i, n);
    for (int64_t i = n - 1; i > 0; i--) { uint64_t t = a[0]; a[0] = a[i]; a[i] = t; sift(a, 0, i); }
}

/* sum of x log2 x over the run lengths of a sorted array */
static double runs(const uint64_t *a, int64_t n, const double *xlog) {
    double s = 0.0;
    int64_t i = 0;
    while (i < n) {
        int64_t j = i + 1;
        while (j < n && a[j] == a[i]) j++;
        s += xlog[j - i];
        i = j;
    }
    return s;
}

/*
 * Plug-in MI of neighbouring tokens inside segments: tok[seg_start[i] .. seg_start[i+1]) dense token ids (< 2^31).
 * pairs, left, right: scratch of n_tokens each. MI = (sum c log c - sum l log l - sum r log r) / n + log2 n.
 */
static double mi(const int32_t *tok, const int32_t *seg_start, int32_t n_seg, uint64_t *pairs, uint64_t *left, uint64_t *right,
                 const double *xlog, const double *log2n) {
    int64_t n = 0;
    for (int32_t s = 0; s < n_seg; s++)
        for (int32_t i = seg_start[s]; i + 1 < seg_start[s + 1]; i++) {
            pairs[n] = ((uint64_t)tok[i] << 32) | (uint64_t)tok[i + 1];
            left[n] = (uint64_t)tok[i];
            right[n] = (uint64_t)tok[i + 1];
            n++;
        }
    if (!n) return -1.0;
    heapsort(pairs, n);
    heapsort(left, n);
    heapsort(right, n);
    return (runs(pairs, n, xlog) - runs(left, n, xlog) - runs(right, n, xlog)) / (double)n + log2n[n];
}

/*
 * The excess of the MI over the in-line permutation (draws), for tokens already in segments; perm: scratch tokens.
 * Returns observed - mean of the nulls; *observed the observed MI; -1e300 when there is no pair.
 */
EXPORT double in_link(const int32_t *tok, const int32_t *seg_start, int32_t n_seg, int32_t draws, uint64_t seed0,
                      uint64_t seed1, uint64_t seed2, uint64_t seed3, int32_t *perm, uint64_t *pairs, uint64_t *left,
                      uint64_t *right, const double *xlog, const double *log2n, double *observed) {
    double obs = mi(tok, seg_start, n_seg, pairs, left, right, xlog, log2n);
    *observed = obs;
    if (obs < 0) return -1e300;
    uint64_t s[4] = {seed0, seed1, seed2, seed3};
    double sum = 0.0;
    int32_t n_tok = seg_start[n_seg];
    for (int32_t i = 0; i < n_tok; i++) perm[i] = tok[i];
    for (int32_t d = 0; d < draws; d++) {
        for (int32_t g = 0; g < n_seg; g++) {
            int32_t a = seg_start[g], m = seg_start[g + 1] - a;
            for (int32_t i = m - 1; i > 0; i--) {
                int32_t j = (int32_t)(next(s) % (uint64_t)(i + 1));
                int32_t t = perm[a + i]; perm[a + i] = perm[a + j]; perm[a + j] = t;
            }
        }
        sum += mi(perm, seg_start, n_seg, pairs, left, right, xlog, log2n);
    }
    return obs - sum / (double)draws;
}

static uint64_t word_key(const int32_t *cells, int32_t n) {
    uint64_t k = (uint64_t)n;
    for (int32_t i = 0; i < n; i++) k = k * 131u + (uint64_t)(cells[i] + 1);
    return k;
}

/*
 * The tokens of a reading for in_link: every line cut at its words without a piece into runs (an empty run dropped),
 * a token = the dense rank of the word's key among the keys of the text (variant 0 the word, 1 its inner part: the
 * cells without the first and the last, the empty key for a word of at most two cells). keys, sorted: scratch of
 * n_words. Returns the number of segments; tok and seg_start (n_segments + 1) filled.
 */
EXPORT int32_t in_tokens(const Ctx *c, int32_t variant, int32_t *tok, int32_t *seg_start, uint64_t *keys, uint64_t *sorted) {
    int32_t n = 0, n_seg = 0, run = 0;
    for (int32_t l = 0; l < c->n_lines; l++) {
        for (int32_t w = c->line_start[l]; w < c->line_start[l + 1]; w++) {
            int32_t len = c->out_len[w];
            if (!len) {
                if (run) { seg_start[n_seg++] = n - run; run = 0; }
                continue;
            }
            const int32_t *cells = c->out_cell + c->word_start[w];
            keys[n] = variant == 0 ? word_key(cells, len) : (len > 2 ? word_key(cells + 1, len - 2) : 0);
            sorted[n] = keys[n];
            n++;
            run++;
        }
        if (run) { seg_start[n_seg++] = n - run; run = 0; }
    }
    seg_start[n_seg] = n;
    heapsort(sorted, n);
    int64_t u = 0;
    for (int64_t i = 0; i < n; i++)
        if (!i || sorted[i] != sorted[u - 1]) sorted[u++] = sorted[i];
    for (int32_t i = 0; i < n; i++) {
        int64_t lo = 0, hi = u - 1;
        while (lo < hi) {
            int64_t mid = (lo + hi) / 2;
            if (sorted[mid] < keys[i]) lo = mid + 1; else hi = mid;
        }
        tok[i] = (int32_t)lo;
    }
    return n_seg;
}
