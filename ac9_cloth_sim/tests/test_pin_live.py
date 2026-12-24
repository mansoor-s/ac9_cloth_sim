# SPDX-License-Identifier: GPL-3.0-or-later
"""Moving a painted pin in Live (pin_live.py): what the screen writes to the solver and reads back.

- A write that fails (the solver reading the file) is kept and written again by the timer, with the same ask.
- A let-go pin rides along in every write until the solver's state shows that ask read; an unanswered let go is
  written again after RESEND_S.
- A drag starts from the solver's state only once that state has answered the last ask (no jump on a quick press).
- The dashed outline: on from DASH_ON of a pin's points on the leash, off below DASH_OFF (a gap between).
- A right click, Esc or the window left while a drag goes put the pin back (owner 12/15); a new left press lets it go.
- Pull Other Pins: every ask of a drag has its number, its last one says that it is over; off, or for a typed place: none.
- A pin that does not hold in place: in hand from the press on, its moves counted from where the cloth is; every end lets it go.
- The pin's quaternion matrix is the solver's (newton_vbd _qmat): the outline drawn where the solver pulls.
- end() leaves no draw handler.

Run: blender -b --factory-startup --python tests/test_pin_live.py -- <parent of ac9_cloth_sim> [out.json]
"""
import json
import os
import sys
import tempfile
import time
import unittest
from contextlib import nullcontext
from pathlib import Path
from types import SimpleNamespace as NS

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
sys.path.insert(0, ARGS[0] if ARGS else str(Path(__file__).resolve().parents[2]))

import bpy                                                   # noqa: E402,F401
import numpy as np                                           # noqa: E402

import ac9_cloth_sim                                         # noqa: E402
ac9_cloth_sim.register()
from ac9_cloth_sim import pin_live as PL                     # noqa: E402
from ac9_cloth_sim import view_visibility as VV              # noqa: E402
from mathutils import Matrix                                 # noqa: E402


def state(folder):
    return {'off': False, 'ids': ['a', 'b'], 'move_file': os.path.join(folder, 'pin_move.json'),
            'state_file': os.path.join(folder, 'pin_state.json'), 'seq': 0, 'pending': None, 'drag': None,
            'sel': None, 'hover': None, 'shown': None, 'state_mt': None, 'state_seq': None, 'dashed': set(),
            'release_due': set()}


def put_state(st, seq, pins):
    with open(st['state_file'], 'w', encoding='utf-8') as f:
        json.dump({'frame': 1, 'seq': seq, 'pins': pins}, f)
    st['state_mt'] = None                                    # as if the file's time changed


def asked(st):
    return json.load(open(st['move_file'], encoding='utf-8'))


