/*
 * The wheel machine as a bytecode interpreter (wheel_vm.py holds the instruction set, the assembler and every table).
 *
 * A program is five blocks of instructions over a register file in three levels (Fable's model of the state,
 * 26 Oct 2026): PAGE registers (disc shifts, origin and direction of the alphabet, output ring, e and i counts),
 * LINE registers (beak, second disc, origin for the line), CURSOR registers (pointer P on the 68 positions of the
 * row, current ring R, node G of the centre's graph, counter C). Blocks: PAGE (start of a page), LINE (start of a
 * line), WORD0 (before every word), LETTER (every plain letter), WORD (after every word).
 *
 * Three uses of one interpreter:
 *   vm_forward  Latin -> cipher: the blocks run on concrete registers, EMIT appends the piece the line cuts.
 *   vm_score    cipher -> classes: for every dynamic state s (P x R x G x C) and letter l the LETTER block runs once
 *               and yields (view, cell, next state); the forward algorithm over (state, class) under the bigram of
 *               the 17 classes sums over every way the page's units split into pieces (P(span | piece) /
 *               P(span | book units), the caller's tables). Settings of a level are searched: the page (every
 *               setting reads the whole page) or the line (every line read alone under every setting).
 *   vm_decode   the best path (Viterbi), the letters of every word and the state before and after it.
 *
 * Geometry lives in the views (wheel_vm.py builds them from the angles of box.sources.wheel): a view is a ring, a
 * kind of piece and a line shape; a cell is (rotation rho of the ring's disc, distance d of the ray from it on the
 * row) and maps to the set of pieces near that angle (a column of W) and to the piece the line cuts (pick).
 *
 * Bit for bit with geo_readback.Reader.run_batch and decode (wave 1) on the machine numpy ran on: the bigram product
 * sums over the 17 classes in order with fused multiply-add (OpenBLAS's sgemm does), every sum over a page of mass is
 * numpy's pairwise sum, the logarithms of the per-word scales are taken by the caller. Freestanding (no libc, no
 * libm): nothing allocated, every buffer is the caller's.
 */
#include <stdint.h>
#include <stddef.h>

#define VM_ABI 4
#define NPOS 68
#define NPLACE 17
#define NC 17
#define MAXLEN 40
#define MAXS 1088
#define NBLOCK 5
#define BLOCKLEN 16
#define HDR 72
#define NSLOT 4
#define WCACHE 48
#define FEAT 16
#define EXPORT __attribute__((visibility("default")))

enum { B_PAGE, B_LINE, B_WORD0, B_LETTER, B_WORD };
enum { OP_END, OP_RESET, OP_SET, OP_COLKEY, OP_FIND, OP_STEP, OP_ALIGN, OP_EMIT, OP_GRAPH, OP_MARK, OP_INC };
enum { RS_ALL, RS_PAGE, RS_LINE, RS_CURSOR };
enum { SRC_CONST, SRC_SEARCH, SRC_PAGE_IN, SRC_LINE_IN };
enum { S_CONST, S_LETTER, S_RUN, S_LENGTH, S_CLAST, S_CCLASS, S_WLAST };
enum { X_NONE, X_JMPQ, X_VIEW, X_BEAK, X_SHIFT, X_GRAPH };
enum { D_FREE, D_P3, D_C3 };
enum { E_NONE, E_TURN, E_BACK, E_RING };
enum { SLIP_EXACT, SLIP_WAVE1 };
enum { W1_NONE, W1_ONE, W1_QUARTER, W1_RUN, W1_LETTER, W1_WORD };
enum {
    R_D1, R_D2, R_D3, R_ORIGIN, R_DIR, R_RING, R_E, R_I, R_KT,
    R_B, R_D2L, R_ORIGINL,
    R_P, R_R, R_G, R_C,
    R_Q, R_L, R_LAST, R_VIEW, R_CELL, R_OVR, R_EMITS, R_BAD, R_NW, R_CL, R_CC, R_MK, R_QU,
    NREG
};
#define N_STATIC 12

/* program header */
enum {
    H_MAGIC, H_UNIT, H_SLIP, H_W1STEP, H_SENSE, H_NR, H_NG, H_NCNT, H_HASMARK, H_MARKKIND, H_MARKRUN,
    H_RINGVIEW = 12, H_GNEXT = 16, H_GRING = 20, H_GQUART = 24, H_OPT = 28, H_MRING = 64
};
#define MAGIC 0x564d3033

typedef struct {
    /* language */
    const float *unigram;        /* 17 */
    const float *bigram;         /* 17 x 17 */
    const float *powers;         /* n_slip x 17 x 17: P^k of every slip length */
    const float *slip_share;     /* n_slip */
    const int32_t *slip_k;       /* n_slip */
    const double *log_unigram;   /* decode: log2 */
    const double *log_bigram;
    float err;
    double log2_err;
    int32_t n_slip;
    /* page */
    int32_t n_words, n_lines, n_types, n_rows;
    const int32_t *word_type;    /* n_words */
    const int32_t *line_start;   /* n_lines + 1 (word index) */
    const int32_t *type_len;     /* units of the canonical reading */
    const int32_t *type_feat;    /* FEAT per type: len, clast, cclass, icount, len-1, clast-1, cclass-1, lost, e at the end (0-3),
                                    clast and cclass without the last 1, 2, 3 units, [15] no slip (the q anchor) */
    const int32_t *span_off;     /* n_types + 1 into span_a, span_b, span_row */
    const int32_t *span_a;
    const int32_t *span_b;
    const int32_t *span_row;
    const uint64_t *row_views;   /* n_rows: bit v = the row has a nonzero weight in view v */
    /* views */
    int32_t n_views;
    const int32_t *view_ndelta;  /* cells of a view: 68 x ndelta */
    const int32_t *view_disc;    /* 0: the pointer's disc (rho = P), 1: second disc (D2 + D2L), 2: third (D3), 3: fixed */
    const int32_t *view_ncols;
    const int32_t *view_cell_off;/* into cell_col, pick_core, pick_glyph */
    const int32_t *cell_col;
    const int32_t *pick_core;
    const int32_t *pick_glyph;
    const int64_t *view_w_off;   /* into W and logW: n_rows x ncols floats */
    const float *W;
    const float *logW;
    const int32_t *core_off;     /* units of a core: core_units[core_off[k] ..core_off[k+1]) */
    const int32_t *core_units;
    /* wheel */
    const int32_t *running;      /* 68: units of the ring 1 item at every row position */
    const int32_t *unit_place;   /* row place of a unit, -1 */
    const int32_t *unit_class;   /* 1 for o l r k t */
    const int32_t *mark_unit;    /* 4: unit id of a + c x i + n, c = 1..3; [0] the unit e (the e marker) */
    const int32_t *find4;        /* 17: where ring 4 carries the glyph of a row place, row positions from the beak, -1 */
    const int32_t *nz_off;       /* n_views x (n_rows + 1): the columns of a row of W that are not zero, in nz_col */
    const int32_t *nz_col;
} Ctx;

typedef struct {
    const int32_t *ev_reset;     /* per word, -1 none (wave 1's column events, page.events) */
    const int32_t *ev_turn;
    const int32_t *ev_origin;
    const int32_t *page_in;      /* NSLOT */
    const int32_t *line_in;      /* n_lines x NSLOT */
} Keys;

typedef struct {
    float *alpha, *layers, *before, *tmp, *slip, *x1, *x2, *mass;
    int32_t *vw, *col, *nx, *wmap, *wkey, *wmap0;
    double *dl, *dbest, *dtmp, *dgain, *dalt;
    int32_t *dtrail, *dcame, *dfrom1, *dfrom2;
    uint8_t *act;                /* masks of the rows that may hold mass (MAXLEN + 8) x MAXS */
    long dirty;                  /* floats per buffer the last call may have left non-zero */
    int32_t *bk_off;             /* the cells (s, l) of every column of every view, grouped: bk_at[bk_off[bk_view[v] + c] ..] */
    int32_t *bk_at;
    int32_t *bk_view;            /* 64 */
    long bk_cap;                 /* ints in bk_off */
    float *kalpha, *klayers, *kbefore, *ktmp, *kslip, *kx1, *kx2, *kmass;   /* mode 2, KB settings a cell */
    uint8_t *kact;
    int32_t kS;                  /* the state count the batched buffers are laid out for (0: unknown) */
} Work;

typedef struct {
    const Ctx *c;
    const int32_t *prog;
    const Keys *k;
    const int32_t *search;
    int32_t level;               /* 0: the search vector fills SRC_SEARCH in PAGE, 1: in LINE */
    int32_t line;
    int32_t S, nR, nG, nCnt;
    int32_t r[NREG];             /* static registers live here */
    int32_t static_key[N_STATIC];
    int32_t compiled;
    uint64_t views;              /* views the program can emit from */
    int32_t reads[4];            /* the WORD block reads the word's length, last unit's place, its class, the marker */
    int32_t buckets;             /* the cells are grouped by column (bk_*) for the current tables */
    int32_t n_wcache;
    int32_t err;
} Run;

static inline int32_t mod(int32_t x, int32_t m) { x %= m; return x < 0 ? x + m : x; }

#if defined(__FMA__) || defined(__aarch64__)
static inline float fma32(float a, float b, float c) { return __builtin_fmaf(a, b, c); }
#else
static inline uint64_t bits_of(double x) { union { double d; uint64_t u; } v; v.d = x; return v.u; }
static inline double double_of(uint64_t u) { union { double d; uint64_t u; } v; v.u = u; return v.d; }
/* a * b + c rounded once: the product is exact in double, the sum is rounded to odd, then to float */
static inline float fma32(float a, float b, float c) {
    double p = (double)a * (double)b, q = (double)c, s = p + q;
    double bb = s - p, e = (p - (s - bb)) + (q - bb);
    if (e != 0.0) {
        uint64_t u = bits_of(s);
        if (!(u & 1)) {
            int up = (e > 0) == (s > 0);
            u = up ? u + 1 : u - 1;
            s = double_of(u);
        }
    }
    return (float)s;
}
#endif

