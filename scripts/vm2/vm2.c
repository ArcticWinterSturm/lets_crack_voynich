/*
 * VM2, layer 2: the core of the wheel machine (docs/distributed/vm/wheel_vm2_zadani_2026-10-29.md, vm1_rozbor.md).
 *
 * A program is bytecode over a register file whose registers have a declared kind: hole (fixed for a run, given by
 * the setting), state (what the reading back carries from step to step; their ranges multiply into S states) and
 * auxiliary (lives inside one run of a block). Eight instructions:
 *
 *   MOV d, s            d = register | #imm
 *   ADD d, a, b, k, m   d = (a + k * b) mod m (m = 0: no mod); k = #imm or a register
 *   TAB d, T, a         d = table T [a]
 *   BR a op b, label    forward jump only (== != < >=, b = register | #imm)
 *   CHOOSE d, n         the scribe's choice 0 .. n-1: a dimension of the table (backward: every one, forward: given)
 *   FAIL                this path does not exist
 *   READ v, rho, q      the wheel: view v, the line at (rho, q) -> a cell (its piece forward, its column backward)
 *   PUT s               a symbol that is not from the wheel (the unit of a marker)
 *
 * Blocks are events: PAGE, SEGMENT (start of a section: page, paragraph, line, list), LINE, WORD0 (before a word),
 * LETTER (every plain letter, exactly one READ), WORD (after a word, PUT allowed), SLIP (a word the scribe slipped
 * on). vm2_table runs a block for every (state, letter, choice) and fills the transducer: LETTER -> Step (cell, next
 * state), the others -> Move (next state, symbols put). vm2_decode (Viterbi, backward) and vm2_forward (writing) run
 * on those tables only; the weights (the columns W of every span, the bigram of the letters) come from the caller:
 * the core knows neither Latin nor the alphabet.
 *
 * The interpreter exists twice from one source (DEFINE_EXEC): exec_fast and exec_trace (one record per instruction);
 * no `if (trace)` in the fast loop. Freestanding: no libc, nothing allocated, every buffer is the caller's.
 */
#include <stdint.h>
#include <stddef.h>

#define VM2_ABI 2
#define NREG 64
#define NIN 8
#define MAXPUT 3
#define MAXLEN 40
#define DEAD 0xffff
#define EXPORT __attribute__((visibility("default")))
#define NEG_INF (-__builtin_inf())

enum { B_PAGE, B_SEGMENT, B_LINE, B_WORD0, B_LETTER, B_WORD, B_SLIP, NBLOCK };
enum { OP_END, OP_MOV, OP_ADD, OP_TAB, OP_BR, OP_CHOOSE, OP_FAIL, OP_READ, OP_PUT };
enum { CMP_EQ, CMP_NE, CMP_LT, CMP_GE };
enum { R_ZERO, R_ONE, R_IN };
enum { E_PROGRAM = -1, E_TAB = -2, E_STATE = -3, E_READS = -4, E_PUTS = -5, E_LETTER = -6, E_WORD = -7, E_EVENT = -8,
       E_LONG = -9, E_CAP = -10, E_RHO = -11, E_CHOICE = -12, E_WIDE = -13 };
#define F_IMM 0x10
#define F_KREG 0x20
#define OPMASK 0x0f

typedef struct { uint8_t op, d, a, b; int16_t k, m; } Ins;

typedef struct {
    int32_t S, n_state;
    const int32_t *state_reg;    /* packing order: the first register varies fastest */
    const int32_t *state_size;
    int32_t n_holes;
    const int32_t *hole_reg;
    const Ins *code;
    const int32_t *block_off;    /* NBLOCK + 1 into code; every block ends in OP_END */
    const int32_t *block_nch;    /* NBLOCK: choices (product of the CHOOSE counts) */
    int32_t n_tabs;
    const int32_t *tab_off;      /* n_tabs + 1 into tab_data */
    const int32_t *tab_data;
} Prog;

typedef struct {
    int32_t n_views;
    const int32_t *view_kind;    /* 0: around the row (cell = rho x a + (q - rho mod b), FAIL past a); 1: a grid a x b */
    const int32_t *view_a;
    const int32_t *view_b;
    const int32_t *view_cell_off;
    const int32_t *cell_col;     /* column of W of a cell; -1 = the line meets nothing (grid views: FAIL) */
    const int32_t *pick_core;    /* the piece written from a cell (forward) */
    const int32_t *pick_glyph;   /* the glyph of ring 4 written in front when READ asks for it, -1 */
    const int32_t *core_off;     /* units of piece k: core_units[core_off[k] .. core_off[k + 1]) */
    const int32_t *core_units;
    int32_t n_units, n_ufeat;
    const int32_t *unit_feat;    /* n_ufeat x n_units: the WORD inputs 2.. from the last unit written (forward) */
} World;

typedef struct { uint32_t cell; uint16_t next, col; uint8_t view, flags; uint16_t pad; } Step;
typedef struct { int32_t next; int16_t put[MAXPUT]; uint8_t nput, pad; } Move;
typedef struct { int32_t pc, op, reg, value, view, cell; } TraceRec;

typedef struct {
    int32_t r[NREG];
    int32_t choice, fail, err;
    int32_t nread, view, cell, rflags;
    int32_t nput;
    int16_t put[MAXPUT];
    TraceRec *tr;
    int32_t ntr, captr;
} Exec;

static inline int32_t mod(int32_t x, int32_t m) { x %= m; return x < 0 ? x + m : x; }

static void trace_ins(Exec *x, const Ins *base, const Ins *i, int32_t reg, int32_t value) {
    if (x->ntr >= x->captr) { x->ntr++; return; }
    TraceRec *t = x->tr + x->ntr++;
    t->pc = (int32_t)(i - base);
    t->op = i->op;
    t->reg = reg;
    t->value = value;
    t->view = x->view;
    t->cell = x->cell;
}

#define NO_TRACE(reg, value) ((void)0)
#define DO_TRACE(reg, value) trace_ins(x, base, i, (reg), (value))
#define NEXT() goto *go[i->op & OPMASK]

