// SPDX-License-Identifier: GPL-3.0-or-later
// AC9 quick cloth: cloth that is stuck through cloth when a simulation starts. Wherever an edge goes through a triangle, both
// are pushed the way that makes the crossing's outline shorter (Volino & Magnenat-Thalmann 2006), and the pairs around it
// are neither kept apart nor held back. Everywhere else the usual rules hold, so the crossings can only become fewer.
#pragma once
#include "geo.cuh"
#include "solve.cuh"

DV bool pierce(float3 a, float3 b, float3 p, float3 q, float3 r, float& t, float& u, float& v) {
    const float3 d = b - a, e1 = q - p, e2 = r - p, h = cross(d, e2), s = a - p, g = cross(s, e1);
    const float k = dot(e1, h);
    if (k == 0) return false;
    u = dot(s, h) / k; v = dot(d, g) / k; t = dot(e2, g) / k;
    return u >= 0 && v >= 0 && u + v <= 1 && t >= 0 && t <= 1;
}
DV float3 unit(float3 a) { const float l = len(a); return l > 1e-20f ? a * (1 / l) : f3(0, 0, 0); }

// edge i of triangle A against triangle B
DV void pierced(const Dev& d, const Cfg& c, int ta, int i, const u32* A, const u32* B) {
    const u32 ia = A[i], ib = A[i == 2 ? 0 : i + 1], io = A[i ? i - 1 : 2];
    const float3 a = f3(d.x[ia]), b = f3(d.x[ib]), p = f3(d.x[B[0]]), q = f3(d.x[B[1]]), r = f3(d.x[B[2]]);
    float t, u, v;
    if (!pierce(a, b, p, q, r, t, u, v)) return;
    atomicAdd(d.cnt + 7, 1);
    const float3 e = unit(b - a), N = unit(cross(q - p, r - p));
    float dn = dot(e, N);
    dn = fabsf(dn) < .1f ? (dn < 0 ? -.1f : .1f) : dn;
    float3 G = f3(0, 0, 0);
    for (int k = 0; k < 2; k++) {                          // the outline's two pieces that start here, one in each face at the edge
        const int o = k ? d.opp[3 * ta + i] : (int)io;
        if (o < 0) continue;
        float3 w = f3(d.x[o]) - a;
        w -= e * dot(w, e);
        float3 R = unit(cross(N, unit(cross(e, w))));
        if (dot(R, w) < 0) R = -R;
        G += R - N * (2 * dot(e, R) / dn);
    }
    G = unit(G);
    const u32 id[5] = {ia, ib, B[0], B[1], B[2]};
    const float W[5] = {1 - t, t, -(1 - u - v), -u, -v};
    for (int k = 0; k < 5; k++) {
        d.mark[id[k]] = 2;
        addF(d, id[k], G * (W[k] * c.tk * c.tmove));
        atomicAdd(d.us + id[k], (int)lrintf(fabsf(W[k]) * c.tk * 256));
    }
}
__global__ void kCross(const Dev d, const Cfg c) {         // the last search's triangle pairs, then those with one common corner
    const int W = gridDim.x * blockDim.x, t = blockIdx.x * blockDim.x + threadIdx.x, n = min(d.cnt[1], d.capTT);
    for (int k = t; k < n; k += W) {
        const int2 q = d.tt[k];
        const uint4 a = d.tv[q.x], b = d.tv[q.y];
        const u32 A[3] = {a.x, a.y, a.z}, B[3] = {b.x, b.y, b.z};
        for (int i = 0; i < 3; i++) { if (a.w >> (3 + i) & 1) pierced(d, c, q.x, i, A, B); if (b.w >> (3 + i) & 1) pierced(d, c, q.y, i, B, A); }
    }
    for (int k = t; k < d.nTC; k += W) {
        const int4 q = d.tc[k];                            // triangle, its edge across from the corner, the other triangle
        const uint4 a = d.tv[q.x], b = d.tv[q.z];
        const u32 A[3] = {a.x, a.y, a.z}, B[3] = {b.x, b.y, b.z};
        pierced(d, c, q.x, q.y, A, B);
    }
}
__global__ void kGrow(const Dev d) {                       // and the points next to them
    const int t = blockIdx.x * blockDim.x + threadIdx.x;
    if (t >= d.T) return;
    const uint4 q = d.tv[t];
    if (q.w == ~0u || (d.mark[q.x] != 2 && d.mark[q.y] != 2 && d.mark[q.z] != 2)) return;
    if (!d.mark[q.x]) d.mark[q.x] = 1;
    if (!d.mark[q.y]) d.mark[q.y] = 1;
    if (!d.mark[q.z]) d.mark[q.z] = 1;
}
