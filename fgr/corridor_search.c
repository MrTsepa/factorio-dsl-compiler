/* Fast search loop for fgr/layout_corridor.py: the same state, moves and score as the Python
 * `anneal`/`evaluate`, which re-scores every state this prints.  Problem on stdin, one
 * zero-violation state per line on stdout, best first, then "closest <cost>". */
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#define MAXK 24                 /* kinds */
#define MAXI 24                 /* items */
#define MAXR 40                 /* runs per row */
#define MAXM 80                 /* machines */
#define EPSV 1e-6
#define FAST (60.0 / 26)
#define LONGA (60.0 / 50)
#define LANE 7.5

static int nb, nk, ni, klen[MAXK], kseq[MAXK][12], kgap[MAXK][12], total[MAXK];
static int nneed[MAXI], needi[MAXI][6], raw[MAXI], final[MAXI], nuse, use[MAXI];
static double needq[MAXI][6], outq[MAXI];

typedef struct { int k[2][MAXR], n[2][MAXR], len[2]; int east[6], cut[3], slot[3][2][2]; } State;

static uint64_t rs;
static uint64_t rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static int ri(int n) { return (int)((rnd() >> 16) % (uint64_t)n); }
static double rd(void) { return (rnd() >> 12) * (1.0 / 4503599627370496.0); }

typedef struct { int x; double q; } Use;
static Use dem[3][2][2][MAXM], sup[3][2][2][MAXM];
static int nd[3][2][2], ns[3][2][2], lo[3][2], hi[3][2], nseg[3];

static int ceilq(double v) { return (int)ceil(v - EPSV); }
static int by_x(const void *a, const void *b) { return ((const Use *)a)->x - ((const Use *)b)->x; }

