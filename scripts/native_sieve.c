/*
 * The hot loops of the sieve (sieve_axes.walk for a text with the scribe, and the shuffling measures of
 * sieve_targets.Lazy) in native code, bit for bit the Python ones: the random generator IS CPython's (MT19937
 * with getrandbits, _randbelow, random, shuffle, choice, choices as random.py draws them); the Python side
 * hands its state in and takes it back, so every draw is the draw Python would make. Floating point: only
 * IEEE + - * / (built with -ffp-contract=off, no FMA) and log2 through the pointer of the libm log2 the
 * Python process uses for math.log2. Sums of floats are left to Python (sum() differs between versions).
 *
 * Freestanding: no libc, every buffer comes from the caller (native_sieve.py). Built by build_native_sieve.py.
 */

typedef unsigned int u32;
typedef int i32;
typedef long long i64;
typedef unsigned char u8;

#define EXPORT __attribute__((visibility("default")))
#define MT_N 624
#define MT_M 397
#define TURNS 17
#define SIGNS 12
#define WORD_CAP 16384

#define ABI 2
#define SEAM_TRIES 8

typedef struct {
    u32 mt[MT_N];
    i32 index;
} Rng;

static u32 genrand(Rng *r) {
    u32 y;
    if (r->index >= MT_N) {
        int kk;
        for (kk = 0; kk < MT_N - MT_M; kk++) {
            y = (r->mt[kk] & 0x80000000u) | (r->mt[kk + 1] & 0x7fffffffu);
            r->mt[kk] = r->mt[kk + MT_M] ^ (y >> 1) ^ ((y & 1u) ? 0x9908b0dfu : 0u);
        }
        for (; kk < MT_N - 1; kk++) {
            y = (r->mt[kk] & 0x80000000u) | (r->mt[kk + 1] & 0x7fffffffu);
            r->mt[kk] = r->mt[kk + (MT_M - MT_N)] ^ (y >> 1) ^ ((y & 1u) ? 0x9908b0dfu : 0u);
        }
        y = (r->mt[MT_N - 1] & 0x80000000u) | (r->mt[0] & 0x7fffffffu);
        r->mt[MT_N - 1] = r->mt[MT_M - 1] ^ (y >> 1) ^ ((y & 1u) ? 0x9908b0dfu : 0u);
        r->index = 0;
    }
    y = r->mt[r->index++];
    y ^= (y >> 11);
    y ^= (y << 7) & 0x9d2c5680u;
    y ^= (y << 15) & 0xefc60000u;
    y ^= (y >> 18);
    return y;
}

/* random._randbelow_with_getrandbits for 0 < n < 2**32: getrandbits(k) = genrand >> (32 - k). */
static u32 randbelow(Rng *r, u32 n) {
    int k = 32 - __builtin_clz(n);
    u32 x = genrand(r) >> (32 - k);
    while (x >= n)
        x = genrand(r) >> (32 - k);
    return x;
}

static double random01(Rng *r) {
    u32 a = genrand(r) >> 5, b = genrand(r) >> 6;
    return (a * 67108864.0 + b) * (1.0 / 9007199254740992.0);
}

static void shuffle(Rng *r, i32 *x, i32 n) {
    for (i32 i = n - 1; i >= 1; i--) {
        i32 j = (i32)randbelow(r, (u32)(i + 1));
        i32 t = x[i];
        x[i] = x[j];
        x[j] = t;
    }
}

static i32 mod17(i64 x) {
    i64 m = x % TURNS;
    return (i32)(m < 0 ? m + TURNS : m);
}

/* ------------------------------------------------------------------------------------------------ the walk */

typedef struct {
    /* the machine (device x core) */
    const i32 *cell_start, *cell_pos;      /* n_cells + 1; the positions of every cell, in Device.cells order */
    const i32 *piece_at;                   /* (pos * 17 + turn) * 4 + quarter -> piece, -1 none */
    const i32 *quarter_of;                 /* pos * 17 + turn */
    const i32 *det_write;                  /* (cell * 17 + turn) * 4 + quarter -> piece, -1 (cell rule not any) */
    const i32 *piece_off, *piece_len, *piece_units;
    const i32 *cell_place;                 /* per cell */
    const i32 *unit_place;                 /* per unit, -1 */
    const i32 *succ, *succ_len;            /* 4 x 4, 4 */
    const i32 *row_off, *row_len, *row_units; /* row sign units of the 17 places */
    const i32 *sign_unit, *sign_place;     /* the 12 ROW_SIGNS */
    /* the text */
    const i32 *key_cell;                   /* char -> cell, -1 */
    const i32 *letter_cell;                /* the key's letters in order -> cell */
    const i32 *word_off, *word_len, *chars;
    const i32 *syl_off, *syl_start, *syl_len;
    const i32 *src_off, *src_len, *src_units; /* the wheel's items (sieve_axes.neutral_source) */
    const i32 *seam_off, *seam_first;      /* per coarse symbol: the first symbols of the words that may follow */
    const i32 *pool;
    const i32 *bench_of;                   /* unit -> bench symbol, -1 */
    const i32 *shape, *page_lines;
    double f, errors;
    i32 n_cells, n_lang_words, n_src, n_pool, n_letters, n_pages, n_units;
    i32 any, in_q, graph_on, trigger;      /* trigger 0 char, 1 word, 2 line */
    i32 base, step, skip, every, shift;    /* base: see native_sieve.BASES; skip 0, 'w' 1, 'p' 2 */
    i32 unit_kind, null_kind, nullstate, q_mode, marker, pseudo;
    i32 u_e, u_o, u_y, u_q, u_k, u_t, u_p, u_f;
    /* out */
    i32 *tok_type, *type_off, *type_len, *type_syms, *hash;
    i32 cap_tokens, cap_types, cap_syms, hcap;
    i32 n_tokens, n_types, n_type_syms, error;
    i64 lost, done;
    Rng rng;
} Walk;

