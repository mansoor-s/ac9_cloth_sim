// SPDX-License-Identifier: GPL-3.0-or-later
// AC9 quick cloth: Fast Preview's live engine. Plain C entry points for ctypes at the end.
#include "build.h"
#include <climits>
#include "search.cuh"
#include "solve.cuh"
#include "steps.cuh"
#include "tangle.cuh"

struct Frame {                    // one frame
    int substeps, rounds;         // steps, and in each how often what is left of the way is tried again
    int every;                    // steps per search
    int calm;                     // a patch sleeps after this many quiet frames (0: never)
    float still, stir;            // quiet: moves less than this in a substep (m); one that moves more than `stir` keeps its neighbors awake
    float drift;                  // however slowly: a patch that has gone this far (m) is not quiet, and wakes its neighbors too
    int patience; float settle;   // cloth that still moves this many frames after the last pull is brought to rest: the friction inside it grows, by e^settle a second
    Cfg c;
};
constexpr float WAIT = .02f;      // more rounds are worth it when this part of all ways is made after a step's first one, or when there are
constexpr int MANY = 4;           // so many pairs for each point: many layers move fast
constexpr float FALL = .3f;       // m/s: cloth whose patches move faster than this on average is on its way down, not jammed
struct Stat { int searches, nvt, nee, ncon, its, rounds, over, awake, crossed; float move; int bad; };

#define CK(e) do { cudaError_t r_ = (e); if (r_ != cudaSuccess) { snprintf(err, sizeof err, "%s:%d %s", __FILE__, __LINE__, cudaGetErrorString(r_)); bad = true; return ret; } } while (0)

struct Engine {
    Dev d{};
    Lists L;
    char err[256]{};
    bool bad = false;
    std::map<std::string, std::pair<void*, size_t>> mem;
    cudaArray_t arr = nullptr;
    float* rest = nullptr;                                 // (host) d.rest after the frame, then the tally
    Stat st{};
    float mt = 0;                                          // the pairs are known (1) or not (0)
    float* X = nullptr;                                     // the coarse matrix's inverse
    float *Xw = nullptr, *Pv = nullptr, *Pc = nullptr, *Pw = nullptr;     // the same while it is made; tiles for that
    bool fresh = false;                                    // it is from the last frame's end
    Vec<u8> on, was_on; Vec<int> quiet;                    // per patch: awake; awake in the last frame; for how many frames it has been quiet
    Vec<float4> from; Vec<u8> seen;                        // where its points were when it last had gone `drift`; known or not
    bool turned = false, moved = false;                    // `on` has changed; all points were put somewhere else
    Vec<Pull> pulls, was;                                  // springs of the next frame; those on the GPU now
    bool pulled = false;                                   // they differ
    Pull* pbuf = nullptr; size_t pcap = 0;
    float4* hx = nullptr;                                  // (host) the points after the last frame
    int ncon = 0, fails = 0;                               // contacts in the last frame; frames in a row whose solve went wrong
    int since = 0;                                         // frames since something pulled anew, or since the cloth fell
    int crossed = -1, fewest = 0, tries = 0;               // edges through triangles (-1: not counted yet); untangling's progress
    int frames = 0;
    int layers = 0;                                        // for so many frames: twice the rounds (see WAIT)

    template <class T> T* alloc(const char* name, size_t c, const void* src = nullptr) {
        T *p = nullptr, *ret = nullptr;
        size_t b = std::max<size_t>(c, 1) * sizeof(T);
        CK(cudaMalloc(&p, b));
        mem[name] = {p, b};
        if (src) CK(cudaMemcpy(p, src, c * sizeof(T), cudaMemcpyHostToDevice));
        else CK(cudaMemset(p, 0, b));
        return p;
    }
    template <class T> T* up(const char* name, const Vec<T>& v) { return alloc<T>(name, v.size(), v.data()); }
    ~Engine() {
        cudaDeviceSynchronize();
        for (auto& m : mem) cudaFree(m.second.first);
        if (d.sdf) cudaDestroyTextureObject(d.sdf);
        if (arr) cudaFreeArray(arr);
        if (rest) cudaFreeHost(rest);
        if (d.wake) cudaFreeHost(d.wake);
        if (hx) cudaFreeHost(hx);
        if (pbuf) cudaFree(pbuf);
    }
};