/* can the machine's three columns serve its arms? jobs: belt/segment per arm */
static int columns(int x, int n, const int *jb, const int *js) {
    static const int P[6][3] = {{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};
    for (int p = 0; p < 6; p++) {
        int ok = 1;
        for (int i = 0; i < n && ok; i++) {
            int c = x + P[p][i];
            ok = c >= lo[jb[i]][js[i]] && c <= hi[jb[i]][js[i]];
        }
        if (ok) return 1;
    }
    return 0;
}

static double evaluate(const State *st, double *violation) {
    static struct { int r, x, item; } m[2 * MAXM];
    int nm = 0, width = 0;
    for (int r = 0; r < 2; r++) {
        int x = 0;
        for (int i = 0; i < st->len[r]; i++)
            for (int c = 0; c < st->n[r][i]; c++) {
                int k = st->k[r][i];
                if (k < 0) { x++; continue; }
                for (int j = 0; j < klen[k]; j++) {
                    if (nm >= MAXM) { *violation = 1e3; return 1e6; }
                    m[nm].r = r; m[nm].x = x; m[nm++].item = kseq[k][j];
                    x += 3 + (j < klen[k] - 1 && kgap[k][j] >= 0);
                }
            }
        if (x > width) width = x;
    }
    int cutany = 0;
    for (int b = 0; b < nb; b++) {
        int c = st->cut[b];
        nseg[b] = 1; lo[b][0] = 0; hi[b][0] = width - 1;
        if (c >= 2 && c <= width - 2) {
            nseg[b] = 2; hi[b][0] = c - 1; lo[b][1] = c + 1; hi[b][1] = width - 1; cutany = 1;
        }
        for (int s = 0; s < 2; s++) for (int l = 0; l < 2; l++) nd[b][s][l] = ns[b][s][l] = 0;
    }
    static int wb[MAXI][12], ws[MAXI][12], wl[MAXI][12]; int nw[MAXI];
    memset(nw, 0, sizeof nw);
    for (int b = 0; b < nb; b++) for (int s = 0; s < nseg[b]; s++) for (int l = 0; l < 2; l++) {
        int i = st->slot[b][s][l];
        if (i >= 0) { wb[i][nw[i]] = b; ws[i][nw[i]] = s; wl[i][nw[i]++] = l; }
    }
    double viol = 0;
    for (int q = 0; q < nm; q++) {
        int r = m[q].r, x = m[q].x, it = m[q].item, n = nneed[it];
#define DIST(b) (r == 0 ? (b) + 1 : nb - (b))
#define REACH(b, s) (DIST(b) <= 2 && (hi[b][s] < x + 2 ? hi[b][s] : x + 2) >= (lo[b][s] > x ? lo[b][s] : x) ? DIST(b) : 0)
#define MISS(COND) { int any = 0; double far = 1e9; \
        for (int j = 0; j < nw[i]; j++) if (COND) { any = 1; int b = wb[i][j], s = ws[i][j]; \
            int g = lo[b][s] - x - 2; if (x - hi[b][s] > g) g = x - hi[b][s]; if (g < 0) g = 0; \
            double f = (double)g / width + (DIST(b) > 2); if (f < far) far = f; } \
        viol += any ? 1 + fmin(1.5, 1.5 * far) : -1; }
        int opt[6][12], no[6];
        for (int a = 0; a < n; a++) {
            int i = needi[it][a]; no[a] = 0;
            for (int j = 0; j < nw[i]; j++) if (REACH(wb[i][j], ws[i][j])) opt[a][no[a]++] = j;
            if (!no[a]) { if (!nw[i]) viol += 3; else MISS(1) opt[a][no[a]++] = -1; }
        }
        int idx[6] = {0}, bestc[6] = {0}, bestarms = 1 << 20, armsb[3][2]; double bestbusy = 0;
        for (;;) {
            double per[3][2] = {{0}}, busy = 0; int arms = 0, cur[3][2] = {{0}};
            for (int a = 0; a < n; a++) {
                int j = opt[a][idx[a]], i = needi[it][a];
                if (j < 0) continue;
                int b = wb[i][j], s = ws[i][j], l = wl[i][j];
                per[b][s] += needq[it][a];
                for (int u = 0; u < nd[b][s][l]; u++) busy += dem[b][s][l][u].q;
            }
            for (int b = 0; b < nb; b++) for (int s = 0; s < 2; s++) if (per[b][s] > 0)
                arms += cur[b][s] = ceilq(per[b][s] / (DIST(b) == 1 ? FAST : LONGA));
            if (arms < bestarms || (arms == bestarms && busy < bestbusy)) {
                bestarms = arms; bestbusy = busy; memcpy(bestc, idx, sizeof idx);
                memcpy(armsb, cur, sizeof cur);
            }
            int a = n - 1;
            while (a >= 0 && ++idx[a] == no[a]) idx[a--] = 0;
            if (a < 0) break;
        }
        int jb[16], js[16], nj = 0, na = bestarms;
        for (int a = 0; a < n; a++) {
            int j = opt[a][bestc[a]], i = needi[it][a];
            if (j < 0) continue;
            int b = wb[i][j], s = ws[i][j], l = wl[i][j];
            dem[b][s][l][nd[b][s][l]].x = x; dem[b][s][l][nd[b][s][l]++].q = needq[it][a];
        }
        for (int b = 0; b < nb; b++) for (int s = 0; s < 2; s++)
            for (int u = 0; u < armsb[b][s] && nj < 16; u++) { jb[nj] = b; js[nj++] = s; }
        if (outq[it] > 0) {
            int i = it, bj = -1, br = 0; double bs = 0;
            for (int j = 0; j < nw[i]; j++) {
                int b = wb[i][j], s = ws[i][j], l = wl[i][j], rr;
                if (l != 1 - r || !(rr = REACH(b, s))) continue;
                double t = 0;
                for (int u = 0; u < ns[b][s][l]; u++) t += sup[b][s][l][u].q;
                if (bj < 0 || t < bs || (t == bs && rr < br)) { bj = j; bs = t; br = rr; }
            }
            if (bj >= 0) {
                int b = wb[i][bj], s = ws[i][bj], l = wl[i][bj];
                sup[b][s][l][ns[b][s][l]].x = x; sup[b][s][l][ns[b][s][l]++].q = outq[it];
                int k = ceilq(outq[it] / (br == 1 ? FAST : LONGA));
                na += k;
                for (int u = 0; u < k && nj < 16; u++) { jb[nj] = b; js[nj++] = s; }
            } else {
                int good = 0;
                for (int j = 0; j < nw[i]; j++) good |= wl[i][j] == 1 - r;
                if (good) MISS(wl[i][j] == 1 - r) else viol += nw[i] ? 2.5 : 3;
            }
        }
        if (na > 3) viol += na - 3;
        else if (cutany && !columns(x, nj, jb, js)) viol += 0.5;
    }
    int exits[MAXI] = {0}, head[2] = {0, 0};
    for (int b = 0; b < nb; b++) for (int s = 0; s < nseg[b]; s++) for (int l = 0; l < 2; l++) {
        int i = st->slot[b][s][l];
        if (i < 0) continue;
        int e = st->east[2 * b + s], enters = e ? s == 0 : s == nseg[b] - 1;
        int leaves = e ? s == nseg[b] - 1 : s == 0;
        Use *D = dem[b][s][l], *S = sup[b][s][l]; int n = nd[b][s][l], h = ns[b][s][l];
        double ts = 0, td = 0;
        for (int u = 0; u < n; u++) td += D[u].q;
        for (int u = 0; u < h; u++) ts += S[u].q;
        if (raw[i]) {
            if (!enters && n) viol += 3;
            viol += fmax(0, td - LANE) / 2;
            continue;
        }
        if (final[i]) {
            if (leaves && h) {
                exits[i] = 1;
                int mate = st->slot[b][s][1 - l];
                if (mate >= 0 && !final[mate] && (nd[b][s][1 - l] || ns[b][s][1 - l]))
                    viol += fmax(0, ts - 0.95 * FAST);
            } else if (h) viol += 3;
            viol += fmax(0, ts - LANE);
            continue;
        }
        if (n > 1) qsort(D, n, sizeof *D, by_x);
        double got = 0;
        for (int v = 0; v < n; v++) {
            int u = e ? v : n - 1 - v;
            double up = 0;
            got += D[u].q;
            for (int w = 0; w < h; w++) if (e ? S[w].x <= D[u].x : S[w].x >= D[u].x) up += S[w].q;
            if (up < got - EPSV) viol += fmin(2, 2 * (got - up) / got);
        }
        if (ts > td + EPSV && td > 0) viol += fmin(1, (ts - td) / ts);
        viol += fmax(0, ts - LANE);
    }
    for (int i = 0; i < ni; i++) if (final[i] && !exits[i]) viol += 3;
    for (int b = 0; b < nb; b++) for (int s = 0; s < nseg[b]; s++) {
        int a = st->slot[b][s][0], c = st->slot[b][s][1];
        if (a >= 0 && !nd[b][s][0] && !ns[b][s][0]) a = -1;
        if (c >= 0 && !nd[b][s][1] && !ns[b][s][1]) c = -1;
        if (a >= 0 && c >= 0 && a != c && (raw[a] || raw[c])) head[st->east[2 * b + s]]++;
    }
    double extra = 0;
    for (int u = 0; u < 2; u++) extra += head[u] == 0 ? 0 : head[u] == 1 ? 1.5 : 2.5 * head[u] - 1;
    *violation = viol;
    return (width + extra) * (8 + nb) + 60 * viol;
}