static double log2d(double x) {
    union { double d; uint64_t u; } v;
    v.d = x;
    int32_t e = (int32_t)((v.u >> 52) & 0x7ff) - 1023;
    v.u = (v.u & 0x000fffffffffffffULL) | 0x3ff0000000000000ULL;
    double m = v.d;
    if (m > 1.4142135623730951) { m *= 0.5; e += 1; }
    double t = (m - 1.0) / (m + 1.0), t2 = t * t, term = t, sum = 0.0;
    for (int i = 1; i < 40; i += 2) { sum += term / i; term *= t2; }
    return e + 2.0 * sum * 1.4426950408889634;
}

static double pw64(const float *a, long n) {
    if (n < 8) {
        double r = 0.0;
        for (long i = 0; i < n; i++) r += (double)a[i];
        return r;
    }
    if (n <= 128) {
        double r[8];
        for (int j = 0; j < 8; j++) r[j] = (double)a[j];
        long i;
        for (i = 8; i < n - (n % 8); i += 8)
            for (int j = 0; j < 8; j++) r[j] += (double)a[i + j];
        double res = ((r[0] + r[1]) + (r[2] + r[3])) + ((r[4] + r[5]) + (r[6] + r[7]));
        for (; i < n; i++) res += (double)a[i];
        return res;
    }
    long n2 = n / 2;
    n2 -= n2 % 8;
    return pw64(a, n2) + pw64(a + n2, n - n2);
}

static float pw32(const float *a, long n) {
    if (n < 8) {
        float r = 0.0f;
        for (long i = 0; i < n; i++) r += a[i];
        return r;
    }
    if (n <= 128) {
        float r[8];
        for (int j = 0; j < 8; j++) r[j] = a[j];
        long i;
        for (i = 8; i < n - (n % 8); i += 8)
            for (int j = 0; j < 8; j++) r[j] += a[i + j];
        float res = ((r[0] + r[1]) + (r[2] + r[3])) + ((r[4] + r[5]) + (r[6] + r[7]));
        for (; i < n; i++) res += a[i];
        return res;
    }
    long n2 = n / 2;
    n2 -= n2 % 8;
    return pw32(a, n2) + pw32(a + n2, n - n2);
}

/* ---- registers and the interpreter ---- */

static void unpack(Run *u, int32_t s, int32_t *r) {
    r[R_P] = s % NPOS;
    s /= NPOS;
    if (u->nR > 1) r[R_R] = s % u->nR;
    s /= u->nR;
    if (u->nG > 1) r[R_G] = s % u->nG;
    s /= u->nG;
    if (u->nCnt > 1) r[R_C] = s % u->nCnt;
}

static int32_t pack(const Run *u, const int32_t *r) {
    int32_t s = 0;
    if (u->nCnt > 1) s = r[R_C];
    s = s * u->nG + (u->nG > 1 ? r[R_G] : 0);
    s = s * u->nR + (u->nR > 1 ? r[R_R] : 0);
    return s * NPOS + mod(r[R_P], NPOS);
}

static void reset(Run *u, int32_t *r, int32_t level) {
    if (level == RS_ALL || level == RS_PAGE) {
        for (int i = R_D1; i <= R_KT; i++) r[i] = 0;
        r[R_DIR] = 1;
    }
    if (level == RS_ALL || level == RS_LINE)
        for (int i = R_B; i <= R_ORIGINL; i++) r[i] = 0;
    if (level == RS_ALL || level == RS_CURSOR) {
        r[R_P] = mod(r[R_D1] + r[R_B], NPOS);
        r[R_R] = u->nR > 1 ? 0 : r[R_RING];
        r[R_G] = 0;
        r[R_C] = 0;
    }
}

static int32_t place_of(const int32_t *r, int32_t letter) {
    return mod(r[R_ORIGIN] + r[R_ORIGINL] + r[R_DIR] * letter, NPLACE);
}

static void graph_step(Run *u, int32_t *r) {
    const int32_t *p = u->prog;
    r[R_G] = p[H_GNEXT + mod(r[R_G], 4)];
    if (p[H_GRING + r[R_G]] >= 0) r[R_R] = p[H_GRING + r[R_G]];
}

static void find(Run *u, int32_t *r, int depth, int32_t ring4) {
    const int32_t *p = u->prog;
    int32_t place = place_of(r, r[R_L]);
    int32_t quarter = u->nG > 1 ? p[H_GQUART + r[R_G]] : -1;
    if (ring4) {
        int32_t j = u->c->find4[place];
        if (j < 0) { r[R_BAD] = 1; return; }
        r[R_Q] = r[R_P] + j;
    } else
        r[R_Q] = quarter >= 0 ? NPLACE * quarter + place : r[R_P] + mod(place - r[R_P], NPLACE);
    int32_t op = p[H_OPT + 2 * place], arg = p[H_OPT + 2 * place + 1];
    if (op == X_JMPQ) r[R_Q] += NPLACE * arg;
    else if (op == X_VIEW) r[R_OVR] = arg;
    else if (op == X_BEAK) r[R_Q] = r[R_P];
    else if (op == X_SHIFT && depth < 3) {
        r[R_P] = mod(r[R_P] + p[H_SENSE] * arg, NPOS);
        find(u, r, depth + 1, ring4);
    } else if (op == X_GRAPH) graph_step(u, r);
}

static int32_t rho(const Run *u, const int32_t *r, int32_t view) {
    int32_t d = u->c->view_disc[view];
    if (d == 0) return mod(r[R_P], NPOS);
    if (d == 1) return mod(r[R_D2] + r[R_D2L], NPOS);
    if (d == 2) return mod(r[R_D3], NPOS);
    return 0;
}

/*
 * Runs one block. out != NULL (forward): EMIT appends units at out[*n] and MARK the marker; otherwise EMIT records
 * the view and the cell (R_VIEW, R_CELL) for the tables and MARK checks R_MK, the marker the reading assumes.
 */
static void run_block(Run *u, int32_t *r, int32_t block, int32_t *out, int32_t *n, int32_t cap, int32_t t) {
    const Ctx *c = u->c;
    const int32_t *p = u->prog;
    const int32_t *ins = p + HDR + block * BLOCKLEN * 4;
    for (int i = 0; i < BLOCKLEN; i++, ins += 4) {
        int32_t op = ins[0], a = ins[1], b = ins[2], v = ins[3];
        if (op == OP_END) return;
        if (op == OP_RESET) reset(u, r, a);
        else if (op == OP_SET) {
            int32_t x = v;
            if (b == SRC_SEARCH) x = u->search ? u->search[v] : 0;
            else if (b == SRC_PAGE_IN) x = u->k->page_in ? u->k->page_in[v] : 0;
            else if (b == SRC_LINE_IN) x = u->k->line_in ? u->k->line_in[u->line * NSLOT + v] : 0;
            r[a] = x;
        } else if (op == OP_COLKEY) {
            if (u->k->ev_reset && u->k->ev_reset[t] >= 0) r[R_P] = u->k->ev_reset[t];
            if (u->k->ev_turn) r[R_P] = mod(r[R_P] + u->k->ev_turn[t], NPOS);
            if (u->k->ev_origin) r[R_ORIGIN] = u->k->ev_origin[t];
        } else if (op == OP_FIND) {
            r[R_OVR] = -1;
            find(u, r, 0, a);
        } else if (op == OP_STEP) {
            int32_t m = b;
            if (a == S_LETTER) m = r[R_L] + 1;
            else if (a == S_RUN) m = c->running[mod(r[R_P], NPOS)];
            else if (a == S_LENGTH) m = r[R_NW];
            else if (a == S_CLAST) m = r[R_CL];
            else if (a == S_CCLASS) m = r[R_CC];
            else if (a == S_WLAST) m = place_of(r, r[R_LAST]);
            r[R_P] = mod(r[R_P] + p[H_SENSE] * m, NPOS);
        } else if (op == OP_ALIGN) {
            int32_t target = place_of(r, r[R_LAST]);
            if (p[H_SENSE] > 0) r[R_P] = r[R_P] + mod(target - r[R_P], NPLACE);
            else r[R_P] = r[R_P] - mod(r[R_P] - target, NPLACE);
            r[R_P] = mod(r[R_P], NPOS);
        } else if (op == OP_EMIT) {
            int32_t view = r[R_OVR] >= 0 ? r[R_OVR] : (a >= 0 ? a : p[H_RINGVIEW + mod(r[R_R], 4)]);
            r[R_EMITS] += 1;
            if (view < 0 || view >= c->n_views) { r[R_BAD] = 1; continue; }
            int32_t rh = rho(u, r, view);
            int32_t d = mod(r[R_Q] + b - rh, NPOS);
            if (d >= c->view_ndelta[view]) { r[R_BAD] = 1; continue; }
            int32_t cell = rh * c->view_ndelta[view] + d;
            r[R_VIEW] = view;
            r[R_CELL] = cell;
            if (out) {
                int32_t at = c->view_cell_off[view] + cell;
                if (v && c->pick_glyph[at] >= 0 && *n < cap) out[(*n)++] = c->pick_glyph[at];
                int32_t core = c->pick_core[at];
                for (int32_t q = c->core_off[core]; q < c->core_off[core + 1] && *n < cap; q++) out[(*n)++] = c->core_units[q];
            }
        } else if (op == OP_GRAPH) graph_step(u, r);
        else if (op == OP_MARK) {
            int32_t m = a == D_P3 ? 1 + mod(r[R_P], 3) : a == D_C3 ? 1 + mod(r[R_C], 3) : r[R_MK];
            if (!out && (r[R_MK] < 1 || m != r[R_MK])) { r[R_BAD] = 1; continue; }
            if (m < 1 || m > 3) { r[R_BAD] = 1; continue; }
            if (out && p[H_MARKKIND] == 1)
                for (int32_t q = 0; q < m && *n < cap; q++) out[(*n)++] = c->mark_unit[0];
            else if (out && *n < cap) out[(*n)++] = c->mark_unit[m];
            if (b == E_TURN) r[R_P] = mod(r[R_P] + p[H_SENSE] * m, NPOS);
            else if (b == E_BACK) r[R_P] = mod(r[R_P] - p[H_SENSE] * m, NPOS);
            else if (b == E_RING) r[R_R] = p[H_MRING + m];
        } else if (op == OP_INC) r[R_C] = mod(r[R_C] + 1, u->nCnt > 1 ? u->nCnt : 1 << 30);
    }
}

