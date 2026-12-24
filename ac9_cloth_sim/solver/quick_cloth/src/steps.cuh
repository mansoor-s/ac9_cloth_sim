// SPDX-License-Identifier: GPL-3.0-or-later
// AC9 quick cloth: from the solve's step to a safe one. No point may cross the plane between it and any cloth near it; it
// first slides along the plane in its way, and what is still too long is cut.
#pragma once
#include "geo.cuh"
#include "solve.cuh"

__global__ void kPull(const Dev d, const Pull* q, const int n, const int on) {      // the hand's and the pins' springs, set or taken off
    const int t = blockIdx.x * blockDim.x + threadIdx.x;
    if (t >= n) return;
    const Pull p = q[t];
    d.att[p.i] = on ? make_float4(p.ax, p.ay, p.az, p.k) : make_float4(0, 0, 0, 0);
    d.atts[p.i] = on ? make_float4(p.sx, p.sy, p.sz, 0) : make_float4(0, 0, 0, 0);
    d.pf[p.i / PV] = on;
}

DV float blockMax(float m) {                               // blocks of 64
    __shared__ float S[2];
    m = warpMax(m);
    if ((threadIdx.x & 31) == 0) S[threadIdx.x >> 5] = m;
    __syncthreads();
    return fmaxf(S[0], S[1]);
}

// The solve's step, kept out of the body. From here on a point stays inside the ball that has this step as a diameter: every
// part of the step that slides along planes in its way ends there. The search takes a larger ball, around this step and `more`
// further ones like it, and finds the pairs that can meet in all of them; those (more < 0) stay inside it
__global__ void kMove(const Dev d, const Cfg c, const int more) {
    const int p = d.act[blockIdx.x], i = p * PV + threadIdx.x;
    const float4 xw = d.x[i];
    // The solution: the last one plus the iterations' steps, and then the best along the last one (less its part along those
    // steps). Without that, what a short solve gets wrong would do work on the cloth and keep it in motion. The cloth's speed
    // weighs more in this than its energy: else one bad contact would slow down all that moves
    float e = d.sc[S0], a = d.sc[S1];
    for (int k = 0; k < c.its; k++) {
        const float pq = d.sc[2 * k + 1], s = d.sc[ST + k];
        e -= over(d.sc[2 * k], pq) * s; a -= over(s * s, pq);
    }
    const float ga = a > .01f * d.sc[S1] ? clampf(e / (a + SWAY * d.sc[S2]), -1, 1) : 0;
    float3 v = f3(d.dl[i]) * (1 + ga);
    for (int k = 0; k < c.its; k++) {
        const float pq = d.sc[2 * k + 1];
        v += pOf(d.p[(size_t)k * d.N + i]) * ((over(d.sc[2 * k], pq) - ga * over(d.sc[ST + k], pq)) * (1 / VS));
    }
    const uint4 G = d.G[i];
    if (d.u[i].w > 0) v = f3(d.r[i]);                      // (blocked in the last step)
    else if (__uint_as_float(G.w) > -.5f && d.pn[i].y == 0) {
        // On the body, the way towards it and away from it is made exact: what is missing there is many times the cloth's weight
        // to the friction that holds it
        const int k = c.its - 1;
        const float3 r = f3(d.r[i]) - f3(d.q[i]) * over(d.sc[2 * k], d.sc[2 * k + 1]);        // what is left to do
        const float2 a = un(G.x), b = un(G.y), e = un(G.z);
        float3 n;
        body(d, f3(xw), 1.0f, n);
        v += n * (dot(n, r) * len2(f3(a.x * n.x, a.y * n.x + b.x * n.y, b.y * n.x + e.x * n.y + e.y * n.z)));
    }
    if (xw.w <= 0) v = f3(0, 0, 0);
    else if (!(len2(v) < 1e6f)) { v = f3(0, 0, 0); atomicAdd(&d.tally->bad, 1); }        // not a number: the solve failed
    d.dl[i] = f4(v * fmin2(1, .02f / fmax2(len(v), 1e-9f)), 0);
    const float most = d.mt[1];
    float l = len(v);
    if (l > 0) { v = v * fmax2(0, 1 - c.dry / (l * (1 + l * l * c.fade))); l = len(v); }
    if (!(l < most)) { v = l < 1e30f ? v * (most / l) : f3(0, 0, 0); l = len(v); }
    if (l > 0) {
        float3 n;
        const float s = body(d, f3(xw), l, n), e = s + dot(n, v), lo = fmin2(s, .2f * c.rad);
        if (s < 1 && e < lo) v += n * (lo - e);
    }
    if (more >= 0) {
        const float n = .5f * (more + 1);
        d.mid[i] = f4(f3(xw) + v * n, xw.w > 0 ? len(v) * (n + .25f * more) + (more ? c.slack : 2e-6f) : 0);
    } else {                                               // no further than the ball that has this step as a diameter fits into the old one
        const float4 m = d.mid[i];
        const float3 D = f3(xw) - f3(m);
        const float a = fmax2(m.w * m.w - len2(D), 0), b = dot(D, v) + m.w * len(v);
        if (b > a) v = v * (a / b);
    }
    d.R[i] = f4(v, 0);
    d.x0[i] = xw;
    if (threadIdx.x == 0) d.pc[p] = 0;
    if (blockIdx.x == 0 && threadIdx.x < 2) d.cnt[8 + threadIdx.x] = 0;
}

