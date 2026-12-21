// Belt router for the v2 final assembly: A* over (tile, facing) states with surface belts and underground pairs.
// Build: g++ -O2 -shared -fPIC -o librouter.so router.cpp   (assemble.py builds it when missing)
// A state (x, y, f) means "an entity on tile (x, y) moves items towards direction f" (0 N, 1 E, 2 S, 3 W).
// From (p, f) the next entity stands on q = p + f: a belt facing f, left(f) or right(f), or an underground entrance facing f whose
// exit stands k tiles further (k = 2 .. reach) facing f. Costs follow PathFinder (negotiated congestion): surface tile cost
// (1 + hist) * (1 + pres * occupancy by other nets); an underground span costs its two end tiles, a fixed penalty, a small cost per tile
// passed under, and the congestion of the axis resource (two underground pairs of the same axis may not overlap on one line).
// blk bits: 1 surface blocked, 2 horizontal underground axis blocked, 4 vertical underground axis blocked.
// An exit stands at most `reach` tiles from its entrance (prototype max_distance), the rule of agent/tesi/underground.py.
// Returns the number of path entries, -1 no route, -2 out too small, -3 bad arguments. Threads may route at the same time.
#include <cstdint>
#include <cstring>
#include <climits>
#include <cmath>
#include <vector>
#include <queue>
#include <algorithm>

static const int DX[4] = {0, 1, 0, -1};
static const int DY[4] = {-1, 0, 1, 0};

struct Node { float f; int s; bool operator<(const Node& o) const { return f > o.f; } };

// Search buffers, one set per thread and reused between calls (STAMP/GEN spare clearing them).
struct Work {
    std::vector<float> G;
    std::vector<int32_t> PAR;
    std::vector<uint8_t> KIND, CLOSED;
    std::vector<uint32_t> STAMP;
    uint32_t GEN = 0;
};
// The tile of the underground entrance that leads to the exit state s (kind 1): one step from the parent, facing as the parent does.
static int entrance(const int32_t* PAR, int s, int W) {
    int p = PAR[s], pt = p / 4, pf = p % 4;
    return (pt / W + DY[pf]) * W + pt % W + DX[pf];
}
// Would an underground span from (ax, ay) to (bx, by) overlap one of this path's own spans on the same line (same axis, same row or column)?
// The fast search looks back 160 states and counts a span from the tile before its entrance; the exact one looks at the whole path.
template <bool exact>
static bool spanclash(const int32_t* PAR, const uint8_t* KIND, int s, int W, int ax, int ay, int bx, int by) {
    for (int i = 0; (exact || i < 160) && s >= 0; i++) {
        int p = PAR[s];
        if (p >= 0 && KIND[s] == 1) {
            int from = exact ? entrance(PAR, s, W) : p / 4;
            int px = from % W, py = from / W, sx = (s / 4) % W, sy = (s / 4) / W;
            if (py == sy && ay == by && ay == py && std::max(std::min(px, sx), std::min(ax, bx)) <= std::min(std::max(px, sx), std::max(ax, bx))) return true;
            if (px == sx && ax == bx && ax == px && std::max(std::min(py, sy), std::min(ay, by)) <= std::min(std::max(py, sy), std::max(ay, by))) return true;
        }
        s = p;
    }
    return false;
}
// Does the best path found so far to state s already stand on tile q? The fast search looks at the last 96 states (stops small spirals);
// the exact one looks at the whole path, underground entrances included.
template <bool exact>
static bool onpath(const int32_t* PAR, const uint8_t* KIND, int s, int q, int W) {
    for (int i = 0; (exact || i < 96) && s >= 0; i++) {
        if (s / 4 == q || (exact && KIND[s] == 1 && entrance(PAR, s, W) == q)) return true;
        s = PAR[s];
    }
    return false;
}
// No tile twice, and no two underground spans of one axis overlapping. path: (x, y, dir, kind) per entry, start to goal.
static bool clean(const std::vector<int32_t>& path, int W) {
    std::vector<int> tiles;
    for (size_t i = 0; i < path.size(); i += 4) tiles.push_back(path[i + 1] * W + path[i]);
    std::sort(tiles.begin(), tiles.end());
    if (std::adjacent_find(tiles.begin(), tiles.end()) != tiles.end()) return false;
    for (size_t i = 0; i < path.size(); i += 4) {
        if (path[i + 3] != 1) continue;
        for (size_t j = i + 8; j < path.size(); j += 4) {
            if (path[j + 3] != 1) continue;
            for (int axis = 0; axis < 2; axis++) {      // 0: both run along a row, 1: along a column
                int o = 1 - axis;
                if (path[i + o] != path[i + 4 + o] || path[j + o] != path[j + 4 + o] || path[i + o] != path[j + o]) continue;
                int lo = std::max(std::min(path[i + axis], path[i + 4 + axis]), std::min(path[j + axis], path[j + 4 + axis]));
                int hi = std::min(std::max(path[i + axis], path[i + 4 + axis]), std::max(path[j + axis], path[j + 4 + axis]));
                if (lo <= hi) return false;
            }
        }
    }
    return true;
}