/*
 * The ways word t can end in the program's marker: c (the count), the units its letters cover, the word's length and
 * last unit (place, class) without the marker. a + c x i + n: the last unit; e marker: c = 1..3 trailing e, or with
 * H_MARKRUN the whole final run of e (up to 3) and nothing else (the piece before the marker never ends in e).
 */
static int32_t marker_ways(const int32_t *prog, const int32_t *ft, int32_t n, int32_t way[3][5]) {
    int32_t k = 0;
    if (prog[H_MARKKIND] == 0) {
        if (ft[3] > 0 && n >= 2) { way[0][0] = ft[3]; way[0][1] = n - 1; way[0][2] = ft[4]; way[0][3] = ft[5]; way[0][4] = ft[6]; k = 1; }
        return k;
    }
    int32_t first = prog[H_MARKRUN] && ft[8] > 1 ? (ft[8] < 3 ? ft[8] : 3) : 1;
    for (int32_t c = first; c <= ft[8] && c <= 3; c++)
        if (n - c >= 1) { way[k][0] = c; way[k][1] = n - c; way[k][2] = n - c; way[k][3] = ft[9 + 2 * (c - 1)]; way[k][4] = ft[10 + 2 * (c - 1)]; k++; }
    return k;
}

static int same_static(const int32_t *a, const int32_t *b) {
    for (int i = 0; i < N_STATIC; i++) if (a[i] != b[i]) return 0;
    return 1;
}

/* LETTER for every (state, letter): view, column of W, next state (-1 when the path is impossible) */
static void compile_letter(Run *u, Work *w) {
    const Ctx *c = u->c;
    if (u->compiled && same_static(u->static_key, u->r)) return;
    for (int i = 0; i < N_STATIC; i++) u->static_key[i] = u->r[i];
    u->compiled = 1;
    u->n_wcache = 0;
    int32_t r[NREG];
    for (int32_t s = 0; s < u->S; s++)
        for (int32_t l = 0; l < NC; l++) {
            for (int i = 0; i < NREG; i++) r[i] = u->r[i];
            unpack(u, s, r);
            r[R_L] = l;
            r[R_LAST] = l;
            r[R_EMITS] = 0;
            r[R_BAD] = 0;
            r[R_OVR] = -1;
            run_block(u, r, B_LETTER, NULL, NULL, 0, 0);
            int32_t at = s * NC + l;
            int lost = !same_static(r, u->r) || (u->nR == 1 && r[R_R] != u->r[R_R]) || (u->nG == 1 && r[R_G] != u->r[R_G]) || (u->nCnt == 1 && r[R_C] != u->r[R_C]);
            if (r[R_BAD] || r[R_EMITS] != 1 || lost) {
                if (r[R_EMITS] != 1 || lost) u->err = r[R_EMITS] != 1 ? 2 : 3;
                w->vw[at] = -1;
                w->nx[at] = -1;
                w->col[at] = 0;
                continue;
            }
            w->vw[at] = r[R_VIEW];
            w->col[at] = c->cell_col[c->view_cell_off[r[R_VIEW]] + r[R_CELL]];
            w->nx[at] = pack(u, r);
        }
    /* the cells grouped by (view, column), in the order of the cells */
    long need = 0;
    for (int32_t v = 0; v < c->n_views && v < 64; v++) {
        w->bk_view[v] = -1;
        if (u->views >> v & 1) { w->bk_view[v] = (int32_t)need; need += c->view_ncols[v] + 1; }
    }
    u->buckets = need <= w->bk_cap;
    if (!u->buckets) return;
    for (long q = 0; q < need; q++) w->bk_off[q] = 0;
    long SZ = (long)u->S * NC;
    for (long at = 0; at < SZ; at++)
        if (w->vw[at] >= 0 && w->bk_view[w->vw[at]] >= 0) w->bk_off[w->bk_view[w->vw[at]] + w->col[at] + 1]++;
    for (long q = 1; q < need; q++) w->bk_off[q] += w->bk_off[q - 1];
    /* fill: a cursor per column, the cells in ascending order */
    for (long at = 0; at < SZ; at++) {
        int32_t v = w->vw[at];
        if (v < 0 || w->bk_view[v] < 0) continue;
        long slot = w->bk_view[v] + w->col[at];
        w->bk_at[w->bk_off[slot]++] = (int32_t)at;
    }
    for (long q = need - 1; q > 0; q--) w->bk_off[q] = w->bk_off[q - 1];
    w->bk_off[0] = 0;
}

/* WORD (or WORD0) for every (state, last letter) given the word's features and the marker: next state or -1 */
static const int32_t *word_map(Run *u, Work *w, int32_t block, int32_t t, int32_t nw, int32_t cl, int32_t cc, int32_t mk) {
    const int32_t *ins = u->prog + HDR + block * BLOCKLEN * 4;
    if (ins[0] == OP_END) return NULL;
    int32_t key[5] = { block, block == B_WORD0 ? t : (u->reads[0] ? nw : 0), u->reads[1] ? cl : 0, u->reads[2] ? cc : 0, u->reads[3] ? mk : 0 };
    int cacheable = 1;
    for (int i = 0; i < BLOCKLEN && ins[4 * i] != OP_END; i++) if (ins[4 * i] == OP_COLKEY) cacheable = 0;
    if (cacheable)
        for (int32_t e = 0; e < u->n_wcache; e++) {
            const int32_t *k = w->wkey + 5 * e;
            if (k[0] == key[0] && k[1] == key[1] && k[2] == key[2] && k[3] == key[3] && k[4] == key[4]) return w->wmap + (long)e * u->S * NC;
        }
    int32_t slot = cacheable ? (u->n_wcache < WCACHE ? u->n_wcache++ : WCACHE - 1) : WCACHE;
    int32_t *map = w->wmap + (long)slot * u->S * NC;
    for (int i = 0; i < 5; i++) w->wkey[5 * slot + i] = cacheable ? key[i] : -9;
    int32_t r[NREG];
    for (int32_t s = 0; s < u->S; s++)
        for (int32_t l = 0; l < NC; l++) {
            for (int i = 0; i < NREG; i++) r[i] = u->r[i];
            unpack(u, s, r);
            r[R_LAST] = l;
            r[R_NW] = nw;
            r[R_CL] = cl;
            r[R_CC] = cc;
            r[R_MK] = mk;
            r[R_BAD] = 0;
            run_block(u, r, block, NULL, NULL, 0, t);
            if (block == B_WORD0) {
                for (int i = 0; i < N_STATIC; i++) u->r[i] = r[i];
            } else if (!same_static(r, u->r) || (u->nR == 1 && r[R_R] != u->r[R_R]) || (u->nG == 1 && r[R_G] != u->r[R_G]) || (u->nCnt == 1 && r[R_C] != u->r[R_C])) u->err = 3;
            map[s * NC + l] = r[R_BAD] ? -1 : pack(u, r);
        }
    return map;
}

/* ---- masked buffers: a row outside the mask is zero in memory ---- */

#define ACT_ALPHA(w) ((w)->act)
#define ACT_LAYER(w, S, b) ((w)->act + MAXS + (long)(b) * (S))
#define ACT_BEFORE(w) ((w)->act + (long)(MAXLEN + 2) * MAXS)
#define ACT_TMP(w) (ACT_BEFORE(w) + MAXS)
#define ACT_SLIP(w) (ACT_BEFORE(w) + 2 * MAXS)
#define ACT_X1(w) (ACT_BEFORE(w) + 3 * MAXS)
#define ACT_X2(w) (ACT_BEFORE(w) + 4 * MAXS)
#define ACT_MASS(w) (ACT_BEFORE(w) + 5 * MAXS)

static void bclear(float *v, uint8_t *a, int32_t S) {
    for (int32_t s = 0; s < S; s++)
        if (a[s]) {
            for (int l = 0; l < NC; l++) v[s * NC + l] = 0.0f;
            a[s] = 0;
        }
}

static void bcopy(float *dv, uint8_t *da, const float *sv, const uint8_t *sa, int32_t S) {
    bclear(dv, da, S);
    for (int32_t s = 0; s < S; s++)
        if (sa[s]) {
            for (int l = 0; l < NC; l++) dv[s * NC + l] = sv[s * NC + l];
            da[s] = 1;
        }
}

/* o = x @ M over the rows of x's mask, the sum over classes in order, fused */
static void btimes(const float *x, const uint8_t *xa, const float *m, float *o, uint8_t *oa, int32_t S) {
    bclear(o, oa, S);
    for (int32_t s = 0; s < S; s++) {
        if (!xa[s]) continue;
        const float *a = x + s * NC;
        float acc[NC];
        for (int l = 0; l < NC; l++) acc[l] = 0.0f;
        for (int k = 0; k < NC; k++) {
            float ak = a[k];
            const float *mk = m + k * NC;
            for (int l = 0; l < NC; l++) acc[l] = fma32(ak, mk[l], acc[l]);
        }
        for (int l = 0; l < NC; l++) o[s * NC + l] = acc[l];
        oa[s] = 1;
    }
}

