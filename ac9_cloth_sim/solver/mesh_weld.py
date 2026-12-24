# SPDX-License-Identifier: GPL-3.0-or-later
"""Vertices at the same place counted as one (numpy only: Blender, the solver's process and the tests import it).

A body exported for a game engine often has its vertices split along the UV seams and hard edges: it looks whole,
but its triangles share no vertex across a seam, so it is many islands (211 on a body a tester sent in). What reads
the body's connectivity then goes wrong: a horizontal section breaks into open pieces instead of closed loops (the
levels and guides are found far off, the tape girths are not found at all), and every seam reads as the edge of a
hole (the start check and Diagnose leave the faces next to it out). Those readers renumber the triangles with
weld_index first. The body's own vertices, their order and the triangles' order stay as they are, and so does what
the solver collides with (it goes by the triangles' places, not by which vertex they share).
"""
import numpy as np

TOL_MM = 0.01        # the tester merged within 0.01 mm; the split copies of one vertex lie far closer


def weld_index(co, tol=TOL_MM):
    """(n,) int64: for each vertex, the lowest index of the vertices at its place (within about tol, in co's units).
    Copies at exactly the same place (a seam's split copies) always merge. Of the pairs a little apart, two grids
    half a cell apart catch those that fall either side of one grid's cell wall; a pair across walls of both grids
    on different axes stays apart (0.036 % of 200,000 pairs 1e-4 mm apart, measured)."""
    co = np.asarray(co, float)
    n = len(co)
    rep = np.arange(n, dtype=np.int64)
    if n < 2 or not np.isfinite(co).all():
        return rep
    groups = []
    for shift in (0.0, 0.5):
        key = np.floor(co / tol + shift).astype(np.int64)
        _, inv = np.unique(key, axis=0, return_inverse=True)
        groups.append(inv.reshape(-1))
    while True:
        before = rep.copy()
        for inv in groups:
            low = np.full(int(inv.max()) + 1, n, np.int64)
            np.minimum.at(low, inv, rep)
            rep = low[inv]
        rep = rep[rep]
        if np.array_equal(rep, before):
            return rep


def open_faces(co, tri, tol=TOL_MM):
    """(len(tri),) bool: the triangles with a corner on an open edge (an edge of one triangle only), the edges taken
    by place. The run's start check and Diagnose leave these out of the inside-the-body test: next to a hole (a
    cropped body) the nearest face's normal says inside for cloth that is outside."""
    tri = np.asarray(tri, np.int64)
    if not len(tri):
        return np.zeros(0, bool)
    W = welded_tri(co, tri, tol)[0]
    E = np.sort(np.r_[W[:, [0, 1]], W[:, [1, 2]], W[:, [2, 0]]], 1)
    u, c = np.unique(E[:, 0] * len(co) + E[:, 1], return_counts=True)
    u = u[c == 1]
    on = np.zeros(len(co), bool)
    on[u // len(co)] = on[u % len(co)] = True
    return on[W].any(1)


def welded_tri(co, tri, tol=TOL_MM):
    """tri renumbered by weld_index (same shape, same order), and the number of vertices merged away."""
    tri = np.asarray(tri, np.int64)
    if not len(tri):
        return tri, 0
    rep = weld_index(co, tol)
    return rep[tri], int(len(rep) - len(np.unique(rep)))
