# SPDX-License-Identifier: GPL-3.0-or-later
"""Painted pins held on the pattern (no bpy; a test feature).

A pin painted on the dressed garment (a vertex group, weights 0..1) is kept as a field on the 2D layout: for each
piece with paint, the painted vertices and one ring round them as layout points (mm), their triangles and weights.
The garment's mesh is made again by every run and its vertex numbers change (a piece turned Off and on renumbers
almost all of them), so a weight kept on a vertex number would land on the wrong place; a field on the layout lands
on the same place of the pattern on any mesh of it (a finer mesh, renumbered vertices).

  capture(flat, piece, F, w, names) -> {piece name: {'pts', 'tris', 'w'}}
  resolve(fields, flat, piece, names) -> w (n,)
  springs(w, mass, sink_mm, g) -> ke (n,) N/m per vertex

Softness is how far the garment would sink if all its weight hung on the pin (mm): the same "medium" means the same
on a light and a heavy garment. Three steps measured on a waistband pinned to the skin through a leg swing: firm
0.2 mm, medium 0.4 mm, soft 0.8 mm left the band 0.45, 0.9 and 1.55 mm from its dressed place (user 2026-12-09:
medium by default).
"""
import numpy as np

SINK_MM = {'FIRM': 0.2, 'MEDIUM': 0.4, 'SOFT': 0.8}
DEFAULT_SINK = 'MEDIUM'
KE_MAX = 2000.0          # N/m on one vertex: a small painted spot holding a heavy garment is capped (and said)


FLOOR = 1e-3                              # the least weight a resolved vertex keeps

def capture(flat, piece, F, w, names):
    """Per piece with any weight: the painted vertices and one ring round them, their triangles, their weights."""
    flat, piece, F, w = np.asarray(flat, float), np.asarray(piece), np.asarray(F), np.asarray(w, float)
    out = {}
    for p in np.unique(piece[w > 0]):
        on = (w > 0) & (piece == p)
        fp = F[(piece[F] == p).all(1)]
        ring = on.copy()
        ring[fp[on[fp].any(1)].ravel()] = True            # the weight falls to 0 on the ring
        keep = fp[ring[fp].all(1)]
        idx = np.unique(keep)
        re = -np.ones(len(flat), np.int64)
        re[idx] = np.arange(len(idx))
        out[str(names[int(p)])] = {'pts': flat[idx].round(4).tolist(), 'tris': re[keep].tolist(),
                                   'w': w[idx].round(4).tolist()}
    return out


