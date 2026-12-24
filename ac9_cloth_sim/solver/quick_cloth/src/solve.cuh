// SPDX-License-Identifier: GPL-3.0-or-later
// AC9 quick cloth: one implicit step. The fabric's stiffness matrix is put together patch by patch and solved by a few
// conjugate gradient steps that start from the last solution. The preconditioner adds the points' own 3 x 3 blocks and a
// coarse model of the whole garment (every ~256 points one node that moves and turns, blended smoothly), so a pull reaches
// the far end at once. The coarse model's inverse is made anew over several substeps while the last one is in use.
#pragma once
#include "geo.cuh"

DV void put(int (*G)[PV], int i, float3 f, float s) {
    if (i < PV) { atomicAdd(&G[0][i], __float2int_rn(f.x * s)); atomicAdd(&G[1][i], __float2int_rn(f.y * s)); atomicAdd(&G[2][i], __float2int_rn(f.z * s)); }
}

DV u8 nth(uchar4 c, int k) { return k == 0 ? c.x : (k == 1 ? c.y : (k == 2 ? c.z : c.w)); }
DV float nth(float4 c, int k) { return k == 0 ? c.x : (k == 1 ? c.y : (k == 2 ? c.z : c.w)); }

// ---- contacts between cloth and cloth: from the last search's pairs -----------------------------------------------------

DV void addF(const Dev& d, int i, float3 f) {
    u64* F = (u64*)(d.fx + 3 * i);
    atomicAdd(F, (u64)__float2ll_rn(f.x * FXS)); atomicAdd(F + 1, (u64)__float2ll_rn(f.y * FXS)); atomicAdd(F + 2, (u64)__float2ll_rn(f.z * FXS));
}
DV void addD(const Dev& d, int i, float3 n, float k, float c) {           // c I + k n n^T
    int* F = d.fd + 6 * i;
    const float s = FDS;
    atomicAdd(F, __float2int_rn((c + k * n.x * n.x) * s)); atomicAdd(F + 1, __float2int_rn((c + k * n.y * n.y) * s)); atomicAdd(F + 2, __float2int_rn((c + k * n.z * n.z) * s));
    atomicAdd(F + 3, __float2int_rn(k * n.x * n.y * s)); atomicAdd(F + 4, __float2int_rn(k * n.x * n.z * s)); atomicAdd(F + 5, __float2int_rn(k * n.y * n.z * s));
}

// Two pieces touch, each at an edge (i, j) or at its point i (j < 0); p: where, n: from there to the other one, t: along the edge.
// That is no contact if one of them rises above the plane there: something else of it is nearer. Level cloth would drag on level
// cloth otherwise, as if each of its edges stood out
struct Side { int i, j; float3 p, n, t; };
DV bool meets(const Dev& d, const Side (&s)[2]) {
    const int2 r[2] = {d.ng[s[0].i], d.ng[s[1].i]};
    bool ok = true;
    for (int k = 0; k < max(r[0].y, r[1].y); k += 4) {     // four at a time: many loads take as long as one
        int4 e[2][4];
        int c[2][4];
        float4 x[2][4];
#pragma unroll
        for (int a = 0; a < 2; a++)
#pragma unroll
            for (int m = 0; m < 4; m++) e[a][m] = d.nl[min(r[a].x + k, r[a].x + r[a].y) + m];
#pragma unroll
        for (int a = 0; a < 2; a++) {
            int far0 = -1, far1 = -1;
#pragma unroll
            for (int m = 0; m < 4; m++) if (k + m < r[a].y && e[a][m].x == s[a].j) { far0 = e[a][m].y; far1 = e[a][m].z; }
#pragma unroll
            for (int m = 0; m < 4; m++) c[a][m] = s[a].j < 0 ? (k + m < r[a].y ? e[a][m].x : -1) : (m == 0 ? far0 : (m == 1 ? far1 : -1));
        }
#pragma unroll
        for (int a = 0; a < 2; a++)
#pragma unroll
            for (int m = 0; m < 4; m++) x[a][m] = d.x[max(c[a][m], 0)];
#pragma unroll
        for (int a = 0; a < 2; a++)
#pragma unroll
            for (int m = 0; m < 4; m++) {
                const float3 v = off(f3(x[a][m]) - s[a].p, s[a].t);
                const float h = dot(v, s[a].n);
                ok = ok && !(c[a][m] >= 0 && h > 0 && h * h > FLAT * FLAT * len2(v));
            }
        if (!ok) return false;
    }
    return true;
}

// Cloth on cloth presses softly at first and harder the deeper it gets. At full stiffness what rounding and a short solve get
// wrong is several times what a light layer weighs, and it would stick to the one below. n from side B to side A, s = distance
DV float touch(const Dev& d, const Cfg& c, uint4 q, const float4* x, float4 w, float3 n, float s, bool ee) {
    const u32 v[4] = {q.x, q.y, q.z, q.w};
    const float W[4] = {w.x, w.y, w.z, w.w}, far = c.cm - s;
    const float3 u = f3(d.u[q.x]) * w.x + f3(d.u[q.y]) * w.y + f3(d.u[q.z]) * w.z + f3(d.u[q.w]) * w.w;      // the slide expected
    const float un = dot(n, u);
    if (!(far - fmin2(un, 0) > 0)) return 0;               // apart now and by the end of the step
    const float3 l = f3(d.dl[q.x]) * w.x + f3(d.dl[q.y]) * w.y + f3(d.dl[q.z]) * w.z + f3(d.dl[q.w]) * w.w;  // and as solved
    const float ln = dot(n, l), p = fmax2(far, 0) / c.cm, kn = c.ck * (SOFT + 2 * (1 - SOFT) * p), P = c.ck * (SOFT * far + (1 - SOFT) * c.cm * p * p);
    // Friction: at most mu times what pressed at the end of the last solves. (Not what the distance says: the friction inside
    // the cloth keeps back the last micrometer of the way out, and that can still be many times the cloth's weight)
    float now = 0, sum = 0, m = 0, all = 1e-6f;            // (sum: of all contacts of its points)
    for (int j = 0; j < 4; j++) if (x[j].w > 0) { const float a = fabsf(W[j]); const float2 N = d.pn[v[j]]; if (N.y > 0) now += a * N.x / N.y; sum += a * N.x; m += a * x[j].w; all += a; }
    // Within a step a contact holds back as well as it presses. One that has done so for a while lets go; after that it is new
    if (sum < -LET * m * len(f3(c.gx, c.gy, c.gz)) && far < 3e-6f) return 0;
    if (ee || w.y == 0 || w.z == 0 || w.w == 0) {          // (above a triangle there is no question)
        const float3 z = f3(0, 0, 0), y = ee ? f3(x[0]) * w.x + f3(x[1]) * w.y : f3(x[0]);
        const int i = w.y != 0 ? 1 : (w.z != 0 ? 2 : 3), j = i < 3 && w.w != 0 ? 3 : (i < 2 && w.z != 0 ? 2 : 0);
        const Side o[2] = {{(int)q.x, ee ? (int)q.y : -1, y, -n, ee ? f3(x[1]) - f3(x[0]) : z},
                           {ee ? (int)q.z : (int)v[i], ee ? (int)q.w : (j ? (int)v[j] : -1), y - n * s, n, ee ? f3(x[3]) - f3(x[2]) : (j ? f3(x[j]) - f3(x[i]) : z)}};
        if (!meets(d, o)) return 0;
    }
    const float k = c.cmu * fmax2(now / all, 0), L = len(l - n * ln), ct = L * c.ck > k ? k / L : (k > 0 ? c.ck : 0);
    const int i = atomicAdd(d.cnt + 5, 1);
    if (i >= d.capCN) return 0;
    Con o;
    o.v = q; o.w = w; o.n = f4(n, kn - ct); o.c = ct; o.P = P;
    d.con[i] = o;
    if (fmin2(fmin2(x[0].w, x[1].w), fmin2(x[2].w, x[3].w)) < 0)
        for (int j = 0; j < 4; j++) for (int k = 0; k < 4; k++) if (x[j].w < 0 && x[k].w > 0) d.met[(size_t)(v[j] / PV) * d.P + v[k] / PV] = 1;
    const float3 f = n * (P - (kn - ct) * ln) - l * ct;    // the force, less what the start already answers
    for (int j = 0; j < 4; j++) if (W[j] != 0 && x[j].w > 0) {
        const float a = fabsf(W[j]);
        d.pc[v[j] / PV] = 1;
        addF(d, v[j], f * W[j]); addD(d, v[j], n, (kn - ct) * a * a, ct * a * a);
    }
    return ct * len2(l) + (kn - ct) * ln * ln;
}