/* one block on the registers in x (load() filled them); the result is x->fail, x->err, the reads and the puts */
#define DEFINE_EXEC(NAME, TRACE)                                                                                      \
    static void NAME(const Prog *p, const World *w, int32_t block, Exec *x) {                                         \
        static const void *const go[16] = {&&l_end, &&l_mov, &&l_add, &&l_tab, &&l_br, &&l_choose, &&l_fail,          \
                                           &&l_read, &&l_put, &&l_bad, &&l_bad, &&l_bad, &&l_bad, &&l_bad, &&l_bad,   \
                                           &&l_bad};                                                                  \
        const Ins *base = p->code + p->block_off[block], *i = base;                                                   \
        int32_t *r = x->r;                                                                                            \
        NEXT();                                                                                                       \
    l_mov:                                                                                                            \
        r[i->d] = (i->op & F_IMM) ? i->k : r[i->a];                                                                   \
        TRACE(i->d, r[i->d]);                                                                                         \
        i++;                                                                                                          \
        NEXT();                                                                                                       \
    l_add: {                                                                                                          \
        int32_t k = (i->op & F_KREG) ? r[i->k] : i->k;                                                                \
        int32_t v = r[i->a] + k * r[i->b];                                                                            \
        r[i->d] = i->m ? mod(v, i->m) : v;                                                                            \
        TRACE(i->d, r[i->d]);                                                                                         \
        i++;                                                                                                          \
        NEXT();                                                                                                       \
    }                                                                                                                 \
    l_tab: {                                                                                                          \
        int32_t t = i->k, a = r[i->a];                                                                                \
        if (t < 0 || t >= p->n_tabs || a < 0 || a >= p->tab_off[t + 1] - p->tab_off[t]) {                             \
            x->err = E_TAB;                                                                                           \
            TRACE(i->d, a);                                                                                           \
            return;                                                                                                   \
        }                                                                                                             \
        r[i->d] = p->tab_data[p->tab_off[t] + a];                                                                     \
        TRACE(i->d, r[i->d]);                                                                                         \
        i++;                                                                                                          \
        NEXT();                                                                                                       \
    }                                                                                                                 \
    l_br: {                                                                                                           \
        int32_t a = r[i->a], b = (i->op & F_IMM) ? i->k : r[i->b];                                                    \
        int c = i->d == CMP_EQ ? a == b : i->d == CMP_NE ? a != b : i->d == CMP_LT ? a < b : a >= b;                  \
        TRACE(-1, c);                                                                                                 \
        i = c ? base + i->m : i + 1;                                                                                  \
        NEXT();                                                                                                       \
    }                                                                                                                 \
    l_choose:                                                                                                         \
        r[i->d] = x->choice % i->k;                                                                                   \
        x->choice /= i->k;                                                                                            \
        TRACE(i->d, r[i->d]);                                                                                         \
        i++;                                                                                                          \
        NEXT();                                                                                                       \
    l_fail:                                                                                                           \
        x->fail = 1;                                                                                                  \
        TRACE(-1, 0);                                                                                                 \
        return;                                                                                                       \
    l_read: {                                                                                                         \
        int32_t v = r[i->a], rho = r[i->b], q = r[i->d], cell;                                                        \
        if (v < 0 || v >= w->n_views) { x->fail = 1; TRACE(-1, v); return; }                                          \
        if (w->view_kind[v] == 0) {                                                                                   \
            if (rho < 0 || rho >= w->view_b[v]) { x->err = E_RHO; TRACE(-1, rho); return; }                           \
            int32_t d = mod(q - rho, w->view_b[v]);                                                                   \
            if (d >= w->view_a[v]) { x->fail = 1; TRACE(-1, d); return; }                                             \
            cell = rho * w->view_a[v] + d;                                                                            \
        } else {                                                                                                      \
            if (rho < 0 || rho >= w->view_a[v] || q < 0 || q >= w->view_b[v]) { x->fail = 1; TRACE(-1, q); return; } \
            cell = rho * w->view_b[v] + q;                                                                            \
            if (w->cell_col[w->view_cell_off[v] + cell] < 0) { x->fail = 1; TRACE(-1, cell); return; }               \
        }                                                                                                             \
        x->nread++;                                                                                                   \
        x->view = v;                                                                                                  \
        x->cell = cell;                                                                                               \
        x->rflags = i->k;                                                                                             \
        TRACE(-1, cell);                                                                                              \
        i++;                                                                                                          \
        NEXT();                                                                                                       \
    }                                                                                                                 \
    l_put:                                                                                                            \
        if (x->nput >= MAXPUT) { x->err = E_PUTS; return; }                                                           \
        x->put[x->nput++] = (int16_t)((i->op & F_IMM) ? i->k : r[i->a]);                                              \
        TRACE(-1, x->put[x->nput - 1]);                                                                               \
        i++;                                                                                                          \
        NEXT();                                                                                                       \
    l_bad:                                                                                                            \
        x->err = E_PROGRAM;                                                                                           \
        return;                                                                                                       \
    l_end:                                                                                                            \
        return;                                                                                                       \
    }

DEFINE_EXEC(exec_fast, NO_TRACE)
DEFINE_EXEC(exec_trace, DO_TRACE)

/* the registers for one run of a block: constants, inputs (IN0 = the letter), holes, the state unpacked, aux = 0 */
static void load(const Prog *p, Exec *x, const int32_t *holes, const int32_t *inputs, int32_t s, int32_t l, int32_t ch) {
    for (int i = 0; i < NREG; i++) x->r[i] = 0;
    x->r[R_ONE] = 1;
    x->r[R_IN] = l;
    if (inputs)
        for (int i = 1; i < NIN; i++) x->r[R_IN + i] = inputs[i - 1];
    for (int32_t h = 0; h < p->n_holes; h++) x->r[p->hole_reg[h]] = holes[h];
    for (int32_t k = 0; k < p->n_state; k++) {
        x->r[p->state_reg[k]] = s % p->state_size[k];
        s /= p->state_size[k];
    }
    x->choice = ch;
    x->fail = x->err = 0;
    x->nread = x->nput = 0;
    x->view = x->cell = -1;
    x->rflags = 0;
}

static int32_t pack(const Prog *p, const Exec *x) {
    int32_t s = 0;
    for (int32_t k = p->n_state - 1; k >= 0; k--) {
        int32_t v = x->r[p->state_reg[k]];
        if (v < 0 || v >= p->state_size[k]) return E_STATE;
        s = s * p->state_size[k] + v;
    }
    return s;
}

static int empty(const Prog *p, int32_t block) { return p->block_off[block + 1] - p->block_off[block] <= 1; }

/* one entry: next state (or -1 when the path fails), the read and the puts in x; < -1 an error of the program */
static int32_t entry(const Prog *p, const World *w, int32_t block, const int32_t *holes, const int32_t *inputs,
                     int32_t s, int32_t l, int32_t ch, Exec *x) {
    load(p, x, holes, inputs, s, l, ch);
    exec_fast(p, w, block, x);
    if (x->err) return x->err;
    if (x->fail) return -1;
    if (block == B_LETTER ? (x->nread != 1 || x->nput) : x->nread) return E_READS;
    if (x->nput && block != B_WORD) return E_PUTS;
    return pack(p, x);
}

/*
 * The transducer of one block under one filling of the holes and one input vector (inputs[0..6] = IN1..IN7):
 * for every (state s, letter l, choice c) at ((s x nl) + l) x nch + c a Step (LETTER) or a Move (the other blocks).
 * Returns 0 or the program's error.
 */
EXPORT int32_t vm2_table(const Prog *p, const World *w, int32_t block, const int32_t *holes, const int32_t *inputs,
                         int32_t nl, void *out) {
    if (block < 0 || block >= NBLOCK || p->S > DEAD) return E_PROGRAM;
    int32_t nch = p->block_nch[block];
    Exec x;
    for (int32_t s = 0; s < p->S; s++)
        for (int32_t l = 0; l < nl; l++)
            for (int32_t ch = 0; ch < nch; ch++) {
                long at = ((long)s * nl + l) * nch + ch;
                int32_t next = entry(p, w, block, holes, inputs, s, l, ch, &x);
                if (next < -1) return next;
                if (block == B_LETTER) {
                    Step *e = (Step *)out + at;
                    int32_t col = next < 0 ? 0 : w->cell_col[w->view_cell_off[x.view] + x.cell];
                    if (col >= DEAD || x.view > 255) return E_WIDE;
                    e->next = next < 0 ? DEAD : (uint16_t)next;
                    e->cell = next < 0 ? 0 : (uint32_t)x.cell;
                    e->view = next < 0 ? 0 : (uint8_t)x.view;
                    e->flags = next < 0 ? 0 : (uint8_t)x.rflags;
                    e->col = (uint16_t)col;
                    e->pad = 0;
                } else {
                    Move *e = (Move *)out + at;
                    e->next = next;
                    e->nput = next < 0 ? 0 : (uint8_t)x.nput;
                    for (int q = 0; q < MAXPUT; q++) e->put[q] = q < e->nput ? x.put[q] : 0;
                    e->pad = 0;
                }
            }
    return 0;
}

/* one entry with a record per instruction (the trace); returns the next state as entry() */
EXPORT int32_t vm2_exec_trace(const Prog *p, const World *w, int32_t block, const int32_t *holes, const int32_t *inputs,
                              int32_t s, int32_t l, int32_t ch, TraceRec *rec, int32_t cap, int32_t *n_rec, int32_t *got) {
    Exec x;
    load(p, &x, holes, inputs, s, l, ch);
    x.tr = rec;
    x.ntr = 0;
    x.captr = cap;
    exec_trace(p, w, block, &x);
    *n_rec = x.ntr;
    got[0] = x.view;
    got[1] = x.cell;
    got[2] = x.rflags;
    got[3] = x.nput;
    for (int q = 0; q < MAXPUT; q++) got[4 + q] = q < x.nput ? x.put[q] : 0;
    if (x.err) return x.err;
    if (x.fail) return -1;
    return pack(p, &x);
}