enum { B_NONE, B_PAGE, B_LINE, B_WORD, B_LETTER, B_PREVWORD, B_INDICATOR, B_AUTOKEY, B_PREVFIRST };
enum { U_LETTER, U_GROUP, U_SYLLABLE, U_WORD };
enum { N_INSIDE, N_WORD, N_SEAMWORD };
enum { Q_NONE, Q_SEAM, Q_NEXT, Q_YQO };
enum { M_NONE, M_LINE_FIRST, M_WORD_FIRST, M_WORD_LAST };

typedef struct {
    i32 page_turn, line_turn, indicator, line_marker, phase, turn, letter_base, letter_no, line_letters, off, forced;
    i32 prev_last, prev_first, prev_cell, word_no;
} Setting;

typedef struct {
    i32 started, need, w, j, s;
    i64 i;
} Chunks;

static i32 state_draws(i32 base) {
    return base == B_WORD || base == B_LETTER || base == B_PREVWORD || base == B_AUTOKEY || base == B_PREVFIRST;
}

static void setting_init(Walk *W, Setting *s, i32 page_turn, i32 line_no) {
    Rng *r = &W->rng;
    s->page_turn = page_turn;
    s->line_turn = state_draws(W->base) ? (i32)randbelow(r, TURNS) : mod17((i64)page_turn + (i64)W->step * line_no);
    s->indicator = -1;
    if (W->base == B_INDICATOR) {
        s->indicator = (i32)randbelow(r, SIGNS);
        s->line_turn = W->sign_place[s->indicator];
    }
    s->line_marker = -1;
    if (W->marker == M_LINE_FIRST && W->pseudo) {
        s->line_marker = (i32)randbelow(r, SIGNS);
        s->line_turn = W->sign_place[s->line_marker];
    }
    s->phase = W->skip == 2 ? (i32)randbelow(r, (u32)W->every) : 0;
    s->turn = s->letter_base = s->line_turn;
    s->letter_no = s->line_letters = s->off = 0;
    s->forced = s->prev_last = s->prev_first = s->prev_cell = -1;
    s->word_no = -1;
}

static void setting_reset(Setting *s, i32 turn) {
    s->turn = s->letter_base = turn;
    s->letter_no = 0;
    s->off = 0;
}

static i32 setting_current(Walk *W, Setting *s) {
    i64 t;
    if (W->base == B_LETTER)
        t = (i64)s->letter_base + (i64)W->step * s->letter_no;
    else if (W->base == B_AUTOKEY && s->prev_cell >= 0)
        t = (i64)W->cell_place[s->prev_cell] + W->step;
    else
        t = s->turn;
    return mod17(t + s->off);
}

static i32 push_row_sign(Walk *W, i32 place, i32 *out, i32 n) {
    i32 p = mod17(place);
    for (i32 k = 0; k < W->row_len[p]; k++)
        out[n++] = W->row_units[W->row_off[p] + k];
    return n;
}

/* Setting.start_word: the marks in front go to out; returns their count. */
static i32 setting_start_word(Walk *W, Setting *s, i32 *out) {
    i32 k = W->step, n = 0, sign = -1;
    s->word_no += 1;
    s->prev_cell = -1;
    if (s->forced >= 0) {
        setting_reset(s, s->forced);
        s->forced = -1;
    } else if (W->marker == M_WORD_FIRST && W->pseudo) {
        sign = (i32)randbelow(&W->rng, SIGNS);
        setting_reset(s, W->sign_place[sign]);
    } else if (W->base == B_NONE) {
        s->turn = s->line_marker >= 0 ? s->line_turn : 0;
    } else if (W->base == B_PAGE) {
        s->turn = s->line_marker >= 0 ? s->line_turn : s->page_turn;
    } else if (W->base == B_WORD || W->base == B_INDICATOR) {
        s->turn = mod17((i64)s->line_turn + (i64)k * s->word_no);
    } else if (W->base == B_AUTOKEY) {
        s->turn = s->line_turn;
    } else if (W->base == B_PREVWORD || W->base == B_PREVFIRST) {
        i32 prev = W->base == B_PREVWORD ? s->prev_last : s->prev_first;
        i32 place = prev >= 0 ? W->unit_place[prev] : -1;
        if (place >= 0)
            s->turn = mod17((i64)place + k);
    }
    if (W->skip == 1 && s->word_no && s->word_no % W->every == 0)
        s->off += W->shift;
    if (s->indicator >= 0 && s->word_no == 0)
        out[n++] = W->sign_unit[s->indicator];
    if (W->marker == M_LINE_FIRST && s->word_no == 0) {
        if (W->pseudo)
            out[n++] = W->sign_unit[s->line_marker];
        else
            n = push_row_sign(W, setting_current(W, s), out, n);
    }
    if (W->marker == M_WORD_FIRST) {
        if (W->pseudo)
            out[n++] = W->sign_unit[sign];
        else
            n = push_row_sign(W, setting_current(W, s), out, n);
    }
    return n;
}

static void setting_advance(Walk *W, Setting *s, i32 cell) {
    s->letter_no += 1;
    s->line_letters += 1;
    s->prev_cell = cell;
    if (W->skip == 2 && (s->phase + s->line_letters) % W->every == 0)
        s->off += W->shift;
}

static i32 setting_end_word(Walk *W, Setting *s, i32 last, i32 first, i32 *out) {
    s->prev_last = last;
    if (first >= 0)
        s->prev_first = first;
    if (W->marker != M_WORD_LAST)
        return 0;
    if (!W->pseudo)
        return push_row_sign(W, setting_current(W, s), out, 0);
    i32 sign = (i32)randbelow(&W->rng, SIGNS);
    s->forced = W->sign_place[sign];
    out[0] = W->sign_unit[sign];
    return 1;
}