static bool upload(const In& in, Engine* e) {
    const bool ret = false;
    char (&err)[256] = e->err;
    bool& bad = e->bad;
    Dev& d = e->d;
    Lists& L = e->L;
    d.N = L.N; d.P = L.P; d.M = L.M; d.T = L.M * MT; d.C = L.C; d.Q = (int)L.nr.size(); d.we = L.we; d.wa = std::max(L.wa, 1);
    d.pt = e->up("pt", L.pt); d.nr = e->up("nr", L.nr); d.hid = e->up("hid", L.hid); d.nhid = e->up("nhid", L.nhid);
    d.tl = e->up("tl", L.tl); d.hl = e->up("hl", L.hl); d.ts = e->up("ts", L.ts); d.hs = e->up("hs", L.hs);
    d.tp = e->up("tp", L.tp); d.ta = e->up("ta", L.ta); d.hr = e->up("hr", L.hr);
    d.ce = e->up("ce", L.ce); d.ca1 = e->up("ca1", L.ca1); d.inc = e->up("inc", L.inc);
    d.A = e->alloc<u32>("A", L.ce.size() / PV * 288); d.A1 = e->alloc<u32>("A1", L.ca1.size() / PV * 192);
    d.nvtl = e->up("nvtl", L.nvtl); d.neel = e->up("neel", L.neel);
    d.cw = e->up("cw", L.cw); d.cq = e->up("cq", L.cq); d.ca = e->up("ca", L.ca); d.cl = e->up("cl", L.cl); d.pag = e->up("pag", L.pag); d.job = e->up("job", L.job); d.na = L.na;
    const size_t N = L.N, P = L.P, n = CD * L.C;
#define V4(k) d.k = e->alloc<float4>(#k, N)
    V4(x); V4(x0); V4(u); V4(att); V4(atts); V4(fa); V4(dx); V4(dl); V4(r); V4(q); d.z = e->alloc<uint4>("z", N); d.qc = e->alloc<float3>("qc", N); d.pc = e->alloc<u8>("pc", P); V4(R); V4(mid); d.pf = e->alloc<u8>("pf", P);
#undef V4
    d.D = e->alloc<uint4>("D", N); d.G = e->alloc<uint4>("G", N); d.p = e->alloc<uint2>("p", N * ITS);
    d.fx = e->alloc<i64>("fx", 3 * N); d.fd = e->alloc<int>("fd", 6 * N);
    d.pn = e->alloc<float2>("pn", N); d.fn = e->alloc<float>("fn", 2 * N);
    d.cen = e->alloc<float4>("cen", CN); d.cmid = e->up("cmid", L.mid);
    const size_t nn = (n + 63) & ~(size_t)63;
    d.Ki = e->alloc<float>("Ki", n * n); d.cr = e->alloc<float>("cr", n); d.cz = e->alloc<float>("cz", n); d.sc = e->alloc<float>("sc", 128);
    e->X = e->alloc<float>("X", nn * nn); e->Xw = e->alloc<float>("Xw", nn * nn);
    e->Pv = e->alloc<float>("Pv", 4096); e->Pc = e->alloc<float>("Pc", nn * 64); e->Pw = e->alloc<float>("Pw", nn * 64);
    d.tr = e->up("tr", Vec<u32>(N, ONE)); d.tw = e->up("tw", Vec<u64>(N, ~0ull));
    d.mark = e->alloc<u8>("mark", N); d.us = e->alloc<int>("us", N); d.opp = e->up("opp", L.opp); d.ng = e->up("ng", L.ng); d.nl = e->up("nl", L.nl); d.tc = e->up("tc", L.tc); d.nTC = (int)L.tc.size();
    d.act = e->alloc<int>("act", P); d.mact = e->alloc<u8>("mact", L.M); d.last = e->alloc<float>("last", P); d.met = e->alloc<u8>("met", P * P); e->alloc<u8>("on", P);
    e->on.assign(P, 1); e->was_on.assign(P, 0); e->quiet.assign(P, 0); e->turned = true;
    e->from.resize(N); e->seen.assign(P, 0);
    d.tv = e->up("tv", L.tv); d.mb = e->alloc<uint4>("mb", L.M); d.tb = e->alloc<uint4>("tb", d.T);
    d.gof = e->up("gof", L.gof); d.gn = e->up("gn", L.gn); d.gm = e->up("gm", L.gm); d.grid = e->up("grid", Vec<int>{(int)TOP, (int)TOP, (int)TOP, 0, 0, 0}); d.gs = 250000;
    d.capMM = in.capMM; d.capTT = in.capTT; d.capPR = in.capPR; d.capCN = in.capCN;
    d.mm = e->alloc<int2>("mm", d.capMM); d.tt = e->alloc<int2>("tt", d.capTT); d.cnt = e->alloc<int>("cnt", 10);
    d.pv = e->alloc<uint4>("pv", d.capPR); d.pe = e->alloc<uint4>("pe", d.capPR); d.kv = e->alloc<uint4>("kv", d.capPR); d.ke = e->alloc<uint4>("ke", d.capPR);
    d.con = e->alloc<Con>("con", d.capCN); d.co = e->alloc<Con>("co", d.capCN);
    d.rest = e->alloc<float>("rest", P + sizeof(Tally) / 4); d.tally = (Tally*)(d.rest + P);
    d.gap = e->alloc<float>("gap", 1); d.mt = e->up("mt", Vec<float>{1, .008f});
    if (bad) return false;
    cudaChannelFormatDesc cd = cudaCreateChannelDesc(16, 16, 16, 16, cudaChannelFormatKindFloat);
    CK(cudaMalloc3DArray(&e->arr, &cd, make_cudaExtent(in.sx, in.sy, in.sz)));
    cudaMemcpy3DParms cp{};
    cp.srcPtr = make_cudaPitchedPtr((void*)in.sdf, in.sx * 8, in.sx, in.sy);
    cp.dstArray = e->arr; cp.extent = make_cudaExtent(in.sx, in.sy, in.sz); cp.kind = cudaMemcpyDefault;
    CK(cudaMemcpy3D(&cp));
    cudaResourceDesc rd{}; rd.resType = cudaResourceTypeArray; rd.res.array.array = e->arr;
    cudaTextureDesc td{}; td.addressMode[0] = td.addressMode[1] = td.addressMode[2] = cudaAddressModeClamp; td.filterMode = cudaFilterModePoint; td.readMode = cudaReadModeElementType;
    CK(cudaCreateTextureObject(&d.sdf, &rd, &td, nullptr));
    d.so = f3(in.ox, in.oy, in.oz); d.si = 1 / in.cell; d.sn = make_int3(in.sx, in.sy, in.sz);
    CK(cudaHostAlloc(&e->rest, P * 4 + sizeof(Tally), cudaHostAllocDefault));
    CK(cudaHostAlloc(&d.wake, P, cudaHostAllocMapped));
    CK(cudaHostAlloc(&e->hx, N * 16, cudaHostAllocDefault));
    memset(d.wake, 0, P);
    return true;
}