static void tidy(State *s, int r) {
    int at[MAXK], k2[MAXR], n2[MAXR], o = 0;
    memset(at, -1, sizeof at);
    for (int i = 0; i < s->len[r]; i++) {
        int k = s->k[r][i], n = s->n[r][i];
        if (!n) continue;
        if (k >= 0 && at[k] >= 0) { n2[at[k]] += n; continue; }
        if (k >= 0) at[k] = o;
        k2[o] = k; n2[o++] = n;
    }
    while (o && k2[o - 1] < 0) o--;
    s->len[r] = o; memcpy(s->k[r], k2, o * sizeof(int)); memcpy(s->n[r], n2, o * sizeof(int));
}
static void insert(State *s, int r, int at, int k, int n) {
    if (s->len[r] >= MAXR - 1) return;
    for (int i = s->len[r]; i > at; i--) { s->k[r][i] = s->k[r][i - 1]; s->n[r][i] = s->n[r][i - 1]; }
    s->k[r][at] = k; s->n[r][at] = n; s->len[r]++;
}
static void drop(State *s, int r, int at) {
    for (int i = at; i < s->len[r] - 1; i++) { s->k[r][i] = s->k[r][i + 1]; s->n[r][i] = s->n[r][i + 1]; }
    s->len[r]--;
}