/* Device.write: the piece of the cell at the turn and quarter, -1 for none. */
static i32 device_write(Walk *W, i32 cell, i32 turn, i32 quarter) {
    if (!W->any)
        return W->det_write[(cell * TURNS + turn) * 4 + quarter];
    i32 ps[64], n = W->cell_start[cell + 1] - W->cell_start[cell];
    if (n > 64) {
        W->error = 1;
        return -1;
    }
    for (i32 k = 0; k < n; k++)
        ps[k] = W->cell_pos[W->cell_start[cell] + k];
    shuffle(&W->rng, ps, n);
    if (W->in_q) {
        i32 tmp[64], m = 0;
        for (i32 k = 0; k < n; k++)
            if (W->quarter_of[ps[k] * TURNS + turn] == quarter)
                tmp[m++] = ps[k];
        for (i32 k = 0; k < n; k++)
            if (W->quarter_of[ps[k] * TURNS + turn] != quarter)
                tmp[m++] = ps[k];
        for (i32 k = 0; k < n; k++)
            ps[k] = tmp[k];
    }
    for (i32 k = 0; k < n; k++) {
        i32 pc = W->piece_at[(ps[k] * TURNS + turn) * 4 + quarter];
        if (pc >= 0)
            return pc;
    }
    return -1;
}

static void automaton_fire(Walk *W, i32 *quarter, i32 cell, i32 event) {
    if (W->graph_on && event == W->trigger)
        *quarter = W->succ[*quarter * 4 + cell % W->succ_len[*quarter]];
}

/* sieve_grammar.plain_chunks: the next chunk as (word, start, length) in the language's chars. */
static void next_chunk(Walk *W, Chunks *g, i32 *w, i32 *start, i32 *len) {
    Rng *r = &W->rng;
    if (!g->started) {
        g->i = randbelow(r, (u32)W->n_lang_words);
        g->started = 1;
        g->need = 1;
    }
    for (;;) {
        if (g->need) {
            g->w = (i32)(g->i % W->n_lang_words);
            g->i += 1;
            g->j = 0;
            g->s = W->syl_off[g->w];
            g->need = 0;
            if (W->unit_kind == U_WORD || (W->unit_kind == U_SYLLABLE && W->syl_off[g->w + 1] == g->s)) {
                g->need = 1;
                *w = g->w;
                *start = 0;
                *len = W->word_len[g->w];
                return;
            }
        }
        i32 wl = W->word_len[g->w];
        if (W->unit_kind == U_SYLLABLE) {
            if (g->s < W->syl_off[g->w + 1]) {
                *w = g->w;
                *start = W->syl_start[g->s];
                *len = W->syl_len[g->s];
                g->s += 1;
                return;
            }
        } else if (W->unit_kind == U_LETTER) {
            if (g->j < wl) {
                *w = g->w;
                *start = g->j;
                *len = 1;
                g->j += 1;
                return;
            }
        } else if (g->j < wl) {
            /* rng.choices((1, 2, 3), (0.4, 0.4, 0.2))[0]: bisect(cum, random() * total, 0, 2) */
            double cum0 = 0.4, cum1 = 0.4 + 0.4, total = cum1 + 0.2 + 0.0;
            double x = random01(r) * total;
            i32 lo = 0, hi = 2;
            while (lo < hi) {
                i32 mid = (lo + hi) / 2;
                double a = mid == 0 ? cum0 : cum1;
                if (x < a)
                    hi = mid;
                else
                    lo = mid + 1;
            }
            i32 gsize = lo + 1;
            *w = g->w;
            *start = g->j;
            *len = gsize < wl - g->j ? gsize : wl - g->j;
            g->j += gsize;
            return;
        }
        g->need = 1;
    }
}

/* sieve_targets.coarse (hook off, p and f apart). */
static i32 coarse(Walk *W, const i32 *u, i32 n, i32 *out) {
    i32 m = 0, i = 0;
    while (i < n) {
        if (i + 3 <= n) {
            i32 e = (u[i] == W->u_e) + (u[i + 1] == W->u_e) + (u[i + 2] == W->u_e);
            if (e == 2) {
                i32 x = u[i] != W->u_e ? u[i] : (u[i + 1] != W->u_e ? u[i + 1] : u[i + 2]);
                if (W->bench_of[x] >= 0) {
                    out[m++] = W->bench_of[x];
                    i += 3;
                    continue;
                }
            }
        }
        out[m++] = u[i];
        i += 1;
    }
    return m;
}

static void emit(Walk *W, const i32 *sym, i32 n) {
    if (W->n_tokens >= W->cap_tokens) {
        W->error = 2;
        return;
    }
    u32 h = 2166136261u;
    for (i32 k = 0; k < n; k++)
        h = (h ^ (u32)sym[k]) * 16777619u;
    h = (h ^ (u32)n) * 16777619u;
    u32 mask = (u32)W->hcap - 1;
    for (u32 slot = h & mask;; slot = (slot + 1) & mask) {
        i32 t = W->hash[slot];
        if (t < 0) {
            if (W->n_types >= W->cap_types || W->n_type_syms + n > W->cap_syms) {
                W->error = 3;
                return;
            }
            t = W->n_types++;
            W->type_off[t] = W->n_type_syms;
            W->type_len[t] = n;
            for (i32 k = 0; k < n; k++)
                W->type_syms[W->n_type_syms++] = sym[k];
            W->hash[slot] = t;
            W->tok_type[W->n_tokens++] = t;
            return;
        }
        if (W->type_len[t] == n) {
            const i32 *a = W->type_syms + W->type_off[t];
            i32 same = 1;
            for (i32 k = 0; k < n && same; k++)
                same = a[k] == sym[k];
            if (same) {
                W->tok_type[W->n_tokens++] = t;
                return;
            }
        }
    }
}

static i32 append(i32 *buf, i32 n, const i32 *x, i32 m, Walk *W) {
    if (n + m > WORD_CAP) {
        W->error = 4;
        return n;
    }
    for (i32 k = 0; k < m; k++)
        buf[n + k] = x[k];
    return n + m;
}

/* sieve_axes.walk's null_piece: the piece a random letter's cell writes at the turn and quarter, -1 none. */
static i32 null_piece(Walk *W, i32 turn, i32 quarter) {
    i32 other = (i32)randbelow(&W->rng, (u32)W->n_letters);
    return device_write(W, W->letter_cell[other], turn, quarter);
}

/*
 * sieve_axes.walk's null_word into out: max(1, n_letters) null pieces, the first drawn up to SEAM_TRIES times to
 * begin with a first symbol of the seam after `last` (-1: no seam rule); none written: a random wheel item.
 * sym is scratch for coarse.
 */
