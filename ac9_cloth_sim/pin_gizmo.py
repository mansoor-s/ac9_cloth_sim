# SPDX-License-Identifier: GPL-3.0-or-later
"""Handles on the selected painted pin in Live: three arrows (move along X / Y / Z), three rings
(turn about X / Y / Z) and a center circle (move parallel to the screen).

The handles pass values only (target_set_handler): a handle's value becomes the pin's transform written to
pin_move.json through pin_live, never Blender's move / rotate operators (those would raise their own modal, write an
undo step in the middle of the run and need an object to move; Fable review 2026-12-13 §4).

Placed at the weighted center of the pin's points where the cloth is now (not the asked place: a handle does not run
ahead of a cloth that cannot follow), turned about that center as it was when the handle was taken. A handle goes all
the way to the place asked (no "let go and drop the rest" as a drag: a handle is for a place meant exactly); a place
the cloth cannot reach shows as the dashed outline, as a drag's.
The Tool tab (the selected thing's attributes, DECISIONS cloth-sim-panel-roles-2026-12-11) shows the selected pin's
Move (its center from where the run started) and Turn, both to type in (a handle has no number entry, Fable 12/13).
Kept on the window manager: no undo step, nothing in the file.
Design DESIGN_pin_live_move_2026-12-13 §4.
"""
import math

import bpy
import numpy as np
from mathutils import Matrix, Vector

from . import pin_live as PL
from .core import mesh_points

AXES = ((1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0))
COLORS = ((0.96, 0.21, 0.32), (0.54, 0.86, 0.0), (0.16, 0.56, 0.96))
# an arrow points and a ring turns along its local Z: Z put on X, on Y, on Z
TURN_TO = (Matrix.Rotation(math.pi / 2, 4, 'Y'), Matrix.Rotation(-math.pi / 2, 4, 'X'), Matrix.Identity(4))
FACE_ON = 0.9          # a ring whose axis is this close to along the view is drawn whole
EDGE_ON = 0.2          # a ring whose axis is this close to across the view (|cos|) is hidden
_groups = []           # the live handle groups (one per 3D view), for pin_live.press to yield to a lit handle


def _st():
    from .dress import AC9_OT_SimDress
    op = AC9_OT_SimDress._active_instance
    st = getattr(op, '_pinlive', None)
    if op is None or not st or st.get('off') or st.get('sel') is None or op.proc is None:
        return None, None
    return op, st


def highlighted():
    """The handle under the mouse (or held): 'move', 'turn' or 'plane', else None. A press there is the handle's, not
    the pin's below it -- except a ring over a pin (pin_live.press): the rings are wide and lie over the pin."""
    for g in list(_groups):
        try:
            for gz, kind, _i in getattr(g, 'parts', ()):
                if gz.is_highlight or gz.is_modal:
                    return kind
        except ReferenceError:
            _groups.remove(g)
    return None


def dragging():
    for g in list(_groups):
        try:
            if any(gz.is_modal for gz in g.gizmos):
                return True
        except ReferenceError:
            _groups.remove(g)
    return False


def _center(op, st, k):
    """The weighted center of pin k's points where the cloth is now, in the object's space."""
    me = op.ob.data
    W = st['W'][k]
    v = np.nonzero(W > 0)[0]
    P = mesh_points.read(me)[v].astype(np.float64)
    w = W[v].astype(np.float64)
    return (P * w[:, None]).sum(0) / max(w.sum(), 1e-12)


def handle_center(op, st, k):
    """Where pin k's handle stands, in the object's space: at the place asked while the cloth walks there (the handle
    does not jump back to the cloth on a let go, Fable 12/15 B-1), on the cloth when it got there or cannot follow."""
    a = (st.get('asked') or {}).get(st['ids'][k])
    cb = _base_center(st, k) if a is not None and k not in st.get('dashed', ()) else None
    if cb is None:
        return _center(op, st, k)
    t = a[0]
    p = np.asarray(t.get('pivot', cb), np.float64)
    return PL._qmat(t.get('quat', (1.0, 0.0, 0.0, 0.0))) @ (cb - p) + p + np.asarray(t.get('move', (0, 0, 0)), np.float64)