/* ---- backward: the best path (Viterbi) ---- */

typedef struct {
    int32_t nl;
    const double *log_start;     /* nl: the first letter of a segment */
    const double *log_bigram;    /* nl x nl */
    double slip_cost;
    int32_t n_words;
    const int32_t *word_type;
    const int32_t *type_len;     /* units of the word's reading */
    const int32_t *span_off;     /* per type: spans [a, b) of its units, each a row of W */
    const int32_t *span_a;
    const int32_t *span_b;
    const int32_t *span_row;
    const uint64_t *row_views;   /* bit v: the row weighs something in view v */
    const int32_t *view_ncols;
    const int64_t *view_w_off;
    const float *logW;           /* per view: rows x columns, log2 of the weight */
    const int32_t *slip_k;       /* per type: hidden letters of an exact slip */
    const int32_t *way_off;      /* per type: its ways of ending, way 0 = all units are letters, no put */
    const int32_t *way_end;      /* the letters end at this unit */
    const int32_t *way_ntail;    /* the units after them that WORD must put */
    const int16_t *way_tail;     /* MAXPUT per way */
} Lattice;

typedef struct {
    const void *const *table;    /* Step * (letter tables) or Move * (the rest) */
    const int32_t *table_nch;
    const uint8_t *seg_start;    /* per word: a section starts here (state 0, log_start) */
    const int32_t *ev_off;       /* per word: Move tables run before its letters, in order (PAGE, SEGMENT, LINE, WORD0) */
    const int32_t *ev_table;
    const int32_t *letter;       /* per word: its letter table */
    const int32_t *word_off;     /* per word: the WORD table of each of its type's ways, -1: no WORD block */
    const int32_t *word_table;
    const int32_t *slip;         /* per word: -2 never, -1 exact (the letter table), else a SLIP table */
    int32_t has_put;             /* WORD puts (the marker): every way is weighed, else the plain way only */
    uint64_t views;
} Plan;

typedef struct {
    double *score, *best, *tmp, *gain, *alt;
    int32_t *trail, *came, *from1, *from2, *src, *srcch;
    uint8_t *alive;
} DWork;

static void gain_of(const Lattice *L, const double *score, double *gain, int32_t *came, uint8_t *alive, int32_t S) {
    int32_t nl = L->nl;
    for (int32_t s = 0; s < S; s++) {
        const double *row = score + (long)s * nl;
        int any = 0;
        for (int32_t l = 0; l < nl; l++) if (row[l] > NEG_INF) { any = 1; break; }
        alive[s] = (uint8_t)any;
        for (int32_t l = 0; l < nl; l++) {
            double best = row[0] + L->log_bigram[l];
            int32_t arg = 0;
            if (any)
                for (int32_t k = 1; k < nl; k++) {
                    double v = row[k] + L->log_bigram[k * nl + l];
                    if (v > best) { best = v; arg = k; }
                }
            gain[(long)s * nl + l] = any ? best : NEG_INF;
            if (came) came[(long)s * nl + l] = arg;
        }
    }
}

static int same_tail(const Move *e, const int16_t *tail, int32_t ntail) {
    if (e->nput != ntail) return 0;
    for (int32_t q = 0; q < ntail; q++) if (e->put[q] != tail[q]) return 0;
    return 1;
}

/* dst[next, l] = max over (s, l, c) moving there of src[s, l], the first s on a tie; only the moves that put `tail` */
static void mmove(const double *src, const Move *T, int32_t nch, const int16_t *tail, int32_t ntail, double *dst,
                  int32_t *from, int32_t S, int32_t nl) {
    long SZ = (long)S * nl;
    for (long q = 0; q < SZ; q++) { dst[q] = NEG_INF; if (from) from[q] = 0; }
    for (int32_t s = 0; s < S; s++)
        for (int32_t l = 0; l < nl; l++) {
            double v = src[(long)s * nl + l];
            if (!(v > NEG_INF)) continue;
            for (int32_t ch = 0; ch < nch; ch++) {
                const Move *e = T + ((long)s * nl + l) * nch + ch;
                if (e->next < 0 || !same_tail(e, tail, ntail)) continue;
                long to = (long)e->next * nl + l;
                if (v > dst[to]) { dst[to] = v; if (from) from[to] = s; }
            }
        }
}

/* the same through the letter table's next states (an unseen letter) */
static void lmove(const double *src, const Step *T, int32_t nch, double *dst, int32_t S, int32_t nl) {
    long SZ = (long)S * nl;
    for (long q = 0; q < SZ; q++) dst[q] = NEG_INF;
    for (int32_t s = 0; s < S; s++)
        for (int32_t l = 0; l < nl; l++) {
            double v = src[(long)s * nl + l];
            if (!(v > NEG_INF)) continue;
            for (int32_t ch = 0; ch < nch; ch++) {
                const Step *e = T + ((long)s * nl + l) * nch + ch;
                if (e->next == DEAD) continue;
                long to = (long)e->next * nl + l;
                if (v > dst[to]) dst[to] = v;
            }
        }
}

static void copy(double *dst, const double *src, long n) { for (long q = 0; q < n; q++) dst[q] = src[q]; }

/*
 * The best path over the words: per word its letters (count -1: read as a slip), the state at its start and after
 * its WORD block, the best value at its end (log2, cumulative over the section), the way it ended (0: all units
 * letters, k: its type's way k, -1: a slip), and per letter (state before, state after, span a, span b, choice)
 * and the cumulative value after it. Every word is read on its own best end (wheel_vm's decode), so word t + 1 need
 * not start where word t ended; the value of the last word of a section is the best path's.
 */
