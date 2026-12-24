# SPDX-License-Identifier: GPL-3.0-or-later
"""The painted pins as a list (pin_paint.py, pin_list.py, a test feature).

- A new pin's id is one past the largest; names are unique (.001).
- A file with the old single pin (AC9 Pin 1) opens as one row, and the next pin is Pin 2.
- The canvas matches its groups to the pins by id: renaming a pin while painting keeps its paint, and painting the
  chosen pin leaves the other pins' fields as they were.
- New / Remove Pin / Clear Paint while painting change the canvas in the same step; empty pins are kept when
  painting ends; the pin painted last stays the chosen one.
- A Simulate takes neither an empty pin nor one switched off.

Run: blender -b --factory-startup --python tests/test_pin_list.py -- <parent of ac9_cloth_sim> [out.json]
"""
import json
import sys
import unittest
from types import SimpleNamespace as NS
from pathlib import Path

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
sys.path.insert(0, ARGS[0] if ARGS else str(Path(__file__).resolve().parents[2]))

import bpy                                                   # noqa: E402
import numpy as np                                           # noqa: E402

import ac9_cloth_sim                                         # noqa: E402
ac9_cloth_sim.register()
from ac9_cloth_sim import pin_paint as PP                    # noqa: E402
from ac9_cloth_sim import placed_view as PV                  # noqa: E402
from ac9_cloth_sim import store as ST                        # noqa: E402


def _square(name, x0):
    pts = [[x0, 0.0], [x0 + 100.0, 0.0], [x0 + 100.0, 100.0], [x0, 100.0]]
    edges = [{'id': 'E' + str(k), 'pts': [a, pts[(k + 1) % 4]]} for k, a in enumerate(pts)]
    return dict(name=name, enabled=True, edges=edges, internal_lines=[])


def _spec_text():
    spec = dict(version=1, name='PinList', units='mm', pieces=[_square('A', 0.0), _square('B', 200.0)], seams=[],
                guides={}, placement={}, twins=[])
    t = bpy.data.texts.new('PinListSpec')
    t.write(json.dumps(spec))
    bpy.context.scene.ac9_cloth_sim.spec_text = t
    ST.invalidate()
    from ac9_cloth_sim import pattern_view as PAT
    PAT.rebuild(bpy.context, *ST.get(bpy.context))        # the pattern's objects (every operation checks them)
    return t


def _canvas(t, n=6):
    """A canvas as make_canvas lays it: piece A then B, an n x n grid each over its 100 mm square."""
    P, FL, PC, T = [], [], [], []
    for k, x0 in enumerate((0.0, 200.0)):
        base = len(P)
        u = np.linspace(0.0, 100.0, n)
        for y in u:
            for x in u:
                P.append([(x0 + x) / 1000.0, y / 1000.0, 0.0])
                FL.append([x0 + x, y])
                PC.append(k)
        for j in range(n - 1):
            for i in range(n - 1):
                v = base + j * n + i
                T += [[v, v + 1, v + n + 1], [v, v + n + 1, v + n]]
    me = bpy.data.meshes.new('AC9_PinCanvas')
    me.from_pydata(P, [], T)
    me.update()
    me.attributes.new(PV.FLAT_ATTR, 'FLOAT2', 'POINT').data.foreach_set('vector', np.asarray(FL).ravel())
    me.attributes.new(PP.PIECE_ATTR, 'INT', 'POINT').data.foreach_set('value', np.asarray(PC, np.int32))
    ob = bpy.data.objects.new('AC9_PinCanvas', me)
    bpy.context.scene.collection.objects.link(ob)
    PP._set_info(ob, {'names': ['A', 'B'], 'mode': '3d', 'cover': [], 'dressed': [], 'state': 'left'})
    ob[PP.OWNER_PROP] = t
    return ob


def _paint(ob, pid, piece):
    """Weight 1 on every vertex of `piece` in pid's group (as a brush would)."""
    g = ob.vertex_groups[PP._canvas_groups(ob)[pid]]
    pc = np.empty(len(ob.data.vertices), np.int32)
    ob.data.attributes[PP.PIECE_ATTR].data.foreach_get('value', pc)
    g.add([int(v) for v in np.nonzero(pc == piece)[0]], 1.0, 'REPLACE')