def _begin(op, st):
    """The handle's start: the solver's transform once it has answered every ask, re-centred on the cloth's center
    (the turn's center). None while the solver has not answered yet (no jump from a stale transform)."""
    PL._read_state(st)
    k = st['sel']
    if st['ids'][k] in st.get('free', ()):
        PL.along(st)                                  # it only moves the cloth: from where that is now
        PL.take(st, k)
        return {'k': k, 'c': _center(op, st, k), 'q': np.array([1.0, 0.0, 0.0, 0.0]), 'mc': np.zeros(3),
                'inv': np.array(op.ob.matrix_world.inverted().to_3x3(), np.float64), 'val': {}}
    if PL.waiting(st):
        return None
    c = handle_center(op, st, k)
    cur = PL._goal(st, k)                             # where it walks to: nothing of the last ask dropped
    p = np.asarray(cur.get('pivot', c), np.float64)
    q = np.asarray(cur.get('quat', (1.0, 0.0, 0.0, 0.0)), np.float64)
    m = np.asarray(cur.get('move', (0.0, 0.0, 0.0)), np.float64)
    # the same targets with the center as the pivot: R (b - p) + p + m = R (b - c) + [R (c - p) + p + m - c]
    mc = PL._qmat(q) @ (c - p) + p + m - c
    inv = np.array(op.ob.matrix_world.inverted().to_3x3(), np.float64)
    PL.along(st)
    return {'k': k, 'c': c, 'q': q / max(np.linalg.norm(q), 1e-30), 'mc': mc, 'inv': inv, 'val': {}}


def _qmul(a, b):
    w1, x1, y1, z1 = a
    w2, x2, y2, z2 = b
    return np.array([w1 * w2 - x1 * x2 - y1 * y2 - z1 * z2, w1 * x2 + x1 * w2 + y1 * z2 - z1 * y2,
                     w1 * y2 - x1 * z2 + y1 * w2 + z1 * x2, w1 * z2 + x1 * y2 - y1 * x2 + z1 * w2])


def ask(g, kind, i, value):
    """The transform for a handle's value: kind 'move' (i an axis, value m along it in world), 'turn' (i an axis,
    value radians), 'turn_world' (i a world axis, value radians counterclockwise looking down the axis; the R key),
    'plane' (value a world vector, m). In the object's space, as the solver's targets."""
    c, q, mc, inv = g['c'], g['q'], g['mc'], g['inv']
    if kind in ('turn', 'turn_world'):
        if kind == 'turn':
            n = -(inv @ np.asarray(AXES[i]))          # Blender's ring value turns about the -axis (measured both sides)
        else:
            n = inv @ np.asarray(tuple(i), np.float64)
        n = n / max(np.linalg.norm(n), 1e-12)
        h = 0.5 * value
        qg = np.array([math.cos(h), *(n * math.sin(h))])
        return {'pivot': c.tolist(), 'quat': _qmul(qg, q).tolist(), 'move': (PL._qmat(qg) @ mc).tolist()}
    d = inv @ (np.asarray(AXES[i]) * value if kind == 'move' else np.asarray(value, np.float64))
    return {'pivot': c.tolist(), 'quat': q.tolist(), 'move': (mc + d).tolist()}


def _handler(kind, i):
    key = (kind, i)

    def get():
        op, st = _st()
        g = st.get('gz') if st else None
        if g is None:
            return (0.0, 0.0, 0.0) if kind == 'plane' else 0.0
        return g['val'].get(key, (0.0, 0.0, 0.0) if kind == 'plane' else 0.0)

    def set_(value):
        op, st = _st()
        if st is None:
            return

        def run():
            g = st.get('gz')
            if g is None:
                g = _begin(op, st)
                if g is None:
                    return                            # the solver catches up first; the next value goes
                st['gz'] = g
            v = tuple(value) if kind == 'plane' else float(value)
            g['val'] = {key: v}
            PL._write(st, {'moves': {st['ids'][g['k']]: ask(g, kind, i, v)}})
        PL._guard(st, run)
    return get, set_


def _bind(gz, kind, i):
    g, s_ = _handler(kind, i)
    gz.target_set_handler("offset", get=g, set=s_)


