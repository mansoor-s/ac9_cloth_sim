# SPDX-License-Identifier: GPL-3.0-or-later
"""Fast Preview's quick engine (solver/quick_cloth): its library, its hand, that cloth never goes through cloth and comes to rest.

Run: python tests/test_quick_cloth.py   (the engine's own tests need an NVIDIA GPU and warp, else they are skipped)"""
import copy
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace as NS

import numpy as np

HERE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(HERE), str(HERE / 'solver')]
from core.ray_pick import first_hit                       # noqa: E402
from core.recipe import fast_preview                      # noqa: E402
from quick_cloth import engine, live                      # noqa: E402

try:
    import warp
    GPU = warp.is_cuda_available() and engine.library() is not None
except (ImportError, engine.Unavailable):
    GPU = False


def sheet(n, side, z=0.0, turn=0.0):
    """A square of cloth of n x n points."""
    a = np.linspace(-side / 2, side / 2, n)
    x, y = np.meshgrid(a, a)
    flat = np.c_[x.ravel(), y.ravel()]
    i = np.arange(n * n).reshape(n, n)
    p, q, r, s = i[:-1, :-1].ravel(), i[:-1, 1:].ravel(), i[1:, :-1].ravel(), i[1:, 1:].ravel()
    c, d = np.cos(turn), np.sin(turn)
    return flat, np.r_[np.c_[p, q, r], np.c_[q, s, r]], np.c_[flat @ [[c, d], [-d, c]], np.full(n * n, z)]


def garment(flat, tri, piece, stitches=(), gram=140.0):
    a, b = flat[tri[:, 1]] - flat[tri[:, 0]], flat[tri[:, 2]] - flat[tri[:, 0]]
    det = a[:, 0] * b[:, 1] - a[:, 1] * b[:, 0]
    pose = np.stack([b[:, 1], -b[:, 0], -a[:, 1], a[:, 0]], 1) / det[:, None]
    e, two = {}, []
    for t, f in enumerate(tri):
        for k in range(3):
            i, j, o = int(f[k]), int(f[(k + 1) % 3]), int(f[(k + 2) % 3])
            if (j, i) in e:
                two.append((e[j, i], o, j, i))
            e[i, j] = o
    edge = np.array(two, np.int32)
    mass = np.zeros(len(flat))
    np.add.at(mass, tri.ravel(), np.repeat(det / 6 * gram / 1000, 3))
    return dict(flat=flat, piece=piece, tri=tri, pose=pose, area=det / 2, materials=np.full((len(tri), 3), (2000., 2000., 100.)),
                edge=edge, hinge_k=np.full(len(edge), 2e-6), hinge_rest=np.zeros(len(edge)),
                stitches=np.asarray(stitches, np.int32).reshape(-1, 2), mass=mass)


def crossings(X, tri):
    """Edges that go through a triangle they have no corner in, by the plain rule."""
    E = np.unique(np.sort(np.r_[tri[:, :2], tri[:, 1:], tri[:, [0, 2]]], 1), axis=0)
    lo, hi = X[tri].min(1), X[tri].max(1)
    a, b, c = (X[tri[:, k]] for k in range(3))
    n = np.cross(b - a, c - a)
    found = 0
    for i, j in E:
        p, q = X[i], X[j]
        on = np.nonzero((np.minimum(p, q) <= hi).all(1) & (np.maximum(p, q) >= lo).all(1) & ~(np.isin(tri, (i, j)).any(1)))[0]
        if not len(on):
            continue
        s, t = ((p - a[on]) * n[on]).sum(1), ((q - a[on]) * n[on]).sum(1)
        m = s * t < 0
        on, s, t = on[m], s[m], t[m]
        x = p + (q - p) * (s / (s - t))[:, None]
        ok = np.ones(len(on), bool)
        for u, v in ((a, b), (b, c), (c, a)):
            ok &= (np.cross(v[on] - u[on], x - u[on]) * n[on]).sum(1) > 0
        found += int(ok.sum())
    return found


