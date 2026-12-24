// SPDX-License-Identifier: GPL-3.0-or-later
// AC9 quick cloth: the search for cloth near cloth. Groups of 16 triangles -> triangle pairs -> vertex-triangle and
// edge-edge pairs closer than `reach`. Each point and each edge belongs to one of its triangles, so every pair comes up
// once; triangles with a common corner are left to a fixed list. Only features with a common point are left out.
#pragma once
#include "geo.cuh"

DV float3 lower(float4 a) { return f3(a.x - a.w, a.y - a.w, a.z - a.w); }
DV float3 upper(float4 a) { return f3(a.x + a.w, a.y + a.w, a.z + a.w); }
DV int before(u32 m) { return __popc(m & ((1u << (threadIdx.x & 31)) - 1)); }        // lanes in m ahead of this one
DV int ahead(int n, int& all) {                          // the warp's sum of n, and its part ahead of this lane
    int s = n;
    for (int o = 1; o < 32; o <<= 1) { const int v = __shfl_up_sync(~0u, s, o); if ((int)(threadIdx.x & 31) >= o) s += v; }
    all = __shfl_sync(~0u, s, 31);
    return s - n;
}

// ---- boxes ------------------------------------------------------------------------------------------------------------
// A box is two corners of three times 20 bits (cells of 4 um; what lies outside the grid counts as at its edge), a guard bit
// above each: subtracting a corner from another one leaves the guards of the directions in which it is not beyond that.
constexpr u32 TOP = (1u << 20) - 1;
constexpr u64 GUARD = 1ull << 20 | 1ull << 41 | 1ull << 62;
DV u64 corner(float3 a) { return (u64)(u32)a.x | (u64)(u32)a.y << 21 | (u64)(u32)a.z << 42; }
DV float3 cells(const Dev& d, float3 a) { a = (a - d.go) * d.gs; return f3(clampf(a.x, 0, TOP), clampf(a.y, 0, TOP), clampf(a.z, 0, TOP)); }
DV uint4 box(float3 lo, float3 hi) { const u64 a = corner(lo), b = corner(hi) | GUARD; return make_uint4((u32)a, (u32)(a >> 32), (u32)b, (u32)(b >> 32)); }
DV u64 low(uint4 a) { return (u64)a.y << 32 | a.x; }
DV u64 high(uint4 a) { return (u64)a.w << 32 | a.z; }
DV bool meet(uint4 a, uint4 b) { return ((high(a) - low(b)) & (high(b) - low(a)) & GUARD) == GUARD; }

// Every point stays inside a ball around the middle of its step (d.mid) in this substep. Boxes hold all places its corners can get to
__global__ void kBoxes(const Dev d, const float reach) { // blocks of 128: 8 groups
    __shared__ float S[6][4];
    const int l = threadIdx.x, t = blockIdx.x * 128 + l;
    if (t < 4) d.cnt[t] = 0;
    float3 lo = f3(1e30f, 1e30f, 1e30f), hi = -lo;
    if (t < d.T) {
        const uint4 q = d.tv[t];
        const float4 a = d.mid[q.x], b = d.mid[q.y], c = d.mid[q.z];
        const float r = .5f * reach + 1e-6f;
        lo = cells(d, vmin(lower(a), vmin(lower(b), lower(c))) - f3(r, r, r)); hi = cells(d, vmax(upper(a), vmax(upper(b), upper(c))) + f3(r, r, r));
        d.tb[t] = q.w == ~0u ? box(f3(TOP, TOP, TOP), f3(0, 0, 0)) : box(lo, hi);        // (a group's filling meets nothing)
    }
    for (int o = 8; o; o >>= 1) {
        lo = vmin(lo, f3(__shfl_xor_sync(~0u, lo.x, o), __shfl_xor_sync(~0u, lo.y, o), __shfl_xor_sync(~0u, lo.z, o)));
        hi = vmax(hi, f3(__shfl_xor_sync(~0u, hi.x, o), __shfl_xor_sync(~0u, hi.y, o), __shfl_xor_sync(~0u, hi.z, o)));
    }
    if ((t & 15) == 0 && t < d.T) d.mb[t >> 4] = box(lo, hi);
    // the space all of them take up
    lo = vmin(lo, f3(__shfl_xor_sync(~0u, lo.x, 16), __shfl_xor_sync(~0u, lo.y, 16), __shfl_xor_sync(~0u, lo.z, 16)));
    hi = vmax(hi, f3(__shfl_xor_sync(~0u, hi.x, 16), __shfl_xor_sync(~0u, hi.y, 16), __shfl_xor_sync(~0u, hi.z, 16)));
    if ((l & 31) == 0) { const int w = l >> 5; S[0][w] = lo.x; S[1][w] = lo.y; S[2][w] = lo.z; S[3][w] = hi.x; S[4][w] = hi.y; S[5][w] = hi.z; }
    __syncthreads();
    if (l < 3) atomicMin(d.grid + l, (int)fminf(fminf(S[l][0], S[l][1]), fminf(S[l][2], S[l][3])));
    else if (l < 6) atomicMax(d.grid + l, (int)fmaxf(fmaxf(S[l][0], S[l][1]), fmaxf(S[l][2], S[l][3])));
}