#define KEEP 200
static State best[KEEP]; static double bcost[KEEP]; static int nbest;
static int same(const State *a, const State *b) {
    if (a->len[0] != b->len[0] || a->len[1] != b->len[1]) return 0;
    for (int r = 0; r < 2; r++)
        if (memcmp(a->k[r], b->k[r], a->len[r] * sizeof(int)) || memcmp(a->n[r], b->n[r], a->len[r] * sizeof(int))) return 0;
    return !memcmp(a->east, b->east, sizeof a->east) && !memcmp(a->cut, b->cut, sizeof a->cut) && !memcmp(a->slot, b->slot, sizeof a->slot);
}
static void keep(const State *s, double c) {
    if (nbest == KEEP && c >= bcost[KEEP - 1]) return;
    for (int i = 0; i < nbest; i++) if (bcost[i] == c && same(s, &best[i])) return;
    int i = nbest < KEEP ? nbest++ : KEEP - 1;
    for (; i > 0 && bcost[i - 1] > c; i--) { best[i] = best[i - 1]; bcost[i] = bcost[i - 1]; }
    best[i] = *s; bcost[i] = c;
}
static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec + 1e-9 * t.tv_nsec; }

int main(void) {
    double secs, hot, cold; int per; unsigned long long seed;
    if (scanf("%d %d %d %lf %llu %lf %lf %d", &nb, &nk, &ni, &secs, &seed, &hot, &cold, &per) != 8) return 2;
    if (nk > MAXK || ni > MAXI || nb > 3) return 3;
    int ntok = 0;
    for (int k = 0; k < nk; k++) {
        if (scanf("%d %d", &total[k], &klen[k]) != 2 || klen[k] > 12) return 2;
        for (int j = 0; j < klen[k]; j++) if (scanf("%d", &kseq[k][j]) != 1) return 2;
        for (int j = 0; j < klen[k] - 1; j++) if (scanf("%d", &kgap[k][j]) != 1) return 2;
        ntok += total[k];
    }
    for (int i = 0; i < ni; i++) {
        int u;
        if (scanf("%d %d %d %lf %d", &raw[i], &final[i], &u, &outq[i], &nneed[i]) != 5 || nneed[i] > 6) return 2;
        if (u) use[nuse++] = i;
        for (int a = 0; a < nneed[i]; a++) if (scanf("%d %lf", &needi[i][a], &needq[i][a]) != 2) return 2;
    }
    rs = seed * 0x9E3779B97F4A7C15ull + 1234567; for (int i = 0; i < 20; i++) rnd();
    double end = now() + secs, closest = 1e18; long steps = (long)per * nk; int stop = 0;
    while (!stop) {
        State s; memset(&s, 0, sizeof s);
        int perm[MAXK], w[2] = {0, 0};
        for (int i = 0; i < nk; i++) perm[i] = i;
        for (int i = nk - 1; i > 0; i--) { int j = ri(i + 1), t = perm[i]; perm[i] = perm[j]; perm[j] = t; }
        for (int i = 0; i < nk; i++) {
            int k = perm[i], r = w[1] < w[0], give = total[k] > 1 ? ri(total[k] + 1) : 0, wt = 3 * klen[k] + klen[k] - 1;
            if (total[k] - give) { insert(&s, r, s.len[r], k, total[k] - give); w[r] += wt * (total[k] - give); }
            if (give) { insert(&s, 1 - r, s.len[1 - r], k, give); w[1 - r] += wt * give; }
        }
        for (int b = 0; b < 3; b++) {
            int W = w[0] > w[1] ? w[0] : w[1];
            s.cut[b] = b < nb && ri(2) ? 2 + ri(W > 3 ? W - 2 : 1) : -1;
            s.east[2 * b] = ri(3) > 0; s.east[2 * b + 1] = ri(3) > 0;
            for (int x = 0; x < 2; x++) for (int l = 0; l < 2; l++) s.slot[b][x][l] = b < nb ? use[ri(nuse)] : -1;
        }
        double v, c = evaluate(&s, &v);
        for (long it = 0; it < steps; it++) {
            if (it % 1024 == 0 && now() > end) { stop = 1; break; }
            double T = hot * pow(cold / hot, (double)it / steps), z = rd();
            State q = s;
            if (z < 0.35) q.slot[ri(nb)][ri(2)][ri(2)] = ri(nuse + 1) ? use[ri(nuse)] : -1;
            else if (z < 0.42) {
                int *a = &q.slot[ri(nb)][ri(2)][ri(2)], *b = &q.slot[ri(nb)][ri(2)][ri(2)], t = *a; *a = *b; *b = t;
            } else if (z < 0.56) {
                int a = ri(2), b = ri(2);
                if (q.len[a] && q.len[b]) {
                    int i = ri(q.len[a]), j = ri(q.len[b]), k = q.k[a][i], n = q.n[a][i];
                    q.k[a][i] = q.k[b][j]; q.n[a][i] = q.n[b][j]; q.k[b][j] = k; q.n[b][j] = n;
                }
            } else if (z < 0.68) {
                int a = ri(2), b = ri(2);
                if (q.len[a]) { int i = ri(q.len[a]), k = q.k[a][i], n = q.n[a][i]; drop(&q, a, i); insert(&q, b, ri(q.len[b] + 1), k, n); }
            } else if (z < 0.80) {
                int r = ri(2), own[MAXR], no = 0;
                for (int i = 0; i < q.len[r]; i++) if (q.k[r][i] >= 0 && total[q.k[r][i]] > 1) own[no++] = i;
                if (no) {
                    int i = own[ri(no)], k = q.k[r][i], g = 1 + ri(q.n[r][i]), at = -1;
                    q.n[r][i] -= g;
                    for (int j = 0; j < q.len[1 - r]; j++) if (q.k[1 - r][j] == k) at = j;
                    if (at >= 0) q.n[1 - r][at] += g; else insert(&q, 1 - r, ri(q.len[1 - r] + 1), k, g);
                }
            } else if (z < 0.86) {
                int r = ri(2), g[MAXR], ng = 0;
                for (int i = 0; i < q.len[r]; i++) if (q.k[r][i] < 0) g[ng++] = i;
                if (ng && rd() < 0.6) drop(&q, r, g[ri(ng)]); else insert(&q, r, ri(q.len[r] + 1), -1, 1);
            } else if (z < 0.95) {
                int b = ri(nb);
                if (q.cut[b] < 0 || rd() < 0.3) q.cut[b] = ri(2) ? 2 + ri(3 * ntok + 2) : -1;
                else { static const int D[4] = {-2, -1, 1, 2}; q.cut[b] += D[ri(4)]; if (q.cut[b] < 2) q.cut[b] = -1; }
            } else { int b = ri(2 * nb); q.east[b] = !q.east[b]; }
            tidy(&q, 0); tidy(&q, 1);
            double v2, c2 = evaluate(&q, &v2);
            if (c2 <= c || rd() < exp((c - c2) / T)) {
                s = q; c = c2;
                if (c < closest) closest = c;
                if (v2 < EPSV) keep(&s, c);
            }
        }
    }
    for (int i = 0; i < nbest; i++) {
        State *s = &best[i];
        printf("%.6f", bcost[i]);
        for (int r = 0; r < 2; r++) { printf(" %d", s->len[r]); for (int j = 0; j < s->len[r]; j++) printf(" %d %d", s->k[r][j], s->n[r][j]); }
        for (int b = 0; b < nb; b++) printf(" %d %d %d", s->cut[b], s->east[2 * b], s->east[2 * b + 1]);
        for (int b = 0; b < nb; b++) for (int x = 0; x < 2; x++) for (int l = 0; l < 2; l++) printf(" %d", s->slot[b][x][l]);
        printf("\n");
    }
    printf("closest %.6f\n", closest);
    return 0;
}