def _open(ob, t):
    pins = PP.load(text=t)
    PP._show(ob, pins, PP.pin_by_id(pins, PP.active_id()))
    PP.mark_open(ob, pins)


class PinList(unittest.TestCase):
    def setUp(self):
        for ob in list(bpy.data.objects):
            bpy.data.objects.remove(ob)
        for t in list(bpy.data.texts):
            bpy.data.texts.remove(t)
        self.t = _spec_text()
        setattr(bpy.context.scene, PP.ACTIVE_PROP, '')

    def test_ids_and_names(self):
        pins = []
        a, b = PP.new_pin(pins), PP.new_pin(pins)
        self.assertEqual((a['id'], a['name'], b['id'], b['name']), ('pin-1', 'Pin 1', 'pin-2', 'Pin 2'))
        pins.remove(b)
        c = PP.new_pin(pins, name='Pin 1')
        self.assertEqual((c['id'], c['name']), ('pin-2', 'Pin 1.001'))     # one past the largest; a unique name
        self.assertEqual(PP.unique_name(pins, 'Pin 1', skip=a), 'Pin 1')   # its own name is no clash

    def test_old_single_pin_opens_as_a_row(self):
        old = [{'id': 'pin-1', 'name': 'AC9 Pin 1', 'sink': 'MEDIUM', 'fields': {}}]
        self.t[PP.STORE_PROP] = json.dumps(old)
        self.assertEqual(PP.active_id(), 'pin-1')
        pins = PP.load()
        self.assertEqual(PP.new_pin(pins)['name'], 'Pin 2')

    def test_painting_the_chosen_pin_leaves_the_others(self):
        pins = []
        PP.new_pin(pins)
        PP.new_pin(pins)
        PP.save(bpy.context, pins)
        ob = _canvas(self.t)
        _open(ob, self.t)
        PP.set_active(bpy.context, 'pin-1')
        self.assertEqual(ob.vertex_groups.active.name, 'Pin 1')
        _paint(ob, 'pin-1', 0)
        PP.fold(bpy.context, ob)
        before = json.dumps(PP.pin_by_id(PP.load(), 'pin-1'))
        PP.set_active(bpy.context, 'pin-2')                        # a row pressed while painting
        self.assertEqual(ob.vertex_groups.active.name, 'Pin 2')
        _paint(ob, 'pin-2', 1)
        pins = PP.fold(bpy.context, ob)
        self.assertEqual(json.dumps(PP.pin_by_id(pins, 'pin-1')), before)
        self.assertEqual(sorted(PP.pin_by_id(pins, 'pin-2')['fields']), ['B'])
        self.assertEqual(sorted(PP.pin_by_id(pins, 'pin-1')['fields']), ['A'])

    def test_rename_while_painting_keeps_the_paint(self):
        pins = []
        PP.new_pin(pins)
        PP.new_pin(pins)
        PP.save(bpy.context, pins)
        ob = _canvas(self.t)
        _open(ob, self.t)
        PP.set_active(bpy.context, 'pin-1')
        bpy.context.scene.ac9_pin_name = 'Pin 2'                    # clashes: made unique
        self.assertEqual(PP.pin_by_id(PP.load(), 'pin-1')['name'], 'Pin 2.001')
        bpy.context.scene.ac9_pin_name = 'Waist'
        self.assertIn('Waist', ob.vertex_groups)
        _paint(ob, 'pin-1', 0)
        pins = PP.fold(bpy.context, ob)
        self.assertEqual(PP.pin_by_id(pins, 'pin-1')['name'], 'Waist')
        self.assertEqual(sorted(PP.pin_by_id(pins, 'pin-1')['fields']), ['A'])
        self.assertEqual(PP.pin_by_id(pins, 'pin-2')['fields'], {})

    def test_new_remove_clear_on_the_canvas(self):
        pins = []
        PP.new_pin(pins)
        PP.save(bpy.context, pins)
        ob = _canvas(self.t)
        _open(ob, self.t)
        _paint(ob, 'pin-1', 0)
        self.assertEqual(bpy.ops.ac9_cloth_sim.pin_new(), {'FINISHED'})
        self.assertEqual(PP.active_id(), 'pin-2')
        self.assertEqual(ob.vertex_groups.active.name, 'Pin 2')
        self.assertEqual(sorted(PP.pin_by_id(PP.load(), 'pin-1')['fields']), ['A'])   # folded before
        _paint(ob, 'pin-2', 1)
        self.assertEqual(bpy.ops.ac9_cloth_sim.pin_clear_paint(pin='pin-1'), {'FINISHED'})
        pins = PP.fold(bpy.context, ob)
        self.assertEqual(PP.pin_by_id(pins, 'pin-1')['fields'], {})                     # not read back from the canvas
        self.assertEqual(sorted(PP.pin_by_id(pins, 'pin-2')['fields']), ['B'])
        self.assertEqual(bpy.ops.ac9_cloth_sim.pin_remove(pin='pin-2'), {'FINISHED'})
        self.assertNotIn('Pin 2', ob.vertex_groups)
        self.assertEqual([p['id'] for p in PP.load()], ['pin-1'])
        self.assertEqual(PP.active_id(), 'pin-1')
        self.assertEqual(PP.new_pin(PP.load())['id'], 'pin-2')

    def test_empty_pins_kept_and_the_last_painted_chosen(self):
        pins = []
        PP.new_pin(pins)
        PP.new_pin(pins)
        PP.save(bpy.context, pins)
        ob = _canvas(self.t)
        _open(ob, self.t)
        PP.set_active(bpy.context, 'pin-1')
        _paint(ob, 'pin-1', 0)
        PP.set_active(bpy.context, 'pin-2')
        setattr(bpy.context.scene, PP.ACTIVE_PROP, 'pin-1')      # as if the list had been left elsewhere
        PP.remove_canvas(bpy.context)
        self.assertIsNone(PP.canvas_object())
        self.assertEqual([p['id'] for p in PP.load()], ['pin-1', 'pin-2'])
        self.assertEqual(getattr(bpy.context.scene, PP.ACTIVE_PROP), 'pin-2')

    def test_canvas_saved_before_the_map(self):
        pins = []
        PP.new_pin(pins)
        PP.new_pin(pins)
        PP.save(bpy.context, pins)
        ob = _canvas(self.t)
        _open(ob, self.t)
        info = PP._info(ob)
        del info['groups']                                         # a file saved while painting before 12/15
        PP._set_info(ob, info)
        _paint(ob, 'pin-1', 0)
        self.assertEqual(bpy.ops.ac9_cloth_sim.pin_new(), {'FINISHED'})
        _paint(ob, 'pin-2', 1)
        pins = PP.fold(bpy.context, ob)
        self.assertEqual(sorted(PP.pin_by_id(pins, 'pin-1')['fields']), ['A'])
        self.assertEqual(sorted(PP.pin_by_id(pins, 'pin-2')['fields']), ['B'])
        self.assertEqual(sorted(PP._canvas_groups(ob)), ['pin-1', 'pin-2', 'pin-3'])

    def test_last_pin_removed_while_painting(self):
        pins = []
        PP.new_pin(pins)
        PP.save(bpy.context, pins)
        ob = _canvas(self.t)
        _open(ob, self.t)
        _paint(ob, 'pin-1', 0)
        self.assertEqual(bpy.ops.ac9_cloth_sim.pin_remove(pin='pin-1'), {'FINISHED'})
        pins = PP.load()
        self.assertEqual([(p['id'], p['fields']) for p in pins], [('pin-1', {})])   # an empty one to paint
        self.assertEqual(PP._canvas_active(ob), 'pin-1')
        self.assertEqual(float(PP._all_weights(ob)[ob.vertex_groups.active.index].sum()), 0.0)

    def test_list_shows_the_painted_garment(self):
        pins = []
        PP.new_pin(pins, name='Mine')
        PP.save(bpy.context, pins)
        ob = _canvas(self.t)
        _open(ob, self.t)
        other = bpy.data.texts.new('OtherSpec')
        other[PP.STORE_PROP] = '[{"id": "pin-1", "name": "Theirs", "fields": {}}]'
        bpy.context.scene.ac9_cloth_sim.spec_text = other          # the garment switched while painting
        ST.invalidate()
        self.assertEqual([p['name'] for p in PP.shown_pins()], ['Mine'])
        bpy.context.scene.ac9_pin_name = 'Waist'
        self.assertEqual(PP.load(text=self.t)[0]['name'], 'Waist')
        self.assertEqual(json.loads(other[PP.STORE_PROP])[0]['name'], 'Theirs')

    def test_clear_paint_keeps_the_brush_on_its_pin(self):
        pins = []
        PP.new_pin(pins)
        PP.new_pin(pins)
        PP.save(bpy.context, pins)
        ob = _canvas(self.t)
        _open(ob, self.t)
        PP.set_active(bpy.context, 'pin-1')
        _paint(ob, 'pin-1', 0)
        order = [g.name for g in ob.vertex_groups]
        self.assertEqual(bpy.ops.ac9_cloth_sim.pin_clear_paint(pin='pin-1'), {'FINISHED'})
        self.assertEqual([g.name for g in ob.vertex_groups], order)
        self.assertEqual(PP._canvas_active(ob), 'pin-1')
        self.assertEqual(PP.fold(bpy.context, ob)[0]['fields'], {})

    def test_rest_and_use_again(self):
        pins = []
        PP.new_pin(pins)
        PP.save(bpy.context, pins)
        self.assertEqual(bpy.ops.ac9_cloth_sim.pin_toggle(pin='pin-1'), {'FINISHED'})
        self.assertIs(PP.load()[0]['on'], False)
        self.assertEqual(bpy.ops.ac9_cloth_sim.pin_toggle(pin='pin-1'), {'FINISHED'})
        self.assertNotIn('on', PP.load()[0])

    def test_hold_in_place_and_not(self):
        pins = []
        PP.new_pin(pins)
        PP.save(bpy.context, pins)
        self.assertEqual(bpy.ops.ac9_cloth_sim.pin_hold(pin='pin-1'), {'FINISHED'})
        self.assertIs(PP.load()[0]['hold'], False)
        self.assertEqual(bpy.ops.ac9_cloth_sim.pin_hold(pin='pin-1'), {'FINISHED'})
        self.assertNotIn('hold', PP.load()[0])

    def test_focus_while_painting(self):
        from ac9_cloth_sim import focus
        from ac9_cloth_sim import guide_edit as GE
        pins = []
        PP.new_pin(pins)
        PP.save(bpy.context, pins)
        ob = _canvas(self.t)
        _open(ob, self.t)
        bpy.context.view_layer.objects.active = ob
        ob.select_set(True)
        self.assertIsNone(focus.current(bpy.context))
        bpy.ops.object.mode_set(mode='WEIGHT_PAINT')
        self.assertEqual(focus.current(bpy.context)['key'], 'pins')
        self.assertTrue(bpy.ops.ac9_cloth_sim.pin_new.poll())            # nothing refused (owner 12/15 "auto")
        said = []
        op = NS(report=lambda kind, msg: said.append(msg))
        focus.finish_first(op, bpy.context, NS(bl_idname='ac9_cloth_sim.pin_new', bl_options={'UNDO'}))
        self.assertEqual(focus.current(bpy.context)['key'], 'pins')      # the edit's own: painting goes on
        focus.finish_first(op, bpy.context, NS(bl_idname='ac9_cloth_sim.overlays_toggle', bl_options={'REGISTER'}))
        self.assertEqual(focus.current(bpy.context)['key'], 'pins')      # changes nothing in the file
        focus.finish_first(op, bpy.context, NS(bl_idname='ac9_cloth_sim.delete_selected', bl_options={'UNDO'}))
        self.assertIsNone(focus.current(bpy.context))                     # another operation: painting finished first
        self.assertIsNone(PP.painted_object(bpy.context))
        self.assertEqual(len(said), 1)
        coll = bpy.data.collections.new(GE.GUIDE_COLL)
        bpy.context.scene.collection.children.link(coll)
        g = bpy.data.objects.new('g', None)
        g[GE.PROP] = 'chest'
        coll.objects.link(g)
        self.assertIsNone(focus.current(bpy.context))     # Edit Guides: its own work mode (work_mode.py)
        self.assertTrue(bpy.ops.ac9_cloth_sim.pin_new.poll())
        bpy.data.objects.remove(g)
        bpy.data.collections.remove(coll)
        self.assertIsNone(focus.current(bpy.context))

    def test_live_follows_the_rest_checkbox(self):
        import os
        import tempfile
        from ac9_cloth_sim import pin_live as PL
        pins = []
        PP.new_pin(pins)
        PP.new_pin(pins)
        PP.save(bpy.context, pins)
        mf = os.path.join(tempfile.mkdtemp(), 'pin_move.json')
        st = {'rec': None, 'rest': set(), 'ids': ['pin-1', 'pin-2'], 'sel': 1, 'seq': 0, 'pending': None,
              'release_due': set(), 'move_file': mf}
        self.assertFalse(PL.sync_rest(st, bpy.context))                 # nothing resting: nothing written
        self.assertFalse(os.path.exists(mf))
        bpy.ops.ac9_cloth_sim.pin_toggle(pin='pin-2')
        self.assertTrue(PL.sync_rest(st, bpy.context))
        self.assertEqual(json.load(open(mf))['rest'], ['pin-2'])
        self.assertIsNone(st['sel'])                                     # a resting pin is not selected
        self.assertFalse(PL.sync_rest(st, bpy.context))                 # read once
        bpy.ops.ac9_cloth_sim.pin_toggle(pin='pin-2')
        self.assertTrue(PL.sync_rest(st, bpy.context))
        self.assertEqual(json.load(open(mf))['rest'], [])

    def test_run_takes_neither_empty_nor_off(self):
        pins = []
        PP.new_pin(pins)
        PP.new_pin(pins)
        PP.new_pin(pins)
        PP.save(bpy.context, pins)
        ob = _canvas(self.t)
        _open(ob, self.t)
        _paint(ob, 'pin-1', 0)
        _paint(ob, 'pin-2', 1)
        PP.remove_canvas(bpy.context)
        pins = PP.load()
        pins[1]['on'] = False
        PP.save(bpy.context, pins)
        flat = np.array([[x, y] for x in (10.0, 50.0) for y in (10.0, 50.0)] +
                        [[200 + x, y] for x in (10.0, 50.0) for y in (10.0, 50.0)])
        fp, F = [0, 0, 1, 1], [[0, 1, 2], [1, 3, 2], [4, 5, 6], [5, 7, 6]]
        out, notes = PP.run_pins(None, ['A', 'B'], flat, fp, F)
        self.assertEqual([p['id'] for p in out], ['pin-1'])
        out, _ = PP.run_pins(None, ['A', 'B'], flat, fp, F, resting=True)    # Live: the resting one too, marked
        self.assertEqual([(p['id'], p.get('rest', False)) for p in out], [('pin-1', False), ('pin-2', True)])
        self.assertTrue(PP.has_pins(resting=True))
        self.assertTrue(PP.has_pins())
        pins[0]['on'] = False
        PP.save(bpy.context, pins)
        self.assertFalse(PP.has_pins())
        self.assertTrue(PP.has_pins(resting=True))
        pins[0].pop('on')
        pins[0]['hold'] = False                                              # it only moves the cloth: for Live alone
        PP.save(bpy.context, pins)
        self.assertEqual(PP.run_pins(None, ['A', 'B'], flat, fp, F)[0], [])
        self.assertFalse(PP.has_pins())
        out, _ = PP.run_pins(None, ['A', 'B'], flat, fp, F, resting=True)
        self.assertEqual([(p['id'], p.get('rest', False), p.get('free', False)) for p in out],
                         [('pin-1', False, True), ('pin-2', True, False)])
        self.assertTrue(PP.has_pins(resting=True))


if __name__ == '__main__':
    r = unittest.main(argv=['x'], exit=False, verbosity=2).result
    if len(ARGS) > 1:
        with open(ARGS[1], 'w', encoding='utf-8') as f:
            json.dump({'run': r.testsRun, 'failures': [str(x[0]) + x[1] for x in r.failures + r.errors]}, f)