__global__ void kPairs(const Dev d, const Cfg c) {
    const int W = gridDim.x * blockDim.x, t = blockIdx.x * blockDim.x + threadIdx.x;
    const int nv = min(d.cnt[2], d.capPR), ne = min(d.cnt[3], d.capPR);
    if (t < 128 && t != S1) d.sc[t] = 0;
    float o = 0;
    if (t < CD * d.C) d.cr[t] = 0;
    // (its three lists begin with different threads: each waits a while for what it reads)
    for (int i = W - 1 - t; i < min(d.cnt[6], d.capCN); i += W) {     // what the last solve's contacts pressed with at its end
        const Con a = d.co[i];
        const u32 v[4] = {a.v.x, a.v.y, a.v.z, a.v.w};
        const float w[4] = {a.w.x, a.w.y, a.w.z, a.w.w};
        const float3 l = f3(d.dl[v[0]]) * w[0] + f3(d.dl[v[1]]) * w[1] + f3(d.dl[v[2]]) * w[2] + f3(d.dl[v[3]]) * w[3];
        const float N = a.P - (a.n.w + a.c) * dot(f3(a.n), l);
        for (int j = 0; j < 4; j++) if (w[j] != 0 && d.x[v[j]].w > 0) { const float k = fabsf(w[j]); d.pc[v[j] / PV] = 1; atomicAdd(d.fn + 2 * v[j], k * N); atomicAdd(d.fn + 2 * v[j] + 1, k); }
    }
    for (int i = t; i < nv; i += W) {
        uint4 q = d.pv[i];
        const float4 x[4] = {d.x[q.x], d.x[q.y], d.x[q.z], d.x[q.w]};
        const float3 p = f3(x[0]), a = f3(x[1]), b = f3(x[2]), e = f3(x[3]);
        float3 w = triBary(a, b, e, p), n = p - (a * w.x + b * w.y + e * w.z);
        float s = len(n);
        if (!(s >= 1e-9f && s < 1)) continue;
        n = n * (1 / s);
        o += touch(d, c, q, x, make_float4(1, -w.x, -w.y, -w.z), n, s, false);
    }
    for (int i = t < W / 4 ? t + W * 3 / 4 : t - W / 4; i < ne; i += W) {
        uint4 q = d.pe[i];
        const float4 x[4] = {d.x[q.x], d.x[q.y], d.x[q.z], d.x[q.w]};
        const float3 a = f3(x[0]), b = f3(x[1]), e = f3(x[2]), g = f3(x[3]);
        float s, r;
        edgeEdge(a, b, e, g, s, r);
        if (!(s > 0 && s < 1 && r > 0 && r < 1)) continue;                // a corner is nearest: a vertex-triangle pair has it
        float3 n = (a + (b - a) * s) - (e + (g - e) * r);
        float l = len(n);
        if (!(l >= 1e-9f && l < 1)) continue;
        o += touch(d, c, q, x, make_float4(1 - s, s, r - 1, -r), n * (1 / l), l, true);
    }
    o = warpSum(o);
    if ((threadIdx.x & 31) == 0 && o != 0) atomicAdd(d.sc + S1, o);
}

// ---- the matrix and the right-hand side ---------------------------------------------------------------------------------
// Two points a, b of a triangle or hinge pull at each other with K (v_b - v_a). A row (one point) keeps some of its pairs:
// `we` full ones, 3 x 3, and `wa` thin ones, g h^T, across a hinge; the pairs other rows keep come in through a list.

extern __shared__ __align__(16) int room[];                // each launch says how much

DV void putM(int* S, int n, u32 sl, float3 a, float3 b, float k) {        // slot += k a b^T (or its transpose); k in the sums' units
    if (sl == 0xffff) return;
    if (sl & 0x8000) { float3 c = a; a = b; b = c; }
    int* o = S + (sl & 0x3fff);
    a = a * k;
    atomicAdd(o, __float2int_rn(a.x * b.x)); atomicAdd(o + n, __float2int_rn(a.x * b.y)); atomicAdd(o + 2 * n, __float2int_rn(a.x * b.z));
    atomicAdd(o + 3 * n, __float2int_rn(a.y * b.x)); atomicAdd(o + 4 * n, __float2int_rn(a.y * b.y)); atomicAdd(o + 5 * n, __float2int_rn(a.y * b.z));
    atomicAdd(o + 6 * n, __float2int_rn(a.z * b.x)); atomicAdd(o + 7 * n, __float2int_rn(a.z * b.y)); atomicAdd(o + 8 * n, __float2int_rn(a.z * b.z));
}

// G with G^T G = the inverse of a symmetric matrix (xx yy zz xy xz yz); positive whatever the rounding does
DV void own(const float (&D)[6], float (&G)[6]) {          // g00, g10, g11, g20, g21, g22
    const float tiny = 1e-6f * (fabsf(D[0]) + fabsf(D[1]) + fabsf(D[2])) + 1e-12f;
    const float a = fmax2(D[0], tiny), l1 = D[3] / a, l2 = D[4] / a;
    const float b = fmax2(D[1] - l1 * D[3], tiny), m = (D[5] - l2 * D[3]) / b;
    const float c = fmax2(D[2] - l2 * D[4] - m * (D[5] - l2 * D[3]), tiny);
    const float ra = rsqrtf(a), rb = rsqrtf(b), rc = rsqrtf(c);
    G[0] = ra; G[1] = -l1 * rb; G[2] = rb; G[3] = (l1 * m - l2) * rc; G[4] = -m * rc; G[5] = rc;
}

DV u32 hh(float a, float b) { const half2 h = __floats2half2_rn(a, b); return *(const u32*)&h; }
DV float2 un(u32 v) { const half2 h = *(const half2*)&v; return make_float2(__low2float(h), __high2float(h)); }
DV float sat(float v) { return clampf(v, -6e4f, 6e4f); }

// The solve's vectors in halves, moves in units of 1 / VS m. d.z: the preconditioned residual, the place, the coarse weights
constexpr float VS = 4096;
DV uint4 packZ(float3 z, float3 x, u32 cq) { z = z * VS; return make_uint4(hh(sat(z.x), sat(z.y)), hh(sat(z.z), x.x), hh(x.y, x.z), cq); }
DV float3 zOf(uint4 v) { const float2 a = un(v.x), b = un(v.y); return f3(a.x, a.y, b.x); }          // (in those units)
DV float3 xOf(uint4 v) { const float2 b = un(v.y), c = un(v.z); return f3(b.y, c.x, c.y); }
DV uint2 packP(float3 p) { return make_uint2(hh(sat(p.x), sat(p.y)), hh(sat(p.z), 0)); }
DV float3 pOf(uint2 v) { const float2 a = un(v.x), b = un(v.y); return f3(a.x, a.y, b.x); }

// The points' own solve and the residual's share for the coarse nodes; the product of residual and solution
DV float precond(const Dev& d, const Patch& q, const int p, const u32 (&g)[3], const float3 v, const float3 x, const u32 cq, float (*P)[PV], float (*W)[PV]) {
    const int t = threadIdx.x;
    const float2 a = un(g[0]), b = un(g[1]), c = un(g[2]);        // 00 10, 11 20, 21 22
    const float3 y = f3(a.x * v.x, a.y * v.x + b.x * v.y, b.y * v.x + c.x * v.y + c.y * v.z);
    d.z[p * PV + t] = packZ(f3(a.x * y.x + a.y * y.y + b.y * y.z, b.x * y.y + c.x * y.z, c.y * y.z), x, cq);
    const float3 m = cross(x * (1 / CL), v);
    P[0][t] = v.x; P[1][t] = v.y; P[2][t] = v.z; P[3][t] = m.x; P[4][t] = m.y; P[5][t] = m.z;
    for (int k = 0; k < q.nAgg; k++) W[k][t] = 0;
    const uchar4 l = d.cl[p * 192 + t];
    const u32 w[4] = {cq & 255, cq >> 8 & 255, cq >> 16 & 255, cq >> 24}, n[4] = {l.x, l.y, l.z, l.w};
#pragma unroll
    for (int k = 3; k >= 0; k--) if (w[k]) W[n[k]][t] = w[k] * (1 / 255.0f);
    return len2(y);
}
DV void restrict_(const Dev& d, const Patch& q, const float (*P)[PV], const float (*W)[PV]) {
    for (int t = threadIdx.x; t < q.nAgg * 6; t += blockDim.x) {
        const int J = t / 6, c = t - J * 6;
        float s = 0;
#pragma unroll 4
        for (int i = 0; i < PV; i += 4) { const float4 a = *(const float4*)&P[c][i], b = *(const float4*)&W[J][i]; s += a.x * b.x + a.y * b.y + a.z * b.z + a.w * b.w; }
        atomicAdd(d.cr + CD * d.pag[q.agg + J] + c, s);
    }
}

