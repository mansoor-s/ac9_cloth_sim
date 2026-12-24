// SPDX-License-Identifier: GPL-3.0-or-later
// AC9 quick cloth: from the garment as the solver has it to the engine's own order and lists (CPU).
#pragma once
#include "common.h"
#include <algorithm>
#include <atomic>
#include <cstdio>
#include <cstring>
#include <map>
#include <numeric>
#include <string>
#include <thread>
#include <vector>

struct In {                       // the garment, in the solver's own order
    int n, nt, ne, ns;
    const float* flat;            // n x 2, meters
    const int* piece;             // n
    const int* tri;               // nt x 3
    const float *pose, *area;     // nt x 4, nt
    const int* mat;               // nt
    const int* edge;              // ne x 4 (across, across, along, along)
    const float *hk, *hr;         // ne: hinge stiffness (N m), rest angle
    const int* spr;               // ns x 2: stitches; their points become one
    const void* sdf;              // cells x 4 halves (outward direction, distance), on either side
    int sx, sy, sz;
    float ox, oy, oz, cell;
    int capPR, capMM, capTT, capCN, agg;
};

template <class T> using Vec = std::vector<T>;
typedef std::pair<int, int> Range;

// f(i, s) for every i < n on several threads, each with its own copy of s
template <class S, class F> static void par(int n, const S& s, F f) {
    std::atomic<int> next{0};
    auto run = [&] { S mine(s); for (int i; (i = next++) < n;) f(i, mine); };
    const int k = std::min(n, (int)std::min(16u, std::thread::hardware_concurrency()));
    Vec<std::thread> t;
    try { for (int i = 1; i < k; i++) t.emplace_back(run); } catch (...) {}
    run();
    for (auto& x : t) x.join();
}

// halves a set of points along its longest direction until the parts have at most B, all of about the same size
static void split(const float* xy, Vec<int>& id, int a, int b, int B, Vec<Range>& out) {
    int k = (b - a + B - 1) / B;
    if (k <= 1) { if (b > a) out.push_back({a, b}); return; }
    double mx = 0, my = 0, xx = 0, xy2 = 0, yy = 0;
    for (int i = a; i < b; i++) { mx += xy[2 * id[i]]; my += xy[2 * id[i] + 1]; }
    mx /= b - a; my /= b - a;
    for (int i = a; i < b; i++) { double x = xy[2 * id[i]] - mx, y = xy[2 * id[i] + 1] - my; xx += x * x; xy2 += x * y; yy += y * y; }
    double th = .5 * atan2(2 * xy2, xx - yy), c = cos(th), s = sin(th);
    auto key = [&](int i) { return c * xy[2 * i] + s * xy[2 * i + 1]; };
    int m = a + (int)((long long)(b - a) * (k / 2) / k);
    std::nth_element(id.begin() + a, id.begin() + m, id.begin() + b, [&](int i, int j) { double u = key(i), v = key(j); return u != v ? u < v : i < j; });
    split(xy, id, a, m, B, out);
    split(xy, id, m, b, B, out);
}

struct Csr { Vec<int> off, val; };
static Csr group(int n, int m, int k, const int* v) {     // point -> rows of an m x k table (entries < 0 left out)
    Csr c; c.off.assign(n + 1, 0);
    for (int i = 0; i < m * k; i++) if (v[i] >= 0) c.off[v[i] + 1]++;
    for (int i = 0; i < n; i++) c.off[i + 1] += c.off[i];
    c.val.resize(c.off[n]);
    Vec<int> at(c.off.begin(), c.off.end() - 1);
    for (int i = 0; i < m * k; i++) if (v[i] >= 0) c.val[at[v[i]]++] = i / k;
    return c;
}
// Which of its two ends keeps each pair (a point of the patch, any point): rows of even length. own[i]: 0 the first, 1 the second
static int deal(const Vec<std::pair<int, int>>& s, Vec<u8>& own) {
    Vec<int> load(PV, 0);
    Vec<Vec<int>> of(PV);
    own.assign(s.size(), 0);
    for (size_t i = 0; i < s.size(); i++) if (s[i].second >= PV) load[s[i].first]++;
    for (size_t i = 0; i < s.size(); i++) if (s[i].second < PV) {
        const int a = s[i].first, b = s[i].second;
        own[i] = load[b] < load[a];
        load[own[i] ? b : a]++;
        of[a].push_back((int)i); of[b].push_back((int)i);
    }
    for (;;) {                                             // hand pairs on from a longest row to one that is two shorter
        const int m = *std::max_element(load.begin(), load.end());
        bool better = false;
        for (int r = 0; r < PV && !better; r++) {
            if (load[r] != m) continue;
            Vec<int> from(PV, -2), at{r};
            from[r] = -1;
            for (size_t h = 0; h < at.size() && !better; h++) for (int i : of[at[h]]) {
                const int a = at[h], b = s[i].first == a ? s[i].second : s[i].first;
                if ((own[i] ? s[i].second : s[i].first) != a || from[b] != -2) continue;
                from[b] = i; at.push_back(b);
                if (load[b] > m - 2) continue;
                load[r]--; load[b]++;
                for (int k = b; k != r;) { const int j = from[k]; own[j] ^= 1; k = s[j].first == k ? s[j].second : s[j].first; }
                better = true;
                break;
            }
            if (!better) return m;
        }
        if (!better) return m;
    }
}
template <class V> static void uniq(V& v) { std::sort(v.begin(), v.end()); v.erase(std::unique(v.begin(), v.end()), v.end()); }

