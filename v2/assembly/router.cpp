// Belt router for the v2 final assembly: A* over (tile, facing) states with surface belts and underground pairs.
// Build: g++ -O2 -shared -fPIC -o librouter.so router.cpp   (assemble.py builds it when missing)
// A state (x, y, f) means "an entity on tile (x, y) moves items towards direction f" (0 N, 1 E, 2 S, 3 W).
// From (p, f) the next entity stands on q = p + f: a belt facing f, left(f) or right(f), or an underground entrance facing f whose
// exit stands k tiles further (k = 2 .. reach) facing f. Costs follow PathFinder (negotiated congestion): surface tile cost
// (1 + hist) * (1 + pres * occupancy by other nets); an underground span costs its two end tiles, a fixed penalty, a small cost per tile
// passed under, and the congestion of the axis resource (two underground pairs of the same axis may not overlap on one line).
// blk bits: 1 surface blocked, 2 horizontal underground axis blocked, 4 vertical underground axis blocked.
#include <cstdint>
#include <cstring>
#include <cmath>
#include <vector>
#include <queue>
#include <algorithm>

static const int DX[4] = {0, 1, 0, -1};
static const int DY[4] = {-1, 0, 1, 0};

struct Node { float f; int s; bool operator<(const Node& o) const { return f > o.f; } };

static std::vector<float> G;
static std::vector<int32_t> PAR;
static std::vector<uint8_t> KIND, CLOSED;
static std::vector<uint32_t> STAMP;
static uint32_t GEN = 0;
// Would an underground span from (ax, ay) to (bx, by) overlap one of this path's own spans on the same line (same axis, same row or column)?
static bool spanclash(int s, int W, int ax, int ay, int bx, int by) {
    for (int i = 0; i < 160 && s >= 0; i++) {
        int p = PAR[s];
        if (p >= 0 && KIND[s] == 1) {
            int px = (p / 4) % W, py = (p / 4) / W, sx = (s / 4) % W, sy = (s / 4) / W;
            if (py == sy && ay == by && ay == py && std::max(std::min(px, sx), std::min(ax, bx)) <= std::min(std::max(px, sx), std::max(ax, bx))) return true;
            if (px == sx && ax == bx && ax == px && std::max(std::min(py, sy), std::min(ay, by)) <= std::min(std::max(py, sy), std::max(ay, by))) return true;
        }
        s = p;
    }
    return false;
}
// Does the best path found so far to state s already stand on tile q (within its last 96 states)? Stops small spirals that cross the path itself.
static bool onpath(int s, int q) {
    for (int i = 0; i < 96 && s >= 0; i++) { if (s / 4 == q) return true; s = PAR[s]; }
    return false;
}