class Plain(unittest.TestCase):
    def test_fast_preview_asks_for_the_quick_engine(self):
        cfg = {'iterations': 12, 'live_every': 4}
        self.assertEqual((fast_preview(cfg)['quick_cloth'], cfg), (True, {'iterations': 12, 'live_every': 4}))

    def test_the_library_is_built_from_these_sources(self):
        self.assertTrue(Path(engine.path()).is_file(), 'run tools/build_quick_cloth.py')

    def test_the_library_does_not_tell_where_it_was_built(self):
        lib = Path(engine.path()).read_bytes()
        for path in (str(Path.home()), '/home/', str(HERE)):
            self.assertNotIn(path.encode(), lib)

    def test_the_hand_pulls_with_a_bounded_force_and_reaches_the_mouse(self):
        _f, _t, X = sheet(12, 0.1)
        for ids in (np.arange(3), np.arange(144)):
            hand, goal = live.Hand(ids, X), X[ids].mean(0) + (0.4, 0, 0.3)
            for _ in range(5):                             # the cloth does not follow
                _i, k, a, b = hand.pull(X, goal, 60)
                self.assertLessEqual(np.linalg.norm(b.mean(0) - a.mean(0)), live.HAND_SPEED / 60 + 1e-6)
                self.assertLessEqual(k.sum() * np.linalg.norm((b - X[ids]).mean(0)), live.HAND_K[0] * live.HAND_AHEAD + 1e-3)
            for _ in range(200):                           # it follows
                Y = X.copy()
                Y[ids] = hand.pull(Y, goal, 60)[3]
                X = Y
            np.testing.assert_allclose(X[ids].mean(0), goal, atol=1e-4)

    def test_what_fails_goes_back_to_the_full_solver(self):
        class State:
            def __init__(self):
                self.x = self.v = None
                self.particle_q = NS(assign=lambda a: setattr(self, 'x', np.array(a)))
                self.particle_qd = NS(zero_=lambda: setattr(self, 'v', 0))

        class Cloth:
            x, closed = np.ones((4, 3), np.float32), False

            def pull(self, *a):
                pass

            def frame(self):
                self.x = self.x * np.nan
                return True

            def speeds(self):
                return np.ones((4, 3))

            def close(self):
                self.closed = True

        def fail(*a):
            raise RuntimeError('GPU')

        def wrong(*a):
            raise IndexError
        pins = {'cap': 1, 'lag': 2, 'leash': 3}
        # a shape that blows up; a frame that fails; a garment that cannot be built anew; one whose data do not fit together
        for broken, left, build in ((Cloth(), False, fail), (type('Failed', (Cloth,), {'frame': fail})(), False, fail), (Cloth(), True, fail), (Cloth(), True, wrong)):
            run = live.Live.__new__(live.Live)
            run.build, run.pins, run.body, run.pin_was = build, lambda f: None, NS(left=lambda x: left), dict(pins)
            run.g = {'s0': State(), 's1': State(), 'LIVEP': {'applied': ()}, 'out': 'no such folder', 'cfg': {}, 'GRAB_SCRIPT': (),
                     'res': {}, 'log': {'grab': []}, 'PINMV': {'cap': 0, 'lag': 0, 'leash': 0}}
            run.log, run.cloth, run.applied, run.hand, run.brush = {'spans': [[1, None]]}, broken, 0, None, None
            run.due = run.told = run.held = None
            run.at, run.eases = 6, False
            self.assertFalse(run.frame(7))
            self.assertTrue(broken.closed)
            self.assertIsNone(run.cloth)
            self.assertEqual(run.g['PINMV'], pins)         # which moves pins its own way
            for s in (run.g['s0'], run.g['s1']):
                np.testing.assert_array_equal(s.x, np.ones((4, 3)))
                self.assertEqual(s.v, 0)
            self.assertFalse(run.frame(8))                 # and stays with it
            self.assertEqual((run.log['spans'][0][0], 'off' in run.log), (1, True))

    def test_the_last_step_of_a_fold_that_eases_in_is_taken_too(self):
        run, asked = live.Live.__new__(live.Live), []
        run.g = {'LIVEP': {'applied': (), 'ramps': []}}
        run.cloth, run.body, run.applied, run.eases = NS(x=None), NS(left=lambda x: False), 0, False
        run.changed = lambda f: asked.append(f) or True
        for f in range(1, 9):
            run.g['LIVEP']['ramps'] = ['fold'] if 3 <= f < 6 else []       # (its last step is taken off the list as it is made)
            self.assertTrue(run.take(f))
        self.assertEqual(asked, [3, 4, 5, 6])

    def test_a_start_shape_with_points_far_off_is_for_the_full_solver(self):
        flat, tri, X = sheet(9, .04)
        run, a = live.Live.__new__(live.Live), lambda x: NS(numpy=lambda: x)
        for far, why in ((0, None), (.03, None), (.2, 'points far off')):
            Y = X.copy()
            Y[40, 2] += far
            run.cloth = None
            run.g = dict(MEMBRANE_BW=1, N_G=81, DELAY=(), LIVEP={}, _RESUME_FRAME=0, frames=9, sel=np.arange(81), d={'flat': flat * 1000}, s0=NS(particle_q=a(Y)),
                         model=NS(particle_count=81, spring_count=0, tri_indices=a(tri.ravel())))
            self.assertEqual(run.unfit(1), why)
            run.cloth = NS(x=Y)                                # (one it has already it keeps)
            self.assertIsNone(run.unfit(1))

    def test_ray_pick_is_the_nearest_triangle(self):
        rng = np.random.default_rng(1)
        co, hits = rng.normal(size=(300, 3)).astype(np.float32), 0
        T = np.array([rng.choice(300, 3, False) for _ in range(500)])
        a, e, f = co[T[:, 0]], co[T[:, 1]] - co[T[:, 0]], co[T[:, 2]] - co[T[:, 0]]
        for _ in range(150):
            o, d = rng.normal(size=3) * 3, rng.normal(size=3)
            d /= np.linalg.norm(d)
            h = np.cross(d, f)
            k = (e * h).sum(1)
            u = ((o - a) * h).sum(1) / k
            q = np.cross(o - a, e)
            v, t = (q @ d) / k, (f * q).sum(1) / k
            ok = np.nonzero((u >= 0) & (v >= 0) & (u + v <= 1) & (t > 0))[0]
            hit = first_hit(co, T, o, d * 2)
            self.assertEqual(hit is None, not len(ok))
            if hit is not None:
                hits += 1
                self.assertEqual(hit[1], ok[np.argmin(t[ok])])
                np.testing.assert_allclose(hit[0], o + d * t[ok].min(), atol=1e-5)
        self.assertGreater(hits, 10)
        self.assertIsNone(first_hit(co, T[:0], o, d))