/* dst[map[s, l], l] += src[s, l]: the mass after a move, sources in order */
static void bmove(const float *src, const uint8_t *sa, const int32_t *map, float *dst, uint8_t *da, int32_t S) {
    bclear(dst, da, S);
    for (int32_t s = 0; s < S; s++) {
        if (!sa[s]) continue;
        for (int l = 0; l < NC; l++) {
            int32_t to = map[s * NC + l];
            if (to >= 0) {
                dst[to * NC + l] += src[s * NC + l];
                da[to] = 1;
            }
        }
    }
}

static double bsum(const float *v, const uint8_t *a, int32_t S) {
    double r = 0.0;
    for (int32_t s = 0; s < S; s++)
        if (a[s])
            for (int l = 0; l < NC; l++) r += (double)v[s * NC + l];
    return r;
}

/* wave 1's slip: geo_readback.Reader.slip, step by step */
static void slip_wave1(Run *u, Work *w, const float *alpha, const uint8_t *aa) {
    const Ctx *c = u->c;
    int32_t S = u->S, step = u->prog[H_W1STEP], sense = u->prog[H_SENSE];
    uint8_t *sa = ACT_SLIP(w), *a1 = ACT_X1(w), *a2 = ACT_X2(w);
    bclear(w->slip, sa, S);
    for (int32_t i = 0; i < c->n_slip; i++) {
        int32_t k = c->slip_k[i];
        float share = c->slip_share[i];
        btimes(alpha, aa, c->powers + (long)i * NC * NC, w->x1, a1, S);
        if (step == W1_LETTER && k > 1) {
            float sum[NC];
            for (int l = 0; l < NC; l++) sum[l] = 0.0f;
            for (int32_t s = 0; s < NPOS; s++)
                if (a1[s])
                    for (int l = 0; l < NC; l++) sum[l] += w->x1[s * NC + l];
            for (int l = 0; l < NC; l++) sum[l] = sum[l] / (float)NPOS;
            for (int32_t s = 0; s < NPOS; s++) {
                for (int l = 0; l < NC; l++) w->slip[s * NC + l] += share * sum[l];
                sa[s] = 1;
            }
            continue;
        }
        bclear(w->x2, a2, S);
        for (int32_t s = 0; s < NPOS; s++) {
            if (!a1[s]) continue;
            if (step == W1_RUN) {
                int32_t to = s;
                for (int32_t j = 0; j < k; j++) to = mod(to + sense * c->running[to], NPOS);
                for (int l = 0; l < NC; l++) w->x2[to * NC + l] += w->x1[s * NC + l];
                a2[to] = 1;
                continue;
            }
            for (int l = 0; l < NC; l++) {
                int32_t move = step == W1_ONE ? k : step == W1_QUARTER ? NPLACE * k : step == W1_LETTER ? l + 1 : 0;
                int32_t to = mod(s + sense * move, NPOS);
                w->x2[to * NC + l] = w->x1[s * NC + l];
                a2[to] = 1;
            }
        }
        for (int32_t s = 0; s < S; s++)
            if (a2[s]) {
                for (int l = 0; l < NC; l++) w->slip[s * NC + l] += share * w->x2[s * NC + l];
                sa[s] = 1;
            }
    }
}

/* the general slip: k letters the scribe slipped on, unseen, each moving the state as LETTER does */
static void slip_exact(Run *u, Work *w, const float *alpha, const uint8_t *aa) {
    const Ctx *c = u->c;
    int32_t S = u->S;
    uint8_t *sa = ACT_SLIP(w), *a1 = ACT_X1(w), *a2 = ACT_X2(w);
    bclear(w->slip, sa, S);
    int32_t done = 0;
    bcopy(w->x2, a2, alpha, aa, S);
    for (int32_t i = 0; i < c->n_slip; i++) {
        while (done < c->slip_k[i]) {
            btimes(w->x2, a2, c->bigram, w->x1, a1, S);
            bmove(w->x1, a1, w->nx, w->x2, a2, S);
            done++;
        }
        float share = c->slip_share[i];
        for (int32_t s = 0; s < S; s++)
            if (a2[s]) {
                for (int l = 0; l < NC; l++) w->slip[s * NC + l] += share * w->x2[s * NC + l];
                sa[s] = 1;
            }
    }
}

static int32_t emits_from(const int32_t *prog, uint64_t *views) {
    uint64_t m = 0;
    int32_t marks = 0;
    for (int b = 0; b < NBLOCK; b++)
        for (int i = 0; i < BLOCKLEN; i++) {
            const int32_t *ins = prog + HDR + (b * BLOCKLEN + i) * 4;
            if (ins[0] == OP_EMIT && ins[1] >= 0) m |= 1ULL << ins[1];
            if (ins[0] == OP_EMIT && ins[1] < 0)
                for (int q = 0; q < 4; q++) if (prog[H_RINGVIEW + q] >= 0) m |= 1ULL << prog[H_RINGVIEW + q];
            if (ins[0] == OP_MARK) marks = 1;
        }
    for (int p = 0; p < NPLACE; p++) if (prog[H_OPT + 2 * p] == X_VIEW) m |= 1ULL << prog[H_OPT + 2 * p + 1];
    *views = m;
    return marks;
}

static int setup(Run *u, const Ctx *c, const int32_t *prog, const Keys *k) {
    if (prog[H_MAGIC] != MAGIC) return -1;
    u->c = c;
    u->prog = prog;
    u->k = k;
    u->nR = prog[H_NR] > 1 ? prog[H_NR] : 1;
    u->nG = prog[H_NG] > 1 ? prog[H_NG] : 1;
    u->nCnt = prog[H_NCNT] > 1 ? prog[H_NCNT] : 1;
    u->S = NPOS * u->nR * u->nG * u->nCnt;
    if (u->S > MAXS) return -2;
    u->compiled = 0;
    u->n_wcache = 0;
    u->err = 0;
    emits_from(prog, &u->views);
    for (int i = 0; i < 4; i++) u->reads[i] = 0;
    for (int i = 0; i < BLOCKLEN; i++) {
        const int32_t *ins = prog + HDR + (B_WORD * BLOCKLEN + i) * 4;
        if (ins[0] == OP_STEP && ins[1] == S_LENGTH) u->reads[0] = 1;
        if (ins[0] == OP_STEP && ins[1] == S_CLAST) u->reads[1] = 1;
        if (ins[0] == OP_STEP && ins[1] == S_CCLASS) u->reads[2] = 1;
        if (ins[0] == OP_MARK) u->reads[3] = 1;
    }
    for (int i = 0; i < NREG; i++) u->r[i] = 0;
    reset(u, u->r, RS_ALL);
    return 0;
}

/* the start of a line: LINE runs on every state (and sets the line's static registers) */
static void line_start(Run *u, Work *w, float *alpha, uint8_t *aa, int32_t line) {
    u->line = line;
    const int32_t *ins = u->prog + HDR + B_LINE * BLOCKLEN * 4;
    if (ins[0] == OP_END) return;
    int32_t r[NREG], first = 1, base[N_STATIC];
    for (int i = 0; i < N_STATIC; i++) base[i] = u->r[i];
    for (int32_t s = 0; s < u->S; s++) {
        for (int i = 0; i < NREG; i++) r[i] = u->r[i];
        for (int i = 0; i < N_STATIC; i++) r[i] = base[i];
        unpack(u, s, r);
        run_block(u, r, B_LINE, NULL, NULL, 0, 0);
        if (first) { for (int i = 0; i < N_STATIC; i++) u->r[i] = r[i]; first = 0; }
        for (int l = 0; l < NC; l++) w->wmap0[s * NC + l] = pack(u, r);
    }
    if (alpha) {
        bmove(alpha, aa, w->wmap0, w->tmp, ACT_TMP(w), u->S);
        bcopy(alpha, aa, w->tmp, ACT_TMP(w), u->S);
    }
}

/*
 * The forward algorithm over words [lo, hi): alpha in, alpha out. parity: every sum over the page is numpy's
 * pairwise sum over the whole array (geo_readback's numbers bit for bit), scale[t] and explained[t] written; else
 * the sums run over the rows that hold mass. Returns the sum of log2 scales.
 */