EXPORT int32_t vm2_decode(const Prog *p, const Lattice *L, const Plan *P, DWork *wk, int32_t *letters, int32_t *count,
                          int32_t *state, double *top_out, int32_t *way_out, int32_t *path, double *path_value) {
    int32_t S = p->S, nl = L->nl;
    long SZ = (long)S * nl;
    double *score = wk->score, *tmpd = wk->tmp, *gain = wk->gain;
    int32_t *trail = wk->trail, *came = wk->came;
    for (int32_t t = 0; t < L->n_words; t++) {
        if (P->seg_start[t]) {
            for (long q = 0; q < SZ; q++) score[q] = NEG_INF;
            for (int32_t l = 0; l < nl; l++) score[l] = L->log_start[l];
        }
        for (int32_t e = P->ev_off[t]; e < P->ev_off[t + 1]; e++) {
            int32_t id = P->ev_table[e];
            mmove(score, (const Move *)P->table[id], P->table_nch[id], NULL, 0, tmpd, NULL, S, nl);
            copy(score, tmpd, SZ);
        }
        const Step *T = (const Step *)P->table[P->letter[t]];
        int32_t nch = P->table_nch[P->letter[t]];
        int32_t ty = L->word_type[t], n = L->type_len[ty];
        if (n > MAXLEN) return E_LONG;
        double *B = wk->best;
        for (long q = 0; q < (long)(n + 1) * SZ; q++) B[q] = NEG_INF;
        for (long q = 0; q < (long)(n + 1) * SZ * 4; q++) trail[q] = 0;
        copy(B, score, SZ);
        for (int32_t sp = L->span_off[ty]; sp < L->span_off[ty + 1];) {
            int32_t a = L->span_a[sp], end = sp, any = 0;
            while (end < L->span_off[ty + 1] && L->span_a[end] == a) {
                if (L->row_views[L->span_row[end]] & P->views) any = 1;
                end++;
            }
            int finite = 0;
            for (long q = 0; q < SZ; q++) if (B[a * SZ + q] > NEG_INF) { finite = 1; break; }
            if (!any || !finite) { sp = end; continue; }
            gain_of(L, B + a * SZ, gain, came, wk->alive, S);
            for (; sp < end; sp++) {
                int32_t row = L->span_row[sp], b = L->span_b[sp];
                if (!(L->row_views[row] & P->views)) continue;
                double *Bb = B + b * SZ;
                int32_t *tb = trail + (long)b * SZ * 4;
                for (long q = 0; q < SZ; q++) { tmpd[q] = NEG_INF; wk->src[q] = 0; wk->srcch[q] = 0; }
                for (int32_t s = 0; s < S; s++) {
                    if (!wk->alive[s]) continue;
                    for (int32_t l = 0; l < nl; l++)
                        for (int32_t ch = 0; ch < nch; ch++) {
                            const Step *e = T + ((long)s * nl + l) * nch + ch;
                            if (e->next == DEAD) continue;
                            double val = gain[(long)s * nl + l] + (double)L->logW[L->view_w_off[e->view] + (long)row * L->view_ncols[e->view] + e->col];
                            long to = (long)e->next * nl + l;
                            if (val > tmpd[to]) { tmpd[to] = val; wk->src[to] = s; wk->srcch[to] = ch; }
                        }
                }
                for (long q = 0; q < SZ; q++)
                    if (tmpd[q] > Bb[q]) {
                        Bb[q] = tmpd[q];
                        tb[q] = a;
                        tb[SZ + q] = wk->src[q];
                        tb[2 * SZ + q] = came[(long)wk->src[q] * nl + (q % nl)];
                        tb[3 * SZ + q] = wk->srcch[q];
                    }
            }
        }
        /* the slip */
        gain_of(L, score, gain, NULL, wk->alive, S);
        if (P->slip[t] >= 0) {
            int32_t id = P->slip[t];
            mmove(gain, (const Move *)P->table[id], P->table_nch[id], NULL, 0, tmpd, NULL, S, nl);
            for (long q = 0; q < SZ; q++) tmpd[q] += L->slip_cost;
        } else if (P->slip[t] == -1) {
            copy(tmpd, gain, SZ);
            for (int32_t j = 1; j < L->slip_k[ty]; j++) {
                lmove(tmpd, T, nch, score, S, nl);
                gain_of(L, score, tmpd, NULL, wk->alive, S);
            }
            lmove(tmpd, T, nch, score, S, nl);
            for (long q = 0; q < SZ; q++) tmpd[q] = score[q] + L->slip_cost;
        } else
            for (long q = 0; q < SZ; q++) tmpd[q] = NEG_INF;
        double *Bn = B + (long)n * SZ, top = NEG_INF, stop = NEG_INF;
        long arg = 0;
        for (long q = 0; q < SZ; q++) {
            if (Bn[q] > top) { top = Bn[q]; arg = q; }
            if (tmpd[q] > stop) stop = tmpd[q];
        }
        int32_t w0 = L->way_off[ty], nways = L->way_off[ty + 1] - w0;
        int32_t plain_id = P->word_table[P->word_off[t]];
        const Move *wm = plain_id >= 0 ? (const Move *)P->table[plain_id] : NULL;
        int32_t wnch = plain_id >= 0 ? P->table_nch[plain_id] : 1;
        int32_t sigma, letter, pos;
        if (P->has_put) {
            double *A1 = wk->gain, *A2 = wk->alt;
            int32_t *f1 = wk->from1, *f2 = wk->from2;
            mmove(Bn, wm, wnch, NULL, 0, A1, f1, S, nl);
            double t1 = NEG_INF, t2 = NEG_INF;
            long a1 = 0, a2 = 0;
            int32_t from2 = 0, pos2 = n, way2 = 0;
            for (long q = 0; q < SZ; q++) if (A1[q] > t1) { t1 = A1[q]; a1 = q; }
            for (int32_t h = 1; h < nways; h++) {
                int32_t id = P->word_table[P->word_off[t] + h];
                int32_t at = L->way_end[w0 + h];
                mmove(B + (long)at * SZ, (const Move *)P->table[id], P->table_nch[id], L->way_tail + (long)(w0 + h) * MAXPUT,
                      L->way_ntail[w0 + h], A2, f2, S, nl);
                for (long q = 0; q < SZ; q++) {
                    if (A2[q] > t2) { t2 = A2[q]; a2 = q; from2 = f2[q]; pos2 = at; way2 = h; }
                    if (A2[q] > A1[q]) A1[q] = A2[q];
                }
            }
            double tops = t1 > t2 ? t1 : t2;
            if (tops < stop) {
                count[t] = -1;
                state[2 * t] = state[2 * t + 1] = -1;
                top_out[t] = stop;
                way_out[t] = -1;
                copy(score, tmpd, SZ);
                continue;
            }
            int use_mark = t2 > t1;
            long q0 = use_mark ? a2 : a1;
            sigma = use_mark ? from2 : f1[q0];
            letter = (int32_t)(q0 % nl);
            pos = use_mark ? pos2 : n;
            state[2 * t + 1] = (int32_t)(q0 / nl);
            top_out[t] = tops;
            way_out[t] = use_mark ? way2 : 0;
            copy(score, A1, SZ);
        } else {
            top_out[t] = top > stop ? top : stop;
            if (top < stop) {
                count[t] = -1;
                state[2 * t] = state[2 * t + 1] = -1;
                way_out[t] = -1;
                if (wm) mmove(tmpd, wm, wnch, NULL, 0, score, NULL, S, nl);
                else copy(score, tmpd, SZ);
                continue;
            }
            if (wm) mmove(Bn, wm, wnch, NULL, 0, score, NULL, S, nl);
            else copy(score, Bn, SZ);
            sigma = (int32_t)(arg / nl);
            letter = (int32_t)(arg % nl);
            pos = n;
            int32_t after = sigma;
            if (wm)
                for (int32_t ch = 0; ch < wnch; ch++) {
                    const Move *e = wm + arg * wnch + ch;
                    if (e->next >= 0 && e->nput == 0) { after = e->next; break; }
                }
            state[2 * t + 1] = after;
            way_out[t] = 0;
        }
        int32_t buf[MAXLEN], got = 0;
        int32_t *pp = path + (long)t * MAXLEN * 5;
        double *pv = path_value + (long)t * MAXLEN;
        while (pos > 0 && got < MAXLEN) {
            const int32_t *tp = trail + (long)pos * SZ * 4;
            long q = (long)sigma * nl + letter;
            int32_t a = tp[q], fr = tp[SZ + q], prev = tp[2 * SZ + q], ch = tp[3 * SZ + q];
            buf[got] = letter;
            pp[5 * got] = fr;
            pp[5 * got + 1] = sigma;
            pp[5 * got + 2] = a;
            pp[5 * got + 3] = pos;
            pp[5 * got + 4] = ch;
            pv[got] = B[(long)pos * SZ + q];
            got++;
            sigma = fr;
            letter = prev;
            pos = a;
        }
        state[2 * t] = sigma;
        count[t] = got;
        for (int32_t i = 0; i < got; i++) letters[(long)t * MAXLEN + i] = buf[got - 1 - i];
        for (int32_t i = 0; i < got / 2; i++) {
            int32_t j = got - 1 - i;
            for (int f = 0; f < 5; f++) { int32_t z = pp[5 * i + f]; pp[5 * i + f] = pp[5 * j + f]; pp[5 * j + f] = z; }
            double z = pv[i]; pv[i] = pv[j]; pv[j] = z;
        }
    }
    return 0;
}

/* ---- layer 3: a section's best path over its words (Viterbi), and the sum over its paths (forward) ---- */

#define MAXNODE 255
#define LN2 0.69314718055994530942
#define LOG2E 1.44269504088896340736
#define SQRT2 1.41421356237309504880

/* 2^x for x <= 0 (no libc: the core is freestanding); 0 below 2^-1022 */
static inline double ex2(double x) {
    if (x < -1022.0) return 0.0;
    double fl = (double)(int64_t)x;
    if (fl > x) fl -= 1.0;
    double f = (x - fl) * LN2, sum = 1.0;
    for (int k = 17; k >= 1; k--) sum = 1.0 + sum * f / k;
    union { double d; uint64_t u; } s;
    s.u = (uint64_t)((int64_t)fl + 1023) << 52;
    return sum * s.d;
}