struct Lists {                    // everything `build` makes, ready to be uploaded
    int n = 0, m = 0, N = 0, P = 0, M = 0, C = 0;
    Vec<int> slot;                // solver vertex -> engine slot
    Vec<int> rep;                 // engine slot -> a solver vertex, or -1
    Vec<Patch> pt; Vec<Near> nr;
    Vec<int> hid, nhid, hinOf;
    Vec<u32> tl, hl, nvtl, neel;
    Vec<ushort4> ts, hs;
    Vec<float4> tp; Vec<float> ta; Vec<float2> hr;
    Vec<u8> ce, ca1, pag; Vec<u16> inc, job;                    // the matrix rows' other ends (full entries, hinge-only entries); what comes in from other rows
    int we = 0, wa = 0, na = 0;                            // the longest rows; most coarse nodes around a patch
    Vec<float4> cw; Vec<uchar4> cq, ca, cl; Vec<int4> mid;
    Vec<uint4> tv; Vec<int> opp; Vec<int4> tc;
    Vec<int2> ng; Vec<int4> nl;   // per point its row of points next to it: that one, the corners across from the edge between them (-1: none)
    Vec<int2> gof; Vec<int> gn; Vec<u16> gm;               // which groups' triangles share corners
    Vec<Vec<int>> near, inGroup;  // patch -> patches it shares cloth with; patch -> groups of triangles with its points
    char err[256]{};
};