static double forward_words(Run *u, Work *w, float *alpha, uint8_t *aa, int32_t lo, int32_t hi, int parity, double *scale_out, uint8_t *expl_out) {
    const Ctx *c = u->c;
    int32_t S = u->S;
    long SZ = (long)S * NC;
    double total = 0.0;
    int32_t hasmark = u->prog[H_HASMARK];
    uint8_t *ta = ACT_TMP(w), *ba = ACT_BEFORE(w), *sa = ACT_SLIP(w), *ma = ACT_MASS(w);
    for (int32_t t = lo; t < hi; t++) {
        for (int32_t ln = 0; ln < c->n_lines; ln++)
            if (c->line_start[ln] == t && t != lo) line_start(u, w, alpha, aa, ln);
        const int32_t *m0 = word_map(u, w, B_WORD0, t, 0, 0, 0, 0);
        if (m0) {
            bmove(alpha, aa, m0, w->tmp, ta, S);
            bcopy(alpha, aa, w->tmp, ta, S);
        }
        compile_letter(u, w);
        int32_t ty = c->word_type[t], n = c->type_len[ty];
        const int32_t *ft = c->type_feat + FEAT * ty;
        if (n > MAXLEN) { u->err = 4; return total; }
        uint8_t exists[MAXLEN + 1];
        for (int i = 0; i <= n; i++) exists[i] = 0;
        float *L = w->layers;
        bcopy(L, ACT_LAYER(w, S, 0), alpha, aa, S);
        exists[0] = 1;
        for (int32_t sp = c->span_off[ty]; sp < c->span_off[ty + 1];) {
            int32_t a = c->span_a[sp];
            int32_t end = sp;
            int any = 0;
            while (end < c->span_off[ty + 1] && c->span_a[end] == a) {
                if (c->row_views[c->span_row[end]] & u->views) any = 1;
                end++;
            }
            if (!exists[a] || !any) { sp = end; continue; }
            btimes(L + a * SZ, ACT_LAYER(w, S, a), c->bigram, w->before, ba, S);
            int32_t active = 0;
            for (int32_t s = 0; s < S; s++) active += ba[s];
            int spread = active * 4 > S;
            for (; sp < end; sp++) {
                int32_t row = c->span_row[sp], b = c->span_b[sp];
                if (!(c->row_views[row] & u->views)) continue;
                float *Lb = L + b * SZ;
                uint8_t *lba = ACT_LAYER(w, S, b);
                if (!parity) {
                    /* search modes: straight into the layer (the order of the sums differs from mode 0) */
                    if (!exists[b]) { bclear(Lb, lba, S); exists[b] = 1; }
                    float *dst = Lb;
                    uint8_t *da = lba;
                    if (u->buckets && spread) {
                        for (int32_t v = 0; v < c->n_views && v < 64; v++) {
                            if (w->bk_view[v] < 0) continue;
                            const int32_t *nz = c->nz_off + (long)v * (c->n_rows + 1);
                            const float *Wr = c->W + c->view_w_off[v] + (long)row * c->view_ncols[v];
                            for (int32_t q = nz[row]; q < nz[row + 1]; q++) {
                                int32_t col = c->nz_col[q];
                                float wv = Wr[col];
                                long slot = w->bk_view[v] + col;
                                for (int32_t z = w->bk_off[slot]; z < w->bk_off[slot + 1]; z++) {
                                    int32_t at = w->bk_at[z], s = at / NC;
                                    if (!ba[s]) continue;
                                    int32_t to = w->nx[at];
                                    dst[to * NC + at % NC] += w->before[at] * wv;
                                    da[to] = 1;
                                }
                            }
                        }
                    } else
                        for (int32_t s = 0; s < S; s++) {
                            if (!ba[s]) continue;
                            for (int l = 0; l < NC; l++) {
                                int32_t at = s * NC + l, v = w->vw[at];
                                if (v < 0) continue;
                                int32_t to = w->nx[at];
                                dst[to * NC + l] += w->before[at] * c->W[c->view_w_off[v] + (long)row * c->view_ncols[v] + w->col[at]];
                                da[to] = 1;
                            }
                        }
                    continue;
                }
                bclear(w->tmp, ta, S);
                for (int32_t s = 0; s < S; s++) {
                    if (!ba[s]) continue;
                    const float *bf = w->before + s * NC;
                    for (int l = 0; l < NC; l++) {
                        int32_t at = s * NC + l, v = w->vw[at];
                        if (v < 0) continue;
                        float x = bf[l] * c->W[c->view_w_off[v] + (long)row * c->view_ncols[v] + w->col[at]];
                        int32_t to = w->nx[at];
                        w->tmp[to * NC + l] += x;
                        ta[to] = 1;
                    }
                }
                if (exists[b]) {
                    for (int32_t s = 0; s < S; s++)
                        if (ta[s]) {
                            for (int l = 0; l < NC; l++) Lb[s * NC + l] = Lb[s * NC + l] + w->tmp[s * NC + l];
                            lba[s] = 1;
                        }
                } else {
                    bcopy(Lb, lba, w->tmp, ta, S);
                    exists[b] = 1;
                }
            }
        }
        if (u->prog[H_SLIP] == SLIP_WAVE1) slip_wave1(u, w, alpha, aa);
        else slip_exact(u, w, alpha, aa);
        for (int32_t s = 0; s < S; s++)
            if (sa[s])
                for (int l = 0; l < NC; l++) w->slip[s * NC + l] = c->err * w->slip[s * NC + l];
        if (ft[15]) bclear(w->slip, sa, S);
        float *found = L + n * SZ;
        uint8_t *fa = ACT_LAYER(w, S, n);
        if (!exists[n]) bclear(found, fa, S);
        double scale;
        float fsum = 0.0f;
        bclear(w->mass, ma, S);
        if (!hasmark) {
            for (int32_t s = 0; s < S; s++)
                if (fa[s] || sa[s]) {
                    for (int l = 0; l < NC; l++) w->mass[s * NC + l] = found[s * NC + l] + w->slip[s * NC + l];
                    ma[s] = 1;
                }
            if (parity) fsum = pw32(found, SZ);
        } else {
            /* the word ends in the marker (marker_ways) or carries none */
            const int32_t *plain = word_map(u, w, B_WORD, t, ft[0], ft[1], ft[2], 0);
            bmove(found, fa, plain, w->mass, ma, S);
            int32_t way[3][5], nw = marker_ways(u->prog, ft, n, way);
            for (int32_t h = 0; h < nw; h++) {
                if (!exists[way[h][1]]) continue;
                const int32_t *mk = word_map(u, w, B_WORD, t, way[h][2], way[h][3], way[h][4], way[h][0]);
                bmove(L + way[h][1] * SZ, ACT_LAYER(w, S, way[h][1]), mk, w->tmp, ta, S);
                for (int32_t s = 0; s < S; s++)
                    if (ta[s]) {
                        for (int l = 0; l < NC; l++) w->mass[s * NC + l] += w->tmp[s * NC + l];
                        ma[s] = 1;
                    }
            }
            if (parity) fsum = pw32(w->mass, SZ);
            for (int32_t s = 0; s < S; s++)
                if (sa[s]) {
                    for (int l = 0; l < NC; l++) w->mass[s * NC + l] += w->slip[s * NC + l];
                    ma[s] = 1;
                }
        }
        scale = parity ? pw64(w->mass, SZ) : bsum(w->mass, ma, S);
        if (expl_out) expl_out[t] = fsum > pw32(w->slip, SZ);
        bclear(alpha, aa, S);
        if (scale > 0)
            for (int32_t s = 0; s < S; s++)
                if (ma[s]) {
                    for (int l = 0; l < NC; l++) alpha[s * NC + l] = (float)((double)w->mass[s * NC + l] / scale);
                    aa[s] = 1;
                }
        if (!hasmark) {
            const int32_t *wm = word_map(u, w, B_WORD, t, ft[0], ft[1], ft[2], 0);
            if (wm) {
                bmove(alpha, aa, wm, w->tmp, ta, S);
                bcopy(alpha, aa, w->tmp, ta, S);
            }
        }
        if (scale_out) scale_out[t] = scale;
        total += scale > 0 ? log2d(scale) : -__builtin_inf();
        if (u->err) return total;
    }
    return total;
}

static void start_alpha(Run *u, Work *w) {
    bclear(w->alpha, ACT_ALPHA(w), u->S);
    int32_t s = pack(u, u->r);
    for (int l = 0; l < NC; l++) w->alpha[s * NC + l] = u->c->unigram[l];
    ACT_ALPHA(w)[s] = 1;
}

/* ---- many settings at once (mode 2): the same tables, a vector of KB settings in every cell ---- */

#define KB 16
#define KROW (NC * KB)
#define KACT_ALPHA(w) ((w)->kact)
#define KACT_LAYER(w, S, b) ((w)->kact + MAXS + (long)(b) * (S))
#define KACT_BEFORE(w) ((w)->kact + (long)(MAXLEN + 2) * MAXS)
#define KACT_TMP(w) (KACT_BEFORE(w) + MAXS)
#define KACT_SLIP(w) (KACT_BEFORE(w) + 2 * MAXS)
#define KACT_X1(w) (KACT_BEFORE(w) + 3 * MAXS)
#define KACT_X2(w) (KACT_BEFORE(w) + 4 * MAXS)
#define KACT_MASS(w) (KACT_BEFORE(w) + 5 * MAXS)

static void kclear(float *v, uint8_t *a, int32_t S) {
    for (int32_t s = 0; s < S; s++)
        if (a[s]) {
            for (int q = 0; q < KROW; q++) v[(long)s * KROW + q] = 0.0f;
            a[s] = 0;
        }
}

static void kcopy(float *dv, uint8_t *da, const float *sv, const uint8_t *sa, int32_t S) {
    kclear(dv, da, S);
    for (int32_t s = 0; s < S; s++)
        if (sa[s]) {
            for (int q = 0; q < KROW; q++) dv[(long)s * KROW + q] = sv[(long)s * KROW + q];
            da[s] = 1;
        }
}

static void ktimes(const float *x, const uint8_t *xa, const float *m, float *o, uint8_t *oa, int32_t S) {
    kclear(o, oa, S);
    for (int32_t s = 0; s < S; s++) {
        if (!xa[s]) continue;
        const float *xs = x + (long)s * KROW;
        float *os = o + (long)s * KROW;
        for (int l = 0; l < NC; l++) {
            float acc[KB];
            for (int k = 0; k < KB; k++) acc[k] = 0.0f;
            for (int cl = 0; cl < NC; cl++) {
                float mc = m[cl * NC + l];
                const float *xc = xs + cl * KB;
                for (int k = 0; k < KB; k++) acc[k] = fma32(xc[k], mc, acc[k]);
            }
            for (int k = 0; k < KB; k++) os[l * KB + k] = acc[k];
        }
        oa[s] = 1;
    }
}

static void kmove(const float *src, const uint8_t *sa, const int32_t *map, float *dst, uint8_t *da, int32_t S) {
    kclear(dst, da, S);
    for (int32_t s = 0; s < S; s++) {
        if (!sa[s]) continue;
        for (int l = 0; l < NC; l++) {
            int32_t to = map[s * NC + l];
            if (to < 0) continue;
            float *d = dst + ((long)to * NC + l) * KB;
            const float *x = src + ((long)s * NC + l) * KB;
            for (int k = 0; k < KB; k++) d[k] += x[k];
            da[to] = 1;
        }
    }
}

static void kadd(float *dst, uint8_t *da, const float *src, const uint8_t *sa, float share, int32_t S) {
    for (int32_t s = 0; s < S; s++)
        if (sa[s]) {
            for (int q = 0; q < KROW; q++) dst[(long)s * KROW + q] += share * src[(long)s * KROW + q];
            da[s] = 1;
        }
}