/* log2 m for m in [1, 2] */
static inline double lg2(double m) {
    double e = 0.0;
    if (m > SQRT2) { m *= 0.5; e = 1.0; }
    double z = (m - 1.0) / (m + 1.0), z2 = z * z, sum = 1.0 / 25;
    for (int k = 23; k >= 1; k -= 2) sum = 1.0 / k + z2 * sum;
    return e + 2.0 * z * sum * LOG2E;
}

/* log2 x for a normal x > 0 */
static inline double lgx(double x) {
    union { double d; uint64_t u; } v;
    v.d = x;
    int64_t e = (int64_t)((v.u >> 52) & 0x7ff) - 1023;
    v.u = (v.u & ((1ULL << 52) - 1)) | (1023ULL << 52);
    return (double)e + lg2(v.d);
}

/* log2 (2^a + 2^b) */
static inline double lse2(double a, double b) {
    if (!(a > NEG_INF)) return b;
    if (!(b > NEG_INF)) return a;
    double m = a > b ? a : b, d = a > b ? b - a : a - b;
    if (d < -64.0) return m;
    return m + lg2(1.0 + ex2(d));
}

/* a linear sum back to log2 over its shift: M + log2 lin, -inf for nothing */
static inline double unshift(double lin, double M) { return lin > 2.2250738585072014e-308 ? M + lgx(lin) : NEG_INF; }

#define ALWAYS static inline __attribute__((always_inline))

typedef struct {
    double *score, *best, *tmp, *gain, *alt, *slipd, *wdist;
    double *pbig;                /* nl x nl: the bigram as probabilities (the sum, filled once a call) */
    double *wmax;                /* per row of W: its best weight over the views (the sum's shift, filled once a call) */
    int32_t *trail;              /* (max nodes + 1) x SZ x 4: span start, source state, previous letter, choice */
    int32_t *orig;               /* (max nodes + 1) x SZ: the q at node 0 of the best path to (node, q) */
    int32_t *came, *src, *srcch, *from, *cur, *spare, *sfrom, *wfrom, *wway;
    int32_t *pred;               /* longest section x SZ: per word, a q after it -> the q after the word before */
    int8_t *how;                 /* longest section x SZ: -1 the slip, else the way it ended */
    int32_t *chosen;             /* longest section: the q after every word on the best path */
    uint8_t *alive;              /* S */
    int32_t *trails;             /* or NULL: per word of the longest section its trail, best, wfrom, wway kept (one pass) */
    double *bests, *tops;        /* tops: per word its distribution after it (the values on the best path) */
    int32_t *wfroms, *wways;
} GWork;

/* gain[s, l] = best (or sum) over the previous letter k of row[s, k] + bigram[k, l]; came = the best k */
ALWAYS void ggain(const Lattice *L, const double *score, double *gain, int32_t *came, uint8_t *alive, int32_t S,
                  const double *pbig, int sum) {
    int32_t nl = L->nl;
    double e[256];
    for (int32_t s = 0; s < S; s++) {
        const double *row = score + (long)s * nl;
        int any = 0;
        double M = NEG_INF;
        for (int32_t l = 0; l < nl; l++) if (row[l] > M) M = row[l];
        any = M > NEG_INF;
        alive[s] = (uint8_t)any;
        if (sum) {
            if (any)
                for (int32_t k = 0; k < nl; k++) e[k] = row[k] > NEG_INF ? ex2(row[k] - M) : 0.0;
            for (int32_t l = 0; l < nl; l++) {
                double lin = 0.0;
                if (any)
                    for (int32_t k = 0; k < nl; k++) lin += e[k] * pbig[k * nl + l];
                gain[(long)s * nl + l] = any ? unshift(lin, M) : NEG_INF;
            }
            continue;
        }
        for (int32_t l = 0; l < nl; l++) {
            double best = row[0] + L->log_bigram[l];
            int32_t arg = 0;
            if (any)
                for (int32_t k = 1; k < nl; k++) {
                    double v = row[k] + L->log_bigram[k * nl + l];
                    if (v > best) { best = v; arg = k; }
                }
            gain[(long)s * nl + l] = any ? best : NEG_INF;
            came[(long)s * nl + l] = arg;
        }
    }
}

static double top_of(const double *x, long n) {
    double M = NEG_INF;
    for (long q = 0; q < n; q++) if (x[q] > M) M = x[q];
    return M;
}

#define ANY_TAIL (-1)

/* dst[next, l] = best (or sum) over (s, l, c) moving there that put `tail` (ntail ANY_TAIL: whatever they put);
   from = the source q (best only); the sum adds linearly under the shift of the source's best value */
ALWAYS void gmove(const double *src, const Move *T, int32_t nch, const int16_t *tail, int32_t ntail, double *dst,
                  int32_t *from, int32_t S, int32_t nl, int sum) {
    long SZ = (long)S * nl;
    double M = sum ? top_of(src, SZ) : 0.0;
    for (long q = 0; q < SZ; q++) { dst[q] = sum ? 0.0 : NEG_INF; if (!sum) from[q] = 0; }
    for (int32_t s = 0; s < S; s++)
        for (int32_t l = 0; l < nl; l++) {
            long at = (long)s * nl + l;
            double v = src[at];
            if (!(v > NEG_INF)) continue;
            double lin = sum ? ex2(v - M) : 0.0;
            for (int32_t ch = 0; ch < nch; ch++) {
                const Move *e = T + at * nch + ch;
                if (e->next < 0 || (ntail != ANY_TAIL && !same_tail(e, tail, ntail))) continue;
                long to = (long)e->next * nl + l;
                if (sum) dst[to] += lin;
                else if (v > dst[to]) { dst[to] = v; from[to] = (int32_t)at; }
            }
        }
    if (sum)
        for (long q = 0; q < SZ; q++) dst[q] = unshift(dst[q], M);
}

/* the same through the letter table's next states (an unseen letter of a slip) */
ALWAYS void glmove(const double *src, const Step *T, int32_t nch, double *dst, int32_t *from, int32_t S, int32_t nl,
                   int sum) {
    long SZ = (long)S * nl;
    double M = sum ? top_of(src, SZ) : 0.0;
    for (long q = 0; q < SZ; q++) { dst[q] = sum ? 0.0 : NEG_INF; if (!sum) from[q] = 0; }
    for (int32_t s = 0; s < S; s++)
        for (int32_t l = 0; l < nl; l++) {
            long at = (long)s * nl + l;
            double v = src[at];
            if (!(v > NEG_INF)) continue;
            double lin = sum ? ex2(v - M) : 0.0;
            for (int32_t ch = 0; ch < nch; ch++) {
                const Step *e = T + at * nch + ch;
                if (e->next == DEAD) continue;
                long to = (long)e->next * nl + l;
                if (sum) dst[to] += lin;
                else if (v > dst[to]) { dst[to] = v; from[to] = (int32_t)at; }
            }
        }
    if (sum)
        for (long q = 0; q < SZ; q++) dst[q] = unshift(dst[q], M);
}

/* map[q] = map[via[q]] where dist[q] is finite (composes the source q of the best path through one more move) */
static void compose(int32_t *map, const int32_t *via, const double *dist, int32_t *spare, long SZ) {
    for (long q = 0; q < SZ; q++) spare[q] = dist[q] > NEG_INF ? map[via[q]] : 0;
    for (long q = 0; q < SZ; q++) map[q] = spare[q];
}

/*
 * One word on the distribution wk->score (the section's value at every q after the word before; out: after this
 * word). best: per q after the word its source q after the word before (pred) and how it ended (how: -1 the slip,
 * else the way), the trail inside the word for the backtrace, and wk->wfrom / wk->wway (per q after WORD: the q where
 * the letters ended, the way). Returns 0 or E_LONG.
 */