def end_if_let_go(st):
    """No handle held any more: the next handle starts from the solver's answer, placed on the cloth."""
    if st.get('gz') is not None and not dragging():
        st['gz'] = None
        PL.over(st)
        if PL.let_go(st) or st.get('along'):
            PL._write(st, {})
        return True
    return False


class AC9_GGT_PinLive(bpy.types.GizmoGroup):
    bl_idname = "AC9_GGT_pin_live"
    bl_label = "AC9 Pin Handles"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'WINDOW'
    bl_options = {'3D', 'PERSISTENT', 'SHOW_MODAL_ALL'}

    @classmethod
    def poll(cls, context):
        op, st = _st()
        if st is None or context.mode != 'OBJECT' or st.get('key') is not None:
            return False                              # hidden while G / R moves the pin
        from . import view_visibility as VV
        return VV.object_allowed(context, op.ob)       # not in the pattern's view

    def setup(self, context):
        self.parts = []
        for i in range(3):
            gz = self.gizmos.new("GIZMO_GT_arrow_3d")
            _bind(gz, 'move', i)
            gz.color, gz.alpha = COLORS[i], 0.8
            gz.color_highlight, gz.alpha_highlight = (1.0, 1.0, 1.0), 1.0
            gz.scale_basis = 0.9
            # starts outside the center circle: an arrow seen end-on or along the screen crossed the middle and took
            # the presses meant for the circle (Fable 12/14 stage 3)
            gz.matrix_offset = Matrix.Translation((0.0, 0.0, 0.28))
            gz.use_draw_offset_scale = True          # the offset in the handle's screen size, not in meters
            self.parts.append((gz, 'move', i))
        for i in range(3):
            gz = self.gizmos.new("GIZMO_GT_dial_3d")
            _bind(gz, 'turn', i)
            gz.draw_options = {'CLIP'}
            gz.color, gz.alpha = COLORS[i], 0.7
            gz.color_highlight, gz.alpha_highlight = (1.0, 1.0, 1.0), 1.0
            gz.scale_basis = 0.7
            self.parts.append((gz, 'turn', i))
        gz = self.gizmos.new("GIZMO_GT_move_3d")
        _bind(gz, 'plane', 0)
        gz.draw_options = {'ALIGN_VIEW'}
        gz.color, gz.alpha = (1.0, 1.0, 1.0), 0.6
        gz.color_highlight, gz.alpha_highlight = (1.0, 1.0, 1.0), 1.0
        gz.scale_basis = 0.2
        gz.select_bias = 2.0          # the middle is the circle's (a ring seen edge-on crosses it; Fable 12/14)
        self.parts.append((gz, 'plane', 0))
        _groups.append(self)

    def draw_prepare(self, context):
        op, st = _st()
        if st is None or dragging():
            return                                    # a held handle stays where it was taken
        try:
            end_if_let_go(st)
            mw = op.ob.matrix_world
            c = mw @ Vector(handle_center(op, st, st['sel']))
        except Exception:                             # noqa: BLE001  never stops the drawing
            return
        rv = context.region_data
        eye = (rv.view_rotation @ Vector((0.0, 0.0, 1.0))) if rv is not None else None
        for gz, kind, i in self.parts:
            # the center circle: no turn, its offset is a world vector
            gz.matrix_basis = Matrix.Translation(c) @ (Matrix.Identity(4) if kind == 'plane' else TURN_TO[i])
            # a ring seen edge-on is a line through the middle: it cannot be turned there and took the presses
            # meant for the center circle (Fable 12/14 stage 3) -> hidden until the view turns
            d = abs(Vector(AXES[i]).dot(eye)) if eye is not None else 0.5
            # hidden where it cannot be used: a ring seen edge-on, an arrow seen end-on (both a line or a dot
            # in the middle that took the presses meant for the center circle)
            gz.hide = (kind == 'turn' and d < EDGE_ON) or (kind == 'move' and d > FACE_ON)
            if kind == 'turn':
                # a ring seen face-on lies in the clipping plane and vanished (seen from behind); no clip then
                gz.draw_options = set() if d > FACE_ON else {'CLIP'}


# -- numbers in the Tool tab -------------------------------------------------------------------------------------------

_syncing = [False]