// Every pair gets a plane between its two sides; a step may use up to `relax` of the way to it. x: the four corners, the
// first k on side A (n points to A). a: how far each corner may go towards the plane, v: how far it wants to go. Where no
// plane fits in between (as good as touching, and rounding hides which side is which) none of the four may move.
DV bool divide(const Cfg& c, const float3* x, const float3* s, int k, float3 n, float gap0, float* a, float* v) {
    float hi = 1e30f, lo = -1e30f, da = 0, db = 0;
    for (int i = 0; i < 4; i++) {
        a[i] = dot(n, x[i]); v[i] = dot(n, s[i]) * (i < k ? -1.0f : 1.0f);
        if (i < k) { hi = fmin2(hi, a[i]); da = fmax2(da, v[i]); } else { lo = fmax2(lo, a[i]); db = fmax2(db, v[i]); }
    }
    if (!(hi - lo > .3f * gap0) || !(gap0 > 2e-8f)) { for (int i = 0; i < 4; i++) { a[i] = 0; v[i] = 1; } return true; }
    const float g = fmin2(hi - lo, gap0) - c.dfloor;
    if (da + db <= c.relax * g) return false;
    if (g <= 0) { for (int i = 0; i < 4; i++) a[i] = 0; return true; }        // (nearly) touching: nothing may come closer
    const float l = clampf(db / (da + db), .05f, .95f), ga = c.relax * (1 - l) * g, gb = c.relax * l * g;
    for (int i = 0; i < 4; i++) a[i] = i < k ? (a[i] - hi) + ga : (lo - a[i]) + gb;
    return true;
}
DV bool plane(const Dev& d, const Cfg& c, const float3* s, uint4 q, bool ee, float* a, float* v, float3& n, float& l) {        // s: how the corners want to move
    const float3 o = f3(d.x[q.x]), x[4] = {f3(0, 0, 0), f3(d.x[q.y]) - o, f3(d.x[q.z]) - o, f3(d.x[q.w]) - o};
    float u, w;
    float3 b;
    if (ee) {
        edgeEdge(x[0], x[1], x[2], x[3], u, w);
        n = x[1] * u - (x[2] + (x[3] - x[2]) * w);
    } else {
        b = triBary(x[1], x[2], x[3], x[0]);
        n = -(x[1] * b.x + x[2] * b.y + x[3] * b.z);
    }
    l = len(n);
    if (l < 1e-4f) {
        // Very close, that difference is mostly rounding; but it stands upright on every edge the nearest places are inside of
        float3 m = n;
        if (ee) {
            const float3 e = x[1], f = x[3] - x[2], g = cross(e, f);
            const bool in = u > 0 && u < 1, jn = w > 0 && w < 1;
            if (in && jn && len2(g) > 1e-4f * len2(e) * len2(f)) m = dot(g, n) < 0 ? -g : g;
            else { if (in) m = off(m, e); if (jn) m = off(m, f); }
        } else {
            const float3 e = x[2] - x[1], f = x[3] - x[1];
            if (b.x > 0 && b.y > 0 && b.z > 0) { m = cross(e, f); if (dot(m, n) < 0) m = -m; }
            else if (b.x > 0 && b.y > 0) m = off(m, e);
            else if (b.x > 0 && b.z > 0) m = off(m, f);
            else if (b.y > 0 && b.z > 0) m = off(m, f - e);
        }
        const float k = len(m);
        n = k > 0 ? m * (1 / k) : f3(0, 0, 1);
    } else n = n * (1 / l);
    return divide(c, x, s, ee ? 2 : 1, n, l, a, v);
}