// The matrix, and the start: d.r = the forces less A times the last solution. sub: the substep's number in the frame
__global__ void kAssemble(const Dev d, const Cfg c, const int sub) {
    __shared__ float X[3][192], U[3][192];
    __shared__ int F[3][PV], E[6][PV];                     // forces; minus the diagonal blocks' own share, in quarters
    __shared__ float far[8];
    int* S = room;
    const int p = d.act[blockIdx.x], t = threadIdx.x, B = blockDim.x, sn = d.we * PV, me = p * PV + t;
    const Patch q = d.pt[p];
    const bool mine = t < PV;
    for (int i = t; i < 3 * PV; i += B) ((int*)F)[i] = ((int*)E)[i] = ((int*)E)[i + 3 * PV] = 0;
    for (int i = t; i < q.we * PV; i += B) for (int k = 0; k < 9; k++) S[k * sn + i] = 0;
    float4 xw = make_float4(0, 0, 0, 0), ul = xw;
    u32 cq = 0;
    float vAv = 0, vr = 0, vMv = 0;
    if (mine) { ul = d.u[me]; cq = *(const u32*)(d.cq + me); }
    const bool pushed = d.pc[p] || d.tangled, pulled = d.pf[p];
    float most = 0;
    for (int i = t; i < PV + q.nHalo; i += B) {
        const int g = i < PV ? p * PV + i : d.hid[q.halo + i - PV];
        const float4 a = d.x[g], b = d.dl[g];
        X[0][i] = a.x; X[1][i] = a.y; X[2][i] = a.z; U[0][i] = b.x; U[1][i] = b.y; U[2][i] = b.z;
        most = fmaxf(most, len2(f3(b)));
        if (i < PV) xw = a;
    }
    most = warpMax(most);
    if ((t & 31) == 0) far[t >> 5] = most;
    for (int k = blockIdx.x; t == 0 && k < d.C; k += gridDim.x) {         // where the coarse nodes turn about: the middle of four of their points
        const int4 m = d.cmid[k];
        d.cen[k] = f4((f3(d.x[m.x]) + f3(d.x[m.y]) + f3(d.x[m.z]) + f3(d.x[m.w])) * .25f, 0);
    }
    __syncthreads();
    // ---- the points' own part: inertia, springs, contacts, the body
    const bool live = mine && xw.w > 0;
    float3 f = f3(0, 0, 0);
    float D[6] = {1, 1, 1, 0, 0, 0}, H[6] = {0, 0, 0, 0, 0, 0}, deep = -1;
    if (live) {
        const float3 x = f3(xw), u = f3(ul);
        const float um = len(u);
        f = (u + f3(c.gx, c.gy, c.gz)) * xw.w;
        float w = xw.w;
        if (pulled) { const float4 a = d.att[me], s = d.atts[me]; f += (f3(a) + f3(s) * (sub + 1) - x) * a.w; w += a.w; }
        if (d.tangled) w += d.us[me] * (1 / 256.0f);
        D[0] = D[1] = D[2] = w;
        float3 n;
        const float s = body(d, x, c.rad + um, n), un = dot(n, u), pen = c.rad - s, pe = pen - fmin2(un, 0);
        const float4 an = d.fa[me];                        // where it stuck, and what pressed at the end of the last solve (/ bk)
        if (pe > 0 && (pen > 3e-6f || c.bk * an.w >= -2 * LET * xw.w * len(f3(c.gx, c.gy, c.gz)))) {      // on the body, or there by the end of the step; and it does not hold the cloth back (see touch)
            const float3 l = at(U, t);
            float3 r = an.w != 0 ? x - f3(an) : f3(0, 0, 0);
            r -= n * dot(n, r);
            const float3 v = r + l - n * dot(n, l);        // how far from where it stuck by the end of the step
            const float N = an.w != 0 ? c.bk * an.w : xw.w * fmax2(-un - dot(n, f3(c.gx, c.gy, c.gz)), 0);         // (new here: what stops it)
            const float L = len(v), k = c.bmu * clampf(N, 0, 2 * c.bk * c.rad), ct = L * c.bk > k ? k / L : (k > 0 ? c.bk : 0), kn = c.bk - ct;
            deep = fmin2(pen, c.bcap);
            f += n * (c.bk * deep) - r * ct;
            D[0] += ct + kn * n.x * n.x; D[1] += ct + kn * n.y * n.y; D[2] += ct + kn * n.z * n.z;
            D[3] = kn * n.x * n.y; D[4] = kn * n.x * n.z; D[5] = kn * n.y * n.z;
        }
    }
    if (mine && pushed) {
        i64* Fx = d.fx + 3 * me;
        int* Fd = d.fd + 6 * me;
        f += f3((float)Fx[0], (float)Fx[1], (float)Fx[2]) * (1.0f / FXS);
        for (int j = 0; j < 6; j++) H[j] = Fd[j] * (1 / FDS);
        Fx[0] = Fx[1] = Fx[2] = 0;
        for (int j = 0; j < 6; j++) Fd[j] = 0;
        // What a short solve gets wrong is now and then many times what the cloth weighs, up or down, and friction would only take
        // the one: a value far beyond the last ones counts in part
        const float2 o = d.pn[me];
        const float C = CUT * (fabsf(o.x) + xw.w * 9.81f * c.h * c.h), a = clampf(d.fn[2 * me], -C, C), b = d.fn[2 * me + 1];
        const float2 n = o.y > 0 ? make_float2(o.x + NEW * (a - o.x), o.y + NEW * (b - o.y)) : make_float2(a, b);
        d.pn[me] = b > 0 || (n.x > 0 && n.y > .05f) ? n : make_float2(0, 0);       // (let go, or long since nothing: what comes then is new)
        d.fn[2 * me] = d.fn[2 * me + 1] = 0;
    } else if (mine) {
        const float2 n = d.pn[me];
        d.pn[me] = n.x > 0 && n.y > .05f ? make_float2(n.x * (1 - NEW), n.y * (1 - NEW)) : make_float2(0, 0);
    }
    most = far[0];
    for (int i = 1; i < B >> 5; i++) most = fmaxf(most, far[i]);
    const float fs = most < 4e-6f ? d.fxs : .25f * d.fxs, ms = d.mxs, mi = 1 / ms;        // (fast cloth: more room for the sums)
    // ---- triangles; the first PV threads are busy with the points
    for (int k = mine ? t + B - PV : t - PV; k < q.nTri; k += B) {
        u32 l = d.tl[q.tri + k];
        float4 D = d.tp[q.tri + k];
        ushort4 sl = d.ts[q.tri + k];
        const float A0 = d.ta[q.tri + k];
        const int a = l & 255, b = (l >> 8) & 255, e = (l >> 16) & 255, m = l >> 24;
        float3 x0 = at(X, a), x1 = at(X, b) - x0, x2 = at(X, e) - x0;
        float3 u = x1 * D.x + x2 * D.z, v = x1 * D.y + x2 * D.w;
        const float lu = fmax2(len(u), 1e-6f), lv = fmax2(len(v), 1e-6f), ks = A0 * c.mks[m];
        const float ku = A0 * c.mku[m] * (lu < 1 ? c.mpu[m] : 1), kv = A0 * c.mkv[m] * (lv < 1 ? c.mpu[m] : 1);
        const float iu = 1 / lu, iv = 1 / lv, su = ku * (1 - iu), sv = kv * (1 - iv), s = ks * dot(u, v);
        const float U3[3] = {-(D.x + D.z), D.x, D.z}, V3[3] = {-(D.y + D.w), D.y, D.w};
        const float au = fmax2(su, 0), av = fmax2(sv, 0), bu = (ku - au) * iu * iu, bv = (kv - av) * iv * iv;
        {
            const float3 d0 = at(U, a), d1 = at(U, b) - d0, d2 = at(U, e) - d0, du = d1 * D.x + d2 * D.z, dv = d1 * D.y + d2 * D.w;
            const float w = ks * (dot(v, du) + dot(u, dv));
            float3 P = du * au + u * (bu * dot(u, du)) + v * w, R = dv * av + v * (bv * dot(v, dv)) + u * w, f1 = P * D.x + R * D.y, f2 = P * D.z + R * D.w;       // what the start answers
            if (a < PV) vAv -= dot(d0, f1 + f2);
            if (b < PV) vAv += dot(at(U, b), f1);
            if (e < PV) vAv += dot(at(U, e), f2);
            P = u * su + v * s; R = v * sv + u * s;
            f1 += P * D.x + R * D.y; f2 += P * D.z + R * D.w;
            put(F, a, f1 + f2, fs); put(F, b, -f1, fs); put(F, e, -f2, fs);
        }
        const u32 slot[3] = {sl.x, sl.y, sl.z};
#pragma unroll
        for (int j = 0; j < 3; j++) {
            const int i0 = j == 2, i1 = j ? 2 : 1;
            const u32 h = slot[j];
            if (h == 0xffff) continue;
            const float uu = U3[i0] * U3[i1], vv = V3[i0] * V3[i1], I = au * uu + av * vv;
            // I + bu uu u u^T + bv vv v v^T + ks (U0 v + V0 u)(U1 v + V1 u)^T
            float3 g0 = v * U3[i0] + u * V3[i0], g1 = (v * U3[i1] + u * V3[i1]) * ks, pu = u * (bu * uu), pv = v * (bv * vv);
            float H[9] = {pu.x * u.x + pv.x * v.x + g0.x * g1.x + I, pu.x * u.y + pv.x * v.y + g0.x * g1.y, pu.x * u.z + pv.x * v.z + g0.x * g1.z,
                          pu.y * u.x + pv.y * v.x + g0.y * g1.x, pu.y * u.y + pv.y * v.y + g0.y * g1.y + I, pu.y * u.z + pv.y * v.z + g0.y * g1.z,
                          pu.z * u.x + pv.z * v.x + g0.z * g1.x, pu.z * u.y + pv.z * v.y + g0.z * g1.y, pu.z * u.z + pv.z * v.z + g0.z * g1.z + I};
            const bool T = h & 0x8000;
            int* o = S + (h & 0x3fff);
#pragma unroll
            for (int r = 0; r < 3; r++)
#pragma unroll
                for (int w = 0; w < 3; w++) atomicAdd(o + (T ? w * 3 + r : r * 3 + w) * sn, __float2int_rn(H[r * 3 + w] * ms));
        }
    }
    // ---- hinges
    for (int k = t; k < q.nHin; k += B) {
        u32 h = d.hl[q.hin + k];
        float2 s = d.hr[q.hin + k];
        ushort4 s0 = d.hs[2 * (q.hin + k)], s1 = d.hs[2 * (q.hin + k) + 1];
        const int i0 = h & 255, i1 = (h >> 8) & 255, i2 = (h >> 16) & 255, i3 = h >> 24;
        float3 x0 = at(X, i0), x1 = at(X, i1), x2 = at(X, i2), x3 = at(X, i3);
        float3 n1 = cross(x2 - x0, x3 - x0), n2 = cross(x3 - x1, x2 - x1), e = x3 - x2;
        const float L = len(e), a1 = len2(n1), a2 = len2(n2);
        float3 J[4] = {f3(0, 0, 0), f3(0, 0, 0), f3(0, 0, 0), f3(0, 0, 0)};
        float K = 0;
        if (a1 >= 1e-14f && a2 >= 1e-14f && L >= 1e-6f) {
            const float th = atan2f(dot(cross(n1, n2), e) / L, dot(n1, n2)), M = s.x * wrap(th - s.y);
            float3 u1 = n1 * (1 / a1), u2 = n2 * (1 / a2), eh = e * (1 / L);
            J[0] = u1 * L; J[1] = u2 * L; J[2] = -(u1 * dot(x3 - x0, eh) + u2 * dot(x3 - x1, eh)); J[3] = u1 * dot(x2 - x0, eh) + u2 * dot(x2 - x1, eh);
            K = s.x * (1 + c.bdamp);
            K = fmin2(K, 4000 / fmax2(fmax2(len2(J[0]), len2(J[1])), fmax2(len2(J[2]), len2(J[3]))));
            const float j0 = dot(J[0], at(U, i0)), j1 = dot(J[1], at(U, i1)), j2 = dot(J[2], at(U, i2)), j3 = dot(J[3], at(U, i3)), Jv = K * (j0 + j1 + j2 + j3), w = M - Jv;
            vAv += Jv * ((i0 < PV ? j0 : 0) + (i1 < PV ? j1 : 0) + (i2 < PV ? j2 : 0) + (i3 < PV ? j3 : 0));
            put(F, i0, J[0] * w, fs); put(F, i1, J[1] * w, fs); put(F, i2, J[2] * w, fs); put(F, i3, J[3] * w, fs);
            putM(S, sn, s0.y, J[0], J[2], K * ms); putM(S, sn, s0.z, J[0], J[3], K * ms);
            putM(S, sn, s0.w, J[1], J[2], K * ms); putM(S, sn, s1.x, J[1], J[3], K * ms); putM(S, sn, s1.y, J[2], J[3], K * ms);
        }
        const u32 z = s0.x;                                // the pair across
        if (z == 0xffff) continue;
        if (!(z & 0x4000)) { putM(S, sn, z, J[0], J[1], K * ms); continue; }
        const float sk = sqrtf(K);
        const float3 a = (z & 0x8000 ? J[1] : J[0]) * sk, b = (z & 0x8000 ? J[0] : J[1]) * sk, bs = b * d.hsc;
        const int o = z & 0x3fff, r = o & 63;
        u32* T = d.A1 + (size_t)(q.ent1 + (o >> 6)) * 192;
        *(uint2*)(T + 2 * r) = make_uint2(hh(a.x, a.y), hh(a.z, bs.x)); T[128 + r] = hh(bs.y, bs.z);
        const float D[6] = {a.x * b.x, a.y * b.y, a.z * b.z, a.x * b.y + a.y * b.x, a.x * b.z + a.z * b.x, a.y * b.z + a.z * b.y};
#pragma unroll
        for (int j = 0; j < 6; j++) { const int v = __float2int_rn(D[j] * (.25f * ms)); if (i0 < PV) atomicAdd(&E[j][i0], v); if (i1 < PV) atomicAdd(&E[j][i1], v); }
    }
    __syncthreads();
    for (int i = t; i < q.we * PV; i += B) {               // the full entries, and what each means for its two ends' own blocks
        const int r = i & 63, o = d.ce[(size_t)q.ent * PV + i];
        if (o == r) continue;
        int v[9];
#pragma unroll
        for (int k = 0; k < 9; k++) v[k] = S[k * sn + i];
        const float m = mi * d.hsc;
        u32* w = d.A + (size_t)(q.ent + (i >> 6)) * 288;
        *(uint4*)(w + 4 * r) = make_uint4(hh(sat(v[0] * m), sat(v[1] * m)), hh(sat(v[2] * m), sat(v[3] * m)), hh(sat(v[4] * m), sat(v[5] * m)), hh(sat(v[6] * m), sat(v[7] * m)));
        ((half*)(w + 256))[r] = __float2half(sat(v[8] * m));
        const int s[6] = {v[0] >> 2, v[4] >> 2, v[8] >> 2, (v[1] >> 2) + (v[3] >> 2), (v[2] >> 2) + (v[6] >> 2), (v[5] >> 2) + (v[7] >> 2)};
#pragma unroll
        for (int j = 0; j < 6; j++) { atomicAdd(&E[j][r], s[j]); if (o < PV) atomicAdd(&E[j][o], s[j]); }
    }
    __syncthreads();
    float (*P)[PV] = (float (*)[PV])room, (*W)[PV] = P + 6;               // (the matrix is written: its room is free)
    if (mine) {
        float3 res = f3(0, 0, 0);
        u32 g[3] = {0, 0, 0};
        if (live) {
            const float3 z = at(U, t);
            const float3 Dz = f3(D[0] * z.x + D[3] * z.y + D[4] * z.z, D[3] * z.x + D[1] * z.y + D[5] * z.z, D[4] * z.x + D[5] * z.y + D[2] * z.z);
            res = f + f3((float)F[0][t], (float)F[1][t], (float)F[2][t]) * (1 / fs) - Dz;
            vAv += dot(z, Dz); vr = dot(z, res); vMv = len2(z) * xw.w;
            float T[6], G[6];
#pragma unroll
            for (int j = 0; j < 6; j++) T[j] = D[j] - E[j][t] * (j < 3 ? 4 * mi : 2 * mi) + H[j];
            own(T, G);
            g[0] = hh(G[0], G[1]); g[1] = hh(G[2], G[3]); g[2] = hh(G[4], G[5]);
        } else cq = 0;
        const float hs = d.hsc;
        if (live && ul.w > 0) {                            // blocked in the last step: it only follows what pulls at it, and the others count on that
            const float2 a = un(g[0]), b = un(g[1]), c_ = un(g[2]);
            const float3 y = f3(a.x * res.x, a.y * res.x + b.x * res.y, b.y * res.x + c_.x * res.y + c_.y * res.z);
            d.r[me] = f4(f3(a.x * y.x + a.y * y.y + b.y * y.z, b.x * y.y + c_.x * y.z, c_.y * y.z), 0);
            res = f3(0, 0, 0); vr = 0; cq = 0;
        } else d.r[me] = f4(res, 0);
        d.D[me] = make_uint4(hh(sat(D[0] * hs), sat(D[1] * hs)), hh(sat(D[2] * hs), sat(D[3] * hs)), hh(sat(D[4] * hs), sat(D[5] * hs)), 0);
        d.G[me] = make_uint4(g[0], g[1], g[2], __float_as_uint(deep));
        const float o = warpSum(precond(d, q, p, g, res, f3(xw), cq, P, W)), e = warpSum(vr), k = warpSum(vMv);
        if ((t & 31) == 0) { atomicAdd(d.sc, o); atomicAdd(d.sc + S0, e); atomicAdd(d.sc + S2, k); }
    }
    vAv = warpSum(vAv);
    if ((t & 31) == 0) atomicAdd(d.sc + S1, vAv);
    __syncthreads();
    restrict_(d, q, P, W);
}

