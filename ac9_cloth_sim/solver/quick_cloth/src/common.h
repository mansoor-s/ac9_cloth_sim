// SPDX-License-Identifier: GPL-3.0-or-later
// AC9 quick cloth (Fast Preview's live engine): shared types and small math.
#pragma once
#include <cuda_runtime.h>
#include <cuda_fp16.h>
#include <cmath>
#include <cstdint>

typedef uint32_t u32;
typedef uint16_t u16;
typedef uint8_t u8;
typedef long long i64;
typedef unsigned long long u64;
typedef __half half;
typedef __half2 half2;

#define HD __host__ __device__ __forceinline__
#define DV __device__ __forceinline__

constexpr int PV = 64;            // points per patch
constexpr int SB = 16;            // points per block that are next to each other
constexpr int MT = 16;            // triangles per meshlet (the collision search's groups)
constexpr int CD = 6;             // unknowns per coarse node: a move and a turn
constexpr int CN = 128;           // most coarse nodes
constexpr int PA = 16;            // most coarse nodes that touch one patch
constexpr float FXS = 4294967296.0f, FDS = 8192.0f;       // contact forces (2^32, long) and stiffnesses (2^13) on points are summed in fixed point
constexpr float CL = 0.03f;       // the length that makes a coarse node's turns comparable to its moves
constexpr int ITS = 16;                                   // most iterations
constexpr u32 ONE = 0x3f800000u;
constexpr float SOFT = .03f;      // cloth on cloth: stiffness at the first touch, of the one it has on average down to no distance
constexpr float NEW = .25f, LET = .25f;                   // what presses is smoothed: the newest one's share; a contact that pulls with this part of the weight lets go
constexpr float CUT = 2.5f;       // the newest one counts as at most this many times the last ones and the point's weight
constexpr float SWAY = 100;       // how much more a solve's last correction minds the cloth's speed than its energy does
constexpr float FLAT = .03f;      // sine of the angle by which cloth may rise above a contact's plane
constexpr int S0 = 40, S1 = 41, S2 = 42, ST = 48;         // scalars, with v the last solution: v.r, v.A v, v.M v / h^2, v.A p of each iteration

HD float3 f3(float x, float y, float z) { return make_float3(x, y, z); }
HD float3 f3(float4 a) { return make_float3(a.x, a.y, a.z); }
HD float4 f4(float3 a, float w) { return make_float4(a.x, a.y, a.z, w); }
HD float3 operator+(float3 a, float3 b) { return f3(a.x + b.x, a.y + b.y, a.z + b.z); }
HD float3 operator-(float3 a, float3 b) { return f3(a.x - b.x, a.y - b.y, a.z - b.z); }
HD float3 operator-(float3 a) { return f3(-a.x, -a.y, -a.z); }
HD float3 operator*(float3 a, float b) { return f3(a.x * b, a.y * b, a.z * b); }
HD float3 operator*(float b, float3 a) { return f3(a.x * b, a.y * b, a.z * b); }
HD float3 operator*(float3 a, float3 b) { return f3(a.x * b.x, a.y * b.y, a.z * b.z); }
HD void operator+=(float3& a, float3 b) { a.x += b.x; a.y += b.y; a.z += b.z; }
HD void operator-=(float3& a, float3 b) { a.x -= b.x; a.y -= b.y; a.z -= b.z; }
HD float dot(float3 a, float3 b) { return fmaf(a.x, b.x, fmaf(a.y, b.y, a.z * b.z)); }
HD float3 cross(float3 a, float3 b) { return f3(a.y * b.z - a.z * b.y, a.z * b.x - a.x * b.z, a.x * b.y - a.y * b.x); }
HD float len2(float3 a) { return dot(a, a); }
HD float len(float3 a) { return sqrtf(dot(a, a)); }
HD float fmin2(float a, float b) { return a < b ? a : b; }
HD float fmax2(float a, float b) { return a > b ? a : b; }
HD float clampf(float a, float lo, float hi) { return a < lo ? lo : (a > hi ? hi : a); }
HD float3 vmin(float3 a, float3 b) { return f3(fmin2(a.x, b.x), fmin2(a.y, b.y), fmin2(a.z, b.z)); }
HD float3 vmax(float3 a, float3 b) { return f3(fmax2(a.x, b.x), fmax2(a.y, b.y), fmax2(a.z, b.z)); }
HD float wrap(float a) { return a > 3.14159265f ? a - 6.28318531f : (a < -3.14159265f ? a + 6.28318531f : a); }

