# SPDX-License-Identifier: GPL-3.0-or-later
"""Pull Other Pins: how the other pins give way to one that is dragged (solver/pin_along.py), on a small net of threads
instead of the solver's cloth; and what the solver makes of the add-on's asks (newton_vbd.py _pin_move_frame), with pins that
hang on the dragged one by a thread each.

Run: python tests/test_pin_along.py"""
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace as NS

import numpy as np

SOLVER = Path(__file__).resolve().parents[1] / 'solver'
sys.path.insert(0, str(SOLVER))
import pin_along as PA                                       # noqa: E402

N, H, WEIGHT, FPS = 25, 0.02, 1.0, 60                # a net of 48 x 48 cm that weighs 1 N, 2 cm between its points
AT = {'dragged': (8, 12), 'above': (2, 12), 'left': (8, 5), 'right': (8, 19), 'below': (14, 12), 'below left': (14, 5),
      'below right': (14, 19), 'far below': (21, 12)}      # row (0 on top), column of each pin's middle
NAMES = list(AT)


class Net:
    """Threads that hold when pulled and give when pushed, held by springs at the pins."""

    def __init__(self):
        i = np.arange(N * N).reshape(N, N)
        self.x = np.stack([H * (i % N), 0.0 * i, -H * (i // N)], -1).reshape(-1, 3).astype(float)
        self.lines = []                             # threads of which no two share a point
        for p, q in ((i[:, :-1], i[:, 1:]), (i[:-1], i[1:]), (i[:-1, :-1], i[1:, 1:]), (i[1:, :-1], i[:-1, 1:])):
            turn = np.indices(p.shape)[1 if p.shape == (N, N - 1) else 0] % 2
            self.lines += [(p[turn == m], q[turn == m]) for m in (0, 1)]
        self.long = [np.linalg.norm(self.x[p] - self.x[q], axis=1) for p, q in self.lines]
        self.at = np.concatenate([i[r - 1:r + 2, c - 1:c + 2].ravel() for r, c in AT.values()])
        self.of = np.repeat(np.arange(len(AT)), 9)
        self.k = np.full(len(self.at), 300.0)
        self.places = self.x[self.at].copy()
        self.home = self.places.copy()

    def frame(self, k):
        """A frame from rest (extended position based dynamics)."""
        light = N * N * 9.81 / WEIGHT                                  # 1 / a point's mass
        x, soft = self.x.copy(), FPS ** 2 / np.maximum(k, 1e-9)[:, None]
        held, tight = np.zeros((len(self.at), 3)), [np.zeros(len(L)) for L in self.long]
        for _ in range(80):
            d = (self.places - x[self.at] - soft * held) / (light + soft)
            held += d
            x[self.at] += light * d
            for (p, q), L, t in zip(self.lines, self.long, tight):
                d = x[p] - x[q]
                n = np.maximum(np.linalg.norm(d, axis=1), 1e-12)
                more = np.maximum(t + (n - L) / (2 * light), 0.0) - t
                t += more
                d *= (light * more / n)[:, None]
                x[p] -= d
                x[q] += d
        self.x = x

    def drag(self, way, frames=40, off=()):
        """The dragged pin goes `way` (m) from where it is, the others give way."""
        k = np.where(np.isin(self.of, [NAMES.index(n) for n in off]), 0.0, self.k)
        A = PA.Along(self.of, k, self.places, self.x[self.at], {0}, WEIGHT)
        start = self.places[self.of == 0].copy()
        for t in np.linspace(0, 1, frames + 1)[1:]:
            self.places[self.of == 0] = start + t * np.asarray(way, float)
            self.frame(A.stiffness(k, self.places, self.x[self.at]))
        return A

    def went(self):
        d = self.x[self.at] - self.home
        return {n: np.linalg.norm(d[self.of == j].mean(0)) for j, n in enumerate(NAMES)}


class Pull(unittest.TestCase):
    def test_beside_and_below_come_along(self):
        net = Net()
        net.drag((0, 0, 0.12))
        w = net.went()
        self.assertGreater(w['dragged'], 0.11, w)
        for n in ('left', 'right', 'below', 'below left', 'below right'):
            self.assertGreater(w[n], 0.02, w)
        self.assertGreater(w['below'], max(w['left'], w['below left']), w)
        self.assertLess(w['far below'], w['below'] + 1e-3, w)
        self.assertLess(w['above'], 0.002, w)                   # the cloth up to it hangs loose
        self.assertAlmostEqual(w['left'], w['right'], delta=0.01)

    def test_sideways(self):
        net = Net()
        net.drag((0.12, 0, 0))
        w = net.went()
        self.assertGreater(w['left'], 0.05, w)
        self.assertLess(w['right'], 0.002, w)

    def test_going_back_brings_them_back(self):
        net = Net()
        net.drag((0, 0, 0.12))
        start = PA.Along(net.of, net.k, net.home, net.home, {0}, WEIGHT)
        for t in np.linspace(1, 0, 41):
            net.places[net.of == 0] = net.home[net.of == 0] + t * np.array([0, 0, 0.12])
            net.frame(start.stiffness(net.k, net.places, net.x[net.at]))
        for _ in range(20):
            net.frame(start.stiffness(net.k, net.places, net.x[net.at]))
        self.assertLess(max(net.went().values()), 0.004, net.went())

    def test_switched_off_pin_holds_nothing(self):
        net = Net()
        A = net.drag((0, 0, 0.12), off=['below'])
        self.assertNotIn(NAMES.index('below'), A.free)
        self.assertNotIn(NAMES.index('below'), A.gone(net.places, net.x[net.at]))

    def test_no_pin_pulls_with_more_than_its_share(self):
        rng = np.random.default_rng(1)
        net = Net()
        x = net.home + rng.normal(size=net.home.shape) * 1e-4
        A = PA.Along(net.of, net.k, net.home, x, {0}, WEIGHT)
        load = np.array([np.linalg.norm((net.k[:, None] * (net.home - x))[net.of == j].sum(0)) for j in range(len(AT))])
        np.testing.assert_array_equal(A.stiffness(net.k, net.home, x), net.k)       # at the start: as it was
        for far in (0.001, 0.05, 0.3):
            y = net.home + np.array([0, far, 0])
            for _ in range(2):                                                      # (the second time it lies still)
                k = A.stiffness(net.k, net.home, y)
            pulls = np.array([np.linalg.norm((k[:, None] * (net.home - y))[net.of == j].sum(0)) for j in range(len(AT))])
            self.assertTrue((pulls[1:] <= load[1:] + PA.SLIP * WEIGHT + 1e-9).all(), pulls)
            self.assertAlmostEqual(pulls[0], 9 * 300.0 * far)                       # the dragged one pulls as it wants

    def test_on_the_move_it_pulls_its_share_at_the_frames_end(self):
        net = Net()
        A = PA.Along(net.of, net.k, net.home, net.home, {0}, WEIGHT)
        step = np.array([0, 0.01, 0])
        for n in range(1, 6):
            k = A.stiffness(net.k, net.home, net.home + n * step)
        then = k * (n + 1) * 0.01                                                   # going on as before
        np.testing.assert_allclose(then[net.of != 0], PA.SLIP * WEIGHT / 9)
        k = A.stiffness(net.k, net.home, net.home + 2.5 * step)                     # half way back, it would be there then
        np.testing.assert_allclose((k * 2.5 * 0.01)[net.of != 0], 2 * PA.SLIP * WEIGHT / 9)

    def test_which_have_come_along(self):
        net = Net()
        A = PA.Along(net.of, net.k, net.home, net.home, {0}, WEIGHT)
        x = net.home.copy()
        x[net.of <= 2] += (0, 0, 0.05)
        x[net.of == 3] += (0, 0, PA.STAY / 2)
        self.assertEqual({j: round(d, 6) for j, d in A.gone(net.home, x).items()}, {1: 0.05, 2: 0.05})


class Array:
    """As much of a Warp array as the solver's pins use."""

    def __init__(self, a):
        self.a = np.array(a, np.float64)

    def numpy(self):
        return self.a.copy()

    def assign(self, a):
        self.a = np.array(a, np.float64)


PLACES = np.array([[0, 0, 0], [0.1, 0, 0], [0.3, 0, 0], [0, 0, -0.1]], float)      # dragged, beside, further off, below
PATCH = np.array([[0, 0, 0], [0.01, 0, 0], [0, 0, 0.01], [0.01, 0.002, 0.01]])      # each pin's points
SLACK = 0.02                                                                         # m more thread than there is way


class Asked(unittest.TestCase):
    def setUp(self, free=()):
        src = (SOLVER / 'newton_vbd.py').read_text(encoding='utf-8')
        x = (PLACES[:, None] + PATCH).reshape(-1, 3)
        self.home, self.of = x.copy(), np.repeat(np.arange(4), 4)
        self.state = os.path.join(tempfile.mkdtemp(), 'pin_state.json')
        wp = NS(zeros=lambda n, dtype=None: Array(np.zeros((n, 3))), vec3=None, array=lambda **k: None)
        pins = NS(ac9_pin_target=Array(x), ac9_pin_stiffness=Array(np.full(16, 500.0)))
        self.g = {'np': np, 'os': os, 'json': json, 'wp': wp, '_kernel': lambda f: f, 'solver': pins, 's0': NS(particle_q=Array(x)),
                  'model': NS(particle_mass=Array(np.full(16, 0.01))), 'N_G': 16, 'PRESEWN': False, 'sub': 10, 'log': {},
                  'PIN_SOFT': (list(range(16)), x.tolist(), [500.0] * 16), 'PIN_OF': self.of, 'PIN_IDS': list('dbfu'),
                  'PIN_REST0': set(), 'PIN_FREE0': set(), 'PIN_MOVES': True, 'cfg': {'live': True, 'pin_state_file': self.state, 'pin_move_cap_mm': 20.0, 'pin_move_lag_mm': 100.0,
                          'pin_move_force_n': 50.0}}
        self.g['PIN_FREE0'].update(free)
        exec(src[src.index('\nPINMV = None\n'):src.index('\nFANCH = None\n')], self.g)
        self.P, self.f = self.g['PINMV'], 0

    def frame(self, n=1, **ask):
        """n frames, the first with this ask; the points then lie at their pins' places, or as near as their thread lets them
        when their pin gives way."""
        for _ in range(n):
            self.f += 1
            self.g['cfg']['pin_script'] = [dict(ask, frame=self.f)] if ask else []
            ask = None
            self.g['_pin_move_frame'](self.f)
            x = self.P['tgt'].copy()
            if self.P['along'] is not None:
                for j in range(1, 4):
                    m, d = x[self.of == j].mean(0), x[self.of == 0].mean(0)
                    far, long = np.linalg.norm(m - d), np.linalg.norm(PLACES[j] - PLACES[0]) + SLACK
                    x[self.of == j] += (d - m) * max(0.0, 1.0 - long / far)
            self.g['s0'].particle_q = Array(x)
        return x

    def drag(self, n, *way, frames=10, **more):
        """Pin d dragged by way (m) from its first place, in steps."""
        a = self.P['goal'][0]
        a = np.zeros(3) if a is None else a[2] + a[0] - a[1][0] * a[0]
        for t in np.linspace(0, 1, frames + 1)[1:]:
            x = self.frame(moves={'d': self.move(a + t * (np.array(way) - a))}, along=n, **more)
        return x

    def move(self, way):
        return {'pivot': [0, 0, 0], 'quat': [1, 0, 0, 0], 'move': list(way)}

    def went(self, x):
        return [round(float(np.linalg.norm((x - self.home)[self.of == j].mean(0))), 4) for j in range(4)]

    def fast(self):
        """Do all pins hold fast, the points at their places?"""
        self.assertIsNone(self.P['along'])
        np.testing.assert_array_equal(self.P['k_now'], self.P['k'])
        np.testing.assert_array_equal(self.g['solver'].ac9_pin_stiffness.numpy(), self.P['k'])

    def test_let_go_they_hold_where_they_have_come_to(self):
        x = self.drag(1, 0, 0, 0.2)
        self.assertGreater(min(self.went(x)[i] for i in (1, 3)), 0.05)
        self.assertAlmostEqual(self.went(x)[2], np.hypot(0.3, 0.2) - 0.32, delta=0.001)     # as much as its thread is too short
        self.assertLess(self.P['k_now'][self.of == 1].max(), self.P['k'].min())
        self.assertEqual(self.P['k_now'][self.of == 0].min(), 500.0)             # the dragged one pulls as ever
        np.testing.assert_array_equal(self.g['solver'].ac9_pin_stiffness.numpy(), self.P['k_now'])
        self.frame(moves={'d': self.move((0, 0, 0.2))}, along=1, over=True, release=['d'])
        self.assertIsNotNone(self.P['along'])                                    # until the dragged one is there
        y = self.frame(3 * PA.SETTLE)
        self.fast()
        np.testing.assert_allclose(y, x, atol=1e-9)
        np.testing.assert_allclose(self.g['solver'].ac9_pin_target.numpy(), x, atol=1e-6)
        self.assertEqual(self.g['log']['pin_move']['along'][0][:2], [1, False])

    def test_the_cloth_under_a_pin_keeps_its_shape(self):
        self.drag(1, 0, 0, 0.2)
        q = self.g['s0'].particle_q
        q.a[4:8] += [[0, 0.003, 0], [0, 0, 0], [0, -0.003, 0], [0.002, 0, 0]]
        self.g['_pin_along_end']()
        np.testing.assert_allclose(self.P['tgt'][4:8], q.a[4:8], atol=1e-12)
        y = self.frame(5)
        np.testing.assert_allclose(y[4:8], q.a[4:8], atol=1e-12)

    def test_put_back_all_go_back(self):
        for how in ('put back', 'dragged back and let go'):
            self.setUp()
            self.drag(1, 0, 0, 0.2)
            if how == 'put back':
                self.frame(moves={'d': self.move((0, 0, 0))}, along=1, over=True)
            else:
                self.drag(1, 0, 0, 0)
                self.frame(along=1, over=True)
            self.fast()
            x = self.frame(30)
            np.testing.assert_allclose(x, self.home, atol=1e-9)
            self.assertTrue(self.g['log']['pin_move']['along'][0][1], how)

    def test_a_typed_place_moves_that_pin_alone(self):
        x = self.drag(1, 0, 0, 0.2)
        y = self.frame(moves={'d': self.move((0, 0, 0.3))})
        self.fast()
        y = self.frame(20)
        np.testing.assert_allclose(y[4:], x[4:], atol=1e-9)
        self.assertEqual(self.went(y)[0], 0.3)

    def test_the_next_drag_starts_where_the_last_one_ended(self):
        x = self.drag(1, 0, 0, 0.2)
        self.frame(moves={'d': self.move((0, 0, 0.2))}, along=1, over=True, release=['d'])
        y = self.drag(2, 0, 0, 0.1)                                               # at once: nothing has settled yet
        np.testing.assert_allclose(y[4:], x[4:], atol=1e-6)                       # (their threads have gone slack)
        self.assertEqual(self.P['along']['n'], 2)
        self.frame(moves={'d': self.move((0, 0, 0.2))}, along=2, over=True)       # put back: to where the first one ended
        z = self.frame(30)
        self.fast()
        np.testing.assert_allclose(z, x, atol=1e-6)

    def test_an_ask_read_twice_starts_nothing(self):
        self.drag(1, 0, 0, 0.2)
        last = dict(moves={'d': self.move((0, 0, 0.2))}, along=1, over=True, release=['d'])
        self.frame(**last)
        self.frame(3 * PA.SETTLE)
        self.frame(**last)
        self.fast()
        self.frame(moves={'d': self.move((0, 0, 0.3))}, along=1)
        self.fast()

    def test_one_ask_is_a_drag_too(self):
        self.frame(moves={'d': self.move((0, 0, 0.5))}, along=1, over=True)       # a short one: read once, when it is over
        self.assertGreater(self.P['along']['over'], 0)
        x = self.frame(45)                                                       # (25 of them on the way)
        self.fast()
        self.assertEqual(self.g['log']['pin_move']['along'][0][1], False)
        self.assertAlmostEqual(self.went(x)[1], np.hypot(0.1, 0.5) - 0.12, delta=0.02)

    def test_a_pin_the_cloth_keeps_from_its_place_ends_it_too(self):
        self.drag(1, 0, 0, 0.04)
        for n in range(PA.LATEST):
            self.assertIsNotNone(self.P['along'])
            self.f += 1
            self.g['cfg']['pin_script'] = [] if n else [
                {'frame': self.f, 'moves': {'d': self.move((0, 0, 0.2))}, 'along': 1, 'over': True}]
            self.g['_pin_move_frame'](self.f)
            self.g['s0'].particle_q.a[:4] = self.home[:4] + (0, 0, 0.05)          # stuck on the way
        self.fast()

    def test_a_pin_switched_off_stays_out_of_it(self):
        for when in ('before', 'meanwhile'):
            self.setUp()
            if when == 'before':
                self.frame(rest=['b'])
            else:
                self.drag(1, 0, 0, 0.1)
            self.drag(1, 0, 0, 0.2, rest=['b'])
            self.assertEqual(self.P['k_now'][self.of == 1].max(), 0.0)
            self.g['_pin_along_end']()
            self.assertEqual(self.P['k_now'][self.of == 1].max(), 0.0)
            self.assertEqual(self.P['k_now'][self.of != 1].min(), 500.0)
            self.assertIsNone(self.P['goal'][1], when)

    def k(self):
        """Each pin's stiffness, as the solver has it."""
        k = self.g['solver'].ac9_pin_stiffness.numpy()
        np.testing.assert_array_equal(k, self.P['k_now'])
        return [float(k[self.of == j].max()) for j in range(4)]

    def said(self):
        with open(self.state, encoding='utf-8') as f:
            return json.load(f)

    def lie(self, x):
        self.g['s0'].particle_q = Array(x)

    def test_a_pin_that_only_moves_the_cloth_holds_in_hand_alone(self):
        self.setUp(free='du')
        self.assertEqual(self.k(), [0, 500, 500, 0])
        self.frame(3)
        fallen = self.home - np.repeat([[0, 0, 0.3], [0, 0, 0], [0, 0, 0], [0, 0, 0.2]], 4, 0)
        fallen[1] += (0.004, 0, 0.002)                                             # and it has come to lie otherwise
        self.lie(fallen)
        self.frame(free=['d', 'u'], hand={'d': 1}, seq=5)
        self.assertEqual(self.k(), [500, 500, 500, 0])
        np.testing.assert_allclose(self.P['tgt'][:4], fallen[:4], atol=1e-12)      # taken where it lay
        np.testing.assert_allclose(self.g['solver'].ac9_pin_target.numpy()[:4], fallen[:4], atol=1e-6)
        self.assertEqual(sorted(self.said()['pins']), ['d'])
        self.assertLess(self.g['log']['pin_move']['step_check_mm'], 1e-3)
        for _ in range(8):
            self.frame(free=['d', 'u'], hand={'d': 1}, moves={'d': self.move((0, 0.1, 0.1))}, seq=6)
        np.testing.assert_allclose(self.P['tgt'][:4], fallen[:4] + (0, 0.1, 0.1), atol=1e-12)
        self.frame(free=['d', 'u'], hand={}, moves={'d': self.move((0, 0.1, 0.12))}, release=['d'], seq=7)
        self.assertEqual(self.k(), [0, 500, 500, 0])
        self.assertEqual((self.said()['seq'], self.said()['pins']), (7, {}))       # the screen hears that it was read
        self.assertIsNone(self.P['goal'][0])
        self.lie(self.home)
        self.frame(free=['d', 'u'], hand={'d': 2}, seq=8)                          # and again from where it is then
        np.testing.assert_allclose(self.P['tgt'][:4], self.home[:4], atol=1e-12)

    def test_taken_again_before_the_let_go_was_read(self):
        self.setUp(free='d')
        for t in (0.02, 0.04):
            x = self.frame(free=['d'], hand={'d': 1}, moves={'d': self.move((0, 0, t))})
        x = x + (0, 0, -0.01)
        self.lie(x)
        self.frame(free=['d'], hand={'d': 2}, release=['d'])
        np.testing.assert_allclose(self.P['tgt'][:4], x[:4], atol=1e-12)
        self.frame(5, free=['d'], hand={'d': 2}, release=['d'], moves={'d': self.move((0, 0, 0.1))})
        np.testing.assert_allclose(self.P['tgt'][:4], x[:4] + (0, 0, 0.1), atol=1e-12)
        self.frame(free=['d'], hand={'d': 2}, moves={'d': self.move((0, 0, 0.2))})
        self.frame(10, free=['d'], hand={'d': 2}, release=['d'], moves={'d': self.move((0, 0, 0.3))})      # on its way: not cut short
        np.testing.assert_allclose(self.P['tgt'][:4], x[:4] + (0, 0, 0.3), atol=1e-12)

    def test_the_others_hold_where_they_are_once_it_is_let_go(self):
        for how in ('let go', 'put back', 'handle'):
            self.setUp(free='du')
            ask = dict(free=['d', 'u'], hand={'d': 1})
            for t in np.linspace(0, 0.2, 11):
                x = self.frame(**ask, moves={'d': self.move((0, 0, t))}, along=1)
            self.assertEqual(self.k()[0::3], [500, 0])
            self.assertLess(self.k()[1], 500)
            self.assertGreater(self.went(x)[1], 0.05)
            ask = dict(free=['d', 'u'], hand={}, along=1, over=True)
            self.frame(**ask, **{'let go': {'moves': {'d': self.move((0, 0, 0.2))}, 'release': ['d']},
                                 'put back': {'moves': {'d': self.move((0, 0, 0))}}, 'handle': {}}[how])
            self.assertIsNone(self.P['along'])                                     # at once
            self.assertEqual(self.k(), [0, 500, 500, 0])
            y = self.frame(30)
            np.testing.assert_allclose(y[4:12], (self.home if how == 'put back' else x)[4:12], atol=1e-9)
            self.frame(**dict(ask, moves={'d': self.move((0, 0, 0.3))}, along=2))  # a whole drag in one ask: nothing in hand
            self.assertIsNone(self.P['along'])

    def test_hold_in_place_switched_while_it_runs(self):
        self.setUp(free='d')
        self.lie(self.home - (0, 0, 0.1))
        self.frame(free=['d'], hand={'d': 1})
        self.frame(free=['d'], hand={})
        self.lie(self.home - (0, 0, 0.3))
        self.frame(free=[], hand={})
        self.assertEqual(self.k(), [500] * 4)
        np.testing.assert_allclose(self.P['tgt'][:4], self.home[:4] - (0, 0, 0.3), atol=1e-12)
        g = self.said()['pins']['d']['goal']                                       # as a move from the start, as ever
        np.testing.assert_allclose(g['move'], (0, 0, -0.3), atol=1e-9)
        self.lie(self.home)
        self.frame(moves={'d': self.move((0, 0, 0))})
        self.frame(free=['b'], hand={})
        self.assertEqual(self.k(), [500, 0, 500, 500])
        self.frame(free=['b'], hand={}, rest=['f'])
        self.assertEqual(self.k(), [500, 0, 0, 500])
        self.frame(free=['b'], hand={}, rest=['b'])
        self.frame(free=['b'], hand={}, rest=[])
        self.assertEqual(self.k(), [500, 0, 500, 500])                             # used again, it holds nothing still
        self.assertIsNone(self.P['goal'][1])

    def test_an_ask_without_the_switch_changes_nothing(self):
        self.setUp(free='d')
        self.frame(moves={'b': self.move((0, 0, 0.01))}, rest=[])
        self.assertEqual(self.k(), [0, 500, 500, 500])
        self.setUp()
        self.frame(moves={'d': self.move((0, 0, 0.01))}, hand={'d': 1})
        self.assertEqual(self.k(), [500] * 4)
        self.assertNotIn('hand', self.g['log']['pin_move'])

    def test_the_screen_is_told_where_they_are(self):
        x = self.drag(1, 0, 0, 0.2)
        x = self.drag(1, 0, 0, 0.2, frames=1)
        with open(self.state, encoding='utf-8') as f:
            said = json.load(f)['pins']
        self.assertEqual(sorted(said), ['b', 'd', 'f', 'u'])
        for j, i in enumerate('dbfu'):
            g = said[i]['goal']
            y = self.g['_pin_apply']([np.array(g[k]) for k in ('pivot', 'quat', 'move')], self.home[self.of == j])
            np.testing.assert_allclose(y, x[self.of == j], atol=1e-6)


if __name__ == '__main__':
    unittest.main()