// Each point's tightest plane. The first time all of the search's pairs are looked at, and those that can meet in this step
// make a short list for all that follows
template <bool first> __global__ void kTight(const Dev d, const Cfg c) {
    const int W = gridDim.x * blockDim.x, t = blockIdx.x * blockDim.x + threadIdx.x, l0 = threadIdx.x & 31;
    for (int ee = 0; ee < 2; ee++) {
        const int n = min(d.cnt[(first ? 2 : 8) + ee], d.capPR);
        const uint4* P = first ? (ee ? d.pe : d.pv) : (ee ? d.ke : d.kv);
        for (int i = ee ? (t + W / 2) % W : t; i - l0 < n; i += W) {     // (the edges with other threads than the points: each waits a while for what it reads)
            bool stay = false;
            uint4 q = make_uint4(0, 0, 0, 0);
            if (i < n) {
                q = P[i];
                const float3 s[4] = {f3(d.R[q.x]), f3(d.R[q.y]), f3(d.R[q.z]), f3(d.R[q.w])};
                float a[4], v[4], l;
                float3 m;
                stay = plane(d, c, s, q, ee, a, v, m, l);
                if (stay) {
                    const u32 id[4] = {q.x, q.y, q.z, q.w};
                    for (int k = 0; k < 4; k++) if (v[k] > a[k]) atomicMin(d.tw + id[k], (u64)__float_as_uint(fmax2(a[k], 0) / v[k]) << 32 | (u32)(i << 1 | ee));
                } else if (first) {                        // however they slide, no corner gets further from here than it wants to go
                    const float A = ee ? fmax2(len2(s[0]), len2(s[1])) : len2(s[0]), B = ee ? fmax2(len2(s[2]), len2(s[3])) : fmax2(len2(s[1]), fmax2(len2(s[2]), len2(s[3])));
                    stay = c.relax * (l - 3 * c.dfloor) < sqrtf(A) + sqrtf(B);
                }
            }
            if (!first) continue;
            int all, mine = ahead(stay, all);
            if (!all) continue;
            mine += __shfl_sync(~0u, l0 == 0 ? atomicAdd(d.cnt + 8 + ee, all) : 0, 0);
            if (stay) (ee ? d.ke : d.kv)[mine] = q;
        }
    }
}

// Each point's step along the plane in its way (first: that is one of the search's pairs, not of the short list); into d.dx
__global__ void kSlide(const Dev d, const Cfg c, const bool first) {
    const int p = d.act[blockIdx.x], i = p * PV + threadIdx.x;
    const u64 k = d.tw[i];
    float3 o = f3(d.R[i]);
    if (k != ~0ull) {
        const bool ee = k & 1;
        const uint4 q = (first ? (ee ? d.pe : d.pv) : (ee ? d.ke : d.kv))[(u32)k >> 1];
        const u32 id[4] = {q.x, q.y, q.z, q.w};
        const float3 s[4] = {f3(d.R[q.x]), f3(d.R[q.y]), f3(d.R[q.z]), f3(d.R[q.w])};
        float a[4], v[4], l;
        float3 n;
        plane(d, c, s, q, ee, a, v, n, l);
        for (int j = 0; j < 4; j++) if ((int)id[j] == i) {
            const float to = l < c.dfloor * 1.5f ? -.25f * c.dfloor : a[j] * .98f;        // touching: a little apart
            const float e = (j < (ee ? 2 : 1) ? -dot(n, o) : dot(n, o)) - to;
            o += n * (j < (ee ? 2 : 1) ? e : -e);
        }
        d.tw[i] = ~0ull;
    }
    d.dx[i] = f4(o, 0);
}