struct Patch {                    // one patch's lists: first entries, then counts
    int halo, tri, hin, agg;
    int ent, ent1, inc;           // the matrix: first row of full entries, of thin ones, of the list of incoming ones (rows of PV)
    int job;                      // point | coarse node << 8 whose product is not zero
    u16 nHalo, nTri, nHin, nOwn, nAgg, nJob;
    u8 we, wa, wi, pad[3];        // and how many rows
};
struct Near { int hid, vt, ee; u16 n, nVT, nEE, pad; };   // pairs near each other in the mesh, in chunks of up to 255 points

struct Cfg {                      // constants of a frame
    float h;                      // substep
    float gx, gy, gz;             // gravity * h^2
    float slack;                  // room in the search's balls for steps that turn out longer than the last one
    float rad, bk, bmu, bcap;     // body contact: radius, stiffness, friction, deepest push
    float cm, ck, cmu;            // cloth on cloth: margin, stiffness, friction
    float reach, mtrav;           // pairs that can get closer than `reach` in a step are found; the longest step
    float relax, dfloor;          // truncation: share of the way to the plane, distance never given up
    float bdamp;                  // bending: damping time / h
    float dry, fade;              // dry friction inside the cloth: what each move loses (m); 1 / (the move for which that is half)^2
    float mku[16], mkv[16], mks[16], mpu[16];                    // per fabric: stretch, shear; the part of the stretch stiffness left where it is pushed together
    float tk, tmove;              // pushing crossed cloth apart: stiffness, how far per step
    int its;                      // iterations of the solve, at most ITS
};

struct Con {                      // an active contact: corners, their weights (side A > 0), normal and extra stiffness along it, slide stiffness, what it presses with
    uint4 v; float4 w, n; float c, P; float pad[2];
};

struct Tally { int over, nvt, nee, ncon, bad; float way, late; };       // of a frame: searches that found too much, most pairs and contacts, points without a usable step; how far all points went, and that after the first round of each step