/* the forward algorithm over words [lo, hi) for nk settings at once, each from its own state; tot[k] = sum of log2 scales */
static void forward_batched(Run *u, Work *w, int32_t lo, int32_t hi, int32_t nk, const int32_t *init, double *tot) {
    const Ctx *c = u->c;
    int32_t S = u->S;
    long SZK = (long)S * KROW;
    uint8_t *aa = KACT_ALPHA(w), *ba = KACT_BEFORE(w), *ta = KACT_TMP(w), *sa = KACT_SLIP(w), *ma = KACT_MASS(w);
    uint8_t *a1 = KACT_X1(w), *a2 = KACT_X2(w);
    float *alpha = w->kalpha;
    kclear(alpha, aa, S);
    for (int32_t k = 0; k < nk; k++) {
        for (int l = 0; l < NC; l++) alpha[((long)init[k] * NC + l) * KB + k] = c->unigram[l];
        aa[init[k]] = 1;
        tot[k] = 0.0;
    }
    int32_t hasmark = u->prog[H_HASMARK];
    for (int32_t t = lo; t < hi; t++) {
        compile_letter(u, w);
        int32_t ty = c->word_type[t], n = c->type_len[ty];
        const int32_t *ft = c->type_feat + FEAT * ty;
        if (n > MAXLEN) { u->err = 4; return; }
        uint8_t exists[MAXLEN + 1];
        for (int i = 0; i <= n; i++) exists[i] = 0;
        float *L = w->klayers;
        kcopy(L, KACT_LAYER(w, S, 0), alpha, aa, S);
        exists[0] = 1;
        for (int32_t sp = c->span_off[ty]; sp < c->span_off[ty + 1];) {
            int32_t a = c->span_a[sp], end = sp, any = 0;
            while (end < c->span_off[ty + 1] && c->span_a[end] == a) {
                if (c->row_views[c->span_row[end]] & u->views) any = 1;
                end++;
            }
            if (!exists[a] || !any) { sp = end; continue; }
            ktimes(L + a * SZK, KACT_LAYER(w, S, a), c->bigram, w->kbefore, ba, S);
            int32_t active = 0;
            for (int32_t s = 0; s < S; s++) active += ba[s];
            int spread = active * 4 > S;
            for (; sp < end; sp++) {
                int32_t row = c->span_row[sp], b = c->span_b[sp];
                if (!(c->row_views[row] & u->views)) continue;
                float *Lb = L + b * SZK;
                uint8_t *lba = KACT_LAYER(w, S, b);
                if (!exists[b]) { kclear(Lb, lba, S); exists[b] = 1; }
                if (u->buckets && spread) {
                    for (int32_t v = 0; v < c->n_views && v < 64; v++) {
                        if (w->bk_view[v] < 0) continue;
                        const int32_t *nz = c->nz_off + (long)v * (c->n_rows + 1);
                        const float *Wr = c->W + c->view_w_off[v] + (long)row * c->view_ncols[v];
                        for (int32_t q = nz[row]; q < nz[row + 1]; q++) {
                            int32_t col = c->nz_col[q];
                            float wv = Wr[col];
                            long slot = w->bk_view[v] + col;
                            for (int32_t z = w->bk_off[slot]; z < w->bk_off[slot + 1]; z++) {
                                int32_t at = w->bk_at[z], s = at / NC;
                                if (!ba[s]) continue;
                                int32_t to = w->nx[at];
                                float *d = Lb + ((long)to * NC + at % NC) * KB;
                                const float *x = w->kbefore + (long)at * KB;
                                for (int k = 0; k < KB; k++) d[k] += x[k] * wv;
                                lba[to] = 1;
                            }
                        }
                    }
                } else
                    for (int32_t s = 0; s < S; s++) {
                        if (!ba[s]) continue;
                        for (int l = 0; l < NC; l++) {
                            int32_t at = s * NC + l, v = w->vw[at];
                            if (v < 0) continue;
                            float wv = c->W[c->view_w_off[v] + (long)row * c->view_ncols[v] + w->col[at]];
                            int32_t to = w->nx[at];
                            float *d = Lb + ((long)to * NC + l) * KB;
                            const float *x = w->kbefore + (long)at * KB;
                            for (int k = 0; k < KB; k++) d[k] += x[k] * wv;
                            lba[to] = 1;
                        }
                    }
            }
        }
        /* the slip: k unseen letters, each moving the state as LETTER does */
        kclear(w->kslip, sa, S);
        kcopy(w->kx2, a2, alpha, aa, S);
        int32_t done = 0;
        for (int32_t i = 0; i < c->n_slip; i++) {
            while (done < c->slip_k[i]) {
                ktimes(w->kx2, a2, c->bigram, w->kx1, a1, S);
                kmove(w->kx1, a1, w->nx, w->kx2, a2, S);
                done++;
            }
            kadd(w->kslip, sa, w->kx2, a2, c->slip_share[i], S);
        }
        for (int32_t s = 0; s < S; s++)
            if (sa[s])
                for (int q = 0; q < KROW; q++) w->kslip[(long)s * KROW + q] *= c->err;
        if (ft[15]) kclear(w->kslip, sa, S);
        float *found = L + n * SZK;
        uint8_t *fa = KACT_LAYER(w, S, n);
        if (!exists[n]) kclear(found, fa, S);
        kclear(w->kmass, ma, S);
        if (!hasmark) {
            kadd(w->kmass, ma, found, fa, 1.0f, S);
        } else {
            const int32_t *plain = word_map(u, w, B_WORD, t, ft[0], ft[1], ft[2], 0);
            kmove(found, fa, plain, w->kmass, ma, S);
            int32_t way[3][5], nw = marker_ways(u->prog, ft, n, way);
            for (int32_t h = 0; h < nw; h++) {
                if (!exists[way[h][1]]) continue;
                const int32_t *mk = word_map(u, w, B_WORD, t, way[h][2], way[h][3], way[h][4], way[h][0]);
                kmove(L + way[h][1] * SZK, KACT_LAYER(w, S, way[h][1]), mk, w->ktmp, ta, S);
                kadd(w->kmass, ma, w->ktmp, ta, 1.0f, S);
            }
        }
        kadd(w->kmass, ma, w->kslip, sa, 1.0f, S);
        double scale[KB];
        for (int k = 0; k < KB; k++) scale[k] = 0.0;
        for (int32_t s = 0; s < S; s++)
            if (ma[s])
                for (int l = 0; l < NC; l++)
                    for (int k = 0; k < KB; k++) scale[k] += (double)w->kmass[((long)s * NC + l) * KB + k];
        kclear(alpha, aa, S);
        for (int32_t s = 0; s < S; s++)
            if (ma[s]) {
                for (int l = 0; l < NC; l++)
                    for (int k = 0; k < KB; k++) {
                        long q = ((long)s * NC + l) * KB + k;
                        alpha[q] = scale[k] > 0 ? (float)((double)w->kmass[q] / scale[k]) : 0.0f;
                    }
                aa[s] = 1;
            }
        if (!hasmark) {
            const int32_t *wm = word_map(u, w, B_WORD, t, ft[0], ft[1], ft[2], 0);
            if (wm) {
                kmove(alpha, aa, wm, w->ktmp, ta, S);
                kcopy(alpha, aa, w->ktmp, ta, S);
            }
        }
        for (int32_t k = 0; k < nk; k++) tot[k] += scale[k] > 0 ? log2d(scale[k]) : -__builtin_inf();
        if (u->err) return;
    }
}

/* can the settings of mode 2 run KB at a time: the exact slip, no per-word column events, no reset inside the line */
static int batchable(const int32_t *prog) {
    if (prog[H_SLIP] != SLIP_EXACT) return 0;
    if (prog[HDR + B_WORD0 * BLOCKLEN * 4] != OP_END) return 0;
    for (int b = B_WORD0; b <= B_WORD; b++)
        for (int i = 0; i < BLOCKLEN; i++)
            if (prog[HDR + (b * BLOCKLEN + i) * 4] == OP_RESET) return 0;
    return 1;
}

/* the batch pays only where the mass spreads over the rows: a step or an alignment per letter, any alignment, more states */
static int spreads(const int32_t *prog, int32_t S) {
    if (S > NPOS) return 1;
    for (int b = B_LETTER; b <= B_WORD; b++)
        for (int i = 0; i < BLOCKLEN; i++) {
            int32_t op = prog[HDR + (b * BLOCKLEN + i) * 4];
            if (op == OP_ALIGN || (b == B_LETTER && op == OP_STEP)) return 1;
        }
    return 0;
}

static void kwipe(Work *w, int32_t S) {
    if (w->kS == S) return;
    long rows = w->kS > 0 ? (long)w->kS : MAXS;
    long sz = rows * KROW;
    for (long q = 0; q < sz; q++) w->kalpha[q] = w->kbefore[q] = w->ktmp[q] = w->kslip[q] = w->kx1[q] = w->kx2[q] = w->kmass[q] = 0.0f;
    for (long q = 0; q < (MAXLEN + 1) * sz; q++) w->klayers[q] = 0.0f;
    for (long q = 0; q < (long)(MAXLEN + 8) * MAXS; q++) w->kact[q] = 0;
    w->kS = S;
}

/* every scratch buffer zero and every mask empty over what the last call may have touched */
static void wipe(Work *w) {
    long sz = w->dirty;
    if (sz <= 0) return;
    long rows = sz / NC;
    for (long q = 0; q < sz; q++) w->alpha[q] = w->before[q] = w->tmp[q] = w->slip[q] = w->x1[q] = w->x2[q] = w->mass[q] = 0.0f;
    for (long q = 0; q < (MAXLEN + 1) * sz; q++) w->layers[q] = 0.0f;
    for (long q = 0; q < (long)(MAXLEN + 8) * MAXS; q++) w->act[q] = 0;
    (void)rows;
    w->dirty = 0;
}