__global__ void kTrunc(const Dev d, const Cfg c) {
    const int W = gridDim.x * blockDim.x, t = blockIdx.x * blockDim.x + threadIdx.x;
    for (int ee = 0; ee < 2; ee++) {
        const int n = min(d.cnt[8 + ee], d.capPR);
        const uint4* P = ee ? d.ke : d.kv;
        for (int i = ee ? (t + W / 2) % W : t; i < n; i += W) {
            const uint4 q = P[i];
            const u32 id[4] = {q.x, q.y, q.z, q.w};
            const float3 s[4] = {f3(d.dx[q.x]), f3(d.dx[q.y]), f3(d.dx[q.z]), f3(d.dx[q.w])};
            float a[4], v[4], l;
            float3 m;
            if (!plane(d, c, s, q, ee, a, v, m, l)) continue;
            for (int k = 0; k < 4; k++) if (v[k] > a[k]) atomicMin(d.tr + id[k], __float_as_uint(fmax2(a[k], 0) / v[k]));
        }
    }
}

// the safe step, and what is left of it for the next round; after the last one the move made, and the body's hold that follows a slip
template <bool last> __global__ void kApply(const Dev d, const Cfg c, const bool first) {
    const int p = d.act[blockIdx.x], i = p * PV + threadIdx.x;
    float4 xw = d.x[i];
    const float3 x0 = f3(d.x0[i]);
    float3 R = f3(d.R[i]), q = f3(d.dx[i]);
    const bool stop = *d.mt == 0;                          // the search found too much: nobody moves now, but all keep their speed
    float k = stop ? 0 : 1, late = 0;
    if (d.tr[i] != ONE) { k *= __uint_as_float(d.tr[i]); d.tr[i] = ONE; }
    q = q * k;
    const float3 D = (f3(xw) - x0 - R) * .5f;              // from the middle of the way from the start to where it wants to go
    const float A = len2(q), B = dot(D, q), w = .5f * len(f3(xw) + R - x0) + 2e-6f, C = len2(D) - w * w;
    if (A > 0 && xw.w > 0) {
        if (A + 2 * B + C > 0) q = q * (C >= 0 ? 0.0f : clampf((-B + sqrtf(fmaxf(B * B - A * C, 0.0f))) / A * 0.9999f, 0, 1));
        xw = f4(f3(xw) + q, xw.w);
        d.x[i] = xw;
        R -= q;
        if (!first) late = len(q);
        if (!last) d.R[i] = f4(R, 0);
    }
    if (!first) { late = warpSum(late); if ((threadIdx.x & 31) == 0 && late > 0) atomicAdd(&d.tally->late, late); }
    if (!last) return;
    if (i == p * PV && blockIdx.x == 0) {                  // the contacts were this solve's
        d.tally->ncon = max(d.tally->ncon, d.cnt[5]);
        d.cnt[6] = d.cnt[5]; d.cnt[5] = 0; d.sc[S1] = 0;
    }
    float3 u = f3(0, 0, 0);
    if (xw.w > 0) {
        const float3 x = f3(xw);
        u = x - x0;
        const float P = __uint_as_float(d.G[i].w);         // how deep it was in this solve; -1: not on the body
        float4 a = d.fa[i];
        float3 n;
        const float pen = c.rad - body(d, x, c.rad, n);
        if (P < -.5f && a.w < 0) a.w = 0;                  // (let go: new after that)
        if (pen > 0) {
            float N = P > -.5f ? P - dot(n, f3(d.dl[i])) : 0;        // what presses, as solved (see touch)
            if (a.w != 0) N = a.w + NEW * (N - a.w);
            if (N == 0) N = 1e-12f;
            float3 at = x;
            if (a.w != 0) {
                float3 r = x - f3(a);
                r -= n * dot(n, r);
                const float L = len(r), hold = c.bmu * clampf(N, 0, 2 * c.rad);
                at = L > hold ? f3(a) + r * (1 - hold / L) : f3(a);
            }
            d.fa[i] = f4(at, N);
        } else if (d.fa[i].w != 0) d.fa[i].w = 0;
    }
    if (stop) u = f3(d.u[i]);
    const float3 way = u + R;                              // where it wanted to go
    // Went less than a third of that: the next solve counts it as held (see kAssemble). Else it would let the cloth around it
    // come along, substep after substep, with something that is jammed
    const bool held = xw.w > 0 && !stop && len2(way) > 1e-6f * c.mtrav * c.mtrav && len2(u) < .1f * len2(way);
    d.u[i] = f4(u, held ? 1.0f : 0.0f);
    if (held) d.dl[i] = f4(f3(0, 0, 0), 0);
    const float gone = len(u), far = blockMax(gone), all = warpSum(gone);
    if (threadIdx.x == 0 && far > d.rest[p]) d.rest[p] = far;
    if ((threadIdx.x & 31) == 0 && all > 0) atomicAdd(&d.tally->way, all);
}