def _pairs(Q, P, T, pad):
    """The points and the triangles whose boxes (pad mm larger) hold them: two arrays, by point and triangle."""
    lo, hi = P[T].min(1) - pad, P[T].max(1) + pad
    step, found = max(1, 4_000_000 // max(len(T), 1)), []
    for k in range(0, len(Q), step):
        q = Q[k:k + step, None]
        i, t = np.nonzero(((q >= lo) & (q <= hi)).all(2))
        found.append((i + k, t))
    return tuple(np.concatenate(v) for v in zip(*found)) if found else (np.zeros(0, int), np.zeros(0, int))


def _first(i, *keys):
    """The place of each point's best pair: the least of the first key, then of the next ones."""
    order = np.lexsort((*keys[::-1], i))
    return order[np.r_[True, i[order][1:] != i[order][:-1]]] if len(order) else order


def _locate(Q, P, T):
    """For each point: (triangle, barycentric (3,)) of the field triangle that holds it, or (-1, 0)."""
    out_t, out_b = np.full(len(Q), -1), np.zeros((len(Q), 3))
    i, t = _pairs(Q, P, T, 1e-6)
    a = P[T[t, 0]]
    v0, v1, v2 = P[T[t, 1]] - a, P[T[t, 2]] - a, Q[i] - a
    d00, d01, d11, d20, d21 = ((p * q).sum(1) for p, q in ((v0, v0), (v0, v1), (v1, v1), (v2, v0), (v2, v1)))
    den = d00 * d11 - d01 * d01
    den = np.where(np.abs(den) < 1e-30, 1e-30, den)
    bv, bw = (d11 * d20 - d01 * d21) / den, (d00 * d21 - d01 * d20) / den
    b = np.stack([1 - bv - bw, bv, bw], 1)
    m = b.min(1)
    k = _first(i, -m, t)
    k = k[m[k] >= -1e-6]
    out_t[i[k]], out_b[i[k]] = t[k], np.clip(b[k], 0, 1)
    return out_t, out_b


def _nearest_on_outline(Q, P, T, W, tol):
    """For each point: the weight at the nearest place of a triangle's edge, 0 where that is further than tol."""
    out = np.zeros(len(Q))
    i, t = _pairs(Q, P, T, tol)
    n = len(i)
    if not n:
        return out
    i, t, side = np.tile(i, 3), np.tile(t, 3), np.repeat(np.arange(3), n)
    u, v = T[t, side], T[t, (side + 1) % 3]
    s, e = P[u], P[v] - P[u]
    at = np.clip(((Q[i] - s) * e).sum(1) / np.maximum((e * e).sum(1), 1e-30), 0, 1)
    d = ((s + at[:, None] * e - Q[i]) ** 2).sum(1)
    k = _first(i, d, side, t)
    k = k[d[k] <= tol ** 2]
    out[i[k]] = (1 - at[k]) * W[u[k]] + at[k] * W[v[k]]
    return out


def resolve(fields, flat, piece, names, snap_mm=1e-3):
    """The weights on a mesh of the same pattern (flat in mm). A vertex outside its piece's field gets 0; one on the
    field's outline by rounding (within snap_mm) takes the outline's weight. A piece of the field that is gone is
    left out (missing() names it)."""
    flat, piece = np.asarray(flat, float), np.asarray(piece)
    w = np.zeros(len(flat))
    idx = {str(n): i for i, n in enumerate(names)}
    for name, f in (fields or {}).items():
        if name not in idx or not f.get('tris'):
            continue
        P, T, W = np.asarray(f['pts'], float), np.asarray(f['tris'], np.int64), np.asarray(f['w'], float)
        sel = np.nonzero((piece == idx[name]) & (flat >= P.min(0) - snap_mm).all(1) & (flat <= P.max(0) + snap_mm).all(1))[0]
        t, bc = _locate(flat[sel], P, T)
        val = np.zeros(len(sel))
        ok = t >= 0
        val[ok] = (bc[ok] * W[T[t[ok]]]).sum(1)
        val[~ok] = _nearest_on_outline(flat[sel[~ok]], P, T, W, snap_mm)
        w[sel] = np.maximum(w[sel], val)
    # below what a field keeps (4 decimals): the rounding of its points, not paint (it spread the paint a ring each
    # time a painted mesh was read and shown again)
    w[w < FLOOR] = 0.0
    return w


def missing(fields, names):
    return sorted(set(fields or {}) - {str(n) for n in names})


def springs(w, mass, sink_mm, g=9.81, ke_max=KE_MAX):
    """N/m per vertex: all the garment's weight on the pin would sink it sink_mm; each vertex's share by its mass x
    weight (a uniform paint on one fabric = by area). Returns (ke, capped count)."""
    w, mass = np.asarray(w, float), np.asarray(mass, float)
    share = mass * w
    if share.sum() <= 0:
        return np.zeros(len(w)), 0
    K = mass.sum() * g / (float(sink_mm) * 0.001)
    ke = K * share / share.sum()
    capped = int((ke > ke_max).sum())
    return np.minimum(ke, ke_max), capped


def sink_mm(step):
    if isinstance(step, (int, float)):
        return float(step)
    return SINK_MM.get(str(step).upper(), SINK_MM[DEFAULT_SINK])