ALWAYS int32_t gword(const Prog *p, const Lattice *L, const Plan *P, GWork *wk, int32_t t, int32_t *pred, int8_t *how,
                     int sum) {
    int32_t S = p->S, nl = L->nl;
    long SZ = (long)S * nl;
    double *score = wk->score, *tmpd = wk->tmp, *gain = wk->gain;
    int32_t *cur = wk->cur;
    if (!sum)
        for (long q = 0; q < SZ; q++) cur[q] = (int32_t)q;
    for (int32_t e = P->ev_off[t]; e < P->ev_off[t + 1]; e++) {
        int32_t id = P->ev_table[e];
        gmove(score, (const Move *)P->table[id], P->table_nch[id], NULL, 0, tmpd, wk->from, S, nl, sum);
        copy(score, tmpd, SZ);
        if (!sum) compose(cur, wk->from, score, wk->spare, SZ);
    }
    const Step *T = (const Step *)P->table[P->letter[t]];
    int32_t nch = P->table_nch[P->letter[t]];
    int32_t ty = L->word_type[t], n = L->type_len[ty];
    if (n > MAXNODE) return E_LONG;
    double *B = wk->best;
    int32_t *trail = wk->trail, *orig = wk->orig, *came = wk->came;
    for (long q = 0; q < (long)(n + 1) * SZ; q++) B[q] = NEG_INF;
    /* the trail and orig are read only where B was raised, which writes them: no clearing */
    if (!sum)
        for (long q = 0; q < SZ; q++) orig[q] = (int32_t)q;
    copy(B, score, SZ);
    for (int32_t sp = L->span_off[ty]; sp < L->span_off[ty + 1];) {
        int32_t a = L->span_a[sp], end = sp, any = 0;
        while (end < L->span_off[ty + 1] && L->span_a[end] == a) {
            if (L->row_views[L->span_row[end]] & P->views) any = 1;
            end++;
        }
        int finite = 0;
        for (long q = 0; q < SZ; q++) if (B[a * SZ + q] > NEG_INF) { finite = 1; break; }
        if (!any || !finite) { sp = end; continue; }
        ggain(L, B + a * SZ, gain, came, wk->alive, S, wk->pbig, sum);
        for (; sp < end; sp++) {
            int32_t row = L->span_row[sp], b = L->span_b[sp];
            if (!(L->row_views[row] & P->views)) continue;
            double *Bb = B + b * SZ;
            double M = sum ? top_of(gain, SZ) + wk->wmax[row] : 0.0;
            for (long q = 0; q < SZ; q++) { tmpd[q] = sum ? 0.0 : NEG_INF; if (!sum) { wk->src[q] = 0; wk->srcch[q] = 0; } }
            for (int32_t s = 0; s < S; s++) {
                if (!wk->alive[s]) continue;
                for (int32_t l = 0; l < nl; l++)
                    for (int32_t ch = 0; ch < nch; ch++) {
                        const Step *e = T + ((long)s * nl + l) * nch + ch;
                        if (e->next == DEAD) continue;
                        double val = gain[(long)s * nl + l] + (double)L->logW[L->view_w_off[e->view] + (long)row * L->view_ncols[e->view] + e->col];
                        long to = (long)e->next * nl + l;
                        if (sum) { if (val > NEG_INF) tmpd[to] += ex2(val - M); }
                        else if (val > tmpd[to]) { tmpd[to] = val; wk->src[to] = s; wk->srcch[to] = ch; }
                    }
            }
            if (sum) {
                for (long q = 0; q < SZ; q++) Bb[q] = lse2(Bb[q], unshift(tmpd[q], M));
                continue;
            }
            int32_t *tb = trail + (long)b * SZ * 4;
            for (long q = 0; q < SZ; q++)
                if (tmpd[q] > Bb[q]) {
                    long at = (long)wk->src[q] * nl + (q % nl);
                    Bb[q] = tmpd[q];
                    tb[q] = a;
                    tb[SZ + q] = wk->src[q];
                    tb[2 * SZ + q] = came[at];
                    tb[3 * SZ + q] = wk->srcch[q];
                    orig[(long)b * SZ + q] = orig[(long)a * SZ + (long)wk->src[q] * nl + came[at]];
                }
        }
    }
    /* the ways of ending: the plain way through WORD, and with a marker the ways that put their tails */
    int32_t w0 = L->way_off[ty], nways = L->way_off[ty + 1] - w0;
    int32_t plain_id = P->word_table[P->word_off[t]];
    double *A1 = wk->wdist, *A2 = wk->alt;
    int32_t *f1 = wk->wfrom, *way = wk->wway;
    double *Bn = B + (long)n * SZ;
    if (plain_id >= 0)
        gmove(Bn, (const Move *)P->table[plain_id], P->table_nch[plain_id], NULL, 0, A1, f1, S, nl, sum);
    else {
        copy(A1, Bn, SZ);
        if (!sum) for (long q = 0; q < SZ; q++) f1[q] = (int32_t)q;
    }
    if (!sum)
        for (long q = 0; q < SZ; q++) way[q] = 0;
    for (int32_t h = 1; P->has_put && h < nways; h++) {
        int32_t id = P->word_table[P->word_off[t] + h];
        int32_t at = L->way_end[w0 + h];
        gmove(B + (long)at * SZ, (const Move *)P->table[id], P->table_nch[id], L->way_tail + (long)(w0 + h) * MAXPUT,
              L->way_ntail[w0 + h], A2, wk->from, S, nl, sum);
        for (long q = 0; q < SZ; q++) {
            if (sum) A1[q] = lse2(A1[q], A2[q]);
            else if (A2[q] > A1[q]) { A1[q] = A2[q]; f1[q] = wk->from[q]; way[q] = h; }
        }
    }
    /* the slip: the word read as k unseen letters (exact) or one SLIP move, then the plain WORD way */
    double *sd = wk->slipd;
    int32_t *sf = wk->sfrom;
    int slipped = P->slip[t] != -2;
    if (slipped) {
        ggain(L, score, gain, came, wk->alive, S, wk->pbig, sum);
        if (!sum) for (long q = 0; q < SZ; q++) sf[q] = (int32_t)((q / nl) * nl + came[q]);
        if (P->slip[t] >= 0) {
            int32_t id = P->slip[t];
            gmove(gain, (const Move *)P->table[id], P->table_nch[id], NULL, 0, sd, wk->from, S, nl, sum);
            if (!sum) compose(sf, wk->from, sd, wk->spare, SZ);
        } else {
            copy(tmpd, gain, SZ);
            for (int32_t j = 1; j < L->slip_k[ty]; j++) {
                glmove(tmpd, T, nch, sd, wk->from, S, nl, sum);
                if (!sum) compose(sf, wk->from, sd, wk->spare, SZ);
                ggain(L, sd, tmpd, came, wk->alive, S, wk->pbig, sum);
                if (!sum) {
                    for (long q = 0; q < SZ; q++) wk->src[q] = (int32_t)((q / nl) * nl + came[q]);
                    compose(sf, wk->src, tmpd, wk->spare, SZ);
                }
            }
            glmove(tmpd, T, nch, sd, wk->from, S, nl, sum);
            if (!sum) compose(sf, wk->from, sd, wk->spare, SZ);
        }
        for (long q = 0; q < SZ; q++) sd[q] += L->slip_cost;
        if (plain_id >= 0) {
            /* nobody read the slipped word's end: every choice of WORD, whatever it puts */
            gmove(sd, (const Move *)P->table[plain_id], P->table_nch[plain_id], NULL, ANY_TAIL, tmpd, wk->from, S, nl, sum);
            copy(sd, tmpd, SZ);
            if (!sum) compose(sf, wk->from, sd, wk->spare, SZ);
        }
    }
    for (long q = 0; q < SZ; q++) {
        double v = A1[q];
        if (sum) {
            score[q] = slipped ? lse2(v, sd[q]) : v;
            continue;
        }
        int end = way[q] == 0 ? n : L->way_end[w0 + way[q]];
        int32_t back = v > NEG_INF ? cur[orig[(long)end * SZ + f1[q]]] : 0;
        int8_t kind = (int8_t)way[q];
        if (slipped && sd[q] > v) { v = sd[q]; back = cur[sf[q]]; kind = -1; }
        score[q] = v;
        pred[q] = back;
        how[q] = kind;
    }
    return 0;
}