static i32 null_word(Walk *W, i32 n_letters, i32 last, i32 turn, i32 quarter, i32 *out, i32 *sym) {
    Rng *r = &W->rng;
    i32 target = -1;
    if (last >= 0) {
        i32 a = W->seam_off[last], b = W->seam_off[last + 1];
        if (b > a)
            target = W->seam_first[a + (i32)randbelow(r, (u32)(b - a))];
    }
    i32 n = 0, pieces = n_letters > 1 ? n_letters : 1;
    for (i32 j = 0; j < pieces && !W->error; j++) {
        i32 p = null_piece(W, turn, quarter);
        if (j == 0 && target >= 0) {
            for (i32 t = 0; t < SEAM_TRIES - 1; t++) {
                if (p >= 0) {
                    coarse(W, W->piece_units + W->piece_off[p], W->piece_len[p], sym);
                    if (sym[0] == target)
                        break;
                }
                p = null_piece(W, turn, quarter);
            }
        }
        if (p >= 0)
            n = append(out, n, W->piece_units + W->piece_off[p], W->piece_len[p], W);
    }
    if (!n) {
        i32 src = (i32)randbelow(r, (u32)W->n_src);
        n = append(out, 0, W->src_units + W->src_off[src], W->src_len[src], W);
    }
    return n;
}

EXPORT i32 sn_abi(void) { return ABI; }
EXPORT i32 sn_walk_size(void) { return (i32)sizeof(Walk); }

/*
 * The reader's view of a text (sieve_axes.walk with clean=True, no twin) and what sieve_axes.Reader makes of it:
 * every word's units, its true cut (cell, length, plain letter) and the context (turn, quarter) of every letter;
 * then the books of the reader per context and the counts of Reader.ambiguous (candidates are letters).
 */
typedef struct {
    i32 *units, *word_off, *word_cut, *cut_cell, *cut_len, *cut_letter, *ctx_turn, *ctx_q;
    i32 cap_units, cap_letters, cap_words;
    i32 n_words, n_units, n_letters, error;
    i64 amb, wrong;
    i32 *book_n, *book_piece;               /* per context (turn * 4 + quarter): BOOK_CAP pieces */
    unsigned long long *book_mask;          /* the cells (of the reader's) that write the piece there */
    i32 *book_done;
} Read;

/* sieve_axes.walk: clean (R given) is the reader's view, else the coarse words of the text, interned. */
static void walk(Walk *W, Read *R) {
    Rng *r = &W->rng;
    static i32 units[WORD_CAP], word[WORD_CAP], sym[WORD_CAP], front[64], back[64];
    Chunks g;
    g.started = 0;
    g.need = 1;
    g.w = g.j = g.s = 0;
    g.i = 0;
    for (i32 k = 0; k < W->hcap; k++)
        W->hash[k] = -1;
    W->n_tokens = W->n_types = W->n_type_syms = W->error = 0;
    W->lost = W->done = 0;
    i32 quarter = 0, line = 0;
    double half = W->errors / 2;
    for (i32 page = 0; page < W->n_pages && !W->error; page++) {
        i32 page_turn = (i32)randbelow(r, TURNS);
        if (W->trigger == 2)
            quarter = 0;
        for (i32 line_no = 0; line_no < W->page_lines[page] && !W->error; line_no++, line++) {
            i32 n_words = W->shape[line];
            Setting s;
            setting_init(W, &s, page_turn, line_no);
            i32 before_last = -1;
            if (W->trigger == 0 || W->trigger == 1)
                quarter = 0;
            i32 words = 0, last_cell = 0;
            while (words < n_words && !W->error) {
                i32 nf = setting_start_word(W, &s, front);
                i32 nu = 0, null_words = 0, true_last = -1, true_first = -1, word_letters = 0;
                for (i32 attempt = 0; attempt < 8 && !W->error; attempt++) {
                    i32 cw, cs, cl;
                    next_chunk(W, &g, &cw, &cs, &cl);
                    const i32 *cc = W->chars + W->word_off[cw] + cs;
                    for (i32 ci = 0; ci < cl; ci++) {
                        W->done += 1;
                        i32 cell = W->key_cell[cc[ci]];
                        i32 turn = setting_current(W, &s), letter_quarter = quarter;
                        i32 piece = cell >= 0 ? device_write(W, cell, turn, quarter) : -1;
                        if (piece < 0) {
                            W->lost += 1;
                            continue;
                        }
                        setting_advance(W, &s, cell);
                        word_letters += 1;
                        const i32 *pu = W->piece_units + W->piece_off[piece];
                        i32 pl = W->piece_len[piece];
                        true_last = pu[pl - 1];
                        if (true_first < 0)
                            true_first = pu[0];
                        if (R) {
                            if (R->n_letters >= R->cap_letters) {
                                R->error = 1;
                                break;
                            }
                            R->cut_cell[R->n_letters] = cell;
                            R->cut_len[R->n_letters] = pl;
                            R->cut_letter[R->n_letters] = cc[ci];
                            R->ctx_turn[R->n_letters] = turn;
                            R->ctx_q[R->n_letters] = quarter;
                            R->n_letters += 1;
                            nu = append(units, nu, pu, pl, W);
                            automaton_fire(W, &quarter, cell, 0);
                            last_cell = cell;
                            continue;
                        }
                        double roll = random01(r);
                        if (roll < half) {
                            i32 other = (i32)randbelow(r, (u32)W->n_letters);
                            i32 alt = device_write(W, W->letter_cell[other], turn, quarter);
                            if (alt < 0)
                                alt = piece;
                            nu = append(units, nu, W->piece_units + W->piece_off[alt], W->piece_len[alt], W);
                        } else if (roll < W->errors) {
                            i32 j = (i32)randbelow(r, (u32)pl);
                            i32 x = W->pool[randbelow(r, (u32)W->n_pool)];
                            i32 at = nu;
                            nu = append(units, nu, pu, pl, W);
                            if (!W->error)
                                units[at + j] = x;
                        } else {
                            nu = append(units, nu, pu, pl, W);
                        }
                        automaton_fire(W, &quarter, cell, 0);
                        last_cell = cell;
                        while (random01(r) < W->f) {
                            if (W->null_kind == N_INSIDE) {
                                i32 extra = null_piece(W, turn, letter_quarter);
                                if (extra >= 0)
                                    nu = append(units, nu, W->piece_units + W->piece_off[extra], W->piece_len[extra], W);
                            } else {
                                null_words += 1;
                            }
                        }
                    }
                    if (nu || (R && R->error))
                        break;
                }
                if (R && R->error) {
                    W->error = 5;
                    break;
                }
                if (!nu && R) {
                    setting_end_word(W, &s, s.prev_last >= 0 ? s.prev_last : W->u_o, -1, back);
                    words += 1;
                    continue;
                }
                if (!nu) {
                    i32 src = (i32)randbelow(r, (u32)W->n_src);
                    nu = append(units, 0, W->src_units + W->src_off[src], W->src_len[src], W);
                    true_last = units[nu - 1];
                    true_first = units[0];
                }
                automaton_fire(W, &quarter, last_cell, 1);
                if (R) {
                    setting_end_word(W, &s, true_last, true_first, back);
                    words += 1;
                    if (R->n_words >= R->cap_words || R->n_units + nu > R->cap_units) {
                        R->error = 2;
                        W->error = 5;
                        break;
                    }
                    for (i32 k = 0; k < nu; k++)
                        R->units[R->n_units + k] = units[k];
                    R->n_units += nu;
                    R->n_words += 1;
                    R->word_off[R->n_words] = R->n_units;
                    R->word_cut[R->n_words] = R->n_letters;
                    continue;
                }
                if (W->q_mode == Q_SEAM && units[0] == W->u_o && before_last == W->u_y) {
                    for (i32 k = nu; k > 0; k--)
                        units[k] = units[k - 1];
                    units[0] = W->u_q;
                    nu += 1;
                } else if (W->q_mode == Q_NEXT && units[0] == W->u_o && nu > 1 &&
                           (units[1] == W->u_k || units[1] == W->u_t || units[1] == W->u_p || units[1] == W->u_f)) {
                    for (i32 k = nu; k > 0; k--)
                        units[k] = units[k - 1];
                    units[0] = W->u_q;
                    nu += 1;
                } else if (W->q_mode == Q_YQO && units[0] == W->u_y && random01(r) < 0.5) {
                    for (i32 k = nu; k > 0; k--)
                        units[k] = units[k - 1];
                    units[0] = W->u_q;
                    units[1] = W->u_o;
                    nu += 1;
                }
                i32 nb = setting_end_word(W, &s, true_last, true_first, back);
                words += 1;
                i32 nw = append(word, 0, front, nf, W);
                nw = append(word, nw, units, nu, W);
                nw = append(word, nw, back, nb, W);
                if (W->error)
                    break;
                emit(W, sym, coarse(W, word, nw, sym));
                before_last = nb ? back[nb - 1] : units[nu - 1];
                for (i32 k = 0; k < null_words; k++) {
                    if (words >= n_words)
                        continue;
                    i32 last = -1;
                    if (W->null_kind == N_SEAMWORD) {
                        i32 cn = coarse(W, units, nu, sym);
                        last = sym[cn - 1];
                    }
                    static i32 nbuf[WORD_CAP];
                    i32 nl = null_word(W, word_letters, last, setting_current(W, &s), quarter, nbuf, sym);
                    const i32 *nul = nbuf;
                    if (W->error)
                        break;
                    words += 1;
                    emit(W, sym, coarse(W, nul, nl, sym));
                    before_last = nul[nl - 1];
                    if (W->nullstate == 0) {
                        s.prev_last = nul[nl - 1];
                        s.prev_first = nul[0];
                    }
                }
            }
            automaton_fire(W, &quarter, last_cell, 2);
        }
    }
}

