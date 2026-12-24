# SPDX-License-Identifier: GPL-3.0-or-later
"""The triangle under the mouse, straight from a mesh's arrays: a search tree of a cloth that moves takes longer to
build than this takes to ask."""
import numpy as np


def first_hit(co, tris, origin, direction):
    """(point (3,), triangle) where the ray from origin along direction first meets the triangles (m x 3 vertex ids of
    co), or None."""
    d = np.asarray(direction, np.float64)
    d = d / np.linalg.norm(d)
    o = np.asarray(origin, np.float64)
    if not len(tris):
        return None
    u = np.cross(d, np.eye(3)[np.argmin(np.abs(d))])
    u /= np.linalg.norm(u)
    x, y, z = ((np.asarray(co, np.float64) - o) @ np.stack([u, np.cross(d, u), d], 1)).T
    a, b, c = np.asarray(tris).T
    xa, ya, xb, yb, xc, yc = x[a], y[a], x[b], y[b], x[c], y[c]
    # seen along the ray: twice the area of the ray's point with each edge, of one sign where the triangle covers it
    wc, wa, wb = xa * yb - xb * ya, xb * yc - xc * yb, xc * ya - xa * yc
    on = np.nonzero(((wa >= 0) & (wb >= 0) & (wc >= 0) | (wa <= 0) & (wb <= 0) & (wc <= 0)) & (wa + wb + wc != 0))[0]
    if not len(on):
        return None
    t = (wa[on] * z[a[on]] + wb[on] * z[b[on]] + wc[on] * z[c[on]]) / (wa + wb + wc)[on]
    t[t <= 0] = np.inf
    i = int(np.argmin(t))
    return None if not np.isfinite(t[i]) else (o + d * t[i], int(on[i]))