// ---- the coarse model ---------------------------------------------------------------------------------------------------


struct M3 { float3 r0, r1, r2; };
DV M3 entry(const Dev& d, const Patch& q, int e) {         // an entry of the matrix by its number in the patch (thin ones follow the full ones)
    const int k = e >> 6, r = e & 63;
    M3 m;
    if (k < q.we) {
        const u32* o = d.A + (size_t)(q.ent + k) * 288;
        const uint4 v = *(const uint4*)(o + 4 * r);
        const float2 a = un(v.x), b = un(v.y), c = un(v.z), e = un(v.w);
        m.r0 = f3(a.x, a.y, b.x); m.r1 = f3(b.y, c.x, c.y); m.r2 = f3(e.x, e.y, __half2float(((const half*)(o + 256))[r]));
    } else {
        const u32* o = d.A1 + (size_t)(q.ent1 + k - q.we) * 192;
        const uint2 v = *(const uint2*)(o + 2 * r);
        const float2 a = un(v.x), b = un(v.y), c = un(o[128 + r]);
        const float3 h = f3(b.y, c.x, c.y);
        m.r0 = h * a.x; m.r1 = h * a.y; m.r2 = h * b.x;
    }
    return m;
}
DV M3 turned(const M3& a) { M3 m; m.r0 = f3(a.r0.x, a.r1.x, a.r2.x); m.r1 = f3(a.r0.y, a.r1.y, a.r2.y); m.r2 = f3(a.r0.z, a.r1.z, a.r2.z); return m; }