EXPORT void sn_walk(Walk *W) { walk(W, 0); }

#define LOOK 2
#define BOOK_CAP 512

/* Device.options: the pieces the cell may write at (turn, quarter), into out; returns their count. */
static i32 options(const Walk *W, i32 cell, i32 turn, i32 quarter, i32 *out) {
    i32 n = 0;
    if (!W->any) {
        i32 pc = W->det_write[(cell * TURNS + turn) * 4 + quarter];
        if (pc >= 0)
            out[n++] = pc;
        return n;
    }
    i32 a = W->cell_start[cell], b = W->cell_start[cell + 1];
    for (i32 pass = W->in_q ? 0 : 1; pass < 2; pass++) {
        for (i32 k = a; k < b; k++) {
            i32 pos = W->cell_pos[k];
            if (pass == 0 && W->quarter_of[pos * TURNS + turn] != quarter)
                continue;
            i32 pc = W->piece_at[(pos * TURNS + turn) * 4 + quarter];
            if (pc < 0)
                continue;
            i32 seen = 0;
            for (i32 j = 0; j < n && !seen; j++)
                seen = out[j] == pc;
            if (!seen)
                out[n++] = pc;
        }
        if (n)
            return n;
    }
    return n;
}

/* Reader.book: the pieces at the context with the reader's cells that write them. */
static i32 book(const Walk *W, Read *R, i32 ctx, unsigned long long cells) {
    if (R->book_done[ctx])
        return R->book_n[ctx];
    i32 m = 0, opt[BOOK_CAP];
    i32 *bp = R->book_piece + ctx * BOOK_CAP;
    unsigned long long *bm = R->book_mask + ctx * BOOK_CAP;
    for (i32 c = 0; c < W->n_cells; c++) {
        if (!(cells >> c & 1ull))
            continue;
        i32 k = options(W, c, ctx / 4, ctx % 4, opt);
        for (i32 j = 0; j < k; j++) {
            i32 at = -1;
            for (i32 x = 0; x < m && at < 0; x++)
                if (bp[x] == opt[j])
                    at = x;
            if (at < 0) {
                if (m >= BOOK_CAP) {
                    R->error = 3;
                    return 0;
                }
                at = m++;
                bp[at] = opt[j];
                bm[at] = 0;
            }
            bm[at] |= 1ull << c;
        }
    }
    R->book_n[ctx] = m;
    R->book_done[ctx] = 1;
    return m;
}