// ---- pairs of groups: each with half of the others, going round. The boxes, now with 9 bits over the space in use, are all in
// shared memory (big: there are too many for that)
extern __shared__ uint2 boxes[];
constexpr int BIG = 7000;                                // more groups than this do not fit
constexpr u32 G9 = 1u << 9 | 1u << 19 | 1u << 29, ACT = 1u << 30;
DV uint2 coarser(const Dev& d, int i, float3 o, float3 k) {
    const uint4 b = d.mb[i];
    const u64 a = low(b), c = high(b);
    auto f = [&](u64 v, int s, float o, float k) { return (u32)(((float)((u32)(v >> s) & TOP) - o) * k); };
    return make_uint2(f(a, 0, o.x, k.x) | f(a, 21, o.y, k.y) << 10 | f(a, 42, o.z, k.z) << 20,
                      f(c, 0, o.x, k.x) | f(c, 21, o.y, k.y) << 10 | f(c, 42, o.z, k.z) << 20 | G9 | (d.mact[i] ? ACT : 0));
}
template <bool big> __global__ void kGroups(const Dev d) {
    __shared__ int found, base;
    const int M = d.M, t = blockIdx.x * blockDim.x + threadIdx.x, i = t % M, ch = t / M, share = gridDim.x * blockDim.x / M;
    const int* g = d.grid;
    const float3 o = f3((float)g[0], (float)g[1], (float)g[2]), k = f3(511.0f / (g[3] - g[0] + 1), 511.0f / (g[4] - g[1] + 1), 511.0f / (g[5] - g[2] + 1));
    if (!big) for (int j = threadIdx.x; j < M; j += blockDim.x) boxes[j] = coarser(d, j, o, k);
    if (threadIdx.x == 0) found = 0;
    const uint2 a = coarser(d, i, o, k);
    const int all = (M + 1) / 2 + (M % 2 == 0 && i < M / 2), S = (M / 2 + share) / share;
    int from = ch * S, to = ch < share ? min(from + S, all) : 0;
    __syncthreads();
    for (int s = 0; s < S; s += 64) {
        u32 hit[2] = {0, 0};
#pragma unroll
        for (int h = 0; h < 2; h++) {
            const int e = min(from + 32, to);
            u32 bit = 1;
            for (int n = from; n < e; n++, bit += bit) {
                const u32 j = (u32)(i + n);
                const uint2 b = big ? coarser(d, min(j, j - M), o, k) : boxes[min(j, j - M)];
                const u32 x = a.y - b.x, y = b.y - a.x;
                if ((~((x & y) | ((x | y) & ACT)) & (G9 | ACT)) == 0) hit[h] |= bit;
            }
            from += 32;
        }
        int all_, mine = ahead(__popc(hit[0]) + __popc(hit[1]), all_);
        if (all_) mine += __shfl_sync(~0u, (threadIdx.x & 31) == 0 ? atomicAdd(&found, all_) : 0, 0);
        __syncthreads();
        if (threadIdx.x == 0) { base = found ? atomicAdd(d.cnt, found) : 0; found = 0; }
        __syncthreads();
        mine += base;
#pragma unroll
        for (int h = 0; h < 2; h++) for (u32 m = hit[h]; m; m &= m - 1) {
            const u32 j = (u32)(i + from - 64 + 32 * h + __ffs(m) - 1);
            if (mine < d.capMM) d.mm[mine] = make_int2(i, (int)min(j, j - M));
            mine++;
        }
        __syncthreads();
    }
}