class PinLive(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()
        self.st = state(self.dir)

    def test_failed_write_is_written_again(self):
        st = self.st
        os.makedirs(st['move_file'])                         # a folder in the way: the replace fails
        PL._write(st, {'moves': {'a': {'move': [0, 0, 0.01]}}})
        self.assertIsNotNone(st['pending'])
        os.rmdir(st['move_file'])
        PL._write(st, None)
        self.assertIsNone(st['pending'])
        self.assertEqual(asked(st)['seq'], 1)
        self.assertEqual(asked(st)['moves']['a']['move'], [0, 0, 0.01])

    def test_release_rides_along_until_read(self):
        st = self.st
        st['release_due'].add('a')
        PL._write(st, {'moves': {'a': {'move': [0, 0, 0.01]}}})
        self.assertEqual(asked(st)['release'], ['a'])
        PL._write(st, {'moves': {'b': {'move': [0, 0, 0.02]}}})   # another pin written before the solver read it
        self.assertEqual(asked(st)['release'], ['a'])
        put_state(st, 2, {})
        PL._read_state(st)
        self.assertEqual(st['release_due'], set())
        PL._write(st, {'moves': {'b': {'move': [0, 0, 0.03]}}})
        self.assertNotIn('release', asked(st))

    def test_unread_moves_ride_along_a_rest(self):
        st = self.st
        PL._write(st, {'moves': {'a': {'move': [0, 0, 0.01]}}})
        st['rest'] = {'b'}
        PL._write(st, {})                                   # a rest before the solver read the move: kept
        self.assertEqual(asked(st)['moves']['a']['move'], [0, 0, 0.01])
        self.assertEqual(asked(st)['rest'], ['b'])
        put_state(st, 2, {})
        PL._read_state(st)
        PL._write(st, {})                                   # read: not sent again
        self.assertNotIn('moves', asked(st))

    def test_unanswered_release_is_written_again(self):
        st = self.st
        st['release_due'].add('a')
        PL._write(st, {})
        st['write_t'] = time.time() - PL.RESEND_S - 0.1
        op = NS(_pinlive=st, mode='LIVE')
        PL.tick(op)
        self.assertEqual(st['seq'], 2)
        self.assertEqual(asked(st)['release'], ['a'])

    def test_drag_starts_from_an_answered_state(self):
        st = self.st
        st['seq'] = 3
        st['drag'] = {'k': 0, 'p0': np.zeros(3), 'start': None}
        put_state(st, 2, {'a': {'pivot': [0, 0, 0], 'quat': [1, 0, 0, 0], 'move': [0, 0, 0.05]}})
        self.assertFalse(PL._start(st))                      # the solver has not read ask 3 yet
        put_state(st, 3, {'a': {'pivot': [0, 0, 0], 'quat': [1, 0, 0, 0], 'move': [0, 0, 0.04]}})
        self.assertTrue(PL._start(st))
        self.assertEqual(st['drag']['start']['move'], [0, 0, 0.04])

    def test_dashed_outline_has_a_gap(self):
        st = self.st
        for share, on in ((0.15, False), (PL.DASH_ON, True), (0.15, True), (PL.DASH_OFF - 0.01, False)):
            put_state(st, 0, {'a': {'leashed_share': share}})
            PL._read_state(st)
            self.assertEqual(0 in st['dashed'], on, share)

    def test_interrupt_puts_back_or_lets_go(self):
        start = {'pivot': [0, 0, 0], 'quat': [1, 0, 0, 0], 'move': [0, 0, 0.01]}
        for kind, value in (('RIGHTMOUSE', 'PRESS'), ('ESC', 'PRESS'), ('WINDOW_DEACTIVATE', 'NOTHING')):
            st = state(tempfile.mkdtemp())          # put back where it was before the press, not let go (owner 12/15)
            st['drag'] = {'k': 0, 'moved': True, 'start': start,
                          'last': {'pivot': [0, 0, 0], 'quat': [1, 0, 0, 0], 'move': [0, 0, 0.02]}}
            self.assertTrue(PL.interrupt(NS(_pinlive=st), NS(window=None), NS(type=kind, value=value)), kind)
            self.assertIsNone(st['drag'])
            self.assertNotIn('release', asked(st), kind)
            self.assertEqual(asked(st)['moves']['a']['move'], [0, 0, 0.01], kind)
            self.assertEqual(st['eat'], {'ESC', 'RIGHTMOUSE'})
        st = state(tempfile.mkdtemp())              # a new left press (the release missed): let go where it is
        st['drag'] = {'k': 0, 'moved': True, 'start': start,
                      'last': {'pivot': [0, 0, 0], 'quat': [1, 0, 0, 0], 'move': [0, 0, 0.02]}}
        self.assertTrue(PL.interrupt(NS(_pinlive=st), NS(window=None), NS(type='LEFTMOUSE', value='PRESS')))
        self.assertEqual(asked(st)['release'], ['a'])
        st = state(tempfile.mkdtemp())
        st['drag'] = {'k': 0, 'moved': False, 'last': None}
        self.assertFalse(PL.interrupt(NS(_pinlive=st), NS(window=None), NS(type='MOUSEMOVE', value='NOTHING')))
        self.assertIsNotNone(st['drag'])

    def test_other_pins_come_along_with_a_numbered_drag(self):
        from ac9_cloth_sim import pin_gizmo as PG
        props = bpy.context.scene.ac9_cloth_sim
        st, op, ctx = self.st, NS(_pinlive=self.st), NS(window=None, workspace=NS(status_text_set=lambda t: None))
        place = {'pivot': [0, 0, 0], 'quat': [1, 0, 0, 0], 'move': [0, 0, 0.01]}
        said = lambda: {k: v for k, v in asked(st).items() if k in ('along', 'over')}

        def drag():
            put_state(st, st['seq'], {'a': {**place, 'move': [0, 0, 0]}})
            st['drag'] = {'k': 0, 'p0': np.zeros(3), 'moved': True, 'start': None, 'last': place}
            self.assertTrue(PL._start(st))
            PL._write(st, {'moves': {'a': place}})
        old = props.pull_lower_pins, PG._st, PG.dragging
        try:
            props.pull_lower_pins = True
            drag()
            self.assertEqual(said(), {'along': 1})
            st['rest'] = {'b'}
            PL._write(st, {})                                       # another pin switched off meanwhile
            self.assertEqual(said(), {'along': 1})
            PL.release(op, ctx, None)
            self.assertEqual(said(), {'along': 1, 'over': True})
            self.assertEqual(asked(st)['release'], ['a'])
            self.assertEqual(asked(st)['moves'], {'a': place})      # the others are the solver's to move
            drag()
            self.assertEqual(said(), {'along': 2})
            PL.cancel(op, ctx)
            self.assertEqual(said(), {'along': 2, 'over': True})
            self.assertEqual(asked(st)['moves']['a']['move'], [0, 0, 0])
            PL.along(st)                                            # a handle, let go
            st['gz'] = {'k': 0}
            PL._write(st, {'moves': {'a': place}})
            self.assertEqual(said(), {'along': 3})
            PG.dragging = lambda: False
            self.assertTrue(PG.end_if_let_go(st))
            self.assertEqual(said(), {'along': 3, 'over': True})
            for back in (False, True):                              # the G key
                PL.along(st)
                st['key'] = {'mode': 'move', 'axis': None, 'g': {'k': 0}, 'back': dict(place, move=[0, 0, 0])}
                PL._write(st, {'moves': {'a': place}})
                n = said()
                self.assertNotIn('over', n)
                PL._key_end(op, st, ctx, back)
                self.assertEqual(said(), {**n, 'over': True})
                self.assertEqual(asked(st)['moves']['a']['move'], [0, 0, 0] if back else [0, 0, 0.01])
            st.update(sel=0, base=np.zeros((2, 3)), W=np.ones((2, 2), np.float32))
            PG._st = lambda: (op, st)
            wm = bpy.context.window_manager.ac9_pin_live
            wm.move = (0, 0, 0.02)                                  # typed: this pin alone
            self.assertEqual(said(), {})
            self.assertAlmostEqual(asked(st)['moves']['a']['move'][2], 0.02)
            props.pull_lower_pins = False
            drag()
            PL.release(op, ctx, None)
            self.assertEqual(said(), {})
        finally:
            props.pull_lower_pins, PG._st, PG.dragging = old

    def test_a_pin_that_only_moves_the_cloth_is_in_hand_until_let_go(self):
        from ac9_cloth_sim import pin_gizmo as PG
        st, ctx = self.st, NS(window=None, mode='OBJECT', workspace=NS(status_text_set=lambda t: None), temp_override=lambda **k: nullcontext())
        cloth = np.array([[0.0, 0.0, 0.5], [0.2, 0.0, 0.5]])
        st.update(free={'a'}, base=cloth + (0, 0, 0.5), W=np.array([[1.0, 1.0], [0.0, 0.0]], np.float32), sel=0)
        op = NS(_pinlive=st, ob=NS(matrix_world=Matrix.Identity(4), data=None), proc=1, _view_at=lambda c, e: (None,) * 4)
        event = NS(type='G', ctrl=False, shift=False, alt=False, oskey=False, mouse_x=0, mouse_y=0)
        old = PL._cloth, PL._pick, PG._center, PG.dragging, PG.highlighted, VV.object_allowed
        n = [0]

        def let_go(moved, at_first=False):
            n[0] += 1
            self.assertEqual(asked(st)['hand'], {})
            self.assertEqual(asked(st)['free'], ['a'])
            self.assertIn('a', asked(st)['release'])                 # (written again until it is read)
            self.assertNotIn('a', st.get('asked', {}))
            if moved is not None:
                self.assertAlmostEqual(asked(st)['moves']['a']['move'][2], moved)
            np.testing.assert_allclose(PG.handle_center(op, st, 0), [0.1, 0, 0.5])
        try:
            PL._cloth, PG._center = (lambda s: cloth.copy()), (lambda *a: np.array([0.1, 0.0, 0.5]))
            PL._pick = lambda *a: (0, np.array([0.05, 0.0, 0.5]), None, None, None)
            PG.highlighted, PG.dragging, VV.object_allowed = (lambda: None), (lambda: False), (lambda *a: True)
            for end in ('release', 'click', 'cancel'):
                st['wait_seq'] = st['seq'] = st['seq'] + 1            # the solver has not answered yet: no matter here
                self.assertTrue(PL.press(op, ctx, event))
                self.assertEqual(asked(st)['hand'], {'a': n[0] + 1})
                self.assertNotIn('moves', asked(st))
                self.assertEqual(st['drag']['start'], {'pivot': [0.05, 0.0, 0.5], 'quat': [1, 0, 0, 0], 'move': [0, 0, 0]})
                np.testing.assert_allclose(PL.base(st, 0), cloth)
                np.testing.assert_allclose(PL.base(st, 1), st['base'])
                if end != 'click':
                    st['drag'].update(moved=True, last=dict(st['drag']['start'], move=[0, 0, 0.1]))
                    PL._write(st, {'moves': {'a': st['drag']['last']}})
                    self.assertIn('a', st['asked'])
                    np.testing.assert_allclose(PG.handle_center(op, st, 0), [0.1, 0, 0.6])
                (PL.cancel(op, ctx) if end == 'cancel' else PL.release(op, ctx, event))
                let_go({'release': 0.1, 'click': None, 'cancel': 0.0}[end])
            for back in (False, True):                               # the G key
                self.assertTrue(PL._key_start(op, st, ctx, event))
                self.assertEqual(asked(st)['hand'], {'a': n[0] + 1})
                PL._write(st, {'moves': {'a': PG.ask(st['key']['g'], 'move', 2, 0.1)}})
                self.assertAlmostEqual(asked(st)['moves']['a']['move'][2], 0.1)
                PL._key_end(op, st, ctx, back)
                let_go(0.0 if back else 0.1)
            st['gz'] = PG._begin(op, st)                             # a handle
            PL._write(st, {'moves': {'a': PG.ask(st['gz'], 'move', 2, 0.1)}})
            self.assertEqual(asked(st)['hand'], {'a': n[0] + 1})
            self.assertTrue(PG.end_if_let_go(st))
            let_go(None)
            st['gz'] = PG._begin(op, st)                             # taken again at once: the last asks are not of this time
            PL._write(st, {})
            self.assertEqual(asked(st)['hand'], {'a': n[0] + 1})
            self.assertNotIn('moves', asked(st))
            PL._guard(st, lambda: 1 / 0)                             # an error: not left hanging in the air
            let_go(None)
        finally:
            PL._cloth, PL._pick, PG._center, PG.dragging, PG.highlighted, VV.object_allowed = old

    def test_hold_in_place_switched_in_the_middle(self):
        from ac9_cloth_sim import pin_paint as PP
        st, ctx = self.st, NS(window=None, workspace=NS(status_text_set=lambda t: None))
        place = {'pivot': [0, 0, 0], 'quat': [1, 0, 0, 0], 'move': [0, 0, 0.1]}
        pins, st['wait_seq'] = [{'id': 'a', 'hold': False}, {'id': 'b'}], 0
        old = PP.record_text, PP.load, PL._cloth
        try:
            PP.record_text, PP.load, PL._cloth = (lambda c: {PP.STORE_PROP: json.dumps(pins)}), (lambda text=None: pins), (lambda s: np.ones((1, 3)))
            self.assertTrue(PL.sync_rest(st, ctx))
            self.assertEqual((asked(st)['free'], asked(st)['hand'], asked(st)['rest']), (['a'], {}, []))
            self.assertFalse(PL.waiting(st))
            self.assertFalse(PL.sync_rest(st, ctx))
            st['drag'] = {'k': 0, 'p0': np.zeros(3), 'moved': True, 'start': None, 'last': place}
            PL._start(st)
            PL._write(st, {'moves': {'a': place, 'b': place}})
            del pins[0]['hold']
            self.assertTrue(PL.sync_rest(st, ctx))
            self.assertEqual((asked(st)['free'], asked(st)['hand']), ([], {}))
            self.assertEqual(asked(st)['moves'], {'b': place})        # its way from another place: not asked of it now
            self.assertIsNone(st['drag'])
            self.assertEqual(st['own'], {})
            pins[0]['hold'] = False
            PL.sync_rest(st, ctx)
            put_state(st, st['seq'], {})
            PL._read_state(st)
            self.assertFalse(PL.waiting(st))
            del pins[0]['hold']
            PL.sync_rest(st, ctx)
            self.assertTrue(PL.waiting(st))                           # a drag starts from where the solver has it hold
        finally:
            PP.record_text, PP.load, PL._cloth = old

    def test_quaternion_matches_the_solver(self):
        src = (Path(PL.__file__).parent / 'solver' / 'newton_vbd.py').read_text(encoding='utf-8')
        i = src.index('def _qmat(')
        j = src.index('\ndef ', i + 1)
        ns = {'np': np}
        exec(src[i:j], ns)                                   # the solver's own function, not a copy
        rng = np.random.default_rng(1)
        for _ in range(20):
            q = rng.normal(size=4)
            np.testing.assert_allclose(PL._qmat(q), ns['_qmat'](q / np.linalg.norm(q)), atol=1e-12)

    def test_handle_turn_keeps_the_center_and_numbers_read_back(self):
        from ac9_cloth_sim import pin_gizmo as PG

        def apply(t, b):
            return (PL._qmat(t['quat']) @ (np.asarray(b) - t['pivot'])) + np.asarray(t['pivot']) + t['move']
        c = np.array([0.1, -0.2, 0.9])
        # a pin already moved: its transform has another pivot
        q0 = np.array([np.cos(0.2), 0.0, 0.0, np.sin(0.2)])
        p0, m0 = np.array([0.0, 0.0, 1.0]), np.array([0.01, 0.0, 0.02])
        mc = PL._qmat(q0) @ (c - p0) + p0 + m0 - c
        g = {'c': c, 'q': q0, 'mc': mc, 'inv': np.eye(3)}
        b = np.array([0.15, -0.25, 0.95])
        before = apply({'pivot': p0, 'quat': q0, 'move': m0}, b)
        self.assertTrue(np.allclose(apply(PG.ask(g, 'move', 0, 0.0), b), before))       # 0 = no change
        t = PG.ask(g, 'turn', 1, 0.5)
        Rg = PL._qmat([np.cos(0.25), 0.0, -np.sin(0.25), 0.0])                          # about -Y: Blender's ring
        np.testing.assert_allclose(apply(t, b), Rg @ (before - c) + c, atol=1e-12)      # turned about the center
        np.testing.assert_allclose(t['quat'][2], -np.sin(0.25) * np.cos(0.2), atol=1e-12)  # the ring's face
        # the Tool tab's numbers: the center's way from the start, whatever pivot the solver sent back
        st = {'ids': ['a'], 'W': np.ones((1, 3), np.float32), 'base': np.array([[0, 0, 0], [0.2, 0, 0], [0, 0.2, 0.]]),
              'shown': {'a': {'pivot': [5.0, 5.0, 5.0], 'quat': [1, 0, 0, 0], 'move': [0.0, 0.0, 0.03]}}}
        mv, q = PG.numbers(st, 0)
        np.testing.assert_allclose(mv, [0, 0, 0.03], atol=1e-12)

    def test_asked_place_is_drawn_at_once_until_reached(self):
        st = self.st
        PL._write(st, {'moves': {'a': {'pivot': [0, 0, 0], 'quat': [1, 0, 0, 0], 'move': [0, 0, 0.05]}}})
        self.assertEqual(st['asked']['a'][0]['move'], [0, 0, 0.05])      # before any answer of the solver
        put_state(st, 1, {'a': {'arrived': False}})
        PL._read_state(st)
        self.assertIn('a', st['asked'])
        put_state(st, 1, {'a': {'arrived': True}})
        PL._read_state(st)
        self.assertNotIn('a', st['asked'])

    def test_handle_stands_at_the_asked_place(self):
        from ac9_cloth_sim import pin_gizmo as PG
        st = self.st
        st['base'] = np.array([[0.0, 0.0, 1.0], [0.2, 0.0, 1.0]])
        st['W'] = np.array([[1.0, 1.0], [0.0, 0.0]], np.float32)
        st['asked'] = {'a': ({'pivot': [0.1, 0, 1], 'quat': [1, 0, 0, 0], 'move': [0, 0, 0.1]}, 1)}
        np.testing.assert_allclose(PG.handle_center(None, st, 0), [0.1, 0.0, 1.1])

    def test_turn_about_a_world_axis(self):
        from ac9_cloth_sim import pin_gizmo as PG
        g = {'c': np.zeros(3), 'q': np.array([1.0, 0, 0, 0]), 'mc': np.zeros(3), 'inv': np.eye(3)}
        t = PG.ask(g, 'turn_world', (0.0, 0.0, 1.0), np.pi / 2)
        p = PL._qmat(t['quat']) @ (np.array([1.0, 0, 0]) - t['pivot']) + t['pivot'] + t['move']
        np.testing.assert_allclose(p, [0, 1, 0], atol=1e-12)   # counterclockwise looking down +Z

    def test_keys_keep_put_back_and_axis(self):
        back = {'pivot': [0, 0, 0], 'quat': [1, 0, 0, 0], 'move': [0, 0, 0]}
        ctx = NS(window=None, workspace=NS(status_text_set=lambda t: None))
        old = PL._key_ask
        PL._key_ask = lambda op, st, key: {'pivot': [0, 0, 0], 'quat': [1, 0, 0, 0],
                                           'move': [0.01 * (key['axis'] or 0), 0, 0]}
        try:
            for kind, kept in (('LEFTMOUSE', True), ('RET', True), ('RIGHTMOUSE', False), ('ESC', False)):
                st = state(tempfile.mkdtemp())
                st['key'] = {'mode': 'move', 'axis': None, 'g': {'k': 0}, 'xy0': (0, 0), 'xy': (0, 0), 'back': back}
                op = NS(_pinlive=st)
                self.assertFalse(PL.key_event(op, ctx, NS(type='TIMER', value='NOTHING')))   # the Live goes on
                self.assertTrue(PL.key_event(op, ctx, NS(type='Y', value='PRESS', mouse_x=0, mouse_y=0)))
                self.assertEqual(st['key']['axis'], 1)
                self.assertEqual(asked(st)['moves']['a']['move'], [0.01, 0, 0])
                self.assertTrue(PL.key_event(op, ctx, NS(type='MOUSEMOVE', value='NOTHING', mouse_x=5, mouse_y=0)))
                self.assertTrue(PL.key_event(op, ctx, NS(type=kind, value='PRESS')), kind)   # Esc: not the Live's
                self.assertIsNone(st['key'])
                self.assertEqual(asked(st)['moves']['a']['move'], [0.01, 0, 0] if kept else [0, 0, 0], kind)
        finally:
            PL._key_ask = old

    def test_held_keys_and_the_end_key(self):
        back = {'pivot': [0, 0, 0], 'quat': [1, 0, 0, 0], 'move': [0, 0, 0]}
        ctx = NS(window=None, workspace=NS(status_text_set=lambda t: None))
        old = PL._key_ask
        PL._key_ask = lambda op, st, key: dict(back)
        try:
            st = state(tempfile.mkdtemp())
            st['key'] = {'mode': 'move', 'axis': None, 'g': {'k': 0}, 'xy0': (0, 0), 'xy': (0, 0), 'back': back}
            op = NS(_pinlive=st)
            PL.key_event(op, ctx, NS(type='X', value='PRESS'))
            self.assertTrue(PL.key_event(op, ctx, NS(type='X', value='PRESS', is_repeat=True)))
            self.assertEqual(st['key']['axis'], 0)                   # held X: once, not flipping
            PL.key_event(op, ctx, NS(type='ESC', value='PRESS'))
            self.assertIsNone(st['key'])
            self.assertTrue(PL.key_event(op, ctx, NS(type='ESC', value='PRESS', is_repeat=True)))   # not the Live's
            self.assertTrue(PL.key_event(op, ctx, NS(type='ESC', value='RELEASE')))
            self.assertFalse(PL.key_event(op, ctx, NS(type='ESC', value='PRESS')))   # a new Esc stops the Live
        finally:
            PL._key_ask = old

    def test_a_rest_alone_does_not_wait_for_an_answer(self):
        st = self.st
        st['wait_seq'] = 0
        PL._write(st, {})                                            # a rest switched: the solver writes no state
        self.assertFalse(PL.waiting(st))
        PL._write(st, {'moves': {'a': {'move': [0, 0, 0.01]}}})
        self.assertTrue(PL.waiting(st))
        put_state(st, st['seq'], {})
        PL._read_state(st)
        self.assertFalse(PL.waiting(st))

    def test_status_line_cleared_when_the_run_ends(self):
        said = []
        st = state(tempfile.mkdtemp())
        st['key'] = {'mode': 'move'}
        old = PL._status
        PL._status = lambda c, k: said.append(k)
        try:
            PL.end(NS(_pinlive=st))
        finally:
            PL._status = old
        self.assertEqual(said, [None])

    def test_g_with_no_pin_selected_is_blenders(self):
        st = self.st
        self.assertFalse(PL.key_event(NS(_pinlive=st), NS(mode='OBJECT'),
                                      NS(type='G', value='PRESS', ctrl=False, shift=False, alt=False, oskey=False)))

    def test_end_removes_the_drawing(self):
        PL._add_draw({'off': True})
        self.assertEqual(len(PL._draw), 1)
        PL.end(None)
        self.assertEqual(PL._draw, [])


if __name__ == '__main__':
    r = unittest.main(argv=['x'], exit=False, verbosity=2).result
    if len(ARGS) > 1:
        Path(ARGS[1]).write_text(json.dumps({'ran': r.testsRun, 'failures': len(r.failures),
                                             'errors': len(r.errors)}), encoding='utf-8')
    os._exit(0 if r.wasSuccessful() else 1)