static i32 same_units(const i32 *a, const i32 *b, i32 n) {
    for (i32 k = 0; k < n; k++)
        if (a[k] != b[k])
            return 0;
    return 1;
}

static i32 ctx_of(Read *R, i32 cut0, i32 letters, i32 n) {
    i32 k = cut0 + (n < letters - 1 ? n : letters - 1);
    return R->ctx_turn[k] * 4 + R->ctx_q[k];
}

/* Reader.ambiguous's ok: some reading of the units from i on reaches target. */
static i32 reads_on(const Walk *W, Read *R, unsigned long long cells, const i32 *u, i32 n_units, i32 cut0, i32 letters, i32 i, i32 n, i32 target) {
    if (i >= target)
        return 1;
    i32 ctx = ctx_of(R, cut0, letters, n);
    i32 m = book(W, R, ctx, cells);
    const i32 *bp = R->book_piece + ctx * BOOK_CAP;
    for (i32 x = 0; x < m; x++) {
        const i32 *p = W->piece_units + W->piece_off[bp[x]];
        i32 pl = W->piece_len[bp[x]];
        if (p[0] != u[i])
            continue;
        i32 e = i + pl;
        if (e > target) {
            if (target < n_units && same_units(p, u + i, target - i))
                return 1;
            continue;
        }
        if (same_units(p, u + i, pl) && reads_on(W, R, cells, u, n_units, cut0, letters, e, n + 1, target))
            return 1;
    }
    return 0;
}

/* sieve_axes.readback (no twin): the reader's text, then amb and wrong of Reader.ambiguous over its words. */
EXPORT void sn_readback(Walk *W, Read *R) {
    R->n_words = R->n_units = R->n_letters = R->error = 0;
    R->word_off[0] = R->word_cut[0] = 0;
    R->amb = R->wrong = 0;
    for (i32 k = 0; k < TURNS * 4; k++)
        R->book_done[k] = 0;
    walk(W, R);
    if (R->error || W->error)
        return;
    unsigned long long cells = 0, on_cell[64];
    i32 letters_on[64];
    for (i32 c = 0; c < 64; c++)
        on_cell[c] = 0;
    for (i32 k = 0; k < R->n_letters; k++) {
        if (R->cut_cell[k] >= 64 || R->cut_letter[k] >= 64) {
            R->error = 4;
            return;
        }
        cells |= 1ull << R->cut_cell[k];
        on_cell[R->cut_cell[k]] |= 1ull << R->cut_letter[k];
    }
    for (i32 c = 0; c < 64; c++) {
        letters_on[c] = 0;
        for (unsigned long long m = on_cell[c]; m; m &= m - 1)
            letters_on[c] += 1;
    }
    for (i32 w = 0; w < R->n_words; w++) {
        const i32 *u = R->units + R->word_off[w];
        i32 n_units = R->word_off[w + 1] - R->word_off[w];
        i32 cut0 = R->word_cut[w], letters = R->word_cut[w + 1] - cut0;
        i32 i = 0;
        for (i32 n = 0; n < letters; n++) {
            i32 ctx = ctx_of(R, cut0, letters, n);
            i32 m = book(W, R, ctx, cells);
            if (R->error)
                return;
            const i32 *bp = R->book_piece + ctx * BOOK_CAP;
            const unsigned long long *bm = R->book_mask + ctx * BOOK_CAP;
            i32 alive = 0, one_cell = -1, one_end = -1;
            for (i32 x = 0; x < m && alive <= 1; x++) {
                const i32 *p = W->piece_units + W->piece_off[bp[x]];
                i32 pl = W->piece_len[bp[x]];
                i32 e = i + pl;
                if (p[0] != u[i] || e > n_units || !same_units(p, u + i, pl))
                    continue;
                i32 target = e + LOOK < n_units ? e + LOOK : n_units;
                if (!reads_on(W, R, cells, u, n_units, cut0, letters, e, n + 1, target))
                    continue;
                for (i32 c = 0; c < 64; c++)
                    if (bm[x] >> c & 1ull) {
                        alive += letters_on[c];
                        one_cell = c;
                        one_end = e;
                    }
            }
            R->amb += alive > 1;
            R->wrong += !(alive == 1 && one_cell == R->cut_cell[cut0 + n] && one_end == i + R->cut_len[cut0 + n]);
            i += R->cut_len[cut0 + n];
        }
    }
}

/* ------------------------------------------------------------------------------------------ the measures */

static double (*log2_of)(double) = 0;

EXPORT void sn_set_log2(double (*f)(double)) { log2_of = f; }

EXPORT double sn_log2(double x) { return log2_of(x); }

/* sieve_targets.burn: what shuffles of lists of these lengths draw. */
EXPORT void sn_burn(Rng *r, const i32 *lengths, i32 n) {
    for (i32 k = 0; k < n; k++)
        for (i32 m = lengths[k]; m > 1; m--)
            randbelow(r, (u32)m);
}

/*
 * The terms c / n * log2(c * n / (left[a] * right[b])) of sieve_targets.mutual_information over in_line_pairs,
 * in the Counter's order (first occurrence), for the lines as they are (draw 0) and dealt draws times
 * (dealt_lines: every line a fresh copy shuffled). Per draw: terms_n[d] terms at terms + d * n_sym * n_sym,
 * pairs_n[d] the pair count. right < 0 = None. counts: n_sym * n_sym, order: n_sym * n_sym, lt, rt: n_sym,
 * idx: one per word.
 */