static void groups(const Dev& d) {
    if (d.M > BIG) kGroups<true><<<std::max(48, (d.M + 1023) / 1024), 1024>>>(d);
    else kGroups<false><<<48, 1024, d.M * 8>>>(d);
}
static void search(Engine* e, const Cfg& c) {
    const Dev& d = e->d;
    kBoxes<<<(d.T + 127) / 128, 128>>>(d, c.reach);
    groups(d);
    kTriPairs<<<48 * 8, 128>>>(d);
    kFeatures<<<48 * 4, 128>>>(d, c.reach);
    if (d.Q) kNear<<<d.Q, 128>>>(d, c.reach);
    kSearched<<<1, 1>>>(d, c.mtrav);
    e->st.searches++;
    e->mt = 1;
}

// The search's grid goes where the garment is; one larger than it gets larger cells
static void center(Engine* e, const float4* x) {
    Dev& d = e->d;
    float a[3] = {1e30f, 1e30f, 1e30f}, b[3] = {-1e30f, -1e30f, -1e30f};
    for (int i = 0; i < d.N; i++) {
        if (e->L.rep[i] < 0) continue;
        const float v[3] = {x[i].x, x[i].y, x[i].z};
        for (int c = 0; c < 3; c++) { a[c] = std::min(a[c], v[c]); b[c] = std::max(b[c], v[c]); }
    }
    const float w = std::max(b[0] - a[0], std::max(b[1] - a[1], b[2] - a[2])) + 1;      // (half a meter to go on each side)
    if (!(w > 0 && w < 1e6f)) return;
    d.gs = std::min(250000.0f, TOP / w);
    const float h = .5f * TOP / d.gs;
    d.go = f3(.5f * (a[0] + b[0]) - h, .5f * (a[1] + b[1]) - h, .5f * (a[2] + b[2]) - h);
}