// P^T A P, patch by patch: rows of the matrix against the nodes' moves and turns. room: per pair of nodes I <= J its 6 x 6 sums
__global__ void kCoarse(const Dev d, const float4* x) {        // x: the points when the matrix was made
    __shared__ float X[3][192], ce[PA][3];
    __shared__ u8 w[192][PA];
    int* S = room;
    const int p = d.act[blockIdx.x], t = threadIdx.x, B = blockDim.x;
    const Patch q = d.pt[p];
    const int nA = q.nAgg, nS = nA * (nA + 1) / 2 * 36, n = CD * d.C;
    const u8* ag = d.pag + q.agg;
    loadX(x, d.hid, q, p, X);
    if (t < nA) { const float4 c = d.cen[ag[t]]; ce[t][0] = c.x; ce[t][1] = c.y; ce[t][2] = c.z; }
    for (int i = t; i < 192 * PA / 4; i += B) ((u32*)w)[i] = 0;
    for (int i = t; i < nS; i += B) S[i] = 0;
    __syncthreads();
    for (int i = t; i < PV + q.nHalo; i += B) {
        const int g = i < PV ? p * PV + i : d.hid[q.halo + i - PV];
        if (x[g].w <= 0) continue;                         // held points do not move
        const uchar4 v = d.cq[g], l = d.cl[p * 192 + i];
        if (v.w) w[i][l.w] = v.w;
        if (v.z) w[i][l.z] = v.z;
        if (v.y) w[i][l.y] = v.y;
        if (v.x) w[i][l.x] = v.x;
    }
    __syncthreads();
    constexpr float I8 = 1 / 255.0f, IL = 1 / (255.0f * CL);
    const float ks = d.kxs / d.hsc, ki = 1 / d.kxs;
    for (int m = t; m < q.nJob; m += B) {
        const int job = d.job[q.job + m], i = job & 255, J = job >> 8, g = p * PV + i;
        if (x[g].w <= 0) continue;
        const float3 xi = at(X, i), cJ = f3(ce[J][0], ce[J][1], ce[J][2]);
        const int qi = w[i][J];
        const float wi = qi * I8;
        const float3 vi = (xi - cJ) * (qi * IL);
        float R[18];
        {
            const uint4 v = d.D[g];
            const float2 a = un(v.x), b = un(v.y), c = un(v.z);         // xx yy, zz xy, xz yz
            const float D[9] = {a.x, b.y, c.x, b.y, a.y, c.y, c.x, c.y, b.x};
#pragma unroll
            for (int r = 0; r < 3; r++) { const float3 ar = f3(D[3 * r], D[3 * r + 1], D[3 * r + 2]), c = cross(vi, ar); R[6 * r] = ar.x * wi; R[6 * r + 1] = ar.y * wi; R[6 * r + 2] = ar.z * wi; R[6 * r + 3] = c.x; R[6 * r + 4] = c.y; R[6 * r + 5] = c.z; }
        }
        const int own_ = q.we + q.wa;
        for (int k = 0; k < own_ + q.wi; k++) {
            int e = k * PV + i, j;
            const bool in = k >= own_;
            if (in) { const u32 h = d.inc[(size_t)(q.inc + k - own_) * PV + i]; if (h == 0xffff) break; e = h; j = e & 63; }
            else j = k < q.we ? d.ce[(size_t)(q.ent + k) * PV + i] : d.ca1[(size_t)(q.ent1 + k - q.we) * PV + i];
            const int qj = w[j][J];
            if (j == i || !(qi | qj)) continue;
            M3 a = entry(d, q, e);
            if (in) a = turned(a);
            const float s = (qj - qi) * I8;
            const float3 v = (at(X, j) - cJ) * (qj * IL) - vi, c0 = cross(v, a.r0), c1 = cross(v, a.r1), c2 = cross(v, a.r2);
            R[0] += a.r0.x * s; R[1] += a.r0.y * s; R[2] += a.r0.z * s; R[3] += c0.x; R[4] += c0.y; R[5] += c0.z;
            R[6] += a.r1.x * s; R[7] += a.r1.y * s; R[8] += a.r1.z * s; R[9] += c1.x; R[10] += c1.y; R[11] += c1.z;
            R[12] += a.r2.x * s; R[13] += a.r2.y * s; R[14] += a.r2.z * s; R[15] += c2.x; R[16] += c2.y; R[17] += c2.z;
        }
        for (int I = 0; I <= J; I++) {
            const int qI = w[i][I];
            if (!qI) continue;
            const float wI = qI * (I8 * ks);
            const float3 v = (xi - f3(ce[I][0], ce[I][1], ce[I][2])) * (qI * (IL * ks));
            int* o = S + (J * (J + 1) / 2 + I) * 36;
#pragma unroll
            for (int c = 0; c < 6; c++) {
                const float3 a = f3(R[c], R[6 + c], R[12 + c]), b = cross(v, a);
                atomicAdd(o + c, __float2int_rn(a.x * wI)); atomicAdd(o + 6 + c, __float2int_rn(a.y * wI)); atomicAdd(o + 12 + c, __float2int_rn(a.z * wI));
                atomicAdd(o + 18 + c, __float2int_rn(b.x)); atomicAdd(o + 24 + c, __float2int_rn(b.y)); atomicAdd(o + 30 + c, __float2int_rn(b.z));
            }
        }
    }
    __syncthreads();
    int J = 0;
    for (int e = t; e < nS; e += B) {
        const int b = e / 36;
        while ((J + 1) * (J + 2) / 2 <= b) J++;
        const int I = b - J * (J + 1) / 2, v = S[e];
        if (v == 0) continue;
        const int k = e - b * 36, r = k / 6, c = k - r * 6;
        atomicAdd(d.Ki + (size_t)(CD * ag[I] + r) * n + CD * ag[J] + c, v * ki);
    }
}