// ---- pairs of triangles without a common corner; a warp per pair of groups. Those of the group with fewer triangles near the
// other one are passed round, two at a time
__global__ void kTriPairs(const Dev d) {
    const int l = threadIdx.x & 31, h = l >> 4, k16 = l & 15, W = gridDim.x * (blockDim.x >> 5);
    const int n = min(d.cnt[0], d.capMM);
    for (int k = blockIdx.x * (blockDim.x >> 5) + (threadIdx.x >> 5); k < n; k += W) {
        const int2 mp = d.mm[k];
        const uint4 b = d.tb[(h ? mp.y : mp.x) * MT + k16];
        const u32 m = __ballot_sync(~0u, meet(b, d.mb[h ? mp.x : mp.y])), ma = m & 0xffff, mb = m >> 16;
        if (!ma || !mb) continue;
        const bool turn = __popc(ma) < __popc(mb);         // the first group's are passed round
        const int rows = turn ? mp.y : mp.x, cols = turn ? mp.x : mp.y, at = turn ? 16 : 0;
        const uint4 a = make_uint4(__shfl_sync(~0u, b.x, at + k16), __shfl_sync(~0u, b.y, at + k16), __shfl_sync(~0u, b.z, at + k16), __shfl_sync(~0u, b.w, at + k16));
        // which ones have a corner in common with this lane's
        const int2 near = d.gof[rows];
        u32 not_ = 0;
        for (int i = 0; i < near.y; i += 32) {
            const u32 f = __ballot_sync(~0u, i + l < near.y && d.gn[near.x + i + l] == cols);
            if (f) { not_ = d.gm[(size_t)(near.x + i + __ffs(f) - 1) * MT + k16]; break; }
        }
        if (mp.x == mp.y) not_ |= (2u << k16) - 1;         // (each pair once)
        if (!((turn ? mb : ma) >> k16 & 1)) not_ = 0xffff;
        u32 hit = 0;
        for (u32 c = turn ? ma : mb; c;) {
            const int c1 = __ffs(c) - 1;
            c &= c - 1;
            const int c2 = c ? __ffs(c) - 1 : c1;
            c &= c - 1;
            const int s = h ? c2 : c1, f = (at ^ 16) + s;
            const uint4 e = make_uint4(__shfl_sync(~0u, b.x, f), __shfl_sync(~0u, b.y, f), __shfl_sync(~0u, b.z, f), __shfl_sync(~0u, b.w, f));
            if (meet(a, e) && !(h && c2 == c1)) hit |= 1u << s;
        }
        hit &= ~not_;
        int all, mine = ahead(__popc(hit), all);
        if (!all) continue;
        mine += __shfl_sync(~0u, l == 0 ? atomicAdd(d.cnt + 1, all) : 0, 0);
        for (; hit; hit &= hit - 1, mine++) if (mine < d.capTT) d.tt[mine] = make_int2(rows * MT + k16, cols * MT + __ffs(hit) - 1);
    }
}

// ---- pairs of features. A block takes one pair of triangles per thread, then shares out all their pairs of points and
// triangles, edges and edges
DV bool stuck(const Dev& d, u32 a, u32 b, u32 c, u32 e) { return d.tangled && d.mark[a] && d.mark[b] && d.mark[c] && d.mark[e]; }