static void page_start(Run *u, int32_t level, const int32_t *search) {
    u->search = level == 0 ? search : NULL;
    for (int i = 0; i < NREG; i++) u->r[i] = 0;
    reset(u, u->r, RS_ALL);
    run_block(u, u->r, B_PAGE, NULL, NULL, 0, 0);
    u->compiled = 0;
    u->n_wcache = 0;
}

/*
 * mode 0: one run of the page (search[0..NSLOT) as the page's search registers), scale and explained per word,
 *         every sum as numpy makes it (geo_readback bit for bit).
 * mode 1: the page under every setting (out[k]).
 * mode 2: every line alone under every setting (out[line * n_set + k]); the line starts from the page's registers,
 *         LINE with the setting, the classes from the unigram; KB settings at a time where the program allows it.
 * mode 3: mode 2 one setting at a time (the check of the batched pass).
 * Returns 0, or a negative code (bad program -1, too many states -2, LETTER without exactly one EMIT -12,
 * LETTER or WORD changing a static register -13, a word too long -14).
 */
EXPORT int32_t vm_score(const Ctx *c, const int32_t *prog, const Keys *k, const int32_t *search, int32_t n_set, int32_t mode,
                        double *out, double *scale_out, uint8_t *expl_out, Work *w) {
    Run u;
    int32_t e = setup(&u, c, prog, k);
    if (e) return e;
    wipe(w);
    w->dirty = (long)u.S * NC;
    if (mode == 0 || mode == 1) {
        int32_t runs = mode == 0 ? 1 : n_set;
        for (int32_t q = 0; q < runs; q++) {
            page_start(&u, 0, search + q * NSLOT);
            u.line = 0;
            run_block(&u, u.r, B_LINE, NULL, NULL, 0, 0);
            start_alpha(&u, w);
            double total = forward_words(&u, w, w->alpha, ACT_ALPHA(w), 0, c->n_words, mode == 0, mode == 0 ? scale_out : NULL, mode == 0 ? expl_out : NULL);
            if (u.err) return -10 - u.err;
            out[q] = total;
        }
        return 0;
    }
    page_start(&u, 1, NULL);
    int32_t page_r[NREG];
    for (int i = 0; i < NREG; i++) page_r[i] = u.r[i];
    if (mode == 2 && batchable(prog) && spreads(prog, u.S)) {
        kwipe(w, u.S);
        int32_t init[KB], key[N_STATIC], ok = 1;
        double tot[KB];
        for (int32_t ln = 0; ln < c->n_lines && ok; ln++)
            for (int32_t q0 = 0; q0 < n_set && ok; q0 += KB) {
                int32_t nk = n_set - q0 < KB ? n_set - q0 : KB;
                for (int32_t q = 0; q < nk; q++) {
                    for (int i = 0; i < NREG; i++) u.r[i] = page_r[i];
                    u.search = search + (q0 + q) * NSLOT;
                    u.line = ln;
                    run_block(&u, u.r, B_LINE, NULL, NULL, 0, 0);
                    init[q] = pack(&u, u.r);
                    u.r[R_B] = 0;
                    if (q == 0) for (int i = 0; i < N_STATIC; i++) key[i] = u.r[i];
                    else if (!same_static(key, u.r)) ok = 0;
                }
                if (!ok) break;
                forward_batched(&u, w, c->line_start[ln], c->line_start[ln + 1], nk, init, tot);
                if (u.err) return -10 - u.err;
                for (int32_t q = 0; q < nk; q++) out[ln * n_set + q0 + q] = tot[q];
            }
        if (ok) return 0;
    }
    for (int32_t q = 0; q < n_set; q++)
        for (int32_t ln = 0; ln < c->n_lines; ln++) {
            for (int i = 0; i < NREG; i++) u.r[i] = page_r[i];
            u.search = search + q * NSLOT;
            u.line = ln;
            run_block(&u, u.r, B_LINE, NULL, NULL, 0, 0);
            start_alpha(&u, w);
            double total = forward_words(&u, w, w->alpha, ACT_ALPHA(w), c->line_start[ln], c->line_start[ln + 1], 0, NULL, NULL);
            if (u.err) return -10 - u.err;
            out[ln * n_set + q] = total;
        }
    return 0;
}

/* ---- the best path ---- */

static void dmove(const double *src, const int32_t *map, double *dst, int32_t *from, int32_t S) {
    for (long q = 0; q < (long)S * NC; q++) { dst[q] = -__builtin_inf(); if (from) from[q] = 0; }
    for (int32_t s = 0; s < S; s++)
        for (int l = 0; l < NC; l++) {
            int32_t to = map[s * NC + l];
            if (to < 0) continue;
            if (src[s * NC + l] > dst[to * NC + l]) {
                dst[to * NC + l] = src[s * NC + l];
                if (from) from[to * NC + l] = s;
            }
        }
}

/* gain[s, l] = max over the class before of score[s, c] + log2 P(l | c), came = the first best c */
static void dgain(const Ctx *c, const double *score, double *gain, int32_t *came, int32_t S) {
    for (int32_t s = 0; s < S; s++)
        for (int l = 0; l < NC; l++) {
            double best = score[s * NC] + c->log_bigram[l];
            int32_t arg = 0;
            for (int k = 1; k < NC; k++) {
                double v = score[s * NC + k] + c->log_bigram[k * NC + l];
                if (v > best) { best = v; arg = k; }
            }
            gain[s * NC + l] = best;
            if (came) came[s * NC + l] = arg;
        }
}

/*
 * The best path under one setting (search[0..NSLOT) in the page's search registers; per_line: one setting per line
 * for LINE's search registers, n_lines x NSLOT). letters[t * MAXLEN ..] the
 * letters of word t, count[t] their number (-1: read as a slip), state[2t] the state at the word's start, state[2t+1]
 * after its letters and the WORD block. Every word is read on its own best end (geo_readback.decode), so the start of
 * word t + 1 need not be the end of word t.
 */