/* the letters of word t on the best path to q (after its WORD block) from the trail gword left */
static int32_t backtrack(const Lattice *L, GWork *wk, int32_t t, int32_t q, int32_t S, int32_t *letters, int32_t *count,
                         int32_t *state, int32_t *path, double *path_value) {
    int32_t nl = L->nl;
    long SZ = (long)S * nl;
    int32_t ty = L->word_type[t], n = L->type_len[ty], w0 = L->way_off[ty];
    int32_t way = wk->wway[q], pos = way == 0 ? n : L->way_end[w0 + way];
    int32_t at = wk->wfrom[q], sigma = at / nl, letter = at % nl;
    int32_t buf[MAXLEN], got = 0;
    int32_t *pp = path + (long)t * MAXLEN * 5;
    double *pv = path_value + (long)t * MAXLEN;
    while (pos > 0) {
        if (got >= MAXLEN) return E_LONG;
        const int32_t *tp = wk->trail + (long)pos * SZ * 4;
        long r = (long)sigma * nl + letter;
        int32_t a = tp[r], fr = tp[SZ + r], prev = tp[2 * SZ + r], ch = tp[3 * SZ + r];
        buf[got] = letter;
        pp[5 * got] = fr;
        pp[5 * got + 1] = sigma;
        pp[5 * got + 2] = a;
        pp[5 * got + 3] = pos;
        pp[5 * got + 4] = ch;
        pv[got] = wk->best[(long)pos * SZ + r];
        got++;
        sigma = fr;
        letter = prev;
        pos = a;
    }
    state[2 * t] = sigma;
    count[t] = got;
    for (int32_t i = 0; i < got; i++) letters[(long)t * MAXLEN + i] = buf[got - 1 - i];
    for (int32_t i = 0; i < got / 2; i++) {
        int32_t j = got - 1 - i;
        for (int f = 0; f < 5; f++) { int32_t z = pp[5 * i + f]; pp[5 * i + f] = pp[5 * j + f]; pp[5 * j + f] = z; }
        double z = pv[i]; pv[i] = pv[j]; pv[j] = z;
    }
    return 0;
}

static void section_start(const Lattice *L, double *score, long SZ) {
    for (long q = 0; q < SZ; q++) score[q] = NEG_INF;
    for (int32_t l = 0; l < L->nl; l++) score[l] = L->log_start[l];
}

/* the sum's tables, once a call: the bigram as probabilities, every row's best weight over the views of the plan */
static void sum_tables(const Lattice *L, const Plan *P, GWork *wk) {
    int32_t nl = L->nl, rows = 0;
    for (int32_t q = 0; q < nl * nl; q++) {
        double x = L->log_bigram[q];
        wk->pbig[q] = x <= 0 ? ex2(x) : 1.0 / ex2(-x);
    }
    int32_t n_types = 0;
    for (int32_t t = 0; t < L->n_words; t++) if (L->word_type[t] + 1 > n_types) n_types = L->word_type[t] + 1;
    for (int32_t sp = 0; sp < L->span_off[n_types]; sp++) if (L->span_row[sp] + 1 > rows) rows = L->span_row[sp] + 1;
    for (int32_t r = 0; r < rows; r++) {
        double M = NEG_INF;
        for (int32_t v = 0; v < 64; v++) {
            if (!((L->row_views[r] & P->views) >> v & 1)) continue;
            const float *w = L->logW + L->view_w_off[v] + (long)r * L->view_ncols[v];
            for (int32_t c = 0; c < L->view_ncols[v]; c++) if ((double)w[c] > M) M = (double)w[c];
        }
        wk->wmax[r] = M > NEG_INF ? M : 0.0;
    }
}

static int32_t sections_sum(const Prog *p, const Lattice *L, const Plan *P, GWork *wk, double *top, double *seg_value) {
    long SZ = (long)p->S * L->nl;
    int32_t t0 = 0;
    sum_tables(L, P, wk);
    for (int32_t t = 0; t < L->n_words; t++) {
        if (t == 0 || P->seg_start[t]) { section_start(L, wk->score, SZ); t0 = t; }
        int32_t code = gword(p, L, P, wk, t, NULL, NULL, 1);
        if (code) return code;
        double total = NEG_INF;
        for (long q = 0; q < SZ; q++) total = lse2(total, wk->score[q]);
        top[t] = total;
        if (t + 1 == L->n_words || P->seg_start[t + 1])
            for (int32_t k = t0; k <= t; k++) seg_value[k] = total;
    }
    return 0;
}

static int32_t sections_best(const Prog *p, const Lattice *L, const Plan *P, GWork *wk, int32_t *letters,
                             int32_t *count, int32_t *state, double *top, int32_t *way_out, int32_t *path,
                             double *path_value, double *seg_value) {
    int32_t S = p->S, nl = L->nl, maxn = 0;
    long SZ = (long)S * nl;
    for (int32_t t = 0; t < L->n_words; t++) if (L->type_len[L->word_type[t]] > maxn) maxn = L->type_len[L->word_type[t]];
    for (int32_t t0 = 0; t0 < L->n_words;) {
        int32_t t1 = t0 + 1;
        while (t1 < L->n_words && !P->seg_start[t1]) t1++;
        int32_t *trail0 = wk->trail, *wfrom0 = wk->wfrom, *wway0 = wk->wway;
        double *best0 = wk->best;
        long nodes = (long)(maxn + 1) * SZ;
        section_start(L, wk->score, SZ);
        for (int32_t t = t0; t < t1; t++) {
            if (wk->trails) {
                wk->trail = wk->trails + (long)(t - t0) * nodes * 4;
                wk->best = wk->bests + (long)(t - t0) * nodes;
                wk->wfrom = wk->wfroms + (long)(t - t0) * SZ;
                wk->wway = wk->wways + (long)(t - t0) * SZ;
            }
            int32_t code = gword(p, L, P, wk, t, wk->pred + (long)(t - t0) * SZ, wk->how + (long)(t - t0) * SZ, 0);
            if (code) return code;
            if (wk->trails) copy(wk->tops + (long)(t - t0) * SZ, wk->score, SZ);
        }
        wk->trail = trail0, wk->best = best0, wk->wfrom = wfrom0, wk->wway = wway0;
        double best = NEG_INF;
        long q = 0;
        for (long r = 0; r < SZ; r++) if (wk->score[r] > best) { best = wk->score[r]; q = r; }
        for (int32_t t = t0; t < t1; t++) seg_value[t] = best;
        if (!(best > NEG_INF)) {
            for (int32_t t = t0; t < t1; t++) {
                count[t] = -2;
                state[2 * t] = state[2 * t + 1] = -1;
                top[t] = NEG_INF;
                way_out[t] = -2;
            }
            t0 = t1;
            continue;
        }
        for (int32_t t = t1 - 1; t >= t0; t--) {
            wk->chosen[t - t0] = (int32_t)q;
            q = wk->pred[(long)(t - t0) * SZ + q];
        }
        /* every word backtracked from its known end: from the kept trails, or in a second pass over the same words */
        section_start(L, wk->score, SZ);
        for (int32_t t = t0; t < t1; t++) {
            int8_t *how = wk->how + (long)(t - t0) * SZ;
            int32_t code = 0;
            if (wk->trails) {
                wk->trail = wk->trails + (long)(t - t0) * nodes * 4;
                wk->best = wk->bests + (long)(t - t0) * nodes;
                wk->wfrom = wk->wfroms + (long)(t - t0) * SZ;
                wk->wway = wk->wways + (long)(t - t0) * SZ;
            } else
                code = gword(p, L, P, wk, t, wk->pred + (long)(t - t0) * SZ, how, 0);
            if (code) return code;
            int32_t end = wk->chosen[t - t0];
            top[t] = wk->trails ? wk->tops[(long)(t - t0) * SZ + end] : wk->score[end];
            state[2 * t + 1] = end / nl;
            way_out[t] = how[end];
            if (how[end] < 0) {
                count[t] = -1;
                state[2 * t] = -1;
                continue;
            }
            code = backtrack(L, wk, t, end, S, letters, count, state, path, path_value);
            if (code) return code;
        }
        wk->trail = trail0, wk->best = best0, wk->wfrom = wfrom0, wk->wway = wway0;
        t0 = t1;
    }
    return 0;
}