@unittest.skipUnless(GPU, 'needs CUDA, warp and the library')
class Engine(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        a = np.linspace(0, 2 * np.pi, 24, endpoint=False)
        ring = np.array([[np.cos(h) * np.sin(v), np.sin(h) * np.sin(v), np.cos(v)] for v in np.linspace(.15, np.pi - .15, 12) for h in a])
        i = np.arange(12 * 24).reshape(12, 24)
        p, q, r, s = i[:-1].ravel(), np.roll(i, -1, 1)[:-1].ravel(), i[1:].ravel(), np.roll(i, -1, 1)[1:].ravel()
        top, bottom = len(ring), len(ring) + 1
        caps = [(top, x, y) for x, y in zip(i[0], np.roll(i[0], -1))] + [(bottom, y, x) for x, y in zip(i[-1], np.roll(i[-1], -1))]
        cls.ball, cls.tris = np.r_[ring, [[0, 0, 1], [0, 0, -1]]] * .05, np.r_[np.c_[p, r, q], np.c_[q, r, s], np.array(caps)]
        cls.body = engine.Body(cls.ball, cls.tris, cls.ball)
        cls.ground = engine.Body(np.r_[cls.ball, cls.box(.8, .8, .02) - (0, 0, .32)], np.r_[cls.tris, np.array(cls.BOX) + len(cls.ball)], cls.ball)      # the ball over a floor

    BOX = [[0, 1, 3], [0, 3, 2], [4, 6, 7], [4, 7, 5], [0, 4, 5], [0, 5, 1], [2, 3, 7], [2, 7, 6], [0, 2, 6], [0, 6, 4], [1, 5, 7], [1, 7, 3]]
    NONE = [], [], np.zeros((0, 3)), np.zeros((0, 3))          # no springs

    @staticmethod
    def box(*half):
        return np.array([[x, y, z] for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]) * half

    def two_sheets(self):
        parts = [sheet(33, .3, .056), sheet(33, .3, .062, .6)]
        n = len(parts[0][0])
        flat, tri, X = np.r_[parts[0][0], parts[1][0] + 1], np.r_[parts[0][1], parts[1][1] + n], np.r_[parts[0][2], parts[1][2]]
        return garment(flat, tri, np.repeat([0, 1], n)), X

    def test_two_sheets_on_a_ball_pulled_hard_never_cross(self):
        g, X = self.two_sheets()
        c = engine.Cloth(g, self.ground, X, np.zeros_like(X))
        try:
            for f in range(40):
                c.frame()
            self.assertLess(c.x[:, 2].min(), .02)              # they hang round the ball
            rng = np.random.default_rng(3)
            for _ in range(6):
                at = c.x[rng.integers(len(X))]
                ids = np.nonzero(np.linalg.norm(c.x - at, axis=1) < .03)[0]
                hand, way = live.Hand(ids, c.x), rng.normal(size=3)
                goal = c.x[ids].mean(0) + way / np.linalg.norm(way) * .3
                for f in range(16):
                    c.pull(*hand.pull(c.x, goal, 60))
                    c.frame()
                self.assertTrue(np.isfinite(c.x).all())
                self.assertEqual(crossings(c.x.astype(np.float64), g['tri']), 0)
            c.pull(*self.NONE)
            for f in range(600):
                if not c.frame():
                    break
            self.assertEqual(c.stat.awake, 0)                  # let go, it comes to rest, no longer stretched
            e = g['tri'][:, [0, 1]]
            self.assertLess((np.linalg.norm(c.x[e[:, 0]] - c.x[e[:, 1]], axis=1) / np.linalg.norm(g['flat'][e[:, 0]] - g['flat'][e[:, 1]], axis=1)).max(), 1.1)
            self.assertEqual(crossings(c.x.astype(np.float64), g['tri']), 0)
        finally:
            c.close()

    def test_a_shape_with_crossings_comes_apart(self):
        g, X = self.two_sheets()
        X[len(X) // 2:, 2] -= .012 * np.exp(-((X[len(X) // 2:, :2] - (.07, .02)) ** 2).sum(1) / .02 ** 2)     # a dent through the first
        self.assertGreater(crossings(X, g['tri']), 0)
        c = engine.Cloth(g, self.body, X, np.zeros_like(X), gravity=0.0)
        try:
            for f in range(90):
                c.frame()
            self.assertEqual((crossings(c.x.astype(np.float64), g['tri']), c.stat.crossed), (0, 0))
        finally:
            c.close()

    def test_what_nothing_pulls_falls_asleep_and_wakes(self):
        flat, tri, X = sheet(33, .3, .056)
        c = engine.Cloth(garment(flat, tri, np.zeros(len(flat), np.int32)), self.body, X, np.zeros_like(X), gravity=0.0)
        try:
            for f in range(120):
                if not c.frame():
                    break
            self.assertEqual(c.stat.awake, 0)
            c.pull([0], [20.0], X[:1], X[:1] + .02)
            self.assertTrue(c.frame())
        finally:
            c.close()

    def test_cloth_that_slept_under_moving_cloth_wakes_where_it_lay(self):
        g, X = self.two_sheets()
        c = engine.Cloth(g, self.body, X, np.zeros_like(X))
        top = np.nonzero(np.linalg.norm(X[:, :2], axis=1) < .02)[0][-9:]
        try:
            for f in range(900):                               # the upper sheet's middle is moved a little, on and on
                at = X[top] + (0, 0, .001 * np.sin(f / 9))
                c.pull(top, np.full(len(top), 5.), at, at)
                c.frame()
            c.pull(*self.NONE)
            for f in range(300):
                if not c.frame():
                    break
            self.assertEqual(c.stat.awake, 0)
            x = c.x.copy()
            c.wake()
            for f in range(20):
                c.frame()
            self.assertLess(np.linalg.norm(c.x - x, axis=1).max(), .004)
        finally:
            c.close()

    def test_cloth_falls_when_its_pins_are_taken_off(self):
        flat, tri, Y = sheet(33, .2)
        X = Y[:, [0, 2, 1]]
        ids = np.nonzero(X[:, 2] > .099)[0]
        c = engine.Cloth(garment(flat, tri, np.zeros(len(flat), np.int32)), engine.Body(self.ball + (0, 0, -90), self.tris, X), X, np.zeros_like(X))
        try:
            for f in range(300):
                c.pull(ids, np.full(len(ids), 200.), X[ids], X[ids])
                if not c.frame():
                    break
            self.assertEqual(c.stat.awake, 0)
            for f in range(300):                               # and falls on and on, at 2 m/s
                c.pull(*self.NONE)
                c.frame()
            self.assertLess((c.x - X)[:, 2].max(), -9.5)
        finally:
            c.close()

    def test_what_sleeps_on_cloth_comes_along_when_that_goes(self):
        big, two, low = sheet(33, .16)
        flat, tri, Y = sheet(17, .08, .003)
        n = len(big)
        g, X = garment(np.r_[big, flat + 1], np.r_[two, tri + n], np.repeat([0, 1], (n, len(flat)))), np.r_[low, Y]
        c, ids, k = engine.Cloth(g, engine.Body(self.ball + (0, 0, -9), self.tris, X), X, np.zeros_like(X)), np.arange(n), np.full(n, 300.)
        try:
            for f in range(300):
                c.pull(ids, k, low, low)
                if not c.frame():
                    break
            self.assertEqual(c.stat.awake, 0)
            for f in range(60):                                # 1.2 m/s, 30 cm: at the end of the first frame it is out of reach
                c.pull(ids, k, low - (0, 0, .02 * min(f, 15)), low - (0, 0, .02 * min(f + 1, 15)))
                c.frame()
            self.assertLess((c.x - X)[n:, 2].max(), -.28)
            self.assertEqual(crossings(c.x.astype(np.float64), g['tri']), 0)
        finally:
            c.close()

    def test_all_cloth_wakes_when_something_no_longer_holds_it_but_not_for_a_brush(self):
        flat, tri, X = sheet(65, .32, .0516)
        c = engine.Cloth(garment(flat, tri, np.zeros(len(flat), np.int32)), engine.Body(self.box(.5, .5, .05), self.BOX, X), X, np.zeros_like(X))
        try:
            for loose, all_ in ((1, False), (0, True)):
                for f in range(200):
                    c.pull(*self.NONE)
                    if not c.frame():
                        break
                at = c.x[:1].copy()
                for f in range(3):
                    c.pull([0], [5.], at, at, loose)
                    c.frame()
                self.assertTrue(0 < c.stat.awake < c.P / 2)
                c.pull(*self.NONE)
                c.frame()
                self.assertEqual(c.stat.awake == c.P, all_)
        finally:
            c.close()

    def test_layers_keep_up_with_each_other(self):
        parts, n = [sheet(17, .08, .0006 * k, .1 * k) for k in range(4)], 17 * 17
        g = garment(np.concatenate([p[0] + k for k, p in enumerate(parts)]), np.concatenate([p[1] + k * n for k, p in enumerate(parts)]), np.repeat(np.arange(4), n))
        X = np.concatenate([p[2] for p in parts])
        c = engine.Cloth(g, engine.Body(self.ball + (0, 0, -9), self.tris, X), X, np.zeros_like(X) - (0, 0, 1.2), gravity=0.0)
        try:
            for f in range(20):                                # 2 mm in a step, .6 mm apart: each has to wait for the one before it
                c.frame()
            self.assertLess((c.x - X)[:, 2].max(), -.34)
            self.assertEqual(crossings(c.x.astype(np.float64), g['tri']), 0)
        finally:
            c.close()

    def test_two_points_in_one_place_and_stiff_fabric(self):
        flat, tri, X = sheet(33, .3, .056)
        g = garment(flat, tri, np.zeros(len(flat), np.int32))
        for stiff, twin in ((1, True), (50, True), (50, False)):       # 2,000 and 100,000 N/m
            Y = X.copy()
            if twin:                                           # (it springs apart there, and the sheet may jump off the ball)
                Y[tri[700, 1]] = Y[tri[700, 0]]
            c = engine.Cloth(dict(g, materials=g['materials'] * stiff), self.ground, Y, np.zeros_like(X))
            try:
                for f in range(300):
                    c.frame()
                    self.assertEqual(c.stat.bad, 0)
                self.assertTrue(np.isfinite(c.x).all())
                self.assertGreater(c.x[:, 2].min(), -.3)
                if not twin:                                   # it hangs round the ball
                    self.assertLess(c.x[:, 2].min(), -.07)
                    self.assertGreater(c.x[:, 2].max(), .049)
            finally:
                c.close()

    def test_cloth_gives_way_when_pushed_together_but_not_when_pulled(self):
        flat, tri, X = sheet(9, .08, .3)
        g = garment(flat, tri, np.zeros(len(flat), np.int32))
        ends = np.flatnonzero(abs(flat[:, 0]) > .039)
        for stiff, way, most in ((2000., -1, None), (2000., 1, .001), (12000., -1, .001)):   # N/m; the last: canvas or leather
            g['materials'][:] = stiff, stiff, 20.
            to = X[ends] + np.outer(np.sign(flat[ends, 0]) * way * .004, [1, 0, 0])  # about 0.004 N on each of 9 points a side
            c = engine.Cloth(g, self.body, X, np.zeros_like(X), gravity=0.0)
            try:
                for _ in range(200):
                    c.pull(ends, np.ones(len(ends)), to, to)
                    c.frame()
                more = float(np.ptp(c.x[:, 0])) / .08 - 1
            finally:
                c.close()
            if most is None:                                    # 0.032 N on 0.08 m against a fiftieth of its stiffness
                self.assertAlmostEqual(more, -.032 / .08 / 40, delta=.002)
            else:
                self.assertLess(abs(more), most)

    def test_a_floor_is_cut_to_what_is_around_the_garment(self):
        body = type('Small', (engine.Body,), {'CELLS': 2_000_000})
        flat, tri, X = sheet(17, .1, .03)
        floor = np.array([[-9., -9, 0], [9, -9, 0], [-9, 9, 0], [9, 9, 0], [0, 0, -9]])
        b = body(floor, [[0, 1, 2], [1, 3, 2], [0, 4, 1], [1, 4, 3], [3, 4, 2], [2, 4, 0]], X)
        self.assertLessEqual(b.n.prod(), b.CELLS)
        self.assertFalse(b.left(X))
        self.assertTrue(b.left(X + (3, 0, 0)))
        c = engine.Cloth(garment(flat, tri, np.zeros(len(flat), np.int32)), b, X, np.zeros_like(X))
        try:
            for f in range(3):
                c.frame()
            self.assertLess(np.ptp(c.x[:, 2]), 3e-4)       # it falls as flat as it was
            self.assertLess(c.x[:, 2].max(), .025)
            for f in range(300):
                if not c.frame():
                    break
            np.testing.assert_allclose(c.x[:, 2], .0015, atol=3e-4)         # and lies on it
        finally:
            c.close()
        with self.assertRaises(engine.Unavailable):
            type('Tiny', (body,), {'CELLS': 1000})(floor, [[0, 1, 2], [1, 3, 2]], X)

    def test_cloth_lies_or_slides_on_a_slope_as_its_friction_says(self):
        flat, tri, X = sheet(20, .095, .0516)
        body, h = engine.Body(self.box(1.5, .1, .05), self.BOX, X), 1 / 600
        for slope, least, most in ((.6, 0, .001), (1., .2, 1.), (1.5, .6, 2.)):        # tan; friction .707
            n = np.hypot(1, slope)
            c = engine.Cloth(garment(flat, tri, np.zeros(len(flat), np.int32)), body, X, np.zeros_like(X), gravity=-9.81 / n, gx=9.81 * slope / n * h * h)
            try:
                for f in range(48):
                    c.frame()
                self.assertTrue(least <= (c.x - X)[:, 0].mean() <= most, (slope, (c.x - X)[:, 0].mean()))
            finally:
                c.close()

    def test_what_was_pressed_on_something_falls_when_let_go(self):
        flat, tri, Y = sheet(20, .095)
        n, nobody = len(flat), np.zeros((0, 3))
        big, two, up = sheet(40, .195)
        both = np.r_[big, flat + 1], np.r_[two, tri + len(big)], np.r_[up, Y - (0, 0, .0004)]
        far = engine.Body(self.ball + (0, 0, -9), self.tris, Y)
        for name, body, g, X, own, way in (
                ('wall', engine.Body(self.box(.05, .3, .3), self.BOX, Y), garment(flat, tri, np.zeros(n, np.int32)), Y[:, [2, 0, 1]] + (.0516, 0, 0), np.arange(n), (-.002, 0, 0)),
                ('ceiling', engine.Body(self.box(.3, .3, .05), self.BOX, Y), garment(flat, tri, np.zeros(n, np.int32)), Y - (0, 0, .0516), np.arange(n), (0, 0, .002)),
                ('held cloth', far, garment(*both[:2], np.repeat([0, 1], (len(big), n))), both[2], np.arange(n) + len(big), (0, 0, .001))):
            if len(g['mass']) > n:
                g['mass'][:len(big)] = 0
            c = engine.Cloth(g, body, X, np.zeros_like(X), calm=3)      # (it falls asleep while it is pressed)
            try:
                for f in range(80):
                    c.pull(*((own, np.full(n, .5), X[own] + way, X[own] + way) if f < 20 else ([], [], nobody, nobody)))
                    c.frame()
                    if f == 19:
                        self.assertLess(abs((c.x - X)[own, 2]).max(), .002, name)
                self.assertLess((c.x - X)[own, 2].max(), -.1, name)
            finally:
                c.close()

    def test_cloth_slides_on_cloth_as_its_friction_says(self):
        big, two, up = sheet(60, .295)
        flat, tri, Y = sheet(16, .075, .0004, turn=.3)
        n, h = len(flat), 1 / 600
        g = garment(np.r_[big, flat + 1], np.r_[two, tri + len(big)], np.repeat([0, 1], (len(big), n)))
        g['mass'][:len(big)] = 0
        X = np.r_[up, Y - (.08, 0, 0)]
        far = engine.Body(self.ball + (0, 0, -9), self.tris, Y)
        for slope, least, most in ((.45, 0, .003), (.9, .1, .2)):          # tan; friction .5: it stays where it lands, or slides 162 mm with nothing else in its way
            q = np.hypot(1, slope)
            c = engine.Cloth(g, far, X, np.zeros_like(X), gravity=-9.81 / q, gx=9.81 * slope / q * h * h)
            try:
                for f in range(20):
                    c.frame()
                self.assertTrue(least <= (c.x - X)[len(big):, 0].mean() <= most, (slope, (c.x - X)[len(big):, 0].mean()))
            finally:
                c.close()

    def test_cloth_that_slides_fast_does_not_stop_dead(self):
        big, two, up = sheet(101, 1.)
        flat, tri, Y = sheet(20, .095, .0004, turn=.35)
        n, h = len(big), 1 / 600
        g = garment(np.r_[big, flat + 2], np.r_[two, tri + n], np.repeat([0, 1], (n, len(flat))))
        g['mass'][:n] = 0
        X = np.r_[up, Y - (.42, 0, 0)]
        q = 2 ** .5
        c = engine.Cloth(g, engine.Body(self.ball + (0, 0, -9), self.tris, Y), X, np.zeros_like(X), gravity=-9.81 / q, gx=9.81 / q * h * h, cloth_mu=.2)
        try:
            for f in range(36):
                c.frame()
            self.assertGreater((c.x - X)[n:, 0].mean(), .36)   # (.75 or so; with nothing but that friction .85)
        finally:
            c.close()

    def test_cloth_that_is_pulled_very_slowly_comes_along(self):
        flat, tri, X = sheet(41, .2, .0516)
        c = engine.Cloth(garment(flat, tri, np.zeros(len(flat), np.int32)), engine.Body(self.box(.5, .2, .05), self.BOX, X), X, np.zeros_like(X))
        ids = np.nonzero(X[:, 0] > .099)[0]
        try:
            for f in range(900):                               # 2 mm/s: slower than what counts as still
                at = X[ids] + (.002 * f / 60, 0, 0)
                c.pull(ids, np.full(len(ids), 20.), at, at)
                c.frame()
            e = tri[:, [0, 1]]
            self.assertLess((np.linalg.norm(c.x[e[:, 0]] - c.x[e[:, 1]], axis=1) / np.linalg.norm(flat[e[:, 0]] - flat[e[:, 1]], axis=1)).max(), 1.05)
            self.assertGreater((c.x - X)[X[:, 0] < -.09, 0].mean(), .025)
        finally:
            c.close()

    def test_a_garment_can_be_carried_far_away(self):
        g, X = self.two_sheets()
        c = engine.Cloth(g, engine.Body(self.ball + (0, 0, -9), self.tris, X), X, np.zeros_like(X), gravity=0.0)
        hand = live.Hand(np.arange(len(X)), X)
        try:
            for f in range(200):
                c.pull(*hand.pull(c.x, X.mean(0) + (.025 * f, 0, 0), 60))
                c.frame()
                self.assertEqual(c.stat.over, 0)
            self.assertGreater((c.x - X)[:, 0].min(), 4)
        finally:
            c.close()

    def open_floor(self, side, shift, more=(), tris=()):
        """A square at z = 0, open; a small box far below it moves the grid's cells by `shift`."""
        parts = [(np.array([[-1, -1, 0], [1, -1, 0], [-1, 1, 0], [1, 1, 0.]]) * side / 2, [[0, 1, 2], [1, 3, 2]]), (self.box(.01, .01, .01) - (.4 * side, .4 * side, .05 + shift), self.BOX)]
        parts += [(more, tris)] if len(more) else []
        n = np.cumsum([0] + [len(v) for v, _t in parts])
        return np.concatenate([v for v, _t in parts]), np.concatenate([np.asarray(t) + k for (_v, t), k in zip(parts, n)])

    def test_an_open_surface_holds_cloth(self):
        flat, tri, X = sheet(17, .1, .012)
        for shift in (0, .001, .002, .003):                    # wherever the grid's cells are
            c = engine.Cloth(garment(flat, tri, np.zeros(len(flat), np.int32)), engine.Body(*self.open_floor(.4, shift), X), X, np.zeros_like(X))
            try:
                for f in range(120):
                    if not c.frame():
                        break
                np.testing.assert_allclose(c.x[:, 2], .0015, atol=2e-4)
                c.set(X + (.25, 0, 0), np.zeros_like(X), garment(flat, tri, np.zeros(len(flat), np.int32))['mass'])
                for f in range(20):                            # past its border there is nothing
                    c.frame()
                self.assertLess(c.x[:, 2].max(), -.05)
            finally:
                c.close()

    def test_a_large_open_floor_beside_a_closed_body_holds_cloth(self):
        flat, tri, X = sheet(17, .1, .012)
        X += (1.2, .1, 0)
        small, n = type('Small', (engine.Body,), {'CELLS': 4_000_000}), len(X)
        for shift in (0, .001, .002, .003):                    # just behind the floor its winding number is 1/2, and the ball's part is not quite 0
            body = small(*self.open_floor(4, shift, self.ball * 4 + (.67, .67, .22), self.tris), X)
            c, low = engine.Cloth(garment(flat, tri, np.zeros(n, np.int32)), body, X, np.zeros_like(X)), X * (1, 1, 0) - (0, 0, .01)
            try:
                for f in range(120):                           # first it is pressed on it with 9 N
                    c.pull(*((np.arange(n), np.full(n, 3.), low, low) if f < 60 else self.NONE))
                    c.frame()
                np.testing.assert_allclose(c.x[:, 2], .0015, atol=2e-4)
            finally:
                c.close()

    def test_a_garment_that_does_not_fit_is_refused_and_the_next_one_works(self):
        a = np.linspace(0, 2 * np.pi, 126, endpoint=False)
        fan = np.r_[[[0, 0]], np.c_[np.cos(a), np.sin(a)] * .05]
        i = np.arange(126)
        with self.assertRaises(engine.Unavailable):
            engine.Cloth(garment(fan, np.c_[0 * i, 1 + i, 1 + (i + 1) % 126], np.zeros(127, np.int32)), self.body, np.c_[fan, 0 * fan[:, 0]], np.zeros((127, 3)))
        flat, tri, X = sheet(9, .04, .06)
        c = engine.Cloth(garment(flat, tri, np.zeros(81, np.int32)), self.body, X, np.zeros_like(X))
        try:
            c.frame()
            self.assertLess(c.x[:, 2].max(), .06)
        finally:
            c.close()

    def test_a_solver_kept_for_the_next_run_can_copy_the_modules(self):
        for module in (engine, live):                          # (resident_runner copies plain values; kernels cannot be copied)
            copy.deepcopy([v for k, v in vars(module).items() if isinstance(v, (int, float, str, tuple, list, dict, set)) and not k.startswith('__')])


if __name__ == '__main__':
    unittest.main()
