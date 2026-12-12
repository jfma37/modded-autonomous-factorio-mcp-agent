/* Core of splitsim.py in C (same model, same order of operations). Built by splitsim.py with gcc -O2 -shared -fPIC. */
#include <string.h>
#define MAXP 8
int sim(int n, const int *row, const int *ntg, const int *tg, const int *issplit, int rmin, int rmax,
        int nin, const int *in_node, const double *in_rate, int nout, const int *out_node, const double *out_dem,
        double T, double measure, double dt, double cap_items, double rate, double *q, double *got) {
    int steps = (int)(T / dt), mstart = (int)((T - measure) / dt);
    for (int i = 0; i < n; i++) q[i] = 0;
    for (int j = 0; j < nout; j++) got[j] = 0;
    double offer[4096], room[4096]; int nprop[4096], prop[4096][MAXP]; double pv[4096][MAXP];
    if (n > 4096) return -1;
    /* nodes come sorted by row: index range of each row */
    int rs[1024], re_[1024]; if (rmax - rmin + 2 > 1024) return -1;
    for (int r = 0; r < 1024; r++) { rs[r] = n; re_[r] = 0; }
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
    return 0;
}