// ---- sleep ----------------------------------------------------------------------------------------------------------------

__global__ void kAwake(const Dev d, const u8* on, const bool all) {        // patches that sleep are held (their masses' sign is turned)
    const int i = blockIdx.x * PV + threadIdx.x;
    float4 x = d.x[i];
    const bool a = on[blockIdx.x];
    if (all || !a || x.w < 0) d.mid[i] = f4(f3(x), 0);
    if (x.w == 0 || (x.w > 0) == a) return;
    x.w = -x.w;
    d.x[i] = d.x0[i] = x;
    d.u[i] = d.q[i] = d.R[i] = d.dx[i] = d.dl[i] = make_float4(0, 0, 0, 0);
    d.z[i] = make_uint4(0, 0, 0, 0);
    for (int k = 0; k < ITS; k++) d.p[(size_t)k * d.N + i] = make_uint2(0, 0);
    d.tr[i] = ONE; d.tw[i] = ~0ull;
}
DV float apart(const Dev& d, uint4 q, bool ee) {           // a pair's distance now
    const float3 a = f3(d.x[q.x]), b = f3(d.x[q.y]), c = f3(d.x[q.z]), e = f3(d.x[q.w]);
    if (!ee) { const float3 w = triBary(b, c, e, a); return len(a - (b * w.x + c * w.y + e * w.z)); }
    float s, t;
    edgeEdge(a, b, c, e, s, t);
    return len((a + (b - a) * s) - (c + (e - c) * t));
}
__global__ void kGap(const Dev d) {                        // (tests: the smallest distance of all pairs, into d.gap)
    const int W = gridDim.x * blockDim.x, t = blockIdx.x * blockDim.x + threadIdx.x;
    float m = 1;
    for (int ee = 0; ee < 2; ee++) for (int i = t; i < min(d.cnt[2 + ee], d.capPR); i += W) m = fmin2(m, apart(d, (ee ? d.pe : d.pv)[i], ee));
    atomicMin((u32*)d.gap, __float_as_uint(m));
}
// What a moving patch touches must not sleep; nor what it has touched since the frame began: what lay on it may be left in the air
__global__ void kWake(const Dev d, const float near_, const float fast) {
    const int W = gridDim.x * blockDim.x, t = blockIdx.x * blockDim.x + threadIdx.x;
    for (int i = t; i < d.P * d.P; i += W) if (d.met[i] && d.last[i % d.P] > fast) d.wake[i / d.P] = 1;
    for (int ee = 0; ee < 2; ee++) {
        const int n = min(d.cnt[2 + ee], d.capPR);
        const uint4* P = ee ? d.pe : d.pv;
        for (int i = t; i < n; i += W) {
            const uint4 q = P[i];
            const int v[4] = {(int)(q.x >> 6), (int)(q.y >> 6), (int)(q.z >> 6), (int)(q.w >> 6)};
            float m = 0;
            for (int k = 0; k < 4; k++) m = fmax2(m, d.last[v[k]]);
            if (m > fast && fmin2(fmin2(d.last[v[0]], d.last[v[1]]), fmin2(d.last[v[2]], d.last[v[3]])) < 0 && apart(d, q, ee) < near_)
                for (int k = 0; k < 4; k++) if (d.last[v[k]] < 0) d.wake[v[k]] = 1;
        }
    }
}