// the contacts' part of the same; of many contacts only some, that count for the others
__global__ void kCoarseCon(const Dev d, const float4* x, const int which) {     // which: 5 within a step, 6 after it (see cnt)
    const int W = gridDim.x * blockDim.x, nc = min(d.cnt[which], d.capCN), n = CD * d.C, every = (nc + 1023) / 1024;
    for (int i = (threadIdx.x * gridDim.x + blockIdx.x) * every; i < nc; i += W * every) {        // (few contacts, much work each: spread over all blocks)
        const Con c = d.con[i];
        const u32 v[4] = {c.v.x, c.v.y, c.v.z, c.v.w};
        int id[16], m = 0;
        float s[16];
        float3 u[16];
        for (int a = 0; a < 4; a++) {
            const float wa = nth(c.w, a);
            const float4 xw = x[v[a]], cw = d.cw[v[a]];
            if (wa == 0 || xw.w <= 0) continue;
            const uchar4 ca = d.ca[v[a]];
            for (int k = 0; k < 4; k++) {
                const float wk = nth(cw, k) * wa;
                if (wk == 0) continue;
                const int I = nth(ca, k);
                int j = 0;
                while (j < m && id[j] != I) j++;
                if (j == m) { id[m] = I; s[m] = 0; u[m] = f3(0, 0, 0); m++; }
                s[j] += wk; u[j] += (f3(xw) - f3(d.cen[I])) * (wk / CL);
            }
        }
        const float3 N = f3(c.n);
        const float K = every;
        for (int a = 0; a < m; a++) for (int b = 0; b < m; b++) {
            if (id[a] > id[b]) continue;
            float* o = d.Ki + (size_t)CD * id[a] * n + CD * id[b];
            for (int k = 0; k < 6; k++) {                  // column k of B_b, times H, against B_a
                float3 e = k < 3 ? f3(k == 0, k == 1, k == 2) * s[b] : cross(f3(k == 3, k == 4, k == 5), u[b]);
                e = e * c.c + N * (c.n.w * dot(N, e));
                const float3 r = e * s[a], q = cross(u[a], e);
                atomicAdd(o + k, r.x * K); atomicAdd(o + n + k, r.y * K); atomicAdd(o + 2 * n + k, r.z * K);
                atomicAdd(o + 3 * n + k, q.x * K); atomicAdd(o + 4 * n + k, q.y * K); atomicAdd(o + 5 * n + k, q.z * K);
            }
        }
    }
}

__global__ void kWhole(const Dev d, float* A, const int nn) {       // the coarse matrix from its upper half, as numbers; filled up to whole tiles
    const int n = CD * d.C, B = blockDim.x, t = threadIdx.x, r = blockIdx.x;
    for (int c = t; c < nn; c += B) {
        const int I = r / CD, J = c / CD;
        const float v = r < n && c < n ? (I <= J ? d.Ki[(size_t)r * n + c] : d.Ki[(size_t)c * n + r]) : 0;
        A[(size_t)r * nn + c] = v + (r == c ? (r < n ? 1e-3f : 1.0f) : 0);
    }
}

// The coarse matrix's inverse: symmetric elimination by tiles of 64 ("sweeps"), only the upper half. For each pivot tile k:
// A_ij -= A_ik P A_kj, A_ik <- A_ik P, A_kk <- -P with P = A_kk^-1; in the end A is minus its inverse.
typedef float M4[4][4];
DV void load4(const float* p, int stride, M4& m) {
#pragma unroll
    for (int r = 0; r < 4; r++) { const float4 v = *(const float4*)(p + r * stride); m[r][0] = v.x; m[r][1] = v.y; m[r][2] = v.z; m[r][3] = v.w; }
}
DV void store4(float* p, int stride, const M4& m, bool turned) {
#pragma unroll
    for (int r = 0; r < 4; r++) *(float4*)(p + r * stride) = turned ? make_float4(m[0][r], m[1][r], m[2][r], m[3][r]) : make_float4(m[r][0], m[r][1], m[r][2], m[r][3]);
}
DV void invert4(M4& a) {                                   // the same for a tile of 4; a direction without stiffness drops out
#pragma unroll
    for (int k = 0; k < 4; k++) {
        const float q = a[k][k] > 1e-12f && a[k][k] < 1e30f ? 1 / a[k][k] : 0;
        const float c[4] = {a[0][k], a[1][k], a[2][k], a[3][k]};
#pragma unroll
        for (int i = 0; i < 4; i++)
#pragma unroll
            for (int j = i; j < 4; j++) {
                const float v = i == k && j == k ? -q : (i == k ? c[j] * q : (j == k ? c[i] * q : fmaf(-c[i] * q, c[j], a[i][j])));
                a[i][j] = v; a[j][i] = v;
            }
    }
#pragma unroll
    for (int i = 0; i < 4; i++)
#pragma unroll
        for (int j = 0; j < 4; j++) a[i][j] = -a[i][j];
}
constexpr int PT = 136;                                    // the upper half of a tile of 64 in blocks of 4 x 4: one per thread
DV void halfPlace(int t, int& i, int& j) { j = (int)((sqrtf(8.0f * t + 1) - 1) * .5f); i = t - j * (j + 1) / 2; if (i < 0) { j--; i = t - j * (j + 1) / 2; } else if (i > j) { j++; i = t - j * (j + 1) / 2; } }
DV void pivotTile(M4& a, float* P) {                       // P = inverse of the tile whose block (i, j) is a
    __shared__ __align__(16) float col[2][16][16], inv[2][16];
    const int t = threadIdx.x;
    int i = 0, j = 0;
    if (t < PT) halfPlace(t, i, j);
    auto put = [&](int k) {                                // column k for the others; its first block inverted
        if (i == k && j == k) { M4 q; for (int r = 0; r < 4; r++) for (int c = 0; c < 4; c++) q[r][c] = a[r][c]; invert4(q); store4(inv[k & 1], 4, q, false); }
        else if (j == k) store4(col[k & 1][i], 4, a, false);
        else if (i == k) store4(col[k & 1][j], 4, a, true);
    };
    if (t < PT) put(0);
    for (int k = 0; k < 16; k++) {
        __syncthreads();
        if (t >= PT) continue;
        M4 p;
        load4(inv[k & 1], 4, p);
        if (i == k && j == k) { for (int r = 0; r < 4; r++) for (int c = 0; c < 4; c++) a[r][c] = -p[r][c]; }
        else {
            M4 u, w;
            load4(col[k & 1][i == k ? j : i], 4, u);
#pragma unroll
            for (int r = 0; r < 4; r++)
#pragma unroll
                for (int c = 0; c < 4; c++) w[r][c] = u[r][0] * p[0][c] + u[r][1] * p[1][c] + u[r][2] * p[2][c] + u[r][3] * p[3][c];
            if (i == k) { for (int r = 0; r < 4; r++) for (int c = 0; c < 4; c++) a[r][c] = w[c][r]; }
            else if (j == k) { for (int r = 0; r < 4; r++) for (int c = 0; c < 4; c++) a[r][c] = w[r][c]; }
            else {
                load4(col[k & 1][j], 4, u);
#pragma unroll
                for (int r = 0; r < 4; r++)
#pragma unroll
                    for (int c = 0; c < 4; c++) a[r][c] -= w[r][0] * u[c][0] + w[r][1] * u[c][1] + w[r][2] * u[c][2] + w[r][3] * u[c][3];
            }
        }
        if (k < 15) put(k + 1);
    }
    if (t < PT) {
#pragma unroll
        for (int r = 0; r < 4; r++)
#pragma unroll
            for (int c = 0; c < 4; c++) a[r][c] = -a[r][c];
        store4(P + 4 * i * 64 + 4 * j, 64, a, false);
        if (i != j) store4(P + 4 * j * 64 + 4 * i, 64, a, true);
    }
}
__global__ void kPivot(const float* A, float* P, const int nn) {      // the first pivot tile
    M4 a;
    int i, j;
    if (threadIdx.x < PT) { halfPlace(threadIdx.x, i, j); load4(A + (size_t)4 * i * nn + 4 * j, nn, a); }
    pivotTile(a, P);
}
template <int R, int C> DV void tileMul(const float* a, const float* b, const int sb, const int r, const int c, float (&s)[R][C]) {      // R x C entries of a^T b
#pragma unroll
    for (int i = 0; i < R; i++)
#pragma unroll
        for (int j = 0; j < C; j++) s[i][j] = 0;
#pragma unroll 4
    for (int l = 0; l < 64; l++) {
        float U[R], V[C];
#pragma unroll
        for (int i = 0; i < R; i += 4) { const float4 v = *(const float4*)(a + l * 64 + r + i); U[i] = v.x; U[i + 1] = v.y; U[i + 2] = v.z; U[i + 3] = v.w; }
#pragma unroll
        for (int i = 0; i < C; i += 4) { const float4 v = *(const float4*)(b + l * sb + c + i); V[i] = v.x; V[i + 1] = v.y; V[i + 2] = v.z; V[i + 3] = v.w; }
#pragma unroll
        for (int i = 0; i < R; i++)
#pragma unroll
            for (int j = 0; j < C; j++) s[i][j] += U[i] * V[j];
    }
}
__global__ void kPanel(float* A, const float* P, float* C, float* W, const int nn, const int k) {       // C_i = A_ik, W_i = C_i P (both turned); 4 blocks of 64 per tile
    __shared__ __align__(16) float a[4096], b[1024];
    const int t = threadIdx.x, i = blockIdx.x >> 2, c0 = (blockIdx.x & 3) * 16;
    if (i == k) {
        for (int e = t; e < 256; e += 64) {
            const int r = c0 + (e >> 4), c = (e & 15) * 4;
            const float4 p = *(const float4*)(P + r * 64 + c);
            *(float4*)(A + (size_t)(k * 64 + r) * nn + k * 64 + c) = make_float4(-p.x, -p.y, -p.z, -p.w);
        }
        return;
    }
    for (int e = t; e < 1024; e += 64) *(float4*)(a + 4 * e) = *(const float4*)(P + 4 * e);
    for (int e = t; e < 256; e += 64) {
        if (i > k) { const int r = e >> 2, c = (e & 3) * 4; *(float4*)(b + r * 16 + c) = *(const float4*)(A + (size_t)(k * 64 + r) * nn + i * 64 + c0 + c); }
        else { const int r = e >> 4, c = (e & 15) * 4; const float4 v = *(const float4*)(A + (size_t)(i * 64 + c0 + r) * nn + k * 64 + c); b[c * 16 + r] = v.x; b[(c + 1) * 16 + r] = v.y; b[(c + 2) * 16 + r] = v.z; b[(c + 3) * 16 + r] = v.w; }
    }
    __syncthreads();
    const int r = (t >> 2) * 4, c = (t & 3) * 4;
    M4 s, o;
    tileMul(a, b, 16, r, c, s);
    load4(b + r * 16 + c, 16, o);
    const size_t at = (size_t)i * 4096 + r * 64 + c0 + c;
    store4(W + at, 64, s, false); store4(C + at, 64, o, false);
    if (i > k) store4(A + (size_t)(k * 64 + r) * nn + i * 64 + c0 + c, nn, s, false);
    else store4(A + (size_t)(i * 64 + c0 + c) * nn + k * 64 + r, nn, s, true);
}
__global__ void kTrail(float* A, float* P, const float* C, const float* W, const int nn, const int k) {        // A_ij -= W_i C_j^T for i <= j
    __shared__ __align__(16) float a[4096], b[4096];
    const int t = threadIdx.x, B = blockDim.x, tn = nn >> 6;
    int i = 0, j = blockIdx.x;
    if (j == 0) i = j = k + 1;                              // the next pivot tile goes first
    else {
        if (j <= (k + 1) * (k + 2) / 2 + k + 1) j--;       // (numbered by columns; the first one took its place)
        int c = 0;
        while (j > c) { j -= c + 1; c++; }
        i = j; j = c;
    }
    if (i == k || j == k || j >= tn) return;
    for (int e = t; e < 1024; e += B) {
        *(float4*)(a + 4 * e) = *(const float4*)(W + (size_t)i * 4096 + 4 * e);
        *(float4*)(b + 4 * e) = *(const float4*)(C + (size_t)j * 4096 + 4 * e);
    }
    __syncthreads();
    A += (size_t)i * 64 * nn + j * 64;
    if (i == k + 1 && j == i) {
        M4 s, v;
        if (t < PT) {
            int r, c;
            halfPlace(t, r, c);
            r *= 4; c *= 4;
            tileMul(a, b, 64, r, c, s);
            load4(A + (size_t)r * nn + c, nn, v);
#pragma unroll
            for (int x = 0; x < 4; x++)
#pragma unroll
                for (int y = 0; y < 4; y++) v[x][y] -= s[x][y];
        }
        pivotTile(v, P);
    } else if (t < 64) {
        const int r = (t >> 3) * 8, c = (t & 7) * 8;
        float s[8][8];
        tileMul(a, b, 64, r, c, s);
#pragma unroll
        for (int x = 0; x < 8; x++)
#pragma unroll
            for (int y = 0; y < 8; y += 4) {
                float4* o = (float4*)(A + (size_t)(r + x) * nn + c + y);
                const float4 v = *o;
                *o = make_float4(v.x - s[x][y], v.y - s[x][y + 1], v.z - s[x][y + 2], v.w - s[x][y + 3]);
            }
    }
}
// (Not in halves: a soft garment's moves are so much larger than a stiff one's that their rounding is as large as those, and
// what the solve then does wrong keeps the cloth in motion)
__global__ void kMirror(const float* A, float* X, const int nn) {      // the upper half, turned round, for both halves
    const int B = blockDim.x, r = blockIdx.x;
    for (int c = r + threadIdx.x; c < nn; c += B) { const float v = -A[(size_t)r * nn + c]; X[(size_t)r * nn + c] = v; X[(size_t)c * nn + r] = v; }
}


