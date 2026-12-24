# SPDX-License-Identifier: GPL-3.0-or-later
"""The quick cloth engine (src/, CUDA) as a library: a garment in it, and the body's distance grid.

bin/ holds the library built from src/ by tools/build_quick_cloth.py. Its name carries the sources' hash, so a library
of other sources is never loaded; without one, Fast Preview runs on the full solver with fewer iterations."""
import ctypes as C
import hashlib
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
P, I, F = C.c_void_p, C.c_int, C.c_float


class Unavailable(Exception):
    pass


class In(C.Structure):
    _fields_ = ([(k, I) for k in ('n', 'nt', 'ne', 'ns')]
                + [(k, P) for k in ('flat', 'piece', 'tri', 'pose', 'area', 'mat', 'edge', 'hk', 'hr', 'spr', 'sdf')]
                + [(k, I) for k in ('sx', 'sy', 'sz')] + [(k, F) for k in ('ox', 'oy', 'oz', 'cell')]
                + [(k, I) for k in ('capPR', 'capMM', 'capTT', 'capCN', 'agg')])


class Cfg(C.Structure):
    _fields_ = ([(k, F) for k in ('h', 'gx', 'gy', 'gz', 'slack', 'rad', 'bk', 'bmu', 'bcap', 'cm', 'ck', 'cmu', 'reach',
                                  'mtrav', 'relax', 'dfloor', 'bdamp', 'dry', 'fade')]
                + [(k, F * 16) for k in ('mku', 'mkv', 'mks', 'mpu')] + [('tk', F), ('tmove', F), ('its', I)])


class Frame(C.Structure):
    _fields_ = [('substeps', I), ('rounds', I), ('every', I), ('calm', I), ('still', F), ('stir', F), ('drift', F), ('patience', I), ('settle', F), ('c', Cfg)]


class Stat(C.Structure):
    _fields_ = ([(k, I) for k in ('searches', 'nvt', 'nee', 'ncon', 'its', 'rounds', 'over', 'awake', 'crossed')]
                + [('move', F), ('bad', I)])


def stamp():
    """The sources' hash (line ends as in the repository)."""
    h = hashlib.sha256()
    for name in sorted(os.listdir(os.path.join(HERE, 'src'))):
        if name.endswith(('.h', '.cuh', '.cu')):
            with open(os.path.join(HERE, 'src', name), 'rb') as f:
                h.update(name.encode() + b'\0' + f.read().replace(b'\r\n', b'\n') + b'\0')
    return h.hexdigest()[:12]


def path():
    return os.path.join(HERE, 'bin', f'quick_cloth-{stamp()}.so')


_LIB = None
THICK = 5000.                       # N/m: a fabric this stiff to stretch is canvas or leather


def library(file=None):
    global _LIB
    if _LIB is not None and file is None:
        return _LIB
    p = file or path()
    if not os.path.exists(p):
        raise Unavailable('no library built from these sources (tools/build_quick_cloth.py)')
    try:
        L = C.CDLL(p)
    except OSError as e:
        raise Unavailable(f'the library cannot be loaded: {e}') from None
    L.qc_new.restype = P
    L.qc_error.restype = C.c_char_p
    for name, types in dict(
            qc_new=[C.POINTER(In), C.c_char_p, I], qc_free=[P], qc_error=[P], qc_sizes=[P, P], qc_maps=[P, P, P, P],
            qc_put=[P, C.c_char_p, P, C.c_size_t], qc_get=[P, C.c_char_p, P, C.c_size_t],
            qc_frame=[P, C.POINTER(Frame), C.POINTER(Stat)], qc_run=[P, C.c_char_p, C.POINTER(Frame), I, P],
            qc_ahead=[P], qc_wake=[P, P, I], qc_awake=[P, P], qc_pull=[P, I, P, P, P, P, I, I], qc_places=[P, P, P]).items():
        getattr(L, name).argtypes = types
    if file is None:
        _LIB = L
    return L