// the patches that take part
static int roster(Engine* e) {
    const int ret = -1;
    char (&err)[256] = e->err;
    bool& bad = e->bad;
    Dev& d = e->d;
    Vec<int> act; Vec<u8> g(d.M, 0);
    for (int p = 0; p < d.P; p++) if (e->on[p]) { act.push_back(p); for (int m : e->L.inGroup[p]) g[m] = 1; }
    d.nA = (int)act.size();
    if (d.nA) CK(cudaMemcpy(d.act, act.data(), d.nA * 4, cudaMemcpyHostToDevice));
    CK(cudaMemcpy(d.mact, g.data(), d.M, cudaMemcpyHostToDevice));
    u8* on = (u8*)e->mem["on"].first;
    CK(cudaMemcpy(on, e->on.data(), d.P, cudaMemcpyHostToDevice));
    kAwake<<<d.P, PV>>>(d, on, e->moved);
    CK(cudaGetLastError());
    for (int p = 0; p < d.P; p++) if (e->on[p] && !e->was_on[p]) { e->mt = 0; e->fresh = false; }      // (awake again: its pairs and its part of the coarse matrix are missing)
    e->was_on = e->on; e->turned = e->moved = false;
    return 0;
}
static void stir(Engine* e, int p) {                      // a patch and those next to it take part again
    e->since = 0;
    auto up = [&](int q) { if (!e->on[q]) { e->on[q] = 1; e->seen[q] = 0; e->turned = true; } e->quiet[q] = 0; };
    up(p);
    for (int q : e->L.near[p]) up(q);
}
static int pull(Engine* e) {                              // the new springs in place of the old ones
    const int ret = -1;
    char (&err)[256] = e->err;
    bool& bad = e->bad;
    const size_t a = e->was.size(), b = e->pulls.size(), m = std::max<size_t>(std::max(a, b), 1);
    if (m > e->pcap) { CK(cudaDeviceSynchronize()); if (e->pbuf) cudaFree(e->pbuf); e->pbuf = nullptr; CK(cudaMalloc(&e->pbuf, 2 * m * sizeof(Pull))); e->pcap = 2 * m; }
    if (a) { CK(cudaMemcpy(e->pbuf, e->was.data(), a * sizeof(Pull), cudaMemcpyHostToDevice)); kPull<<<((int)a + 127) / 128, 128>>>(e->d, e->pbuf, (int)a, 0); }
    if (b) { CK(cudaMemcpy(e->pbuf, e->pulls.data(), b * sizeof(Pull), cudaMemcpyHostToDevice)); kPull<<<((int)b + 127) / 128, 128>>>(e->d, e->pbuf, (int)b, 1); }
    CK(cudaGetLastError());
    bool same = a == b;
    for (size_t i = 0; same && i < b; i++) same = e->was[i].i == e->pulls[i].i && fabsf(e->was[i].k - e->pulls[i].k) < .2f * e->pulls[i].k;
    if (!same) e->fresh = false;                               // (a hand's hold changes the coarse matrix a lot)
    e->was = e->pulls; e->pulled = false;
    return 0;
}
// after a frame: patches that hardly moved for a while fall asleep; what moves wakes those next to it and those it touches. (Slow
// pulls too: what sleeps holds still, and the cloth in between would take all of the way)
static int doze(Engine* e, const Frame& f) {
    const int ret = -1;
    char (&err)[256] = e->err;
    bool& bad = e->bad;
    Dev& d = e->d;
    const int P = d.P;
    Vec<float> last(P);
    bool some = false;
    for (int p = 0; p < P; p++) { last[p] = e->on[p] ? e->rest[p] : -1; some |= !e->on[p]; }
    for (int p = 0; p < P; p++) if (e->on[p]) {
        const float4* x = e->hx + p * PV; float4* o = &e->from[p * PV];
        float m = 0;
        if (e->seen[p]) for (int i = 0; i < PV; i++) { const float a = x[i].x - o[i].x, b = x[i].y - o[i].y, c = x[i].z - o[i].z; m = std::max(m, a * a + b * b + c * c); }
        if (e->seen[p] && !(m > f.drift * f.drift)) continue;
        if (e->seen[p]) last[p] = std::max(last[p], 1.01f * f.stir);
        e->seen[p] = 1;
        std::copy(x, x + PV, o);
    }
    memset(d.wake, 0, P);
    if (some) {
        CK(cudaMemcpy(d.last, last.data(), P * 4, cudaMemcpyHostToDevice));
        kWake<<<48 * 4, 256>>>(d, 2 * f.c.cm + .001f, f.stir);
        CK(cudaDeviceSynchronize());
    }
    for (int p = 0; p < P; p++) {
        bool stirred = false;
        for (int q : e->L.near[p]) stirred |= last[q] > f.stir;
        if (e->on[p]) {
            e->quiet[p] = last[p] < f.still ? e->quiet[p] + 1 : 0;
            if (e->quiet[p] >= f.calm && !stirred) { e->on[p] = 0; e->turned = true; }
        } else if (stirred || d.wake[p]) { e->on[p] = 1; e->seen[p] = 0; e->quiet[p] = 0; e->turned = true; }
    }
    return 0;
}

static int roomC(const Dev& d) { return d.na * (d.na + 1) / 2 * 144; }
// The coarse inverse anew, from the last matrix
static void coarse(Engine* e, const float4* x, int contacts) {
    const Dev& d = e->d;
    const int n = CD * d.C, nn = (n + 63) & ~63, tn = nn >> 6;
    float* A = e->Xw;
    cudaMemsetAsync(d.Ki, 0, (size_t)n * n * 4);
    kCoarse<<<d.nA, 128, roomC(d)>>>(d, x);
    kCoarseCon<<<48, 128>>>(d, x, contacts);
    kWhole<<<nn, 128>>>(d, A, nn);
    kPivot<<<1, 160>>>(A, e->Pv, nn);
    for (int k = 0; k < tn; k++) {
        kPanel<<<4 * tn, 64>>>(A, e->Pv, e->Pc, e->Pw, nn, k);
        kTrail<<<tn * (tn + 1) / 2, 160>>>(A, e->Pv, e->Pc, e->Pw, nn, k);
    }
    kMirror<<<nn, 128>>>(A, e->X, nn);
    e->fresh = true;
}