static bool build(const In& in, Lists& L) {
    auto fail = [&](const char* s) { snprintf(L.err, sizeof L.err, "%s", s); return false; };
    const int n = L.n = in.n;
    // ---- stitched points become one
    Vec<int> up(n);
    std::iota(up.begin(), up.end(), 0);
    auto root = [&](int i) { while (up[i] != i) i = up[i] = up[up[i]]; return i; };
    for (int i = 0; i < in.ns; i++) { int a = root(in.spr[2 * i]), b = root(in.spr[2 * i + 1]); if (a != b) up[std::max(a, b)] = std::min(a, b); }
    Vec<int> of(n), rep;
    for (int i = 0; i < n; i++) if (root(i) == i) { of[i] = (int)rep.size(); rep.push_back(i); }
    for (int i = 0; i < n; i++) of[i] = of[root(i)];
    const int m = L.m = (int)rep.size();
    Vec<float> xy(2 * (size_t)m);
    Vec<int> piece(m), tri(3 * (size_t)in.nt), hin(4 * (size_t)in.ne);
    for (int i = 0; i < m; i++) { xy[2 * i] = in.flat[2 * rep[i]]; xy[2 * i + 1] = in.flat[2 * rep[i] + 1]; piece[i] = in.piece[rep[i]]; }
    for (int i = 0; i < 3 * in.nt; i++) tri[i] = of[in.tri[i]];
    for (int i = 0; i < in.nt; i++) if (tri[3 * i] == tri[3 * i + 1] || tri[3 * i + 1] == tri[3 * i + 2] || tri[3 * i] == tri[3 * i + 2]) return fail("a stitch closes a triangle");
    for (int i = 0; i < in.ne; i++) {
        const int* e = in.edge + 4 * i;
        bool ok = e[0] >= 0 && e[1] >= 0 && in.hk[i] > 0;
        for (int k = 0; k < 4 && ok; k++) hin[4 * i + k] = of[e[k]];
        for (int k = 0; k < 6 && ok; k++) { static const int A[6] = {0, 0, 0, 1, 1, 2}, B[6] = {1, 2, 3, 2, 3, 3}; ok = hin[4 * i + A[k]] != hin[4 * i + B[k]]; }
        if (!ok) for (int k = 0; k < 4; k++) hin[4 * i + k] = -1;
    }
    // ---- order: pieces, coarse nodes, patches of 64, blocks of 16
    Vec<int> id(m);
    std::iota(id.begin(), id.end(), 0);
    std::stable_sort(id.begin(), id.end(), [&](int a, int b) { return piece[a] < piece[b]; });
    int AV = in.agg > 0 ? in.agg : 128;
    Vec<Range> nodes, parts;
    for (;; AV += PV) {
        nodes.clear();
        for (int a = 0; a < m;) { int b = a; while (b < m && piece[id[b]] == piece[id[a]]) b++; split(xy.data(), id, a, b, AV, nodes); a = b; }
        if ((int)nodes.size() <= CN) break;
        if (AV > m) return fail("too many pieces");
    }
    const int C = L.C = (int)nodes.size();
    Vec<int> node;                                         // patch -> coarse node
    for (int k = 0; k < C; k++) { split(xy.data(), id, nodes[k].first, nodes[k].second, PV, parts); node.resize(parts.size(), k); }
    Csr vt = group(m, in.nt, 3, tri.data()), vh = group(m, in.ne, 4, hin.data());
    struct Part { Range r; int node; Vec<int> halo, tri, hin; Vec<std::pair<int, int>> slots; };
    Vec<Vec<Part>> made(parts.size());
    std::atomic<bool> many{false};
    par((int)parts.size(), Vec<int>(m, -1), [&](int p, Vec<int>& loc) {
        Vec<Range> todo{parts[p]};
        while (!todo.empty() && !many) {
            Part q;
            const int a0 = todo.back().first, b0 = todo.back().second;
            q.r = todo.back(); q.node = node[p];
            todo.pop_back();
            for (int i = a0; i < b0; i++) {
                q.tri.insert(q.tri.end(), vt.val.begin() + vt.off[id[i]], vt.val.begin() + vt.off[id[i] + 1]);
                q.hin.insert(q.hin.end(), vh.val.begin() + vh.off[id[i]], vh.val.begin() + vh.off[id[i] + 1]);
            }
            uniq(q.tri); uniq(q.hin);
            Vec<Range> sub;
            split(xy.data(), id, a0, b0, SB, sub);
            for (int i = a0; i < b0; i++) loc[id[i]] = i - a0;
            for (int t : q.tri) for (int k = 0; k < 3; k++) if (loc[tri[3 * t + k]] < 0) q.halo.push_back(tri[3 * t + k]);
            for (int h : q.hin) for (int k = 0; k < 4; k++) if (loc[hin[4 * h + k]] < 0) q.halo.push_back(hin[4 * h + k]);
            uniq(q.halo);
            bool big = PV + q.halo.size() > 192;
            if (!big) {
                for (size_t i = 0; i < q.halo.size(); i++) loc[q.halo[i]] = PV + (int)i;
                auto pair = [&](int a, int b) { a = loc[a]; b = loc[b]; if (a > b) std::swap(a, b); if (a < PV) q.slots.push_back({a, b}); };
                for (int t : q.tri) { const int* v = &tri[3 * t]; pair(v[0], v[1]); pair(v[0], v[2]); pair(v[1], v[2]); }
                for (int h : q.hin) { const int* v = &hin[4 * h]; for (int a = 0; a < 4; a++) for (int b = a + 1; b < 4; b++) pair(v[a], v[b]); }
                uniq(q.slots);
                big = q.slots.size() > 640 || q.halo.size() > 128;
                for (int v : q.halo) loc[v] = -1;
            }
            for (int i = a0; i < b0; i++) loc[id[i]] = -1;
            if (!big) { made[p].push_back(std::move(q)); continue; }
            if (b0 - a0 < 2 * SB) { many = true; return; }       // a patch with too many neighbors is halved
            const int mid = a0 + ((b0 - a0) / SB + 1) / 2 * SB;
            todo.push_back({mid, b0}); todo.push_back({a0, mid});
        }
    });
    if (many) return fail("a point has too many neighbors");
    Vec<Part> D;
    parts.clear(); node.clear();
    for (auto& v : made) for (auto& q : v) { parts.push_back(q.r); node.push_back(q.node); D.push_back(std::move(q)); }
    const int P = L.P = (int)parts.size(), N = L.N = P * PV;
    L.rep.assign(N, -1); L.slot.assign(n, -1);
    Vec<int> at(m);
    for (int p = 0; p < P; p++) for (int i = parts[p].first; i < parts[p].second; i++) { at[id[i]] = p * PV + i - parts[p].first; L.rep[at[id[i]]] = rep[id[i]]; }
    for (int i = 0; i < n; i++) L.slot[i] = at[of[i]];
    // ---- coarse weights: each node's share spreads over the mesh for a few steps; the four largest stay
    Vec<Vec<int>> nb(m);
    for (int t = 0; t < in.nt; t++) for (int k = 0; k < 3; k++) { int a = tri[3 * t + k], b = tri[3 * t + (k + 1) % 3]; nb[a].push_back(b); nb[b].push_back(a); }
    for (auto& v : nb) uniq(v);
    Vec<int> nodeOf(m);
    for (int p = 0; p < P; p++) for (int i = parts[p].first; i < parts[p].second; i++) nodeOf[id[i]] = node[p];
    Vec<float> W((size_t)m * C, 0), W2((size_t)m * C);
    for (int i = 0; i < m; i++) W[(size_t)i * C + nodeOf[i]] = 1;
    const int steps = std::max(8, (int)lround(8 * sqrt(AV / 128.0)));
    for (int s = 0; s < steps; s++) {
        par((m + 255) / 256, 0, [&](int q, int) { for (int i = q * 256; i < std::min(m, (q + 1) * 256); i++) {
            float* o = &W2[(size_t)i * C];
            memcpy(o, &W[(size_t)i * C], C * sizeof(float));
            for (int j : nb[i]) { const float* w = &W[(size_t)j * C]; for (int c = 0; c < C; c++) o[c] += w[c]; }
            float k = 1.0f / (1 + nb[i].size());
            for (int c = 0; c < C; c++) o[c] *= k;
        } });
        W.swap(W2);
    }
    L.cw.assign(N, make_float4(0, 0, 0, 0)); L.cq.assign(N, make_uchar4(0, 0, 0, 0)); L.ca.assign(N, make_uchar4(0, 0, 0, 0));
    par((m + 255) / 256, 0, [&](int q, int) { for (int i = q * 256; i < std::min(m, (q + 1) * 256); i++) {
        const float* w = &W[(size_t)i * C];
        int c[4]; float v[4], s = 0;
        for (int k = 0; k < 4; k++) {
            c[k] = nodeOf[i]; v[k] = 0;
            for (int j = 0; j < C; j++) { bool used = false; for (int l = 0; l < k; l++) used |= c[l] == j; if (!used && w[j] > v[k]) { v[k] = w[j]; c[k] = j; } }
            s += v[k];
        }
        for (int k = 1; k < 4; k++) if (v[k] < .02f * s) { v[k] = 0; c[k] = c[0]; }
        s = v[0] + v[1] + v[2] + v[3];
        int w8[4], rest = 255;                             // in 1/255, that add up exactly
        for (int k = 3; k > 0; k--) rest -= w8[k] = (int)lround(255 * v[k] / s);
        w8[0] = rest;
        L.cw[at[i]] = make_float4(w8[0] / 255.0f, w8[1] / 255.0f, w8[2] / 255.0f, w8[3] / 255.0f);
        L.cq[at[i]] = make_uchar4((u8)w8[0], (u8)w8[1], (u8)w8[2], (u8)w8[3]);
        L.ca[at[i]] = make_uchar4((u8)c[0], (u8)c[1], (u8)c[2], (u8)c[3]);
    } });
    L.mid.resize(C);
    for (int c = 0; c < C; c++) {                          // four points around the node's middle
        const int a = nodes[c].first, b = nodes[c].second;
        float mx = 0, my = 0;
        for (int i = a; i < b; i++) { mx += xy[2 * id[i]] / (b - a); my += xy[2 * id[i] + 1] / (b - a); }
        Vec<int> v(id.begin() + a, id.begin() + b);
        auto far = [&](int i) { const float x = xy[2 * i] - mx, y = xy[2 * i + 1] - my; return x * x + y * y; };
        std::stable_sort(v.begin(), v.end(), [&](int i, int j) { return far(i) < far(j); });
        const int k = (int)v.size() - 1;
        L.mid[c] = make_int4(at[v[0]], at[v[std::min(k, 1)]], at[v[std::min(k, 2)]], at[v[std::min(k, 3)]]);
    }
    // ---- the patches' lists with local corners
    Vec<Lists> each(P);
    par(P, Vec<int>(m, -1), [&](int p, Vec<int>& loc) {
        const Part& q = D[p];
        Lists& O = each[p];
        O.pt.push_back(Patch{});
        Patch& r = O.pt[0];
        r.nHalo = (u16)q.halo.size(); r.nTri = (u16)q.tri.size(); r.nHin = (u16)q.hin.size();
        const int a0 = parts[p].first, no = r.nOwn = (u16)(parts[p].second - a0);
        for (int i = 0; i < no; i++) loc[id[a0 + i]] = i;
        for (int i = 0; i < r.nHalo; i++) { loc[q.halo[i]] = PV + i; O.hid.push_back(at[q.halo[i]]); }
        // the matrix has an entry for every pair of points in a triangle or a hinge. The pair across a hinge that no triangle
        // couples is the product of two vectors; all others are full. One end keeps the entry, the other one gets its share
        typedef std::pair<int, int> Two;
        auto two = [&](int a, int b) { a = loc[a]; b = loc[b]; if (a > b) std::swap(a, b); return Two(a, b); };
        std::map<Two, int> uses;                           // (>= 1000: not only across hinges)
        for (int t : q.tri) { const int* v = &tri[3 * t]; for (int k = 0; k < 3; k++) uses[two(v[k], v[(k + 1) % 3])] += 1000; }
        for (int h : q.hin) { const int* v = &hin[4 * h]; for (int a = 0; a < 4; a++) for (int b = a + 1; b < 4; b++) uses[two(v[a], v[b])] += a == 0 && b == 1 ? 1 : 1000; }
        Vec<Two> full, thin;
        Vec<int> of_;                                      // the thin ones' hinges
        for (auto& u : uses) if (u.first.first < PV && u.second >= 1000) full.push_back(u.first);
        for (size_t i = 0; i < q.hin.size(); i++) { const Two k = two(hin[4 * q.hin[i]], hin[4 * q.hin[i] + 1]); if (k.first < PV && uses[k] < 1000) { thin.push_back(k); of_.push_back((int)i); } }
        std::map<Two, u16> slot_;                          // entry (rows of PV, thin ones after 0x4000), 0x8000: kept by the second point
        Vec<u16> across(q.hin.size(), 0xffff);
        Vec<Vec<u16>> in_(PV);
        int width[2];
        for (int k = 0; k < 2; k++) {
            const Vec<Two>& s = k ? thin : full;
            Vec<u8> own;
            const int w = width[k] = s.empty() ? 0 : deal(s, own);
            Vec<u8>& col = k ? O.ca1 : O.ce;
            const size_t o = col.size();
            for (int j = 0; j < w; j++) for (int i = 0; i < PV; i++) col.push_back((u8)i);
            Vec<int> n(PV, 0);
            for (size_t i = 0; i < s.size(); i++) {
                const int a = own[i] ? s[i].second : s[i].first, b = own[i] ? s[i].first : s[i].second, e = n[a]++ * PV + a;
                col[o + e] = (u8)b;
                (k ? across[of_[i]] : slot_[s[i]]) = (u16)(e | (k ? 0x4000 : 0) | (own[i] ? 0x8000 : 0));
                if (b < PV) in_[b].push_back((u16)(e + (k ? width[0] * PV : 0)));
            }
        }
        r.we = (u8)width[0]; r.wa = (u8)width[1];
        O.we = std::max(O.we, width[0]); O.wa = std::max(O.wa, width[1]);
        size_t wi = 0;
        for (auto& v : in_) { std::sort(v.begin(), v.end()); wi = std::max(wi, v.size()); }
        r.wi = (u8)wi;
        for (size_t k = 0; k < wi; k++) for (int i = 0; i < PV; i++) O.inc.push_back(k < in_[i].size() ? in_[i][k] : 0xffff);
        auto slot = [&](int a, int b) -> u16 {
            const bool t = loc[a] > loc[b];
            const Two k = two(a, b);
            auto f = slot_.find(k);
            return f == slot_.end() ? (u16)0xffff : (u16)(f->second ^ (t ? 0x8000 : 0));
        };
        for (int t : q.tri) {
            const int* v = &tri[3 * t];
            const float* f = in.pose + 4 * t;
            O.tl.push_back(loc[v[0]] | loc[v[1]] << 8 | loc[v[2]] << 16 | (u32)in.mat[t] << 24);
            O.tp.push_back(make_float4(f[0], f[1], f[2], f[3])); O.ta.push_back(in.area[t]);
            O.ts.push_back(make_ushort4(slot(v[0], v[1]), slot(v[0], v[2]), slot(v[1], v[2]), 0));
        }
        for (size_t i = 0; i < q.hin.size(); i++) {
            const int h = q.hin[i], *v = &hin[4 * h];
            O.hl.push_back(loc[v[0]] | loc[v[1]] << 8 | loc[v[2]] << 16 | (u32)loc[v[3]] << 24);
            O.hr.push_back(make_float2(in.hk[h], in.hr[h])); O.hinOf.push_back(h);
            const u16 far = across[i] == 0xffff ? slot(v[0], v[1]) : (u16)(across[i] ^ (loc[v[0]] > loc[v[1]] ? 0x8000 : 0));
            O.hs.push_back(make_ushort4(far, slot(v[0], v[2]), slot(v[0], v[3]), slot(v[1], v[2])));
            O.hs.push_back(make_ushort4(slot(v[1], v[3]), slot(v[2], v[3]), 0, 0));
        }
        // coarse nodes around the patch, and each member's places among them
        Vec<int> ag;
        for (int i = 0; i < PV + r.nHalo; i++) {
            int g = i < no ? p * PV + i : (i < PV ? -1 : O.hid[i - PV]);
            if (g < 0) continue;
            const u8 c[4] = {L.ca[g].x, L.ca[g].y, L.ca[g].z, L.ca[g].w};
            for (int k = 0; k < 4; k++) ag.push_back(c[k]);
        }
        uniq(ag);
        if ((int)ag.size() > PA) { many = true; return; }
        r.nAgg = (u16)ag.size();
        for (int a : ag) O.pag.push_back((u8)a);
        while (O.pag.size() % 4) O.pag.push_back(0);
        for (int i = 0; i < PV + 192 - PV; i++) {
            int g = i < no ? p * PV + i : (i < PV || i >= PV + r.nHalo ? -1 : O.hid[i - PV]);
            uchar4 o = make_uchar4(0, 0, 0, 0);
            if (g >= 0) { auto f = [&](u8 c) { return (u8)(std::lower_bound(ag.begin(), ag.end(), (int)c) - ag.begin()); }; o = make_uchar4(f(L.ca[g].x), f(L.ca[g].y), f(L.ca[g].z), f(L.ca[g].w)); }
            O.cl.push_back(o);                             // 192 per patch
        }
        // the coarse matrix (its upper half) needs the products of these points' rows with these nodes
        O.na = std::max(O.na, (int)r.nAgg);
        {
            const uchar4* l = &O.cl[0];
            Vec<u32> has(192, 0);
            for (int i = 0; i < PV + r.nHalo; i++) {
                if (i >= no && i < PV) continue;
                const uchar4 w = L.cq[i < PV ? p * PV + i : O.hid[i - PV]];
                has[i] = (w.x ? 1u << l[i].x : 0) | (w.y ? 1u << l[i].y : 0) | (w.z ? 1u << l[i].z : 0) | (w.w ? 1u << l[i].w : 0);
            }
            Vec<u32> all(has);
            for (auto& u : uses) { all[u.first.first] |= has[u.first.second]; all[u.first.second] |= has[u.first.first]; }
            for (int i = 0; i < no; i++) {
                const u32 m = all[i];
                for (int J = 0; J < r.nAgg; J++) if ((m >> J & 1) && (has[i] & ((2u << J) - 1))) O.job.push_back((u16)(i | J << 8));
            }
        }
        r.nJob = (u16)O.job.size();
        for (int i = 0; i < no; i++) loc[id[a0 + i]] = -1;
        for (int v : q.halo) loc[v] = -1;
    });
    if (many) return fail("a patch touches too many coarse nodes");
    auto add = [](auto& a, const auto& b) { const int o = (int)a.size(); a.insert(a.end(), b.begin(), b.end()); return o; };
    for (const Lists& O : each) {
        Patch r = O.pt[0];
        r.halo = add(L.hid, O.hid); r.tri = add(L.tl, O.tl); r.hin = add(L.hl, O.hl); r.agg = add(L.pag, O.pag); r.job = add(L.job, O.job);
        r.ent = add(L.ce, O.ce) / PV; r.ent1 = add(L.ca1, O.ca1) / PV; r.inc = add(L.inc, O.inc) / PV;
        add(L.tp, O.tp); add(L.ta, O.ta); add(L.ts, O.ts); add(L.hr, O.hr); add(L.hinOf, O.hinOf); add(L.hs, O.hs); add(L.cl, O.cl);
        L.we = std::max(L.we, O.we); L.wa = std::max(L.wa, O.wa); L.na = std::max(L.na, O.na);
        L.pt.push_back(r);
    }
    // ---- the search's triangles: groups of 16 near each other in the pattern; every point and every edge belongs to one
    Vec<float> cen(2 * (size_t)in.nt);
    Vec<int> ti(in.nt);
    std::iota(ti.begin(), ti.end(), 0);
    for (int t = 0; t < in.nt; t++) for (int k = 0; k < 2; k++) cen[2 * t + k] = in.flat[2 * in.tri[3 * t] + k] + in.flat[2 * in.tri[3 * t + 1] + k] + in.flat[2 * in.tri[3 * t + 2] + k];
    std::stable_sort(ti.begin(), ti.end(), [&](int a, int b) { return in.piece[in.tri[3 * a]] < in.piece[in.tri[3 * b]]; });
    Vec<Range> grp;
    for (int a = 0; a < in.nt;) {
        int b = a;
        while (b < in.nt && in.piece[in.tri[3 * ti[b]]] == in.piece[in.tri[3 * ti[a]]]) b++;
        split(cen.data(), ti, a, b, MT, grp);
        a = b;
    }
    const int M = L.M = (int)grp.size();
    L.tv.assign((size_t)M * MT, make_uint4(0, 0, 0, 0));
    Vec<char> seen(m, 0);
    Vec<Vec<std::pair<int, int>>> eof(m);                  // smaller point -> (larger, owning triangle)
    Vec<u32> own(in.nt, 0);
    for (int g = 0; g < M; g++) for (int k = 0; k < MT; k++) {
        uint4& q = L.tv[(size_t)g * MT + k];
        if (grp[g].first + k >= grp[g].second) { q = L.tv[(size_t)g * MT]; q.w = ~0u; continue; }    // filled up with a copy that counts for nothing
        const int t = ti[grp[g].first + k], *v = &tri[3 * t];
        u32 f = 0;
        for (int a = 0; a < 3; a++) if (!seen[v[a]]) { seen[v[a]] = 1; f |= 1u << a; }
        for (int a = 0; a < 3; a++) {
            int x = std::min(v[a], v[(a + 1) % 3]), y = std::max(v[a], v[(a + 1) % 3]);
            bool had = false;
            for (auto& e : eof[x]) had |= e.first == y;
            if (!had) { eof[x].push_back({y, t}); f |= 8u << a; }
        }
        own[t] = f;
        q = make_uint4(at[v[0]], at[v[1]], at[v[2]], f);
    }
    Vec<int> place(in.nt);                                 // triangle -> its place in the groups
    for (int g = 0; g < M; g++) for (int k = grp[g].first; k < grp[g].second; k++) place[ti[k]] = g * MT + k - grp[g].first;
    Vec<std::map<int, Vec<u16>>> beside(M);
    par((M + 15) / 16, 0, [&](int q, int) { for (int g = q * 16; g < std::min(M, (q + 1) * 16); g++) {
        auto& with = beside[g];
        for (int k = grp[g].first; k < grp[g].second; k++) for (int a = 0; a < 3; a++) for (int i = vt.off[tri[3 * ti[k] + a]]; i < vt.off[tri[3 * ti[k] + a] + 1]; i++) {
            const int o = place[vt.val[i]];
            Vec<u16>& r = with.emplace(o / MT, Vec<u16>(MT, 0)).first->second;
            r[k - grp[g].first] |= (u16)(1u << o % MT);
        }
    } });
    for (auto& with : beside) {
        L.gof.push_back(make_int2((int)L.gn.size(), (int)with.size()));
        for (auto& w : with) { L.gn.push_back(w.first); L.gm.insert(L.gm.end(), w.second.begin(), w.second.end()); }
    }
    L.opp.assign((size_t)M * MT * 3, -1);
    for (int t = 0; t < in.nt; t++) for (int a = 0; a < 3; a++) {
        const int x = tri[3 * t + a], y = tri[3 * t + (a + 1) % 3];
        for (int i = vt.off[x]; i < vt.off[x + 1]; i++) {
            const int s = vt.val[i], *w = &tri[3 * s];
            if (s == t || (w[0] != y && w[1] != y && w[2] != y)) continue;
            for (int b = 0; b < 3; b++) if (w[b] != x && w[b] != y) L.opp[3 * (size_t)place[t] + a] = at[w[b]];
        }
    }
    L.ng.assign(N, make_int2(0, 0));
    for (int v = 0; v < m; v++) {
        const size_t a = L.nl.size();
        for (int i = vt.off[v]; i < vt.off[v + 1]; i++) for (int k = 0; k < 3; k++) {
            const int *w = &tri[3 * vt.val[i]], x = w[k], y = w[(k + 1) % 3];
            if (x != v && y != v) continue;
            const int o = at[x == v ? y : x], c = at[w[(k + 2) % 3]];
            size_t j = a;
            while (j < L.nl.size() && L.nl[j].x != o) j++;
            if (j == L.nl.size()) L.nl.push_back(make_int4(o, c, -1, 0));
            else L.nl[j].z = c;
        }
        L.ng[at[v]] = make_int2((int)a, (int)(L.nl.size() - a));
    }
    L.nl.resize(L.nl.size() + 4, make_int4(-1, -1, -1, 0));       // (it is read four at a time)
    L.near.resize(P); L.inGroup.resize(P);
    for (int p = 0; p < P; p++) { for (int i = 0; i < L.pt[p].nHalo; i++) L.near[p].push_back(L.hid[L.pt[p].halo + i] / PV); uniq(L.near[p]); }
    for (int g = 0; g < M; g++) for (int k = 0; k < MT; k++) { const uint4 q = L.tv[(size_t)g * MT + k]; for (u32 v : {q.x, q.y, q.z}) L.inGroup[v / PV].push_back(g); }
    for (auto& v : L.inGroup) uniq(v);
    // ---- pairs of triangles with a common corner: the search skips them, their pairs are a fixed list
    struct Pairs { Vec<int4> tc; Vec<std::pair<int, uint4>> nv, ne; };      // (home patch, corners)
    Vec<Pairs> some((M + 15) / 16);
    par((int)some.size(), Vec<int>(in.nt, -1), [&](int q, Vec<int>& mark) { for (int g = q * 16; g < std::min(M, (q + 1) * 16); g++) for (int k = grp[g].first; k < grp[g].second; k++) {
        const int t = ti[k], *v = &tri[3 * t];
        Pairs& o_ = some[q];
        mark[t] = t;
        for (int a = 0; a < 3; a++) for (int i = vt.off[v[a]]; i < vt.off[v[a] + 1]; i++) {
            const int s = vt.val[i], *w = &tri[3 * s];
            if (mark[s] == t) continue;
            mark[s] = t;
            {                                              // one common corner: the edge across from it can go through the other triangle
                int both = 0, o = 0;
                for (int b = 0; b < 3; b++) if (v[b] == w[0] || v[b] == w[1] || v[b] == w[2]) { both++; o = (b + 1) % 3; }
                if (both == 1 && (own[t] >> (3 + o) & 1)) o_.tc.push_back(make_int4(place[t], o, place[s], 0));
            }
            for (int b = 0; b < 3; b++) if (own[t] >> b & 1) if (v[b] != w[0] && v[b] != w[1] && v[b] != w[2])
                o_.nv.push_back({at[v[b]] / PV, make_uint4(at[v[b]], at[w[0]], at[w[1]], at[w[2]])});
            if (s < t) continue;
            for (int b = 0; b < 3; b++) if (own[t] >> (3 + b) & 1) for (int c = 0; c < 3; c++) if (own[s] >> (3 + c) & 1) {
                int a0 = v[b], a1 = v[(b + 1) % 3], b0 = w[c], b1 = w[(c + 1) % 3];
                if (a0 != b0 && a0 != b1 && a1 != b0 && a1 != b1) o_.ne.push_back({at[a0] / PV, make_uint4(at[a0], at[a1], at[b0], at[b1])});
            }
        }
    } });
    Vec<Vec<uint4>> nv(P), ne(P);                          // by home patch
    for (auto& q : some) {
        L.tc.insert(L.tc.end(), q.tc.begin(), q.tc.end());
        for (auto& x : q.nv) nv[x.first].push_back(x.second);
        for (auto& x : q.ne) ne[x.first].push_back(x.second);
    }
    {
        Vec<int> with(N, -1), as(N);                       // the last list each point was in, and where
        Near c{};
        auto flush = [&]() { if (c.nVT || c.nEE) L.nr.push_back(c); c = Near{}; c.hid = (int)L.nhid.size(); c.vt = (int)L.nvtl.size(); c.ee = (int)L.neel.size(); };
        auto add = [&](const uint4& q) -> u32 {
            const u32 v[4] = {q.x, q.y, q.z, q.w};
            int more = 0;
            for (int i = 0; i < 4; i++) more += with[v[i]] != c.hid;
            if (c.n + more > 255) flush();
            u32 o = 0;
            for (int i = 0; i < 4; i++) {
                if (with[v[i]] != c.hid) { with[v[i]] = c.hid; as[v[i]] = (int)c.n++; L.nhid.push_back((int)v[i]); }
                o |= (u32)as[v[i]] << (8 * i);
            }
            return o;
        };
        for (int p = 0; p < P; p++) {
            flush();
            for (auto& q : nv[p]) { const u32 o = add(q); L.nvtl.push_back(o); c.nVT++; }
            for (auto& q : ne[p]) { const u32 o = add(q); L.neel.push_back(o); c.nEE++; }
        }
        flush();
    }
    return true;
}