/*
 * Layer 3: every section (seg_start) read as one path over its words, the state carried across the word boundaries.
 * A slip is the word read as k unseen letters and then any choice of the WORD block (its end unread, so whatever it
 * puts; vm2_decode lets only a WORD move without puts through).
 * mode 0: the best path (Viterbi): per word its letters (count -1: read as a slip; -2: the section has no path),
 * the state at its letters' start and after it, the value of the best path at its end (log2, cumulative over the
 * section), the way it ended (-1 the slip), per letter its path and value; seg_value = the best path's value, on
 * every word of its section. mode 1: the sum over the paths (forward algorithm, log2): top = the sum over every
 * path up to the word's end, seg_value = the section's sum. Same transducer tables, lattice and plan as vm2_decode.
 */
EXPORT int32_t vm2_segments(const Prog *p, const Lattice *L, const Plan *P, GWork *wk, int32_t mode, int32_t *letters,
                            int32_t *count, int32_t *state, double *top, int32_t *way_out, int32_t *path,
                            double *path_value, double *seg_value) {
    if (mode == 1) return sections_sum(p, L, P, wk, top, seg_value);
    if (mode != 0) return E_PROGRAM;
    return sections_best(p, L, P, wk, letters, count, state, top, way_out, path, path_value, seg_value);
}

/* ---- forward: writing ---- */

typedef struct {
    int32_t nl;
    const int32_t *plain;
    int32_t n_plain;
    const int32_t *word_end;     /* plain word boundaries, or NULL */
    const int32_t *lengths;      /* the manuscript's shape: a word takes letters while it nears lengths[t] units */
    int32_t n_words;
    const uint8_t *seg_start;
    const uint8_t *line_start;
    const int32_t *holes;        /* per word: the holes of its line */
    const int32_t *w0_inputs;    /* per word: IN1..IN7 of WORD0 (the word's events), or NULL */
    const int32_t *letter_choice;/* per plain letter, or NULL (0) */
    const int32_t *word_choice;  /* per word, or NULL (0) */
    const void *const *table;
    const int32_t *table_nch;
    const int32_t *letter;       /* per word: its letter table */
} Forward;

static int32_t event(const Prog *p, const World *w, int32_t block, const int32_t *holes, const int32_t *inputs,
                     int32_t s) {
    if (empty(p, block)) return s;
    Exec x;
    int32_t next = entry(p, w, block, holes, inputs, s, 0, 0, &x);
    return next == -1 ? E_EVENT : next;
}

/*
 * The plain letters through the tables: units out, out_end[t] the end of word t, taken[t] its letters; per word
 * (state at its start, after its events, after its letters, after WORD) and per plain letter (state before, after,
 * view, cell, first unit, end unit). Returns the number of units or an error: -6 a letter the table cannot write
 * (taken[t] = -1, out_end[t] = the letter's index), -7 a word end WORD cannot write (out_end[t] = -1).
 */
EXPORT int32_t vm2_forward(const Prog *p, const World *w, const Forward *f, int32_t *out, int32_t cap, int32_t *out_end,
                           int32_t *taken, int32_t *wstate, int32_t *lpath) {
    int32_t s = 0, n = 0, at = 0, nl = f->nl;
    for (int32_t t = 0; t < f->n_words; t++) {
        const int32_t *holes = f->holes + (long)t * p->n_holes;
        wstate[4 * t] = s;
        if (f->seg_start[t]) {
            s = 0;
            if (t == 0) s = event(p, w, B_PAGE, holes, NULL, s);
            if (s >= 0) s = event(p, w, B_SEGMENT, holes, NULL, s);
        }
        if (s >= 0 && f->line_start[t]) s = event(p, w, B_LINE, holes, NULL, s);
        if (s >= 0) s = event(p, w, B_WORD0, holes, f->w0_inputs ? f->w0_inputs + (long)t * (NIN - 1) : NULL, s);
        if (s < 0) { taken[t] = -1; out_end[t] = -1; return s; }
        wstate[4 * t + 1] = s;
        const Step *T = (const Step *)f->table[f->letter[t]];
        int32_t nch = f->table_nch[f->letter[t]];
        int32_t start = n, got = 0, last = 0;
        int32_t stop = f->word_end ? f->word_end[t] : f->n_plain;
        while (at < stop) {
            int32_t ch = f->letter_choice ? f->letter_choice[at] : 0;
            if (ch < 0 || ch >= nch) { taken[t] = -1; out_end[t] = at; return E_CHOICE; }
            const Step *e = T + ((long)s * nl + f->plain[at]) * nch + ch;
            int32_t np = 0, glyph = -1, core = 0, off = 0;
            if (e->next != DEAD) {
                off = w->view_cell_off[e->view] + e->cell;
                glyph = (e->flags & 1) ? w->pick_glyph[off] : -1;
                core = w->pick_core[off];
                np = (glyph >= 0) + w->core_off[core + 1] - w->core_off[core];
            }
            if (f->lengths && n > start && (n - start) + np - f->lengths[t] > f->lengths[t] - (n - start)) break;
            if (e->next == DEAD) { taken[t] = -1; out_end[t] = at; return E_LETTER; }
            int32_t *lp = lpath + (long)at * 6;
            lp[0] = s;
            lp[1] = e->next;
            lp[2] = e->view;
            lp[3] = e->cell;
            lp[4] = n;
            if (glyph >= 0 && n < cap) out[n++] = glyph;
            for (int32_t q = w->core_off[core]; q < w->core_off[core + 1] && n < cap; q++) out[n++] = w->core_units[q];
            lp[5] = n;
            s = e->next;
            last = f->plain[at];
            at++;
            got++;
            if (f->lengths && n - start >= f->lengths[t]) break;
        }
        wstate[4 * t + 2] = s;
        int32_t in[NIN - 1];
        for (int i = 0; i < NIN - 1; i++) in[i] = 0;
        in[0] = n - start;
        for (int32_t k = 0; k < w->n_ufeat && k < NIN - 2; k++) in[1 + k] = n > start ? w->unit_feat[(long)k * w->n_units + out[n - 1]] : 0;
        int32_t ch = f->word_choice ? f->word_choice[t] : 0;
        if (ch < 0 || ch >= p->block_nch[B_WORD]) { taken[t] = -1; out_end[t] = -1; return E_WORD; }
        Exec x;
        int32_t next = entry(p, w, B_WORD, holes, in, s, last, ch, &x);
        if (next < -1) return next;
        if (next < 0) { taken[t] = -1; out_end[t] = -1; return E_WORD; }
        for (int32_t q = 0; q < x.nput && n < cap; q++) out[n++] = x.put[q];
        s = next;
        wstate[4 * t + 3] = s;
        out_end[t] = n;
        taken[t] = got;
        if (n >= cap) return E_CAP;
    }
    return n;
}

EXPORT int32_t vm2_abi(void) { return VM2_ABI; }

EXPORT int32_t vm2_sizes(int32_t which) {
    if (which == 0) return (int32_t)sizeof(Prog);
    if (which == 1) return (int32_t)sizeof(World);
    if (which == 2) return (int32_t)sizeof(Lattice);
    if (which == 3) return (int32_t)sizeof(Plan);
    if (which == 4) return (int32_t)sizeof(DWork);
    if (which == 5) return (int32_t)sizeof(Forward);
    if (which == 6) return (int32_t)sizeof(Step);
    if (which == 7) return (int32_t)sizeof(Move);
    if (which == 8) return (int32_t)sizeof(TraceRec);
    if (which == 9) return MAXLEN;
    if (which == 10) return NREG;
    if (which == 12) return (int32_t)sizeof(GWork);
    if (which == 13) return MAXNODE;
    return MAXPUT;
}
