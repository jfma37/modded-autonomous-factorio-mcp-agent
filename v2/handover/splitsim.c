/* Core of splitsim.py in C (same model, same order of operations). Built by splitsim.py with gcc -O2 -shared -fPIC. */
#include <stdlib.h>
#include <string.h>
#define MAXP 8
#define MAXN (1 << 20)   /* sanity limit on nodes and rows; the working arrays are on the heap */
/* 0 = done, -1 = bad arguments, -2 = out of memory. Nodes come sorted by row; a target stands one row below its source. */
int sim(int n, const int *row, const int *ntg, const int *tg, const int *issplit, int rmin, int rmax,
        int nin, const int *in_node, const double *in_rate, int nout, const int *out_node, const double *out_dem,
        double T, double measure, double dt, double cap_items, double rate, double *q, double *got) {
    if (n <= 0 || n > MAXN || nin < 0 || nin > n || nout < 0 || nout > n || rmax < rmin || (long long)rmax - rmin >= MAXN) return -1;
    if (!(dt > 0) || !(T > 0) || !(measure > 0) || !(T / dt < 1e9)) return -1;
    if (measure > T) measure = T;
    for (int i = 0; i < n; i++) {
        if (row[i] < rmin || row[i] > rmax || (i && row[i] < row[i - 1]) || ntg[i] < 0 || ntg[i] > 2) return -1;
        for (int a = 0; a < ntg[i]; a++) { int d = tg[2 * i + a]; if (d < 0 || d >= n || row[d] != row[i] + 1) return -1; }
    }
    for (int j = 0; j < nin; j++) if (in_node[j] < 0 || in_node[j] >= n) return -1;
    for (int j = 0; j < nout; j++) if (out_node[j] < 0 || out_node[j] >= n) return -1;
    int steps = (int)(T / dt), mstart = (int)((T - measure) / dt), nrows = rmax - rmin + 2;
    double *offer = malloc(n * sizeof *offer), *room = malloc(n * sizeof *room);
    int *nprop = malloc(n * sizeof *nprop), *rs = malloc(nrows * sizeof *rs), *re_ = malloc(nrows * sizeof *re_);
    int (*prop)[MAXP] = malloc(n * sizeof *prop);
    double (*pv)[MAXP] = malloc(n * sizeof *pv);
    int rc = -2;
    if (!offer || !room || !nprop || !prop || !pv || !rs || !re_) goto done;
    for (int i = 0; i < n; i++) q[i] = 0;
    for (int j = 0; j < nout; j++) got[j] = 0;
    /* index range of each row */
    for (int r = 0; r < nrows; r++) { rs[r] = n; re_[r] = 0; }
    for (int i = 0; i < n; i++) { int r = row[i] - rmin; if (i < rs[r]) rs[r] = i; if (i + 1 > re_[r]) re_[r] = i + 1; }
    for (int k = 0; k < steps; k++) {
        for (int j = 0; j < nout; j++) {
            int t = out_node[j]; double take = q[t]; if (take > out_dem[j] * dt) take = out_dem[j] * dt; if (take > rate * dt) take = rate * dt;
            q[t] -= take; if (k >= mstart) got[j] += take;
        }
        for (int r = rmax - 1; r >= rmin; r--) {
            for (int i = rs[r - rmin]; i < re_[r - rmin]; i++) if (ntg[i]) {
                offer[i] = q[i] < rate * dt ? q[i] : rate * dt;
                for (int a = 0; a < ntg[i]; a++) { int d = tg[2 * i + a]; double rm = cap_items - q[d], lim = rate * dt * (issplit[d] ? 2 : 1); room[d] = rm < lim ? rm : lim; }
            }
            for (int it = 0; it < 6; it++) {
                int any = 0;
                for (int i = rs[r + 1 - rmin]; i < re_[r + 1 - rmin]; i++) nprop[i] = 0;
                for (int i = rs[r - rmin]; i < re_[r - rmin]; i++) if (ntg[i] && offer[i] > 1e-12) {
                    int live[2], nl = 0;
                    for (int a = 0; a < ntg[i]; a++) if (room[tg[2 * i + a]] > 1e-12) live[nl++] = tg[2 * i + a];
                    for (int a = 0; a < nl; a++) { int d = live[a]; if (nprop[d] < MAXP) { prop[d][nprop[d]] = i; pv[d][nprop[d]] = offer[i] / nl; nprop[d]++; any = 1; } }
                }
                if (!any) break;
                for (int d = rs[r + 1 - rmin]; d < re_[r + 1 - rmin]; d++) if (nprop[d]) {
                    double want = 0, give[MAXP]; for (int p = 0; p < nprop[d]; p++) want += pv[d][p];
                    if (want <= room[d] + 1e-12) for (int p = 0; p < nprop[d]; p++) give[p] = pv[d][p];
                    else {
                        int left[MAXP], nleft = nprop[d]; double rm = room[d];
                        for (int p = 0; p < nprop[d]; p++) { left[p] = 1; give[p] = 0; }
                        while (nleft) {
                            double share = rm / nleft; int small = 0;
                            for (int p = 0; p < nprop[d]; p++) if (left[p] && pv[d][p] <= share) { give[p] = pv[d][p]; rm -= pv[d][p]; left[p] = 0; nleft--; small = 1; }
                            if (!small) { for (int p = 0; p < nprop[d]; p++) if (left[p]) give[p] = share; break; }
                        }
                    }
                    for (int p = 0; p < nprop[d]; p++) { int s = prop[d][p]; q[s] -= give[p]; q[d] += give[p]; room[d] -= give[p]; offer[s] -= give[p]; }
                }
            }
        }
        for (int j = 0; j < nin; j++) { int t = in_node[j]; double add = in_rate[j] * dt, rm = cap_items - q[t]; if (add > rm) add = rm; q[t] += add; }
    }
    for (int j = 0; j < nout; j++) got[j] /= measure;
    rc = 0;
done:
    free(offer); free(room); free(nprop); free(prop); free(pv); free(rs); free(re_);
    return rc;
}
