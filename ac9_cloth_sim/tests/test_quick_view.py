# SPDX-License-Identifier: GPL-3.0-or-later
"""A run that gives 60 shapes a second: what is read once per redraw, what is kept from shape to shape, and what a timer
event in between does.

Run: blender -b --factory-startup --python tests/test_quick_view.py -- <parent of ac9_cloth_sim>"""
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
sys.path.insert(0, ARGS[0] if ARGS else str(Path(__file__).resolve().parents[2]))

import bpy                                                   # noqa: E402
import numpy as np                                           # noqa: E402

import ac9_cloth_sim                                         # noqa: E402
from ac9_cloth_sim import dress as D, overlay as O, redraw as R      # noqa: E402

if not hasattr(bpy.types.Scene, 'ac9_cloth_sim'):
    ac9_cloth_sim.register()


def sheet(name='Sheet'):
    me = bpy.data.meshes.new(name)
    me.from_pydata([(0, 0, 0), (1, 0, 0), (0, 1, 0), (1, 1, 0)], [], [(0, 1, 2), (1, 3, 2)])
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    bpy.context.view_layer.update()
    return ob


class OnePerRedraw(unittest.TestCase):
    def setUp(self):
        self.calls = []

        @R.once
        def read(context, name, more=None):
            self.calls.append(name)
            return [name]
        self.read = read
        self.draw = R.drawing(lambda *a, **k: read(bpy.context, *a, **k))
        self.addCleanup(R._end)

    def test_kept_within_a_redraw_only(self):
        R._begin()
        self.assertIs(self.draw('a'), self.draw('a'))
        self.assertIsNot(self.draw('a'), self.draw('b'))
        self.assertIsNot(self.draw('a', more=1), self.draw('a', more=2))
        self.assertEqual(self.calls, ['a', 'b', 'a', 'a'])
        R._end()
        R._begin()
        self.draw('a')
        self.assertEqual(len(self.calls), 5)

    def test_reads_anew_outside_a_drawing(self):
        R._begin()
        self.draw('a')
        self.read(bpy.context, 'a')                          # a redraw is open, but this caller is no drawing of it
        R._end()
        self.draw('a')                                       # a drawing, but no redraw is open (a picture off screen)
        self.assertEqual(self.calls, ['a'] * 3)

    def test_a_drawing_that_fails_ends(self):
        def broken():
            raise ValueError
        R._begin()
        self.assertRaises(ValueError, R.drawing(broken))
        self.read(bpy.context, 'a')
        self.read(bpy.context, 'a')
        self.assertEqual(self.calls, ['a', 'a'])


class ShapeAfterShape(unittest.TestCase):
    def test_a_new_shape_keeps_the_surface_and_moves_the_mesh(self):
        ob = sheet()
        was, tris = O.surface(ob), O._garment_tris(ob, 0, 4)
        X = np.array([(0, 0, 1), (1, 0, 1), (0, 1, 1), (1, 1, 2)], np.float32)
        for quiet in (False, True):
            X[:, 2] += 1
            D.set_positions(ob, X, quiet)
            bpy.context.view_layer.update()
            self.assertEqual(O.surface(ob), was)
            self.assertTrue(O.only_moved(ob.data))
            self.assertIs(O._garment_tris(ob, 0, 4), tris)
            np.testing.assert_allclose(D.garment_co(bpy.context, ob), X)
            shown = ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).data
            np.testing.assert_allclose([v.co[:] for v in shown.vertices], X)
            n = np.cross(X[1] - X[0], X[2] - X[0])
            np.testing.assert_allclose(shown.polygons[0].normal[:], n / np.linalg.norm(n), atol=1e-6)

    def test_another_change_counts(self):
        ob = sheet()
        was = O.surface(ob)
        ob.data.update()
        bpy.context.view_layer.update()
        self.assertNotEqual(O.surface(ob), was)

    def test_a_change_that_waits_is_not_taken_for_a_shape(self):
        ob = sheet()
        was = O.surface(ob)
        ob.data.update()                                     # no depsgraph update yet
        D.set_positions(ob, np.ones((4, 3), np.float32))
        bpy.context.view_layer.update()
        self.assertNotEqual(O.surface(ob), was)

    def test_a_shape_of_another_size_is_refused(self):
        ob = sheet()
        self.assertRaises(ValueError, D.set_positions, ob, np.zeros((5, 3), np.float32), True)

    def test_the_cloth_under_the_mouse(self):
        ob = sheet()
        for seen, face in ((None, 1), (np.array([False, True]), 1), (np.array([True, False]), None)):
            _co, _T, hit = D.cloth_under(ob, (.9, .9, 5), (0, 0, -1), seen)
            self.assertEqual(hit and hit[1], face)
        np.testing.assert_allclose(D.cloth_under(ob, (.9, .9, 5), (0, 0, -1))[2][0], (.9, .9, 0), atol=1e-6)