EXPORT int32_t vm_decode(const Ctx *c, const int32_t *prog, const Keys *k, const int32_t *search, int32_t per_line,
                         int32_t *letters, int32_t *count, int32_t *state, Work *w) {
    Run u;
    int32_t e = setup(&u, c, prog, k);
    if (e) return e;
    if ((long)u.S * NC > w->dirty) w->dirty = (long)u.S * NC;
    page_start(&u, per_line ? 1 : 0, per_line ? NULL : search);
    u.line = 0;
    if (per_line) u.search = search;
    run_block(&u, u.r, B_LINE, NULL, NULL, 0, 0);
    int32_t S = u.S;
    long SZ = (long)S * NC;
    double *score = w->dl, *best = w->dbest, *tmpd = w->dtmp, *gain = w->dgain;
    int32_t *trail = w->dtrail, *came = w->dcame;
    for (long q = 0; q < SZ; q++) score[q] = -__builtin_inf();
    int32_t s0 = pack(&u, u.r);
    for (int l = 0; l < NC; l++) score[s0 * NC + l] = c->log_unigram[l];
    int32_t sense = prog[H_SENSE], step = prog[H_W1STEP];
    for (int32_t t = 0; t < c->n_words; t++) {
        for (int32_t ln = 1; ln < c->n_lines; ln++)
            if (c->line_start[ln] == t) {
                if (per_line) u.search = search + ln * NSLOT;
                line_start(&u, w, NULL, NULL, ln);
                if (prog[HDR + B_LINE * BLOCKLEN * 4] != OP_END) {
                    dmove(score, w->wmap0, tmpd, NULL, S);
                    for (long q = 0; q < SZ; q++) score[q] = tmpd[q];
                }
            }
        const int32_t *m0 = word_map(&u, w, B_WORD0, t, 0, 0, 0, 0);
        if (m0) {
            dmove(score, m0, tmpd, NULL, S);
            for (long q = 0; q < SZ; q++) score[q] = tmpd[q];
        }
        compile_letter(&u, w);
        if (u.err) return -10 - u.err;
        int32_t ty = c->word_type[t], n = c->type_len[ty];
        const int32_t *ft = c->type_feat + FEAT * ty;
        if (n > MAXLEN) return -14;
        double *B = best;
        for (long q = 0; q < (long)(n + 1) * SZ; q++) B[q] = -__builtin_inf();
        for (long q = 0; q < (long)(n + 1) * SZ * 3; q++) trail[q] = 0;
        for (long q = 0; q < SZ; q++) B[q] = score[q];
        for (int32_t sp = c->span_off[ty]; sp < c->span_off[ty + 1];) {
            int32_t a = c->span_a[sp], end = sp, any = 0;
            while (end < c->span_off[ty + 1] && c->span_a[end] == a) {
                if (c->row_views[c->span_row[end]] & u.views) any = 1;
                end++;
            }
            int finite = 0;
            for (long q = 0; q < SZ; q++) if (B[a * SZ + q] > -__builtin_inf()) { finite = 1; break; }
            if (!any || !finite) { sp = end; continue; }
            dgain(c, B + a * SZ, gain, came, S);
            for (; sp < end; sp++) {
                int32_t row = c->span_row[sp], b = c->span_b[sp];
                if (!(c->row_views[row] & u.views)) continue;
                double *Bb = B + b * SZ;
                int32_t *tb = trail + (long)b * SZ * 3;
                /* moved[to] = the best value[s] over the states s that move to `to`, the first s on a tie */
                for (long q = 0; q < SZ; q++) { tmpd[q] = -__builtin_inf(); w->x1[q] = 0; }
                int32_t *src = (int32_t *)w->x1;
                for (int32_t s = 0; s < S; s++)
                    for (int l = 0; l < NC; l++) {
                        int32_t at = s * NC + l, v = w->vw[at];
                        if (v < 0) continue;
                        double val = gain[at] + (double)c->logW[c->view_w_off[v] + (long)row * c->view_ncols[v] + w->col[at]];
                        int32_t to = w->nx[at] * NC + l;
                        if (val > tmpd[to]) { tmpd[to] = val; src[to] = s; }
                    }
                for (long q = 0; q < SZ; q++)
                    if (tmpd[q] > Bb[q]) {
                        Bb[q] = tmpd[q];
                        tb[q] = a;
                        tb[SZ + q] = src[q];
                        tb[2 * SZ + q] = came[src[q] * NC + (q % NC)];
                    }
            }
        }
        /* the slip */
        dgain(c, score, gain, NULL, S);
        if (prog[H_SLIP] == SLIP_WAVE1) {
            int32_t lost = prog[H_UNIT] == 1 ? 1 : ft[7];
            for (int32_t s = 0; s < NPOS; s++)
                for (int l = 0; l < NC; l++) {
                    int32_t move = 0;
                    if (step == W1_LETTER && prog[H_UNIT] == 1) move = l + 1;
                    else if (step == W1_ONE) move = lost;
                    else if (step == W1_QUARTER) move = NPLACE * lost;
                    tmpd[mod(s + sense * move, NPOS) * NC + l] = gain[s * NC + l] + c->log2_err;
                }
        } else {
            for (long q = 0; q < SZ; q++) tmpd[q] = gain[q];
            for (int32_t j = 1; j < ft[7]; j++) {
                dmove(tmpd, w->nx, score, NULL, S);
                dgain(c, score, tmpd, NULL, S);
            }
            dmove(tmpd, w->nx, score, NULL, S);
            for (long q = 0; q < SZ; q++) tmpd[q] = score[q] + c->log2_err;
        }
        if (ft[15])
            for (long q = 0; q < SZ; q++) tmpd[q] = -__builtin_inf();
        double *Bn = B + (long)n * SZ, top = -__builtin_inf(), stop = -__builtin_inf();
        long arg = 0;
        for (long q = 0; q < SZ; q++) {
            if (Bn[q] > top) { top = Bn[q]; arg = q; }
            if (tmpd[q] > stop) stop = tmpd[q];
        }
        const int32_t *wm = word_map(&u, w, B_WORD, t, ft[0], ft[1], ft[2], 0);
        if (prog[H_HASMARK]) {
            /* the plain hypothesis (no marker: impossible when MARK always writes) against the word ending in its marker */
            double *A1 = w->dgain, *A2 = w->dalt;
            int32_t *f1 = w->dfrom1, *f2 = w->dfrom2;
            dmove(Bn, wm, A1, f1, S);
            double t1 = -__builtin_inf(), t2 = -__builtin_inf();
            long a1 = 0, a2 = 0;
            int32_t from2 = 0, pos2 = n;
            for (long q = 0; q < SZ; q++)
                if (A1[q] > t1) { t1 = A1[q]; a1 = q; }
            int32_t way[3][5], nw = marker_ways(prog, ft, n, way);
            for (int32_t h = 0; h < nw; h++) {
                const int32_t *wk = word_map(&u, w, B_WORD, t, way[h][2], way[h][3], way[h][4], way[h][0]);
                dmove(B + (long)way[h][1] * SZ, wk, A2, f2, S);
                for (long q = 0; q < SZ; q++) {
                    if (A2[q] > t2) { t2 = A2[q]; a2 = q; from2 = f2[q]; pos2 = way[h][1]; }
                    if (A2[q] > A1[q]) A1[q] = A2[q];
                }
            }
            double tops = t1 > t2 ? t1 : t2;
            if (tops < stop) {
                count[t] = -1;
                state[2 * t] = state[2 * t + 1] = -1;
                for (long q = 0; q < SZ; q++) score[q] = tmpd[q];
                continue;
            }
            int use_mark = t2 > t1;
            long q0 = use_mark ? a2 : a1;
            int32_t from = use_mark ? from2 : f1[q0];
            int32_t letter = (int32_t)(q0 % NC), pos = use_mark ? pos2 : n, got = 0, sigma = from;
            state[2 * t + 1] = (int32_t)(q0 / NC);
            for (long q = 0; q < SZ; q++) score[q] = A1[q];
            int32_t buf[MAXLEN];
            while (pos > 0 && got < MAXLEN) {
                buf[got++] = letter;
                const int32_t *tp = trail + (long)pos * SZ * 3;
                long q = (long)sigma * NC + letter;
                int32_t a = tp[q], fr = tp[SZ + q], prev = tp[2 * SZ + q];
                sigma = fr;
                letter = prev;
                pos = a;
            }
            state[2 * t] = sigma;
            count[t] = got;
            for (int32_t i = 0; i < got; i++) letters[t * MAXLEN + i] = buf[got - 1 - i];
            continue;
        }
        if (top < stop) {
            count[t] = -1;
            state[2 * t] = state[2 * t + 1] = -1;
            if (wm) dmove(tmpd, wm, score, NULL, S);
            else for (long q = 0; q < SZ; q++) score[q] = tmpd[q];
            continue;
        }
        if (wm) dmove(Bn, wm, score, NULL, S);
        else for (long q = 0; q < SZ; q++) score[q] = Bn[q];
        int32_t sigma = (int32_t)(arg / NC), letter = (int32_t)(arg % NC), pos = n, got = 0;
        state[2 * t + 1] = wm && wm[arg] >= 0 ? wm[arg] : sigma;
        int32_t buf[MAXLEN];
        while (pos > 0 && got < MAXLEN) {
            buf[got++] = letter;
            const int32_t *tp = trail + (long)pos * SZ * 3;
            long q = (long)sigma * NC + letter;
            int32_t a = tp[q], from = tp[SZ + q], prev = tp[2 * SZ + q];
            sigma = from;
            letter = prev;
            pos = a;
        }
        state[2 * t] = sigma;
        count[t] = got;
        for (int32_t i = 0; i < got; i++) letters[t * MAXLEN + i] = buf[got - 1 - i];
    }
    return u.err ? -10 - u.err : 0;
}

/* ---- Latin -> cipher ---- */

/*
 * The program writing plain letters. word_end (plain word boundaries) or lengths (the manuscript's shape: a cipher
 * word takes letters while the next piece brings it nearer to lengths[t] units, geo_readback.forward) say where a
 * cipher word ends. marks[t]: the marker the scribe chooses for word t under the free driver. per_line: search
 * holds one setting per line (n_lines x NSLOT) for the search registers of LINE. Out: the units,
 * out_end[t] the end of word t in them, taken[t] the letters it took. Returns the number of units or < 0.
 * Whatever the reading back holds impossible is refused, never written: a letter whose LETTER block goes bad
 * (`find ring4` on a place ring 4 has no glyph for, EMIT outside its view, MARK without a count) returns -6, a
 * WORD block gone bad (MARK) -7, a LETTER block without exactly one EMIT -12 (as vm_score); taken[t] = -1 and out_end[t] = the plain letter's index (-6) or -1 (-7) mark
 * where.
 */
EXPORT int32_t vm_forward(const Ctx *c, const int32_t *prog, const Keys *k, const int32_t *search,
                          const int32_t *plain, int32_t n_plain, const int32_t *word_end, const int32_t *lengths,
                          int32_t n_words, const int32_t *line_start_w, int32_t n_lines, const int32_t *marks,
                          int32_t per_line, int32_t *out, int32_t cap, int32_t *out_end, int32_t *taken) {
    Run u;
    int32_t e = setup(&u, c, prog, k);
    if (e) return e;
    page_start(&u, per_line ? 1 : 0, per_line ? NULL : search);
    int32_t r[NREG], tr[NREG];
    for (int i = 0; i < NREG; i++) r[i] = u.r[i];
    int32_t n = 0, at = 0, line = 0;
    for (int32_t t = 0; t < n_words; t++) {
        if (line < n_lines && line_start_w[line] == t) {
            u.line = line++;
            if (per_line) u.search = search + u.line * NSLOT;
            run_block(&u, r, B_LINE, NULL, NULL, 0, t);
        }
        run_block(&u, r, B_WORD0, NULL, NULL, 0, t);
        int32_t start = n, got = 0, last = 0;
        int32_t stop = word_end ? word_end[t] : n_plain;
        while (at < stop) {
            for (int i = 0; i < NREG; i++) tr[i] = r[i];
            tr[R_L] = plain[at];
            tr[R_LAST] = plain[at];
            tr[R_EMITS] = 0;
            tr[R_OVR] = -1;
            int32_t piece[64], np = 0;
            run_block(&u, tr, B_LETTER, piece, &np, 64, t);
            if (lengths && n > start && (n - start) + np - lengths[t] > lengths[t] - (n - start)) break;
            if (tr[R_EMITS] != 1) return -12;
            if (tr[R_BAD]) { taken[t] = -1; out_end[t] = at; return -6; }
            for (int32_t q = 0; q < np && n < cap; q++) out[n++] = piece[q];
            for (int i = 0; i < NREG; i++) r[i] = tr[i];
            last = plain[at];
            at++;
            got++;
            if (lengths && n - start >= lengths[t]) break;
        }
        r[R_LAST] = last;
        r[R_NW] = n - start;
        r[R_CL] = n > start && c->unit_place[out[n - 1]] >= 0 ? c->unit_place[out[n - 1]] : 0;
        r[R_CC] = n > start ? c->unit_class[out[n - 1]] : 0;
        r[R_MK] = marks ? marks[t] : 0;
        r[R_BAD] = 0;
        run_block(&u, r, B_WORD, out, &n, cap, t);
        if (r[R_BAD]) { taken[t] = -1; out_end[t] = -1; return -7; }
        out_end[t] = n;
        taken[t] = got;
        if (n >= cap) return -5;
    }
    return n;
}

EXPORT int32_t vm_abi(void) { return VM_ABI; }
EXPORT int32_t vm_sizes(int32_t which) {
    if (which == 0) return (int32_t)sizeof(Ctx);
    if (which == 1) return (int32_t)sizeof(Keys);
    if (which == 2) return (int32_t)sizeof(Work);
    if (which == 3) return MAXLEN;
    if (which == 4) return MAXS;
    return WCACHE;
}