__global__ void kFeatures(const Dev d, const float reach) {
    constexpr int B = 128;
    __shared__ float X[4][6][B];
    __shared__ u32 I[6][B];
    __shared__ u16 V[6 * B], E[9 * B];                   // pair | point or edges << 8
    __shared__ int nv, ne;
    __shared__ int2 base;
    const int t = threadIdx.x, l = t & 31, n = min(d.cnt[1], d.capTT);
    for (int k = blockIdx.x * B; k < n; k += gridDim.x * B) {
        if (t == 0) nv = ne = 0;
        __syncthreads();
        u32 mv = 0, me = 0;
        if (k + t < n) {
            const int2 q = d.tt[k + t];
            const uint4 a = d.tv[q.x], b = d.tv[q.y];
            const u32 v[6] = {a.x, a.y, a.z, b.x, b.y, b.z};
#pragma unroll
            for (int i = 0; i < 6; i++) { const float4 p = d.mid[v[i]]; X[0][i][t] = p.x; X[1][i][t] = p.y; X[2][i][t] = p.z; X[3][i][t] = p.w; I[i][t] = v[i]; }
            const u32 ea = a.w >> 3 & 7, eb = b.w >> 3 & 7;
            mv = (a.w & 7) | (b.w & 7) << 3;
            me = (ea & 1 ? eb : 0) | (ea & 2 ? eb << 3 : 0) | (ea & 4 ? eb << 6 : 0);
        }
        int av, ae, iv = ahead(__popc(mv), av), ie = ahead(__popc(me), ae);
        int bv = 0, be = 0;
        if (l == 0) { bv = atomicAdd(&nv, av); be = atomicAdd(&ne, ae); }
        iv += __shfl_sync(~0u, bv, 0); ie += __shfl_sync(~0u, be, 0);
        for (; mv; mv &= mv - 1) V[iv++] = (u16)(t | (__ffs(mv) - 1) << 8);
        for (; me; me &= me - 1) E[ie++] = (u16)(t | (__ffs(me) - 1) << 8);
        __syncthreads();
        const int cv = nv, ce = ne;
        auto P = [&](int i, int p) { return f3(X[0][i][p], X[1][i][p], X[2][i][p]); };
        auto R = [&](int i, int p) { return X[3][i][p]; };
        u32 hv = 0, he = 0;
        for (int i = t, bit = 1; i < cv; i += B, bit += bit) {
            const int f = V[i], p = f & 255, a = f >> 8, o = a < 3 ? 3 : 0;
            const float3 v = P(a, p), x = P(o, p), y = P(o + 1, p), z = P(o + 2, p), w = triBary(x, y, z, v);
            const float r = reach + R(a, p) + fmax2(R(o, p), fmax2(R(o + 1, p), R(o + 2, p)));
            if (len2(v - (x * w.x + y * w.y + z * w.z)) < r * r) hv |= bit;
        }
        for (int i = t, bit = 1; i < ce; i += B, bit += bit) {
            const int f = E[i], p = f & 255, a = (f >> 8) / 3, b = 3 + (f >> 8) % 3, a1 = a == 2 ? 0 : a + 1, b1 = b == 5 ? 3 : b + 1;
            const float3 x = P(a, p), y = P(a1, p), z = P(b, p), w = P(b1, p);
            float s, u;
            edgeEdge(x, y, z, w, s, u);
            const float r = reach + fmax2(R(a, p), R(a1, p)) + fmax2(R(b, p), R(b1, p));
            if (len2((x + (y - x) * s) - (z + (w - z) * u)) < r * r) he |= bit;
        }
        if (d.tangled) {
            for (int i = t, bit = 1; i < cv; i += B, bit += bit) { const int f = V[i], p = f & 255, a = f >> 8, o = a < 3 ? 3 : 0; if (stuck(d, I[a][p], I[o][p], I[o + 1][p], I[o + 2][p])) hv &= ~bit; }
            for (int i = t, bit = 1; i < ce; i += B, bit += bit) { const int f = E[i], p = f & 255, a = (f >> 8) / 3, b = 3 + (f >> 8) % 3; if (stuck(d, I[a][p], I[a == 2 ? 0 : a + 1][p], I[b][p], I[b == 5 ? 3 : b + 1][p])) he &= ~bit; }
        }
        __syncthreads();
        if (t == 0) nv = ne = 0;
        __syncthreads();
        iv = ahead(__popc(hv), av); ie = ahead(__popc(he), ae);
        bv = be = 0;
        if (l == 0) { bv = atomicAdd(&nv, av); be = atomicAdd(&ne, ae); }
        iv += __shfl_sync(~0u, bv, 0); ie += __shfl_sync(~0u, be, 0);
        __syncthreads();
        if (t == 0) { const u64 o = atomicAdd((u64*)(d.cnt + 2), (u64)(u32)ne << 32 | (u32)nv); base = make_int2((int)(u32)o, (int)(o >> 32)); }
        __syncthreads();
        iv += base.x; ie += base.y;
        for (; hv; hv &= hv - 1, iv++) if (iv < d.capPR) {
            const int f = V[t + B * (__ffs(hv) - 1)], p = f & 255, a = f >> 8, o = a < 3 ? 3 : 0;
            d.pv[iv] = make_uint4(I[a][p], I[o][p], I[o + 1][p], I[o + 2][p]);
        }
        for (; he; he &= he - 1, ie++) if (ie < d.capPR) {
            const int f = E[t + B * (__ffs(he) - 1)], p = f & 255, a = (f >> 8) / 3, b = 3 + (f >> 8) % 3;
            d.pe[ie] = make_uint4(I[a][p], I[a == 2 ? 0 : a + 1][p], I[b][p], I[b == 5 ? 3 : b + 1][p]);
        }
        __syncthreads();
    }
}

