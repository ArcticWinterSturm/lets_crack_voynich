/*
 * The gate's reference: the first wheel machine (../wheel_vm.c, included unchanged) with three more exports that
 * hand out what it computes inside: the LETTER table (view, cell, next state) and a WORD / WORD0 map at the static
 * registers its PAGE and LINE blocks reach (some of them forced), and vm_decode copied with one more output, the
 * value of every word's best end (the old decode computes it and throws it away). Built by gate.py with the host's
 * gcc; never deployed.
 */
#include "../wheel_vm.c"

static int32_t prepare(Run *u, const Ctx *c, const int32_t *prog, const Keys *k, const int32_t *search, const int32_t *force) {
    int32_t e = setup(u, c, prog, k);
    if (e) return e;
    page_start(u, 0, search);
    u->line = 0;
    run_block(u, u->r, B_LINE, NULL, NULL, 0, 0);
    for (int i = 0; i < N_STATIC; i++)
        if (force[i] != -9999) u->r[i] = force[i];
    return 0;
}

/* compile_letter's loop, the cell kept: view -1 / next -1 where the path is impossible; -20 where the old one errs */
EXPORT int32_t o_letter(const Ctx *c, const int32_t *prog, const Keys *k, const int32_t *search, const int32_t *force,
                        int32_t *view, int32_t *cell, int32_t *nx) {
    Run u;
    int32_t e = prepare(&u, c, prog, k, search, force);
    if (e) return e;
    int32_t r[NREG];
    for (int32_t s = 0; s < u.S; s++)
        for (int32_t l = 0; l < NC; l++) {
            for (int i = 0; i < NREG; i++) r[i] = u.r[i];
            unpack(&u, s, r);
            r[R_L] = l;
            r[R_LAST] = l;
            r[R_EMITS] = 0;
            r[R_BAD] = 0;
            r[R_OVR] = -1;
            run_block(&u, r, B_LETTER, NULL, NULL, 0, 0);
            int32_t at = s * NC + l;
            int lost = !same_static(r, u.r) || (u.nR == 1 && r[R_R] != u.r[R_R]) || (u.nG == 1 && r[R_G] != u.r[R_G]) || (u.nCnt == 1 && r[R_C] != u.r[R_C]);
            if (r[R_EMITS] != 1 || lost) return -20;
            if (r[R_BAD]) { view[at] = -1; cell[at] = 0; nx[at] = -1; continue; }
            view[at] = r[R_VIEW];
            cell[at] = r[R_CELL];
            nx[at] = pack(&u, r);
        }
    return u.S;
}

/* word_map's loop for one block (B_WORD0 = 2, B_WORD = 4) and one key */
EXPORT int32_t o_word(const Ctx *c, const int32_t *prog, const Keys *k, const int32_t *search, const int32_t *force,
                      int32_t block, int32_t t, int32_t nw, int32_t cl, int32_t cc, int32_t mk, int32_t *next) {
    Run u;
    int32_t e = prepare(&u, c, prog, k, search, force);
    if (e) return e;
    int32_t r[NREG];
    for (int32_t s = 0; s < u.S; s++)
        for (int32_t l = 0; l < NC; l++) {
            for (int i = 0; i < NREG; i++) r[i] = u.r[i];
            unpack(&u, s, r);
            r[R_LAST] = l;
            r[R_NW] = nw;
            r[R_CL] = cl;
            r[R_CC] = cc;
            r[R_MK] = mk;
            r[R_BAD] = 0;
            run_block(&u, r, block, NULL, NULL, 0, t);
            if (block == B_WORD && (!same_static(r, u.r) || (u.nR == 1 && r[R_R] != u.r[R_R]) || (u.nG == 1 && r[R_G] != u.r[R_G]) || (u.nCnt == 1 && r[R_C] != u.r[R_C]))) return -20;
            if (block == B_WORD0) {
                int32_t origin = r[R_ORIGIN];
                next[s * NC + l] = r[R_BAD] ? -1 : pack(&u, r) + NPOS * u.nR * u.nG * u.nCnt * origin;
            } else
                next[s * NC + l] = r[R_BAD] ? -1 : pack(&u, r);
        }
    return u.S;
}

/* vm_decode of ../wheel_vm.c, line for line, with top_out[t]: the best value at the word's end (the slip's when it won) */
EXPORT int32_t o_decode(const Ctx *c, const int32_t *prog, const Keys *k, const int32_t *search, int32_t per_line,
                        int32_t *letters, int32_t *count, int32_t *state, double *top_out, Work *w) {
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
                top_out[t] = stop;
                for (long q = 0; q < SZ; q++) score[q] = tmpd[q];
                continue;
            }
            top_out[t] = tops;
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
        top_out[t] = top > stop ? top : stop;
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