// ---- conjugate gradients ------------------------------------------------------------------------------------------------
// They start from the last solution, whose speed is right wherever nothing new holds or pushes. d.sc: for each iteration i
// 2 i: r.z, 2 i + 1: p.A p. The halves in the matrix only make the steps a little less exact, not the residual they start from.

constexpr int NS = 48;                                     // blocks of the coarse kernel

DV float over(float a, float b) { const float q = a / b; return b > 0 && fabsf(q) < 1e30f ? q : 0; }

// The same for the contacts: each takes its points' directions from their parts, for they are only being made
DV void contacts(const Dev& d, const int it, const int blocks, const float beta, const bool last_) {
    const int W = blocks * blockDim.x, nc = min(d.cnt[5], d.capCN), t = threadIdx.x;
    const uint2* last = d.p + (size_t)(it - 1) * d.N;
    float o = 0, e_ = 0;
    for (int i = blockIdx.x * blockDim.x + t; i < nc; i += W) {
        const Con c = d.con[i];
        const u32 v[4] = {c.v.x, c.v.y, c.v.z, c.v.w};
        const float w[4] = {c.w.x, c.w.y, c.w.z, c.w.w};
        float3 u = f3(0, 0, 0), l = u;
        bool live[4];
#pragma unroll
        for (int k = 0; k < 4; k++) {
            const uint4 z = d.z[v[k]];
            const u32 cq = z.w;
            live[k] = cq && w[k] != 0;
            if (!live[k]) continue;
            const uchar4 a = d.ca[v[k]];
            const u32 m[4] = {a.x, a.y, a.z, a.w};
            float3 s = f3(0, 0, 0), r = s;
#pragma unroll
            for (int j = 0; j < 4; j++) { const float q = (float)(cq >> 8 * j & 255); const float* e = d.cz + CD * m[j]; s += f3(e[0], e[1], e[2]) * q; r += f3(e[3], e[4], e[5]) * q; }
            float3 p = zOf(z) + (s + cross(r, xOf(z) * (1 / CL))) * (VS / 255);
            if (it) p += pOf(last[v[k]]) * beta;
            u += p * w[k];
            l += f3(d.dl[v[k]]) * w[k];
        }
        u = u * (1 / VS);
        const float3 n = f3(c.n), f = u * c.c + n * (c.n.w * dot(n, u));
        o += dot(f, u); e_ += dot(f, l);
        if (!last_) for (int k = 0; k < 4; k++) if (live[k]) { float* q = (float*)(d.qc + v[k]); atomicAdd(q, f.x * w[k]); atomicAdd(q + 1, f.y * w[k]); atomicAdd(q + 2, f.z * w[k]); }
    }
    o = warpSum(o); e_ = warpSum(e_);
    if ((t & 31) == 0 && o != 0) { atomicAdd(d.sc + 1 + 2 * it, o); atomicAdd(d.sc + ST + it, e_); }
}