// features of triangles with a common corner, that a sharp fold can bring together: a fixed list
__global__ void kNear(const Dev d, const float reach) {
    __shared__ float X[4][256];
    const Near q = d.nr[blockIdx.x];
    const int t = threadIdx.x, B = blockDim.x;
    for (int i = t; i < q.n; i += B) { const float4 a = d.mid[d.nhid[q.hid + i]]; X[0][i] = a.x; X[1][i] = a.y; X[2][i] = a.z; X[3][i] = a.w; }
    __syncthreads();
    auto P = [&](int i) { return f3(X[0][i], X[1][i], X[2][i]); };
    const int* id = d.nhid + q.hid;
    for (int k = t; k < q.nVT; k += B) {
        const u32 l = d.nvtl[q.vt + k];
        const int i = l & 255, a = l >> 8 & 255, b = l >> 16 & 255, c = l >> 24;
        const float3 v = P(i), x = P(a), y = P(b), z = P(c), w = triBary(x, y, z, v);
        const float s = len2(v - (x * w.x + y * w.y + z * w.z)), r = reach + X[3][i] + fmax2(X[3][a], fmax2(X[3][b], X[3][c]));
        if (s >= r * r || stuck(d, id[i], id[a], id[b], id[c])) continue;
        const int e = atomicAdd(d.cnt + 2, 1);
        if (e < d.capPR) d.pv[e] = make_uint4(id[i], id[a], id[b], id[c]);
    }
    for (int k = t; k < q.nEE; k += B) {
        const u32 l = d.neel[q.ee + k];
        const int a = l & 255, b = l >> 8 & 255, c = l >> 16 & 255, e = l >> 24;
        const float3 x = P(a), y = P(b), z = P(c), w = P(e);
        float s, r;
        edgeEdge(x, y, z, w, s, r);
        const float o = len2((x + (y - x) * s) - (z + (w - z) * r)), m = reach + fmax2(X[3][a], X[3][b]) + fmax2(X[3][c], X[3][e]);
        if (o >= m * m || stuck(d, id[a], id[b], id[c], id[e])) continue;
        const int i = atomicAdd(d.cnt + 3, 1);
        if (i < d.capPR) d.pe[i] = make_uint4(id[a], id[b], id[c], id[e]);
    }
}

// after an overflow nobody moves in this step, and the next steps are shorter
__global__ void kSearched(const Dev d, const float most) {
    const int over = d.cnt[0] > d.capMM || d.cnt[1] > d.capTT || d.cnt[2] > d.capPR || d.cnt[3] > d.capPR;
    d.mt[0] = over ? 0 : 1;
    d.mt[1] = over ? fmax2(.5f * d.mt[1], .05f * most) : fmin2(1.1f * d.mt[1], most);
    Tally& a = *d.tally;
    a.over += over; a.nvt = max(a.nvt, d.cnt[2]); a.nee = max(a.nee, d.cnt[3]);
    for (int i = 0; i < 6; i++) d.grid[i] = i < 3 ? (int)TOP : 0;
}
