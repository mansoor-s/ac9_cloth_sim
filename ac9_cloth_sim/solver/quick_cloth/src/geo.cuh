// SPDX-License-Identifier: GPL-3.0-or-later
// AC9 quick cloth: closest points, the body's distance grid, a patch's points in shared memory.
#pragma once
#include "common.h"

// ---- geometry ---------------------------------------------------------------------------------------------------------

HD float dprod(float a, float b, float c, float d) {      // a b - c d without cancellation
    float w = c * d, e = fmaf(-c, d, w), r = fmaf(a, b, -w);
    return r + e;
}

DV float3 off(float3 n, float3 e) { return n - e * (dot(n, e) / fmax2(len2(e), 1e-20f)); }        // without its part along e
DV float3 triBary(float3 a, float3 b, float3 c, float3 p) {       // closest point of a triangle, as weights
    float3 ab = b - a, ac = c - a, ap = p - a;
    float d1 = dot(ab, ap), d2 = dot(ac, ap);
    if (d1 <= 0 && d2 <= 0) return f3(1, 0, 0);
    float3 bp = p - b;
    float d3 = dot(ab, bp), d4 = dot(ac, bp);
    if (d3 >= 0 && d4 <= d3) return f3(0, 1, 0);
    float3 cp = p - c;
    float d5 = dot(ab, cp), d6 = dot(ac, cp);
    if (d6 >= 0 && d5 <= d6) return f3(0, 0, 1);
    float vc = d1 * d4 - d3 * d2;
    if (vc <= 0 && d1 >= 0 && d3 <= 0) { float v = d1 / (d1 - d3); return f3(1 - v, v, 0); }
    float vb = d5 * d2 - d1 * d6;
    if (vb <= 0 && d2 >= 0 && d6 <= 0) { float w = d2 / (d2 - d6); return f3(1 - w, 0, w); }
    float va = d3 * d6 - d5 * d4;
    if (va <= 0 && d4 - d3 >= 0 && d5 - d6 >= 0) { float w = (d4 - d3) / ((d4 - d3) + (d5 - d6)); return f3(0, 1 - w, w); }
    const float all = va + vb + vc;
    if (!(all > 0)) return f3(1, 0, 0);                    // (no area)
    const float k = 1 / all, v = vb * k, w = vc * k;
    return f3(1 - v - w, v, w);
}

DV void edgeEdge(float3 p1, float3 q1, float3 p2, float3 q2, float& s, float& t) {    // closest points of two segments
    float3 d1 = q1 - p1, d2 = q2 - p2, r = p1 - p2;
    float a = dot(d1, d1), e = dot(d2, d2), f = dot(d2, r), c = dot(d1, r), b = dot(d1, d2);
    float den = dprod(a, e, b, b);
    s = den > 0 ? clampf(dprod(b, f, c, e) / den, 0, 1) : 0;
    t = e > 0 ? (b * s + f) / e : 0;                       // (an edge without length is a point)
    if (t < 0) { t = 0; s = a > 0 ? clampf(-c / a, 0, 1) : 0; }
    else if (t > 1) { t = 1; s = a > 0 ? clampf((b - c) / a, 0, 1) : 0; }
}

// ---- the body ---------------------------------------------------------------------------------------------------------

DV float body(const Dev& d, float3 p, float reach, float3& n) {    // distance (inside < 0) and outward direction
    float3 u = (p - d.so) * d.si;
    int i = (int)floorf(u.x), j = (int)floorf(u.y), k = (int)floorf(u.z);
    n = f3(0, 0, 1);
    if (i < 0 || j < 0 || k < 0 || i > d.sn.x - 2 || j > d.sn.y - 2 || k > d.sn.z - 2) return 1.0f;
    float a = u.x - i, b = u.y - j, c = u.z - k;
    if (tex3D<float4>(d.sdf, i + (a > .5f) + .5f, j + (b > .5f) + .5f, k + (c > .5f) + .5f).w > reach + 0.9f / d.si) return 1.0f;
    float4 s = make_float4(0, 0, 0, 0);
    for (int m = 0; m < 8; m++) {
        float w = ((m & 1) ? a : 1 - a) * ((m & 2) ? b : 1 - b) * ((m & 4) ? c : 1 - c);
        float4 q = tex3D<float4>(d.sdf, i + (m & 1) + .5f, j + ((m >> 1) & 1) + .5f, k + (m >> 2) + .5f);
        s.x += w * q.x; s.y += w * q.y; s.z += w * q.z; s.w += w * q.w;
    }
    float l = sqrtf(s.x * s.x + s.y * s.y + s.z * s.z);
    if (l > 1e-6f) n = f3(s.x / l, s.y / l, s.z / l);
    return s.w;
}

// ---- a patch's points in shared memory ---------------------------------------------------------------------------------

DV void loadX(const float4* x, const int* hid, const Patch& q, int p, float (*X)[192]) {
    for (int i = threadIdx.x; i < PV + q.nHalo; i += blockDim.x) {
        float4 a = x[i < PV ? p * PV + i : hid[q.halo + i - PV]];
        X[0][i] = a.x; X[1][i] = a.y; X[2][i] = a.z;
    }
}
DV float3 at(float (*X)[192], int i) { return f3(X[0][i], X[1][i], X[2][i]); }
DV float3 at3(float (*X)[PV], int i) { return f3(X[0][i], X[1][i], X[2][i]); }
template <class T> DV T warpSum(T v) { for (int o = 16; o; o >>= 1) v += __shfl_xor_sync(~0u, v, o); return v; }
DV float warpMax(float v) { for (int o = 16; o; o >>= 1) v = fmaxf(v, __shfl_xor_sync(~0u, v, o)); return v; }