EXPORT void sn_seam(Rng *r, const i32 *line_off, i32 n_lines, const i32 *left, const i32 *right, i32 n_sym, i32 draws,
                    i32 *idx, i64 *counts, i32 *order, i64 *lt, i64 *rt, double *terms, i32 *terms_n, i64 *pairs_n) {
    i32 cells = n_sym * n_sym;
    for (i32 d = 0; d <= draws; d++) {
        for (i32 k = 0; k < cells; k++)
            counts[k] = 0;
        for (i32 k = 0; k < n_sym; k++)
            lt[k] = rt[k] = 0;
        i32 no = 0;
        i64 n = 0;
        for (i32 l = 0; l < n_lines; l++) {
            i32 a = line_off[l], b = line_off[l + 1];
            for (i32 k = a; k < b; k++)
                idx[k] = k;
            if (d)
                shuffle(r, idx + a, b - a);
            for (i32 k = a; k + 1 < b; k++) {
                i32 x = left[idx[k]], y = right[idx[k + 1]];
                if (x < 0 || y < 0)
                    continue;
                i32 c = x * n_sym + y;
                if (!counts[c])
                    order[no++] = c;
                counts[c] += 1;
                n += 1;
            }
        }
        pairs_n[d] = n;
        terms_n[d] = n ? no : 0;
        if (!n)
            continue;
        for (i32 k = 0; k < no; k++) {
            lt[order[k] / n_sym] += counts[order[k]];
            rt[order[k] % n_sym] += counts[order[k]];
        }
        double *t = terms + (i64)d * cells;
        for (i32 k = 0; k < no; k++) {
            i64 c = counts[order[k]];
            i64 lr = lt[order[k] / n_sym] * rt[order[k] % n_sym];
            t[k] = ((double)c / (double)n) * log2_of((double)(c * n) / (double)lr);
        }
    }
}

/* sieve_targets.gallows_after: (hit, n) for the lines (draw 0) and dealt draws times; before and gallows are bits of flags. */
EXPORT void sn_gallows(Rng *r, const i32 *line_off, i32 n_lines, const i32 *flags, i32 before, i32 gallows, i32 draws, i32 *idx, i64 *out) {
    for (i32 d = 0; d <= draws; d++) {
        i64 hit = 0, n = 0;
        for (i32 l = 0; l < n_lines; l++) {
            i32 a = line_off[l], b = line_off[l + 1];
            for (i32 k = a; k < b; k++)
                idx[k] = k;
            if (d)
                shuffle(r, idx + a, b - a);
            for (i32 k = a; k + 1 < b; k++)
                if (flags[idx[k]] & before) {
                    n += 1;
                    hit += (flags[idx[k + 1]] & gallows) != 0;
                }
        }
        out[2 * d] = hit;
        out[2 * d + 1] = n;
    }
}

/* sieve_targets.repeats: xx, aba of the words, and their sums over draws cumulative shuffles. */
EXPORT void sn_repeats(Rng *r, const i32 *ids, i32 n, i32 draws, i32 *work, i64 *out) {
    i64 xx = 0, aba = 0, nx = 0, na = 0;
    for (i32 k = 0; k + 1 < n; k++)
        xx += ids[k] == ids[k + 1];
    for (i32 k = 0; k + 2 < n; k++)
        aba += ids[k] == ids[k + 2];
    for (i32 k = 0; k < n; k++)
        work[k] = ids[k];
    for (i32 d = 0; d < draws; d++) {
        shuffle(r, work, n);
        for (i32 k = 0; k + 1 < n; k++)
            nx += work[k] == work[k + 1];
        for (i32 k = 0; k + 2 < n; k++)
            na += work[k] == work[k + 2];
    }
    out[0] = xx;
    out[1] = aba;
    out[2] = nx;
    out[3] = na;
}

/* ------------------------------------------------------------------------------------------- text arrays */

/*
 * The per word arrays of the last walk's text (its types and the type of every word): the first, the last and
 * the second symbol (-1 none), flags (1 a gallows symbol, 2 the last symbol is l, 4 it is y, 8 an a-family
 * symbol) and the count of e. is_gallows, is_afam: per vocabulary id.
 */
EXPORT void sn_text(const Walk *W, const u8 *is_gallows, const u8 *is_afam, i32 u_l, i32 *first, i32 *last, i32 *second, i32 *flags, i32 *e_count,
                    i32 *type_first, i32 *type_last, i32 *type_second, i32 *type_flags, i32 *type_e) {
    for (i32 t = 0; t < W->n_types; t++) {
        const i32 *s = W->type_syms + W->type_off[t];
        i32 n = W->type_len[t], fl = 0, e = 0;
        for (i32 k = 0; k < n; k++) {
            if (is_gallows[s[k]])
                fl |= 1;
            if (is_afam[s[k]])
                fl |= 8;
            e += s[k] == W->u_e;
        }
        if (s[n - 1] == u_l)
            fl |= 2;
        if (s[n - 1] == W->u_y)
            fl |= 4;
        type_first[t] = s[0];
        type_last[t] = s[n - 1];
        type_second[t] = n > 1 ? s[1] : -1;
        type_flags[t] = fl;
        type_e[t] = e;
    }
    for (i32 k = 0; k < W->n_tokens; k++) {
        i32 t = W->tok_type[k];
        first[k] = type_first[t];
        last[k] = type_last[t];
        second[k] = type_second[t];
        flags[k] = type_flags[t];
        e_count[k] = type_e[t];
    }
}

/* ------------------------------------------------------------------------------------------------ page R2 */

static double (*pow_of)(double, double) = 0;

EXPORT void sn_set_pow(double (*f)(double, double)) { pow_of = f; }

EXPORT double sn_square(double x) { return x == 0.0 ? 0.0 : pow_of(x < 0.0 ? -x : x, 2.0); }

#define PARTIALS 256

/* math.fsum for finite values (CPython's msum with its half-even correction); err set when out of partials. */
static double fsum(const double *xs, i32 n, i32 *err) {
    double p[PARTIALS];
    i32 m = 0;
    for (i32 k = 0; k < n; k++) {
        double x = xs[k];
        i32 i = 0;
        for (i32 j = 0; j < m; j++) {
            double y = p[j];
            if ((x < 0 ? -x : x) < (y < 0 ? -y : y)) {
                double t = x;
                x = y;
                y = t;
            }
            double hi = x + y;
            double yr = hi - x;
            double lo = y - yr;
            if (lo != 0.0)
                p[i++] = lo;
            x = hi;
        }
        m = i;
        if (x != 0.0) {
            if (m >= PARTIALS) {
                *err = 1;
                return 0.0;
            }
            p[m++] = x;
        }
    }
    double hi = 0.0, lo = 0.0;
    if (m > 0) {
        hi = p[--m];
        while (m > 0) {
            double x = hi, y = p[--m];
            hi = x + y;
            double yr = hi - x;
            lo = y - yr;
            if (lo != 0.0)
                break;
        }
        if (m > 0 && ((lo < 0.0 && p[m - 1] < 0.0) || (lo > 0.0 && p[m - 1] > 0.0))) {
            double y = lo * 2.0;
            double x = hi + y;
            double yr = x - hi;
            if (y == yr)
                hi = x;
        }
    }
    return hi;
}