constexpr int AT = 256;
static int roomA(const Dev& d) { return std::max(9 * d.we * PV * 4, (6 + PA) * PV * 4); }      // bytes
static int roomD(const Dev& d) { return (d.we + d.wa) * PV * 6; }
static int conBlocks(const Engine* e) { return std::min(96, std::max(e->ncon, 1) * 5 / 512 + 2); }        // for as many contacts as there were lately
static void solve(Engine* e, const Cfg& c) {
    Dev& d = e->d;
    const int cb = conBlocks(e);
    for (int i = 0;; i++) {
        const bool last = i == c.its - 1;
        kNodes<<<NS, 256>>>(d, e->X, i);
        kDir<<<cb + d.nA, 128, roomD(d)>>>(d, i, cb, last);
        if (last) break;
        kUpdate<<<d.nA, 128>>>(d, i);
    }
}

// counts the edges that go through triangles, and gets them pushed apart in this step
static int tangle(Engine* e, const Cfg& c) {
    const int ret = -1;
    char (&err)[256] = e->err;
    bool& bad = e->bad;
    Dev& d = e->d;
    cudaMemsetAsync(d.us, 0, (size_t)d.N * 4); cudaMemsetAsync(d.mark, 0, d.N); cudaMemsetAsync(d.cnt + 7, 0, 4);
    cudaMemsetAsync(d.fx, 0, (size_t)d.N * 24);
    kCross<<<48 * 4, 256>>>(d, c);
    kGrow<<<(d.T + 255) / 256, 256>>>(d);
    int n = 0;
    CK(cudaMemcpy(&n, d.cnt + 7, 4, cudaMemcpyDeviceToHost));
    if (e->crossed < 0 || n < e->fewest) { e->fewest = n; e->tries = 0; }
    const bool part = e->crossed > 0;                      // the last search left some pairs out
    e->crossed = n;
    if (n && ++e->tries < 400) { search(e, c); return 0; } // without the pairs around them
    if (n) { cudaMemsetAsync(d.us, 0, (size_t)d.N * 4); cudaMemsetAsync(d.mark, 0, d.N); cudaMemsetAsync(d.fx, 0, (size_t)d.N * 24); }        // no way out: left as they are
    d.tangled = 0;
    if (n || part || !e->mt) search(e, c);
    return 0;
}

static int substep(Engine* e, const Frame& f, int s) {
    const int ret = -1;
    char (&err)[256] = e->err;
    bool& bad = e->bad;
    Dev& d = e->d;
    const Cfg& c = f.c;
    const int G = 48 * 4;
    if (d.tangled && tangle(e, c)) return ret;
    std::swap(d.con, d.co);
    kPairs<<<G, 256>>>(d, c);
    kAssemble<<<d.nA, AT, roomA(d)>>>(d, c, s);
    if (!e->fresh) coarse(e, d.x, 5);
    solve(e, c);
    const int every = d.tangled ? 1 : std::max(f.every, 1);
    const bool fresh = s % every == 0 || !e->mt;
    kMove<<<d.nA, PV>>>(d, c, fresh ? std::min(every, f.substeps - s) - 1 : -1);
    e->st.its += c.its;
    if (fresh) search(e, c);
    for (int k = 0; k < f.rounds; k++) {
        if (k) kTight<false><<<G, 256>>>(d, c);
        else kTight<true><<<G, 256>>>(d, c);
        kSlide<<<d.nA, PV>>>(d, c, !k);
        kTrunc<<<G, 256>>>(d, c);
        if (k < f.rounds - 1) kApply<false><<<d.nA, PV>>>(d, c, !k);
        else kApply<true><<<d.nA, PV>>>(d, c, !k);
    }
    e->st.rounds += f.rounds;
    CK(cudaGetLastError());
    return 0;
}

// Room in the fixed-point sums and in the halves for the garment's stiffest fabric
static void fit(Dev& d, const Cfg& c) {
    float k = 0;
    for (int i = 0; i < 16; i++) k = std::max(k, std::max(c.mku[i], std::max(c.mkv[i], c.mks[i])));
    float s = 1;
    while (k * s > 8000) s *= .5f;
    d.fxs = 2097152 * s; d.mxs = 8192 * s; d.kxs = 512 * s; d.hsc = s;
}