// new direction p = z + beta p, and q = A p. The first `cb` blocks do the contacts, the others a patch each
__global__ void kDir(const Dev d, const int it, const int cb, const bool last_) {          // blocks of 128
    __shared__ float V[3][192], Y[3][PV], cz[PA][6], far[4];
    const int t = threadIdx.x, row = t & 63, h = t >> 6;
    const float beta = it ? over(d.sc[2 * it], d.sc[2 * it - 2]) : 0;
    if (blockIdx.x == 0) for (int i = t; i < CD * d.C; i += 128) d.cr[i] = 0;
    if ((int)blockIdx.x < cb) { contacts(d, it, cb, beta, last_); return; }
    const int p = d.act[blockIdx.x - cb];
    const Patch q = d.pt[p];
    const int n = (d.we + d.wa) * PV;
    u32* M = (u32*)room;                                   // what goes to the other end of each entry, in halves: x and y, then z
    half* Mz = (half*)(M + n);
    const uint2* last = d.p + (size_t)(it - 1) * d.N;
    uint2* now = d.p + (size_t)it * d.N;
    if (t < q.nAgg * 6) ((float*)cz)[t] = d.cz[CD * d.pag[q.agg + t / 6] + t % 6];
    float most = 0;
    u32 mine = 0;                                          // the coarse weights of this thread's own point, 0: held
    __syncthreads();
    for (int i = t; i < PV + q.nHalo; i += 128) {
        const int g = i < PV ? p * PV + i : d.hid[q.halo + i - PV];
        const uint4 z = d.z[g];
        const u32 cq = z.w;
        float3 v = f3(0, 0, 0);
        if (cq) {
            const uchar4 l = d.cl[p * 192 + i];
            const u32 w[4] = {cq & 255, cq >> 8 & 255, cq >> 16 & 255, cq >> 24}, m[4] = {l.x, l.y, l.z, l.w};
            float3 a = v, b = v;                           // the nodes' moves (about the origin) and turns, blended
#pragma unroll
            for (int k = 0; k < 4; k++) { const float* s = cz[m[k]]; const float wk = (float)w[k]; a += f3(s[0], s[1], s[2]) * wk; b += f3(s[3], s[4], s[5]) * wk; }
            v = zOf(z) + (a + cross(b, xOf(z) * (1 / CL))) * (VS / 255);
            if (it) v += pOf(last[g]) * beta;
        }
        V[0][i] = v.x; V[1][i] = v.y; V[2][i] = v.z;
        most = fmaxf(most, fmaxf(fabsf(v.x), fmaxf(fabsf(v.y), fabsf(v.z))));
        if (i < PV) { now[g] = packP(v); mine = cq; }
    }
    most = warpMax(most);
    if ((t & 31) == 0) far[t >> 5] = most;
    __syncthreads();
    most = fmaxf(fmaxf(far[0], far[1]), fmaxf(far[2], far[3]));
    const float ms = most > 1e-20f ? .3f / most : 0, mi = most * (1 / .3f);
    const float3 pi = at(V, row);
    float3 y = f3(0, 0, 0);
    for (int k = h; k < q.we; k += 2) {
        const size_t e = q.ent + k;
        const u32* o = d.A + e * 288;
        const uint4 u = *(const uint4*)(o + 4 * row);
        const float2 a = un(u.x), b = un(u.y), c = un(u.z), f = un(u.w);
        const float g = __half2float(((const half*)(o + 256))[row]);
        const float3 v = at(V, d.ce[e * PV + row]) - pi;
        y.x += a.x * v.x + a.y * v.y + b.x * v.z; y.y += b.y * v.x + c.x * v.y + c.y * v.z; y.z += f.x * v.x + f.y * v.y + g * v.z;
        const int m = k * PV + row;
        M[m] = hh((a.x * v.x + b.y * v.y + f.x * v.z) * ms, (a.y * v.x + c.x * v.y + f.y * v.z) * ms); Mz[m] = __float2half((b.x * v.x + c.y * v.y + g * v.z) * ms);
    }
    for (int k = h; k < q.wa; k += 2) {
        const size_t e = q.ent1 + k;
        const u32* o = d.A1 + e * 192;
        const uint2 u = *(const uint2*)(o + 2 * row);
        const float2 a = un(u.x), b = un(u.y), c = un(o[128 + row]);
        const float3 v = at(V, d.ca1[e * PV + row]) - pi, g = f3(a.x, a.y, b.x), f = f3(b.y, c.x, c.y);
        y += g * dot(f, v);
        const float3 r = f * dot(g, v);
        const int m = (q.we + k) * PV + row;
        M[m] = hh(r.x * ms, r.y * ms); Mz[m] = __float2half(r.z * ms);
    }
    __syncthreads();
    float3 in = f3(0, 0, 0);
    for (int k = h; k < q.wi; k += 2) {
        const u32 e = d.inc[(size_t)(q.inc + k) * PV + row];
        if (e != 0xffff) { const float2 a = un(M[e]); in += f3(a.x, a.y, __half2float(Mz[e])); }
    }
    y -= in * mi;
    if (h) { Y[0][row] = y.x; Y[1][row] = y.y; Y[2][row] = y.z; }
    __syncthreads();
    if (h) return;
    const int g = p * PV + t;
    const uint4 D = d.D[g];
    const float2 a = un(D.x), b = un(D.y), c = un(D.z);    // xx yy, zz xy, xz yz
    y += at3(Y, row) + f3(a.x * pi.x + b.y * pi.y + c.x * pi.z, b.y * pi.x + a.y * pi.y + c.y * pi.z, c.x * pi.x + c.y * pi.y + b.x * pi.z);
    y = y * (1 / (d.hsc * VS));
    if (!mine) y = f3(0, 0, 0);
    d.q[g] = f4(y, __uint_as_float(mine));
    const float o = warpSum(dot(y, pi) * (1 / VS)), e = warpSum(dot(y, f3(d.dl[g])));
    if ((t & 31) == 0) { atomicAdd(d.sc + 1 + 2 * it, o); atomicAdd(d.sc + ST + it, e); }
}

// step along p; then the points' own solve and the residual's share for the coarse nodes
__global__ void kUpdate(const Dev d, const int it) {       // blocks of 128
    __shared__ __align__(16) float P[6][PV], W[PA][PV];
    const int p = d.act[blockIdx.x], t = threadIdx.x;
    const Patch q = d.pt[p];
    const float al = over(d.sc[2 * it], d.sc[2 * it + 1]);
    float o = 0;
    if (t < PV) {
        const int i = p * PV + t;
        float4 y = d.q[i];
        const uint4 G = d.G[i];
        if (d.pc[p]) { const float3 c = d.qc[i]; y.x += c.x; y.y += c.y; y.z += c.z; d.qc[i] = f3(0, 0, 0); }
        const bool on = __float_as_uint(y.w);              // (not held)
        const float3 v = on ? f3(d.r[i]) - f3(y) * al : f3(0, 0, 0);
        const u32 g[3] = {G.x, G.y, G.z};
        if (on) d.r[i] = f4(v, 0);
        o = precond(d, q, p, g, v, f3(d.x[i]), __float_as_uint(y.w), P, W);
    }
    o = warpSum(o);
    if ((t & 31) == 0 && t < PV) atomicAdd(d.sc + 2 * it + 2, o);
    __syncthreads();
    restrict_(d, q, P, W);
}

__global__ void kNodes(const Dev d, const float* X, const int it) {      // cz = X cr, turns about the nodes' centers, for iteration `it`; NS blocks of 256
    __shared__ __align__(16) float r[CN * CD];
    __shared__ float z[CN * CD];
    const int t = threadIdx.x, B = blockDim.x, n = CD * d.C, nn = (n + 63) & ~63, rows = (n + NS * CD - 1) / (NS * CD) * CD, r0 = blockIdx.x * rows;
    if (r0 >= n) return;
    for (int J = t; J < d.C; J += B) {
        const float* a = d.cr + CD * J;
        const float3 f = f3(a[0], a[1], a[2]), m = f3(a[3], a[4], a[5]) - cross(f3(d.cen[J]) * (1 / CL), f);
        float* o = r + CD * J;
        o[0] = f.x; o[1] = f.y; o[2] = f.z; o[3] = m.x; o[4] = m.y; o[5] = m.z;
    }
    for (int i = n + t; i < nn; i += B) r[i] = 0;
    __syncthreads();
    for (int l = t >> 5; l < rows; l += B >> 5) {          // a warp per row, 4 columns per lane
        const int row = r0 + l;
        if (row >= n) break;
        const float4* a = (const float4*)(X + (size_t)row * nn);
        float s = 0;
        for (int c = t & 31; c < (n + 3) >> 2; c += 32) { const float4 v = a[c], p = ((const float4*)r)[c]; s += v.x * p.x + v.y * p.y + v.z * p.z + v.w * p.w; }
        s = warpSum(s);
        if ((t & 31) == 0) z[l] = s;
    }
    __syncthreads();
    for (int J = t; J < rows / CD && r0 / CD + J < d.C; J += B) {
        const float* a = z + CD * J;
        const float3 u = f3(a[3], a[4], a[5]), v = f3(a[0], a[1], a[2]) - cross(u, f3(d.cen[r0 / CD + J]) * (1 / CL));
        float* b = d.cz + r0 + CD * J;
        b[0] = v.x; b[1] = v.y; b[2] = v.z; b[3] = u.x; b[4] = u.y; b[5] = u.z;
    }
    if (t < 32) {
        const float o = warpSum(t < rows && r0 + t < n ? z[t] * r[r0 + t] : 0);
        if (t == 0) atomicAdd(d.sc + 2 * it, o);
    }
}