class _Kernels:
    """The body grid's, made at the first use. (In a class: a solver process that is kept for the next run copies the
    modules' plain values, and a kernel cannot be copied.)"""
    made = None


def _kernels():
    if _Kernels.made is None:
        import warp as wp

        @wp.kernel
        def sides(m: wp.uint64, x: wp.array(dtype=wp.vec3), t: wp.array(dtype=int), closed: int, out: wp.array(dtype=int)):
            # 1: a triangle inside the body (two overlapping parts): nothing outside may be pushed towards it.
            # 2: one of an open surface (a floor, a garment): its back is not inside anything
            i = wp.tid()
            a = x[t[3 * i]]
            b = x[t[3 * i + 1]]
            c = x[t[3 * i + 2]]
            p = (a + b + c) / 3.0
            n = wp.normalize(wp.cross(b - a, c - a)) * 2e-4
            q = wp.mesh_query_point_sign_winding_number(m, p + n, 1.0)
            if q.result and q.sign < 0.0:
                out[i] = 1
                return
            if closed:
                return
            # (just behind a large plane the number is 1/2, give or take the approximation: not inside)
            q = wp.mesh_query_point_sign_winding_number(m, p - n, 1.0, 2.0, 0.75)
            if q.result and q.sign > 0.0:
                out[i] = 2

        @wp.kernel
        def blocks(full: wp.uint64, seen: wp.uint64, o: wp.vec3, h: float, nx: int, ny: int, near: wp.array(dtype=float)):
            # the distance of each block's middle, < 0 inside (known only where no surface goes through the block)
            i = wp.tid()
            p = o + (wp.vec3(float(i % nx), float((i // nx) % ny), float(i // (nx * ny))) * float(BLOCK) + wp.vec3(MID, MID, MID)) * h
            q = wp.mesh_query_point_no_sign(seen, p, 1000.0)
            d = wp.length(p - wp.mesh_eval_position(seen, q.face, q.u, q.v))
            if d > CORNER * h and wp.mesh_query_point_sign_winding_number(full, p, 1000.0).sign < 0.0:
                d = -d
            near[i] = d

        @wp.kernel
        def cells(full: wp.uint64, seen: wp.uint64, o: wp.vec3, h: float, n: wp.vec3i, m: wp.vec3i, pick: wp.array(dtype=int),
                  near: wp.array(dtype=float), back: wp.array(dtype=int), out: wp.array(dtype=wp.vec4h)):
            i = wp.tid()
            b = pick[i // (BLOCK * BLOCK * BLOCK)]
            k = i % (BLOCK * BLOCK * BLOCK)
            x = k % BLOCK
            y = (k // BLOCK) % BLOCK
            z = k // (BLOCK * BLOCK)
            off = wp.length(wp.vec3(float(x) - MID, float(y) - MID, float(z) - MID)) * h
            x += b % m[0] * BLOCK
            y += (b // m[0]) % m[1] * BLOCK
            z += b // (m[0] * m[1]) * BLOCK
            if x >= n[0] or y >= n[1] or z >= n[2]:
                return
            p = o + wp.vec3(float(x), float(y), float(z)) * h
            q = wp.mesh_query_point_no_sign(seen, p, wp.abs(near[b]) + off + 1e-4)
            d = p - wp.mesh_eval_position(seen, q.face, q.u, q.v)
            g = 1.0
            if wp.abs(near[b]) > CORNER * h:
                g = wp.sign(near[b])
            elif wp.mesh_query_point_sign_winding_number(full, p, 1000.0).sign < 0.0:
                g = -1.0
            if g > 0.0 and wp.length(d) < BACK and back[q.face] > 0:
                # behind an open surface: inside, so far as it is not past its border
                e = back[q.face]
                w = wp.vec3(q.u, q.v, 1.0 - q.u - q.v)
                k = int(0)
                for j in range(3):
                    if w[j] < 1e-5:
                        k += 1 << j
                rim = (k == 1 and (e & 2) > 0) or (k == 2 and (e & 4) > 0) or (k == 4 and (e & 8) > 0)
                rim = rim or (k == 6 and (e & 16) > 0) or (k == 5 and (e & 32) > 0) or (k == 3 and (e & 64) > 0)
                if not rim and wp.mesh_query_point_sign_normal(seen, p, wp.length(d) + 1e-4).sign < 0.0:
                    g = -1.0
            r = wp.mesh_eval_face_normal(seen, q.face)
            if wp.length(d) > 1e-4:                         # (closer to it, d is mostly rounding)
                r = wp.normalize(d) * g
            out[x + n[0] * (y + n[1] * z)] = wp.vec4h(wp.vec4(r[0], r[1], r[2], wp.length(d) * g))

        _Kernels.made = sides, blocks, cells
    return _Kernels.made


BLOCK = 4                           # cells along each side of a block
MID = (BLOCK - 1) / 2               # its middle, and how far its corners are from there (cells)
CORNER = MID * 3 ** .5
BACK = .01                          # m: how thick an open surface counts as, behind it


class Body:
    """The still body's distance grid: per cell the way out and how far it is (m, < 0 inside). A body too large for one
    (with a floor, say) is cut to what lies around the garment; `left` tells when that is no longer enough."""

    CELLS = 24_000_000              # at most: 16 bytes each on the GPU
    FAR = 5                         # cells: further out than a point goes in a step, all that counts is that it is far
    AROUND = (1.0, .8, .6, .45, .3, .2)      # m

    def __init__(self, verts, tris, near, cell=.004, pad=.012):
        import warp as wp
        verts, tris = np.asarray(verts, np.float32), np.asarray(tris, np.int32).reshape(-1)
        lo, hi = verts.min(0) - pad, verts.max(0) + pad
        self.room = None            # the garment has to stay in here
        if self._cells(lo, hi, cell).prod() > self.CELLS:
            near = np.asarray(near, np.float32)
            for way in self.AROUND:
                a, b = near.min(0) - way, near.max(0) + way
                cut = np.maximum(lo, np.minimum(a, hi - 4 * cell)), np.minimum(hi, np.maximum(b, lo + 4 * cell))
                if self._cells(*cut, cell).prod() <= self.CELLS:
                    break
            else:
                raise Unavailable('the body around the garment is too large')
            self.room = np.where(a > lo, a + .03, -np.inf), np.where(b < hi, b - .03, np.inf)
            lo, hi = cut
        self.n, self.origin, self.cell = self._cells(lo, hi, cell).astype(int), lo, float(cell)
        sides, blocks, cells = _kernels()
        x = wp.array(verts, dtype=wp.vec3)
        t = wp.array(tris, dtype=int)
        full = wp.Mesh(x, t, support_winding_number=True)
        b = wp.zeros(len(tris) // 3, dtype=int)
        tris = tris.reshape(-1, 3)
        wp.launch(sides, len(b), inputs=[full.id, x, t, int(_closed(tris, len(verts))), b])
        b = b.numpy()
        tris = tris[b != 1]
        back = wp.array(_borders(verts, tris, b[b != 1] == 2), dtype=int)
        seen = wp.Mesh(x, wp.array(tris.ravel(), dtype=int))
        n, m, o = wp.vec3i(*self.n.tolist()), (self.n + BLOCK - 1) // BLOCK, wp.vec3(*lo.tolist())
        near = wp.empty(int(m.prod()), dtype=float)
        wp.launch(blocks, len(near), inputs=[full.id, seen.id, o, float(cell), int(m[0]), int(m[1]), near])
        pick = wp.array(np.flatnonzero(near.numpy() < (CORNER + self.FAR) * cell), dtype=int)
        self.grid = wp.full(int(self.n.prod()), wp.vec4h(0.0, 0.0, 1.0, 1.0), dtype=wp.vec4h)
        wp.launch(cells, len(pick) * BLOCK ** 3, inputs=[full.id, seen.id, o, float(cell), n, wp.vec3i(*m.tolist()), pick, near, back, self.grid])

    @staticmethod
    def _cells(lo, hi, cell):
        return np.ceil((hi - lo).astype(np.float64) / cell) + 1

    def left(self, x):
        """Has the garment left the part of the body that is in the grid?"""
        return self.room is not None and bool((x.min(0) < self.room[0]).any() or (x.max(0) > self.room[1]).any())


def _same(a):
    """A number for each row of a (n x 3, 32-bit floats): equal rows have the same one."""
    k = (np.ascontiguousarray(a, np.float32) + 0.0).view(np.uint32).astype(np.uint64)
    return (k * np.array([0x9E3779B97F4A7C15, 0xC2B2AE3D27D4EB4F, 0x165667B19E3779F9], np.uint64)).sum(1)


def _closed(t, n):
    """Every edge has a triangle on each side: as often this way round as that way (their random numbers then cancel)."""
    r = np.random.default_rng(1).integers(0, 1 << 63, n, np.uint64) * 2 + 1
    a, b = t.ravel(), t[:, [1, 2, 0]].ravel()
    k = r[a] * r[b]
    return int(np.where(a < b, k, 0 - k).sum()) == 0


def _borders(x, t, open_):
    """Per triangle 0, or for one of an open surface 1 + 2, 4, 8: the side across from its corner 0, 1, 2 is on the border,
    + 16, 32, 64: that corner is."""
    out = np.zeros(len(t), np.int32)
    if not open_.any():
        return out
    _, same = np.unique(_same(x), return_inverse=True)      # (corners in one place are one)
    t = same.ravel()[t]
    e = np.sort(np.concatenate([t[:, [1, 2]], t[:, [2, 0]], t[:, [0, 1]]]), 1).astype(np.int64)
    _, i, n = np.unique(e[:, 0] * len(x) + e[:, 1], return_inverse=True, return_counts=True)
    rim = n[i.ravel()] == 1
    at = np.zeros(len(x), bool)
    at[e[rim].ravel()] = True
    rim = rim.reshape(3, -1)
    for k in range(3):
        out += (rim[k] * 2 + at[t[:, k]] * 16) << k
    return np.where(open_, out + 1, 0).astype(np.int32)


class Cloth:
    """A garment whose stitches are closed. `g`: flat (n x 2, m), piece (n), tri (nt x 3), pose (nt x 4), area (nt),
    materials (nt x (ku, kv, ks)), edge (ne x 4), hinge_k, hinge_rest (ne), stitches (ns x 2), mass (n, 0 = held)."""

    def __init__(self, g, body, x, v, lib=None, caps=None, **par):
        nt = len(g['tri'])                                  # the lists have room for many layers: point and edge pairs, groups, triangle pairs, contacts
        caps = caps or (max(1 << 20, 24 * nt), max(1 << 17, 4 * nt), max(1 << 20, 48 * nt), max(1 << 17, 3 * nt))
        self.L = library(lib)
        self.p = None
        self._keep = []

        def a(v, t):
            v = np.ascontiguousarray(v, t)
            self._keep.append(v)
            return v.ctypes.data
        mats = np.asarray(g['materials'], np.float32)
        _, i, mat = np.unique(_same(mats), return_index=True, return_inverse=True)
        self.mats = mats[i]
        if len(self.mats) > 16:
            raise Unavailable('more than 16 fabrics')
        x = np.asarray(x, np.float64)
        self.n = len(x)
        self.org = ((x.min(0) + x.max(0)) / 2).astype(np.float32)
        s = np.asarray(g['stitches'], np.int32).reshape(-1, 2)
        k = In(n=self.n, nt=nt, ne=len(g['edge']), ns=len(s), flat=a(g['flat'], np.float32),
               piece=a(g['piece'], np.int32), tri=a(g['tri'], np.int32), pose=a(np.reshape(g['pose'], (-1, 4)), np.float32),
               area=a(g['area'], np.float32), mat=a(mat.ravel(), np.int32), edge=a(g['edge'], np.int32),
               hk=a(g['hinge_k'], np.float32), hr=a(g['hinge_rest'], np.float32), spr=a(s, np.int32),
               sdf=body.grid.ptr, sx=int(body.n[0]), sy=int(body.n[1]), sz=int(body.n[2]),
               ox=body.origin[0] - self.org[0], oy=body.origin[1] - self.org[1], oz=body.origin[2] - self.org[2],
               cell=body.cell, capPR=caps[0], capMM=caps[1], capTT=caps[2], capCN=caps[3], agg=0)
        err = C.create_string_buffer(256)
        self.p = self.L.qc_new(C.byref(k), err, 256)
        self._keep = []
        if not self.p:
            raise Unavailable(err.value.decode(errors='replace'))
        z = np.zeros(12, np.int32)
        self.L.qc_sizes(self.p, z.ctypes.data)
        self.N, self.P, self.nh = int(z[0]), int(z[1]), int(z[7])
        self.slot, self.rep, self.hin = np.zeros(self.n, np.int32), np.zeros(self.N, np.int32), np.zeros(self.nh, np.int32)
        self.L.qc_maps(self.p, self.slot.ctypes.data, self.rep.ctypes.data, self.hin.ctypes.data)
        self.ok = self.rep >= 0
        self.count = np.maximum(np.bincount(self.slot, minlength=self.N), 1)
        self.hinge_k = np.asarray(g['hinge_k'], np.float32)
        self.stat = Stat()
        self.settings(**par)
        self.set(x, v, g['mass'])

    def settings(self, substeps=10, its=2, rounds=2, every=2, calm=12, still=.0048, stir=.0144, drift=1e-4, fastest=2., reach=None, slack=1e-4,
                 relax=.85, gravity=-9.81, fps=60, radius=.0015, body_k=2122., body_mu=.707, body_cap=.005, gap=.0003, cloth_k=1745.,
                 cloth_mu=.5, bend_damp=.05, dry=(.05, .1), settle=(2., 3.), push=.02, **more):
        """`its`: iterations of the solve in each substep, `rounds`: tries to go what is left of the way, `every`: substeps per
        search, which finds what can get closer than `reach` (a little more than `gap`, where cloth begins to press on cloth;
        with twice that every layer would also be paired with the next but one). Cloth slower than `still` (m/s) for `calm`
        frames sleeps, faster than `stir` it wakes what it touches; one that has gone `drift` (m) is not still, and wakes the
        cloth next to it, however slow it is. `dry`: friction inside the cloth, which brings it to rest: the part of its weight
        it takes to overcome it, and the speed (m/s) at which half of it is left. `settle`: cloth that still moves this many seconds after the last pull is brought to rest
        (its layers are jammed); that friction grows, e-fold so many times a second. `push`: the part of the stretch stiffness that is left
        where cloth is pushed together: real cloth gives way there in folds finer than the mesh, and with all of it even
        thin cloth stands stiff instead of hanging in folds. Canvas and leather (over THICK) keep all of it."""
        h = 1.0 / fps / substeps
        c = Cfg(h=h, gz=gravity * h * h, slack=slack, rad=radius, bk=body_k, bmu=body_mu, bcap=body_cap, cm=gap, ck=cloth_k,
                cmu=cloth_mu, reach=reach or gap + 1e-4, mtrav=fastest * h, relax=relax, dfloor=1e-5, bdamp=bend_damp / h, tk=3000.,
                tmove=.002, its=its, dry=dry[0] * 9.81 * h * h, fade=1 / (dry[1] * h) ** 2)
        for i, m in enumerate(self.mats):
            c.mku[i], c.mkv[i], c.mks[i] = m
            c.mpu[i] = push if max(m[0], m[1]) < THICK else 1.0
        for k, v in more.items():
            setattr(c, k, v)
        self.f = Frame(substeps, rounds, every, calm, still * h, stir * h, drift, round(settle[0] * fps), settle[1], c)

    def gravity(self, g):
        self.f.c.gz = g * self.f.c.h ** 2
        self.wake()

    def close(self):
        if self.p:
            self.L.qc_free(self.p)
            self.p = None

    __del__ = close

    def _put(self, name, v):
        v = np.ascontiguousarray(v, np.float32)
        if self.L.qc_put(self.p, name.encode(), v.ctypes.data, v.nbytes) != 0:
            raise RuntimeError(f'the GPU did not take {name}')

    def _get(self, name, shape):
        v = np.zeros(shape, np.float32)
        if self.L.qc_get(self.p, name.encode(), v.ctypes.data, v.nbytes) != 0:
            raise RuntimeError(f'the GPU did not give {name}')
        return v

    def _mean(self, a):
        a = np.asarray(a, np.float64)
        return np.stack([np.bincount(self.slot, a[:, i], self.N) for i in range(3)], 1) / self.count[:, None]

    def set(self, x, v, mass):
        """Places (m), speeds (m/s) and masses (kg, 0: held) of all points; nothing touches yet."""
        c = self.f.c
        m = np.asarray(mass, np.float64)
        held = np.bincount(self.slot, m <= 0, self.N) > 0
        w = np.where(self.ok & ~held, np.bincount(self.slot, m, self.N), 0) / c.h ** 2
        a = np.zeros((self.N, 4), np.float32)
        a[:, :3] = np.where(self.ok[:, None], self._mean(np.asarray(x, np.float64) - self.org), 0)
        a[:, 3] = w
        p = a[self.ok, :3]
        _, i, n = np.unique(_same(p), return_inverse=True, return_counts=True)
        twin = n[i] > 1                          # points in one place would hold each other fast: a little apart
        p[twin] += np.random.default_rng(0).choice([-3e-5, 3e-5], (int(twin.sum()), 3))
        a[self.ok, :3] = p
        u = np.zeros((self.N, 4), np.float32)
        u[:, :3] = self._mean(v) * c.h * ~held[:, None]
        self._put('u', u)
        self._put('dl', u)                       # (where the first solve starts)
        self._put('fa', np.zeros((self.N, 4)))
        self._put('x', a)
        self.x = np.zeros((self.n, 3), np.float32)
        self.x[:] = x

    def hinge_rest(self, rest):
        self._put('hr', np.stack([self.hinge_k[self.hin], np.asarray(rest, np.float32)[self.hin]], 1))
        self.wake()

    def wake(self, ids=None):
        v = np.ascontiguousarray([] if ids is None else ids, np.int32)
        self.L.qc_wake(self.p, v.ctypes.data, -1 if ids is None else len(v))

    def pull(self, ids, k, start, end, loose=0):
        """The springs that pull during the next frame, all of them: points, N/m, the places (m) at its start and end. The
        last `loose` ones hold nothing up (a brush); when another one goes or gets weaker, all of the cloth wakes."""
        ids = np.ascontiguousarray(ids, np.int32)
        k = np.ascontiguousarray(k, np.float32)
        a = np.ascontiguousarray(np.asarray(start, np.float64).reshape(-1, 3) - self.org, np.float32)
        b = np.ascontiguousarray(np.asarray(end, np.float64).reshape(-1, 3) - self.org, np.float32)
        self.L.qc_pull(self.p, len(ids), ids.ctypes.data, k.ctypes.data, a.ctypes.data, b.ctypes.data, loose, self.f.substeps)

    def frame(self):
        """One frame; True when anything moved (self.x: the new places)."""
        if self.L.qc_frame(self.p, C.byref(self.f), C.byref(self.stat)) != 0:
            raise RuntimeError(self.L.qc_error(self.p).decode(errors='replace'))
        if not self.stat.awake:
            return False
        self.L.qc_places(self.p, self.org.ctypes.data, self.x.ctypes.data)
        return True

    def ahead(self):
        """What the next frame needs of this one, made while the caller shows it."""
        self.L.qc_ahead(self.p)

    def speeds(self):
        """The points' speeds now (m/s)."""
        return self._get('u', (self.N, 4))[self.slot, :3] / self.f.c.h