static int frame(Engine* e, const Frame& in) {
    Frame f = in;
    if (e->layers) f.rounds *= 2;
    if (++e->since > f.patience) {                          // jammed somewhere, it would never come to rest by itself
        const float more = expf(fminf((e->since - f.patience) * f.settle * f.substeps * f.c.h, 20.0f));
        f.c.dry *= more; f.c.fade /= more * more;
    }
    const int ret = -1;
    char (&err)[256] = e->err;
    bool& bad = e->bad;
    e->st = Stat{};
    fit(e->d, f.c);
    if (++e->frames % 8 == 0) center(e, e->hx);
    if (e->pulled && pull(e)) return ret;
    if (e->turned && roster(e)) return ret;
    e->st.awake = e->d.nA; e->st.crossed = std::max(e->crossed, 0);
    if (!e->d.nA) return 0;                                 // all still
    const size_t nr = e->d.P * 4 + sizeof(Tally);
    cudaMemsetAsync(e->d.rest, 0, nr);
    if (e->d.nA < e->d.P) cudaMemsetAsync(e->d.met, 0, (size_t)e->d.P * e->d.P);
    if (!e->mt) search(e, f.c);                            // the first contacts
    for (int s = 0; s < f.substeps; s++) if (substep(e, f, s)) return ret;
    e->st.crossed = std::max(e->crossed, 0);
    CK(cudaMemcpyAsync(e->hx, e->d.x, (size_t)e->d.N * 16, cudaMemcpyDeviceToHost));
    CK(cudaMemcpyAsync(e->rest, e->d.rest, nr, cudaMemcpyDeviceToHost));
    CK(cudaDeviceSynchronize());
    e->fresh = false;
    const Tally& a = *(const Tally*)(e->rest + e->d.P);
    e->st.over = a.over; e->st.nvt = a.nvt; e->st.nee = a.nee; e->ncon = e->st.ncon = a.ncon; e->st.bad = a.bad;
    e->st.move = *std::max_element(e->rest, e->rest + e->d.P);
    float all = 0;
    for (int p = 0; p < e->d.P; p++) all += e->rest[p];
    if (all > FALL * f.c.h * e->d.P) e->since = 0;
    e->fails = a.bad ? e->fails + 1 : 0;
    e->layers = a.late > WAIT * a.way || (a.nvt + a.nee) / PV > MANY * e->d.nA ? 6 : std::max(e->layers - 1, 0);
    if (e->fails > 30) { snprintf(err, sizeof err, "the solve fails"); return ret; }
    if (f.calm && !e->d.tangled && doze(e, f)) return ret;
    return bad ? -1 : 0;
}

static bool fits(Engine* e) {                              // very long rows of the matrix have no room in a block's shared memory
    const Dev& d = e->d;
    int most = 0, dev = 0;
    auto ok = [&](auto* k, int more) { cudaFuncAttributes a{}; return cudaFuncGetAttributes(&a, k) == cudaSuccess && (int)a.sharedSizeBytes + more <= most; };
    if (cudaGetDevice(&dev) == cudaSuccess && cudaDeviceGetAttribute(&most, cudaDevAttrMaxSharedMemoryPerBlock, dev) == cudaSuccess && ok(kAssemble, roomA(d)) && ok(kDir, roomD(d)) && ok(kCoarse, roomC(d))) return true;
    snprintf(e->err, sizeof e->err, "a point has too many neighbors");
    return false;
}