extern "C" int route(int W, int H, const uint8_t* blk, const int32_t* owner,
                     const int32_t* occS, const int32_t* occH, const int32_t* occV,
                     const float* hS, const float* hH, const float* hV,
                     int net, float pres, float turn_pen, float ug_pen, float ug_gap, float hw, float ucf,
                     int nstarts, const int32_t* starts, const float* start_cost,
                     int gx, int gy, int gdir, int bx0, int by0, int bx1, int by1, int reach,
                     int32_t* out, int out_cap, int max_exp) {
    size_t NS = (size_t)W * H * 4;
    if (G.size() != NS) { G.assign(NS, 0); PAR.assign(NS, -1); KIND.assign(NS, 0); CLOSED.assign(NS, 0); STAMP.assign(NS, 0); GEN = 0; }
    GEN++;
    if (GEN == 0) { std::fill(STAMP.begin(), STAMP.end(), 0); GEN = 1; }
    auto inb = [&](int x, int y) { return x >= bx0 && y >= by0 && x <= bx1 && y <= by1 && x >= 0 && y >= 0 && x < W && y < H; };
    auto sok = [&](int t) { return !(blk[t] & 1) && (owner[t] < 0 || owner[t] == net); };
    auto cS = [&](int t) { return (1.0f + hS[t]) * (1.0f + pres * (float)occS[t]); };
    auto hcost = [&](int x, int y) { return hw * (float)(std::abs(x - gx) + std::abs(y - gy)); };
    std::priority_queue<Node> open;
    for (int i = 0; i < nstarts; i++) {
        int x = starts[3 * i], y = starts[3 * i + 1], f = starts[3 * i + 2];
        if (!inb(x, y)) continue;
        int t = y * W + x; if (!sok(t)) continue;
        int s = t * 4 + f; float g = start_cost[i] + cS(t);
        if (STAMP[s] != GEN || g < G[s]) { STAMP[s] = GEN; G[s] = g; PAR[s] = -1; KIND[s] = 0; CLOSED[s] = 0; open.push({g + hcost(x, y), s}); }
    }
    int goal = -1, exp = 0;
    while (!open.empty()) {
        Node nd = open.top(); open.pop();
        int s = nd.s;
        if (CLOSED[s] && STAMP[s] == GEN) continue;
        CLOSED[s] = 1;
        int t = s / 4, f = s % 4, x = t % W, y = t / W;
        if (x == gx && y == gy && f == gdir) { goal = s; break; }
        if (++exp > max_exp) break;
        float g0 = G[s];
        int qx = x + DX[f], qy = y + DY[f];
        if (!inb(qx, qy)) continue;
        int q = qy * W + qx;
        if (!sok(q)) continue;
        float cq = cS(q);
        bool qOn = onpath(s, q);
        // surface belt at q
        for (int k = -1; k <= 1 && !qOn; k++) {
            int g2 = (f + k + 4) % 4; int s2 = q * 4 + g2;
            float ng = g0 + cq + (k ? turn_pen : 0.0f);
            if (STAMP[s2] != GEN) { STAMP[s2] = GEN; CLOSED[s2] = 0; G[s2] = INFINITY; }
            if (!CLOSED[s2] && ng < G[s2]) { G[s2] = ng; PAR[s2] = s; KIND[s2] = 0; open.push({ng + hcost(qx, qy), s2}); }
        }
        // underground pair: entrance at q facing f, exit at q + k*f facing f
        const uint8_t axbit = (f == 1 || f == 3) ? 2 : 4;
        const int32_t* occU = (f == 1 || f == 3) ? occH : occV;
        const float* hU = (f == 1 || f == 3) ? hH : hV;
        if (qOn || (blk[q] & axbit)) continue;
        float ucost = hU[q] + pres * ucf * (float)occU[q];
        for (int k = 1; k <= reach; k++) {
            int rx = qx + DX[f] * k, ry = qy + DY[f] * k;
            if (!inb(rx, ry)) break;
            int r = ry * W + rx;
            if (blk[r] & axbit) break;
            ucost += hU[r] + pres * ucf * (float)occU[r];
            if (k < 2 || !sok(r) || onpath(s, r) || spanclash(s, W, qx, qy, rx, ry)) continue;
            int s2 = r * 4 + f;
            float ng = g0 + cq + cS(r) + ug_pen + ug_gap * (float)(k - 1) + ucost;
            if (STAMP[s2] != GEN) { STAMP[s2] = GEN; CLOSED[s2] = 0; G[s2] = INFINITY; }
            if (!CLOSED[s2] && ng < G[s2]) { G[s2] = ng; PAR[s2] = s; KIND[s2] = 1; open.push({ng + hcost(rx, ry), s2}); }
        }
    }
    if (goal < 0) return -1;
    // walk back: list of (x, y, dir, kind) with kind 0 belt / start, 1 underground entrance, 2 underground exit
    std::vector<int32_t> rev;
    int s = goal;
    while (s >= 0) {
        int t = s / 4, f = s % 4, x = t % W, y = t / W;
        if (KIND[s] == 1) {
            rev.insert(rev.end(), {x, y, f, 2});
            int p = PAR[s]; int pt = p / 4, pf = p % 4; int ex = pt % W + DX[pf], ey = pt / W + DY[pf];
            rev.insert(rev.end(), {ex, ey, f, 1});
        } else rev.insert(rev.end(), {x, y, f, 0});
        s = PAR[s];
    }
    int n = (int)rev.size() / 4;
    if (n * 4 > out_cap) return -2;
    for (int i = 0; i < n; i++) for (int j = 0; j < 4; j++) out[4 * i + j] = rev[4 * (n - 1 - i) + j];
    return n;
}