struct Dev {                      // device arrays
    int N, P, T, M, C, Q;         // points (padded), patches, triangles, meshlets, coarse nodes, near chunks
    Patch* pt; Near* nr;
    int *hid, *nhid;              // patches' halo points; the near chunks' points
    u32 *tl, *hl;                 // patches' triangles, hinges (local corners)
    ushort4 *ts, *hs;             // the matrix entries their corner pairs go to (hinges: 2 each)
    float4* tp; float* ta;        // rest frame (inverse), rest area
    float2* hr;                   // hinge: stiffness, rest angle
    int we, wa;                   // the longest rows of full and of thin entries
    u8 *ce, *ca1; u16* inc;       // the entries' other ends; what comes in from other rows
    u32 *A, *A1;                  // the entries, in halves, per row of 64 points: 4 x 64 words + 64 halves (3 x 3); 2 x 64 + 64 words (g h^T)
    u32 *nvtl, *neel;             // pairs near each other in the mesh (local corners)
    float4* cw; uchar4 *cq, *ca, *cl;     // coarse weights (cq: in 1/255) and nodes of each point; the nodes' places in the patch's list (own + halo)
    u8* pag; u16* job; int na;    // patches' coarse nodes; their work for the coarse matrix; most nodes of a patch
    // state
    float4 *x, *x0, *u;           // place, w = mass / h^2 (0 = held or empty); place at the substep's start; last move, w = 1: something was in its way
    float4 *att, *atts, *fa;      // spring to a point (pins, the hand), its move per substep; where the body holds it, w = what presses there (/ bk), smoothed, 0 = nowhere
    u8* pf;                       // the patches with springs
    i64* fx; int* fd;             // contact forces and diagonal blocks, fixed point
    float2* pn; float* fn;        // what the contacts of the last solves press with in all and how many they are (their weights' sum), smoothed; the last one's
    uint4 *D, *G;                 // halves: the matrix's own part per point (xx yy zz xy xz yz); the inverse of its whole block as G^T G (00 10 11 20 21 22)
    // the solve
    float4 *dl, *r, *q;           // the last solution, where the next one starts; residual; q.w: coarse weights as in cq, 0 for a point that is held
    uint4* z;                     // see packZ
    float3* qc; u8* pc;           // the contacts' part of q; the patches it is not zero in
    uint2* p;                     // the search directions of all iterations, one after the other
    float4* cen; int4* cmid;      // coarse nodes' centers; the points they are taken from
    float* Ki;                    // coarse matrix, upper half
    float *cr, *cz;               // restricted residual, solution
    float* sc;                    // scalars
    float fxs, mxs, kxs, hsc;     // what a patch sums in fixed point has room for this fabric: forces, matrix, coarse matrix; scale of the halves
    // steps
    float4 *R, *dx;               // move still to make; that along the plane in its way
    u32* tr; u64* tw;             // truncation factor (float bits); factor and pair of the tightest plane
    float4* mid;                  // the step's middle (x + R / 2) and half its length: the point stays in that ball
    // collision search
    u8* mark; int tangled;        // points of cloth that is stuck through cloth: pairs among them are left out
    int2* ng; int4* nl;           // per point its row of points next to it: that one, the corners across from the edge between them (-1: none)
    int *us, *opp; int4* tc; int nTC;       // their stiffness; per triangle edge the corner beyond it; pairs of triangles with one common corner
    int* act; int nA; u8* mact;    // the awake patches; groups of triangles with an awake point
    float* rest;                  // per patch: its fastest move in this frame
    float* last;                  // the same of the frame before, < 0 asleep
    u8* wake;                     // (host) per patch: touched by a moving one
    u8* met;                      // P x P: this patch (asleep) and that one (awake) pressed on each other in this frame
    uint4* tv;                    // triangle: corners, w = owned corners (3 bits) | owned edges (3 bits) << 3
    uint4 *mb, *tb;               // boxes of the groups and of the triangles, packed
    int* grid; float3 go; float gs;        // the cells in use (least, most); the grid's corner, 1 / cell
    int2* gof; int* gn; u16* gm;  // per group its row of groups it shares corners with (first, how many); those; per triangle of it which of theirs
    int2 *mm, *tt;                // meshlet pairs, triangle pairs
    int capMM, capTT, capPR, capCN;
    int* cnt;                     // 0 meshlet pairs, 1 triangle pairs, 2 VT, 3 EE, 5 contacts, 6 those of the last solve, 7 edges through triangles, 8 VT, 9 EE in the short lists
    uint4 *pv, *pe, *kv, *ke;     // pairs: v, a, b, c / a0, a1, b0, b1; those that can meet in this step
    Con *con, *co;                // this solve's; the last one's
    Tally* tally;
    float* gap;
    float* mt;                    // 1, or 0 after an overflow: nobody moves
    cudaTextureObject_t sdf;
    float3 so; float si; int3 sn; // body distance grid: first cell's center, 1 / cell, cells
};

struct Pull { int i; float k; float ax, ay, az, sx, sy, sz, hold; };       // a spring: point, stiffness, where it pulls to and that place's move per substep; the part of the stiffness that holds the cloth