class TimerInBetween(unittest.TestCase):
    def setUp(self):
        C = D.AC9_OT_SimDress
        self.ob, self.dir = sheet(), tempfile.mkdtemp()
        self.op = NS(_quick=True, _quick_due=0.0, proc=object(), _release=None, stage_dir=self.dir, k=0, QUICK_POLL_S=60,
                     _garment=lambda context: self.ob, _stage_file=lambda name: os.path.join(self.dir, name))
        self.tick = lambda: C._quick_tick(self.op, bpy.context)
        self.op._take_shape = lambda context, quiet=False: C._take_shape(self.op, context, quiet)

    def shape(self, z):
        np.save(os.path.join(self.dir, 'new.npy'), np.full((4, 3), z, np.float32))
        os.replace(os.path.join(self.dir, 'new.npy'), os.path.join(self.dir, 'live.npy'))

    def test_shapes_come_to_the_screen_between_the_full_ticks(self):
        with patch.object(D, 'redraw_views') as drawn:
            self.assertFalse(self.tick())                    # the first one is a full tick
            self.assertTrue(self.tick())
            drawn.assert_not_called()                        # nothing new: nothing drawn
            for z in (1.0, 2.0):
                self.shape(z)
                self.assertTrue(self.tick())
                self.assertTrue(self.tick())                 # the same shape: once
                np.testing.assert_allclose(D.garment_co(bpy.context, self.ob), z)
            self.assertEqual(drawn.call_count, 2)
        self.op._quick_due = time.monotonic() - 1
        self.assertFalse(self.tick())

    def test_only_for_a_quick_run_that_goes(self):
        self.tick()
        for name, value in (('_quick', False), ('proc', None), ('_release', 1)):
            with self.subTest(name), patch.object(self.op, name, value):
                self.assertFalse(self.tick())

    def test_half_a_file_waits_for_the_next_event(self):
        self.tick()
        with open(os.path.join(self.dir, 'live.npy'), 'wb') as f:
            f.write(b'half')
        with patch.object(D, 'redraw_views') as drawn, patch.object(D, '_trace'):
            self.assertTrue(self.tick())
            drawn.assert_not_called()


class TheRunEnds(unittest.TestCase):
    def test_edit_mode_is_left_before_the_result_is_shown(self):
        ob = sheet()
        bpy.context.view_layer.objects.active = ob
        bpy.ops.object.mode_set(mode='EDIT')
        X = np.arange(12, dtype=np.float32).reshape(4, 3)
        op = NS(ob=ob, info={'dir': tempfile.mkdtemp(), 'stages': ['live']}, _mk=('', None, None, None, X * 1000))
        self.assertRaises(D.NoFrame, D.AC9_OT_SimDress._finish, op, bpy.context)    # no frame: the start is shown again
        self.assertEqual(ob.mode, 'OBJECT')
        np.testing.assert_allclose(D.garment_co(bpy.context, ob), X)


if __name__ == '__main__':
    result = unittest.main(argv=[sys.argv[0]], exit=False).result
    sys.stdout.flush()
    os._exit(0 if result.wasSuccessful() else 1)