template <bool exact>
static int search(Work& w, int W, int H, const uint8_t* blk, const int32_t* owner,
                     const int32_t* occS, const int32_t* occH, const int32_t* occV,
                     const float* hS, const float* hH, const float* hV,
                     int net, float pres, float turn_pen, float ug_pen, float ug_gap, float hw, float ucf,
                     int nstarts, const int32_t* starts, const float* start_cost,
                     int gx, int gy, int gdir, int bx0, int by0, int bx1, int by1, int reach,
                     std::vector<int32_t>& path, int max_exp) {
    size_t NS = (size_t)W * H * 4;
    if (w.G.size() != NS) { w.G.assign(NS, 0); w.PAR.assign(NS, -1); w.KIND.assign(NS, 0); w.CLOSED.assign(NS, 0); w.STAMP.assign(NS, 0); w.GEN = 0; }
    if (++w.GEN == 0) { std::fill(w.STAMP.begin(), w.STAMP.end(), 0); w.GEN = 1; }
    float* const G = w.G.data(); int32_t* const PAR = w.PAR.data(); uint32_t* const STAMP = w.STAMP.data();
    uint8_t* const KIND = w.KIND.data(); uint8_t* const CLOSED = w.CLOSED.data(); const uint32_t GEN = w.GEN;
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
        bool qOn = onpath<exact>(PAR, KIND, s, q, W);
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
            if (k < 2 || !sok(r) || onpath<exact>(PAR, KIND, s, r, W) || spanclash<exact>(PAR, KIND, s, W, qx, qy, rx, ry)) continue;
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
    path.clear();
    for (size_t i = rev.size(); i > 0; i -= 4) path.insert(path.end(), rev.begin() + (i - 4), rev.begin() + i);
    return (int)path.size() / 4;
}

extern "C" int route(int W, int H, const uint8_t* blk, const int32_t* owner,
                     const int32_t* occS, const int32_t* occH, const int32_t* occV,
                     const float* hS, const float* hH, const float* hV,
                     int net, float pres, float turn_pen, float ug_pen, float ug_gap, float hw, float ucf,
                     int nstarts, const int32_t* starts, const float* start_cost,
                     int gx, int gy, int gdir, int bx0, int by0, int bx1, int by1, int reach,
                     int32_t* out, int out_cap, int max_exp) {
    if (W <= 0 || H <= 0 || (long long)W * H > INT_MAX / 4 || nstarts < 0 || out_cap < 0 || reach < 0 || gdir < 0 || gdir > 3) return -3;
    for (int i = 0; i < nstarts; i++) if (starts[3 * i + 2] < 0 || starts[3 * i + 2] > 3) return -3;
    static thread_local Work w;
    std::vector<int32_t> path;
    // the fast search first; only a path that crosses itself is searched again with the exact (slower) checks
    for (int exact = 0; exact < 2; exact++) {
        auto run = exact ? search<true> : search<false>;
        int n = run(w, W, H, blk, owner, occS, occH, occV, hS, hH, hV, net, pres, turn_pen, ug_pen, ug_gap, hw, ucf,
                    nstarts, starts, start_cost, gx, gy, gdir, bx0, by0, bx1, by1, reach, path, max_exp);
        if (n < 0) return n;
        if (!clean(path, W)) continue;
        if (n * 4 > out_cap) return -2;
        std::copy(path.begin(), path.end(), out);
        return n;
    }
    return -1;
}