extern "C" {
void* qc_new(const In* in, char* err, int nerr) {
    cudaGetLastError();                                    // (one that somebody left)
    Engine* e = new Engine;
    if (!build(*in, e->L) || !upload(*in, e) || !fits(e)) { snprintf(err, nerr, "%s", e->L.err[0] ? e->L.err : (e->err[0] ? e->err : "out of memory")); delete e; return nullptr; }
    return e;
}
void qc_free(void* p) { delete (Engine*)p; }
const char* qc_error(void* p) { return ((Engine*)p)->err; }
void qc_sizes(void* p, int* o) { const Engine* e = (Engine*)p; const int v[12] = {e->d.N, e->d.P, e->d.T, e->d.M, e->d.C, 0, e->d.Q, (int)e->L.hl.size(), (int)e->L.tl.size(), (int)e->L.ce.size(), e->L.m, 0}; memcpy(o, v, sizeof v); }
void qc_maps(void* p, int* slot, int* rep, int* hin) {
    const Lists& L = ((Engine*)p)->L;
    if (slot) std::copy(L.slot.begin(), L.slot.end(), slot);
    if (rep) std::copy(L.rep.begin(), L.rep.end(), rep);
    if (hin) std::copy(L.hinOf.begin(), L.hinOf.end(), hin);
}
int qc_put(void* p, const char* name, const void* src, size_t bytes) {
    Engine* e = (Engine*)p; auto i = e->mem.find(name);
    if (i == e->mem.end() || bytes > i->second.second) return -1;
    if (!strcmp(name, "x")) {                              // moved from outside: the pairs are void, and cloth may go through cloth
        e->mt = 0; e->crossed = -1; e->tries = 0; e->since = 0; e->layers = 6; e->d.tangled = 1; e->turned = e->moved = true;
        std::fill(e->on.begin(), e->on.end(), 1); std::fill(e->quiet.begin(), e->quiet.end(), 0);
        cudaMemset(e->d.mark, 0, e->d.N); cudaMemset(e->d.cnt + 5, 0, 8);
        std::fill(e->seen.begin(), e->seen.end(), 0);
        if (bytes == (size_t)e->d.N * 16) { memcpy(e->hx, src, bytes); center(e, e->hx); e->frames = 0; }
    }
    return cudaMemcpy(i->second.first, src, bytes, cudaMemcpyHostToDevice) == cudaSuccess ? 0 : -2;
}
int qc_get(void* p, const char* name, void* dst, size_t bytes) {
    Engine* e = (Engine*)p; auto i = e->mem.find(name);
    if (i == e->mem.end() || bytes > i->second.second) return -1;
    void* s = i->second.first;
    return cudaMemcpy(dst, s, bytes, cudaMemcpyDeviceToHost) == cudaSuccess ? 0 : -2;
}
void qc_wake(void* p, const int* v, int n) {              // these points (n < 0: all) take part again
    Engine* e = (Engine*)p;
    for (int i = 0; i < n; i++) stir(e, e->L.slot[v[i]] / PV);
    if (n < 0) for (int q = 0; q < e->d.P; q++) stir(e, q);
}
// The springs that pull during the next frame, all of them (none: n = 0): points, stiffness (N/m), and the places they
// pull to at its start and at its end. The last `loose` of them (a brush) hold nothing up. Points that are one share their springs.
void qc_pull(void* p, int n, const int* v, const float* k, const float* from, const float* to, int loose, int substeps) {
    Engine* e = (Engine*)p;
    std::map<int, int> at;
    Vec<double> a;                                         // stiffness, places x stiffness, stiffness of those that hold
    for (int i = 0; i < n; i++) {
        if (!(k[i] > 0)) continue;
        const int s = e->L.slot[v[i]];
        auto f = at.emplace(s, (int)at.size()).first;
        if ((size_t)f->second * 8 == a.size()) a.resize(a.size() + 8, 0.0);
        double* o = &a[(size_t)f->second * 8];
        o[0] += k[i];
        if (i < n - loose) o[7] += k[i];
        for (int c = 0; c < 3; c++) { o[1 + c] += (double)k[i] * from[3 * i + c]; o[4 + c] += (double)k[i] * to[3 * i + c]; }
    }
    Vec<Pull> q;
    for (auto& f : at) {
        const double* o = &a[(size_t)f.second * 8];
        const double s = 1 / o[0], h = s / substeps;
        q.push_back(Pull{f.first, (float)o[0], (float)(o[1] * s), (float)(o[2] * s), (float)(o[3] * s), (float)((o[4] - o[1]) * h), (float)((o[5] - o[2]) * h), (float)((o[6] - o[3]) * h), (float)o[7]});
    }
    // what pulls differently than in the last frame wakes the cloth there; what no longer holds as it did, all of it
    size_t i = 0, j = 0;
    bool same = q.size() == e->pulls.size(), less = false;
    while (i < q.size() || j < e->pulls.size()) {
        const int s = i < q.size() ? q[i].i : INT_MAX, o = j < e->pulls.size() ? e->pulls[j].i : INT_MAX;
        bool move = true;
        if (s == o) {
            const Pull &x = q[i], &y = e->pulls[j];
            move = fabsf(x.k - y.k) > 1e-4f * y.k || fabsf(x.ax - y.ax) + fabsf(x.ay - y.ay) + fabsf(x.az - y.az) > 2e-6f || fabsf(x.sx) + fabsf(x.sy) + fabsf(x.sz) > 1e-7f;
            same &= !memcmp(&x, &y, sizeof x);
            less |= x.hold < .999f * y.hold;
        } else { same = false; less |= o < s && e->pulls[j].hold > 0; }
        if (move) stir(e, std::min(s, o) / PV);
        i += s <= o; j += o <= s;
    }
    if (less) qc_wake(p, nullptr, -1);
    if (!same) { e->pulls.swap(q); e->pulled = true; }
}
void qc_places(void* p, const float* org, float* out) {   // the points after the last frame, in the garment's own order
    const Engine* e = (Engine*)p;
    for (int i = 0; i < e->L.n; i++) { const float4 x = e->hx[e->L.slot[i]]; out[3 * i] = x.x + org[0]; out[3 * i + 1] = x.y + org[1]; out[3 * i + 2] = x.z + org[2]; }
}
void qc_awake(void* p, u8* o) { Engine* e = (Engine*)p; std::copy(e->on.begin(), e->on.end(), o); }
// What can be done for the next frame while the caller shows this one
void qc_ahead(void* p) { Engine* e = (Engine*)p; if (e->d.nA && !e->fresh && !e->turned) coarse(e, e->d.x0, 6); }
int qc_frame(void* p, const Frame* f, Stat* s) { Engine* e = (Engine*)p; int r = frame(e, *f); if (s) *s = e->st; return r; }

// tests and timing: run one kernel, or time it
int qc_run(void* p, const char* k, const Frame* f, int reps, double* us) {
    Engine* e = (Engine*)p; Dev& d = e->d; const Cfg& c = f->c; const int G = 48 * 4; std::string s = k;
    const int n = CD * d.C, nn = (n + 63) & ~63, tn = nn >> 6;
    if (e->turned) roster(e);
    fit(d, c);
    auto go = [&]() {
        if (s == "pairs") { cudaMemsetAsync(d.cnt + 5, 0, 4); kPairs<<<G, 256>>>(d, c); }
        else if (s == "assemble") kAssemble<<<d.nA, AT, roomA(d)>>>(d, c, 0);
        else if (s == "coarse") { cudaMemsetAsync(d.Ki, 0, (size_t)n * n * 4); kCoarse<<<d.nA, 128, roomC(d)>>>(d, d.x); }
        else if (s == "coarsecon") kCoarseCon<<<48, 128>>>(d, d.x, 6);
        else if (s == "whole") kWhole<<<nn, 128>>>(d, e->Xw, nn);
        else if (s == "pivot") kPivot<<<1, 160>>>(e->Xw, e->Pv, nn);
        else if (s == "panel") kPanel<<<4 * tn, 64>>>(e->Xw, e->Pv, e->Pc, e->Pw, nn, tn / 2);
        else if (s == "trail") kTrail<<<tn * (tn + 1) / 2, 160>>>(e->Xw, e->Pv, e->Pc, e->Pw, nn, tn / 2);
        else if (s == "mirror") kMirror<<<nn, 128>>>(e->Xw, e->X, nn);
        else if (s == "coarse all") coarse(e, d.x, 6);
        else if (s == "solve") solve(e, c);
        else if (s == "gap") { cudaMemsetAsync(d.gap, 0x3f, 4); kGap<<<G, 256>>>(d); }
        else if (s == "dir") kDir<<<conBlocks(e) + d.nA, 128, roomD(d)>>>(d, 1, conBlocks(e), true);
        else if (s == "update") kUpdate<<<d.nA, 128>>>(d, 0);
        else if (s == "nodes") kNodes<<<NS, 256>>>(d, e->X, 0);
        else if (s == "move") kMove<<<d.nA, PV>>>(d, c, 0);
        else if (s == "tight") { cudaMemsetAsync(d.cnt + 8, 0, 8); kTight<true><<<G, 256>>>(d, c); }
        else if (s == "tight2") kTight<false><<<G, 256>>>(d, c);
        else if (s == "trunc") kTrunc<<<G, 256>>>(d, c);
        else if (s == "slide") kSlide<<<d.nA, PV>>>(d, c, true);
        else if (s == "apply") kApply<false><<<d.nA, PV>>>(d, c, true);
        else if (s == "boxes") kBoxes<<<(d.T + 127) / 128, 128>>>(d, c.reach);
        else if (s == "groups") { cudaMemsetAsync(d.cnt, 0, 4); groups(d); }
        else if (s == "tripairs") { cudaMemsetAsync(d.cnt + 1, 0, 4); kTriPairs<<<48 * 8, 128>>>(d); }
        else if (s == "features") { cudaMemsetAsync(d.cnt + 2, 0, 8); kFeatures<<<48 * 4, 128>>>(d, c.reach); }
        else if (s == "near") kNear<<<d.Q, 128>>>(d, c.reach);
        else if (s == "searched") kSearched<<<1, 1>>>(d, c.mtrav);
        else if (s == "search") search(e, c);
        else if (s == "end") kApply<true><<<d.nA, PV>>>(d, c, false);
        else return false;
        return true;
    };
    if (!go()) return -1;
    cudaDeviceSynchronize();
    if (us) {
        cudaEvent_t a, b; cudaEventCreate(&a); cudaEventCreate(&b);
        cudaEventRecord(a);
        for (int i = 0; i < reps; i++) go();
        cudaEventRecord(b); cudaEventSynchronize(b);
        float ms = 0; cudaEventElapsedTime(&ms, a, b); *us = ms * 1000.0 / reps;
        cudaEventDestroy(a); cudaEventDestroy(b);
    }
    cudaError_t r = cudaGetLastError();
    if (r != cudaSuccess) { snprintf(e->err, sizeof e->err, "%s: %s", k, cudaGetErrorString(r)); return -2; }
    return 0;
}
}