/*
 * sieve_targets.page_r2 with value = the per word integer: rows = the mean of every line (fmean of integers), the
 * line's page; then for the rows (draw 0) and after each of draws cumulative shuffles of the values: the terms
 * (v - grand) ** 2 of every row at total + d * n_lines and len(g) * (fmean(g) - grand) ** 2 of every page with a
 * line at between + d * n_pages (n_groups of them); Python sums them. Returns 0, or 1 for an empty line (the
 * Python code raises there) or a sum out of partials.
 */
EXPORT i32 sn_page_r2(Rng *r, const i32 *line_off, const i32 *line_page, i32 n_lines, const i32 *value, i32 shift, i32 mask, i32 draws, double *vals, double *total,
                      double *between, i32 n_pages, i32 *n_groups) {
    i32 err = 0;
    for (i32 l = 0; l < n_lines; l++) {
        i32 a = line_off[l], b = line_off[l + 1];
        if (b == a)
            return 1;
        i64 s = 0;
        for (i32 k = a; k < b; k++)
            s += (value[k] >> shift) & mask;
        vals[l] = (double)s / (double)(b - a);
    }
    for (i32 d = 0; d <= draws; d++) {
        if (d) {
            for (i32 i = n_lines - 1; i >= 1; i--) {
                i32 j = (i32)randbelow(r, (u32)(i + 1));
                double t = vals[i];
                vals[i] = vals[j];
                vals[j] = t;
            }
        }
        double grand = fsum(vals, n_lines, &err) / (double)n_lines;
        double *tt = total + (i64)d * n_lines;
        for (i32 l = 0; l < n_lines; l++)
            tt[l] = sn_square(vals[l] - grand);
        double *bt = between + (i64)d * n_pages;
        i32 g = 0, l = 0;
        while (l < n_lines) {
            i32 a = l;
            while (l < n_lines && line_page[l] == line_page[a])
                l++;
            double mean = fsum(vals + a, l - a, &err) / (double)(l - a);
            bt[g++] = (double)(l - a) * sn_square(mean - grand);
        }
        *n_groups = g;
    }
    return err;
}

/* -------------------------------------------------------------------------------------------- word link */

/*
 * word_link.word_link for one variant with the in-line null: tok is the variant's token of every word, line_off
 * the segments (every non-empty line). Draw 0 is the text; draws 1.. permute every segment by
 * rng.sample(range(n), n) (random.sample's pool branch: always taken when k == n). Per draw the MI terms
 * c / n * log2(c * n / (left[a] * right[b])) in the Counter's order at terms + d * cap, terms_n[d] of them,
 * pairs_n[d] the pairs. hash: hcap (a power of 2) slots; pa, pb, pc: cap; lt, rt: n_sym; perm, pool: words.
 * Returns 0, 1 when the pairs outgrow cap, 2 for a token outside n_sym.
 */
EXPORT i32 sn_link(Rng *r, const i32 *line_off, i32 n_lines, const i32 *tok, i32 n_sym, i32 draws, i32 *perm, i32 *pool, i32 *hash, i32 hcap,
                   i32 *pa, i32 *pb, i64 *pc, i32 cap, i64 *lt, i64 *rt, double *terms, i32 *terms_n, i64 *pairs_n) {
    u32 mask = (u32)hcap - 1;
    for (i32 k = 0; k < line_off[n_lines]; k++)
        if (tok[k] < 0 || tok[k] >= n_sym)
            return 2;
    for (i32 d = 0; d <= draws; d++) {
        for (i32 k = 0; k < hcap; k++)
            hash[k] = -1;
        i32 np = 0;
        i64 n = 0;
        for (i32 l = 0; l < n_lines; l++) {
            i32 a = line_off[l], m = line_off[l + 1] - a;
            if (d) {
                for (i32 k = 0; k < m; k++)
                    pool[k] = k;
                for (i32 k = 0; k < m; k++) {
                    i32 j = (i32)randbelow(r, (u32)(m - k));
                    perm[k] = tok[a + pool[j]];
                    pool[j] = pool[m - k - 1];
                }
            } else {
                for (i32 k = 0; k < m; k++)
                    perm[k] = tok[a + k];
            }
            for (i32 k = 0; k + 1 < m; k++) {
                i32 x = perm[k], y = perm[k + 1];
                u32 h = ((u32)x * 2654435761u) ^ ((u32)y * 2246822519u);
                u32 slot = h & mask;
                for (;; slot = (slot + 1) & mask) {
                    i32 e = hash[slot];
                    if (e < 0) {
                        if (np >= cap)
                            return 1;
                        hash[slot] = np;
                        pa[np] = x;
                        pb[np] = y;
                        pc[np] = 1;
                        np += 1;
                        break;
                    }
                    if (pa[e] == x && pb[e] == y) {
                        pc[e] += 1;
                        break;
                    }
                }
                n += 1;
            }
        }
        pairs_n[d] = n;
        terms_n[d] = np;
        if (!n)
            continue;
        for (i32 k = 0; k < np; k++)
            lt[pa[k]] = rt[pb[k]] = 0;
        for (i32 k = 0; k < np; k++) {
            lt[pa[k]] += pc[k];
            rt[pb[k]] += pc[k];
        }
        double *t = terms + (i64)d * cap;
        for (i32 k = 0; k < np; k++) {
            i64 c = pc[k];
            t[k] = ((double)c / (double)n) * log2_of((double)(c * n) / (double)(lt[pa[k]] * rt[pb[k]]));
        }
    }
    return 0;
}