def _base_center(st, k):
    """Pin k's weighted center where its moves count from (pin_live.base), in the object's space; None unknown."""
    base = PL.base(st, k)
    if base is None:
        return None
    W = st['W'][k]
    v = np.nonzero(W > 0)[0]
    w = W[v].astype(np.float64)
    return (base[v] * w[:, None]).sum(0) / max(w.sum(), 1e-12)


def numbers(st, k):
    """(move, quat) of pin k as the Tool tab shows it: its center's way from the start, and its turn."""
    cb = _base_center(st, k)
    cur = PL._goal(st, k)                             # the place asked, not the walk on its way
    if cb is None:
        return None
    p = np.asarray(cur.get('pivot', cb), np.float64)
    q = np.asarray(cur.get('quat', (1.0, 0.0, 0.0, 0.0)), np.float64)
    m = np.asarray(cur.get('move', (0.0, 0.0, 0.0)), np.float64)
    return PL._qmat(q) @ (cb - p) + p + m - cb, q / max(np.linalg.norm(q), 1e-30)


def sync(st):
    """The solver's answer into the fields (not while a field writes its own ask)."""
    wm = bpy.context.window_manager
    nb = getattr(wm, 'ac9_pin_live', None)
    if nb is None or st.get('sel') is None:
        return
    got = numbers(st, st['sel'])
    if got is None:
        return
    from mathutils import Quaternion
    _syncing[0] = True
    try:
        nb.move = got[0].tolist()
        nb.turn = Quaternion(got[1].tolist()).to_euler('XYZ')
    finally:
        _syncing[0] = False


def _typed(self, context):
    if _syncing[0]:
        return
    op, st = _st()
    if st is None:
        return
    k = st['sel']
    cb = _base_center(st, k)
    if cb is None or st['ids'][k] in st.get('free', ()):
        return
    q = self.turn.to_quaternion()
    st['along'] = None                                # a typed place: this pin alone
    PL._guard(st, lambda: PL._write(st, {'moves': {st['ids'][k]: {
        'pivot': cb.tolist(), 'quat': [q.w, q.x, q.y, q.z], 'move': list(self.move)}}}))


class AC9_PinLiveNumbers(bpy.types.PropertyGroup):
    move: bpy.props.FloatVectorProperty(
        name="Move", description="Where the pin's center has gone from where Simulate started (it walks there)",
        subtype='TRANSLATION', unit='LENGTH', size=3, update=_typed)
    turn: bpy.props.FloatVectorProperty(
        name="Turn", description="How far the pin is turned about its center", subtype='EULER', unit='ROTATION',
        size=3, update=_typed)


from .tool_tab import _ToolTab, _base_poll        # noqa: E402  (after the property group the panel draws)
from .i18n import CTX                               # noqa: E402


class AC9_PT_ToolPinLive(_ToolTab, bpy.types.Panel):
    """The pin selected in a running Simulate: its move and turn, to type in."""
    bl_label = "AC9 Pin"

    @classmethod
    def poll(cls, context):
        op, st = _st()
        return st is not None and _base_poll(context) and st.get('base') is not None

    def draw(self, context):
        op, st = _st()
        if st is None:
            return
        nb = context.window_manager.ac9_pin_live
        col = self.layout.column()
        pid = st['ids'][st['sel']]
        col.label(text=pid, text_ctxt=CTX, translate=False, icon='PINNED')
        from .pin_list import draw_hold
        draw_hold(col, pid, pid not in st.get('free', ()))
        if pid not in st.get('free', ()):             # (one that only moves the cloth has no place to type in)
            col.prop(nb, 'move')
            col.prop(nb, 'turn')


CLASSES = (AC9_GGT_PinLive, AC9_PinLiveNumbers, AC9_PT_ToolPinLive)


def register():
    for c in CLASSES:
        bpy.utils.register_class(c)
    bpy.types.WindowManager.ac9_pin_live = bpy.props.PointerProperty(type=AC9_PinLiveNumbers,
                                                                     options={'HIDDEN', 'SKIP_SAVE'})


def unregister():
    _groups.clear()
    try:
        del bpy.types.WindowManager.ac9_pin_live
    except AttributeError:
        pass
    for c in reversed(CLASSES):
        bpy.utils.unregister_class(c)
