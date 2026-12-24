# SPDX-License-Identifier: GPL-3.0-or-later
"""The buttons' two tools in the left toolbar and the Pattern panel, as the seams' (user 2026-11-29, DECISIONS
cloth-sim-buttons-tools-2026-11-29; before, "Add Button" in the panel was a modal of its own: it was not pressed,
the toolbar did not change and a placed button could not be picked on the screen).

  Edit Buttons  click: pick a button or a hole (Shift: add / take out; drag on nothing: box)
                drag: move it (a button's snapped hole goes with it; a hole dragged is set by hand)
                X / Del: the button under the cursor (its hole with it), a hole: only the hole; else the picked ones
                right-click: fasten / unfasten, remove the hole, remove, style
  Add Buttons   click where the button goes (One), or on a line or an edge for a row of them (Line), then click
                where its hole goes: on a twin or on a piece sewn to it the holes snap to the matching places (Ctrl:
                no snapping). Enter: no hole (for show); right-click / Esc: cancel. Hole: None in the tool settings
                places buttons for show with one click.

A button's hole is its own (spec buttons[].hole); which piece it closes onto is the piece its hole is on, never a
field of the piece (the older Closes onto is only read by the staged run, core/roles). The same tools work on the
flat pattern and on the dressed garment (a point under the mouse is a piece's layout point either way,
button_ui.point_in_view). Picked buttons are drawn in the selection color in every view while a button tool is on.
"""
from . import messages as MSG
import bpy
import gpu
import numpy as np
from bpy_extras.view3d_utils import location_3d_to_region_2d
from gpu_extras.batch import batch_for_shader
from mathutils import Vector

from . import button_ui as BU
from . import icons as _IC
from . import pattern_view as PV
from . import redraw
from . import store
from . import undo_guard as UG
from .core import buttons as BT
from .core import spec as S
from .core import tool_policy as TP
from .i18n import CTX, rpt, tx

EDIT_ID = "ac9_cloth_sim.edit_buttons_tool"
ADD_ID = "ac9_cloth_sim.add_button_tool"
TOOL_IDS = (EDIT_ID, ADD_ID)
HIT_PX = 12.0                 # how near a button or a hole a click picks it (screen pixels)
LINE_PX = 14.0                # how near a line or an edge the Line placing takes it
RING_PX = 7.0
C_MARK = (0.9, 0.9, 0.9, 0.9)
C_HOVER = (1.0, 1.0, 1.0, 1.0)
C_SEL = TP.SELECTED_COLOR
C_LINK = (1.0, 0.69, 0.17, 0.75)
C_NEW = (0.46, 1.0, 0.69, 1.0)
C_BAD = (1.0, 0.25, 0.2, 1.0)

_ui = {'hover': None,          # (button id, 'BUTTON' | 'HOLE') under the mouse
       'shadow': None,         # {'pts': [(piece, mm)], 'bad': bool, 'from': [(piece, mm)]}: what a click would place
       'drag': None,           # {'items': [(piece, mm)], 'from': [(piece, mm)]}: where a drag would put them
       'box': None,            # (x0, y0, x1, y1) region pixels
       'note': None}
_handles = []


def active(context):
    from . import toolbar as TB
    return TB.active_tool(context) in TOOL_IDS


def _tag(context):
    for a in context.screen.areas if context.screen else ():
        if a.type == 'VIEW_3D':
            a.tag_redraw()


# ---------------------------------------------------------------- where the buttons are on the screen

def _flat_world(context, pt):
    return PV.layout_matrix(context) @ Vector((float(pt[0]) * PV.MM, float(pt[1]) * PV.MM, 0.0))


_gc = {'key': None, 'data': None}


def _garment_data(context, g):
    """The evaluated garment's triangles with their layout points (its UVs) and piece, read once per update."""
    from . import garment_mark as GM
    key = (g.name, GM._updates[0], context.scene.frame_current)
    if _gc['key'] == key:
        return _gc['data']
    import json
    data = None
    me = g.evaluated_get(context.evaluated_depsgraph_get()).data
    uvl = me.uv_layers.active
    att = me.attributes.get('ac9_piece')
    try:
        names = json.loads(g.get('ac9_piece_names', '[]'))
    except (TypeError, ValueError):
        names = []
    if uvl is not None and att is not None and len(me.polygons):
        fp = np.empty(len(me.polygons), np.int32)
        att.data.foreach_get('value', fp)
        me.calc_loop_triangles()
        nt = len(me.loop_triangles)
        poly = np.empty(nt, np.int32)
        me.loop_triangles.foreach_get('polygon_index', poly)
        loops = np.empty(nt * 3, np.int32)
        me.loop_triangles.foreach_get('loops', loops)
        verts = np.empty(nt * 3, np.int32)
        me.loop_triangles.foreach_get('vertices', verts)
        U = np.empty(len(me.loops) * 2, np.float32)
        uvl.data.foreach_get('uv', U)
        co = np.empty(len(me.vertices) * 3, np.float32)
        me.vertices.foreach_get('co', co)
        data = dict(names=names, tp=fp[poly], U=U.reshape(-1, 2).astype(np.float64) * 1000.0,
                    L=loops.reshape(-1, 3), V=verts.reshape(-1, 3), CO=co.reshape(-1, 3).astype(np.float64),
                    M=g.matrix_world.copy())
    _gc.update(key=key, data=data)
    return data


def _garment_world(data, piece, pt):
    """The world point of layout point pt (mm) of piece on the dressed garment, or None."""
    from . import garment_mark as GM
    if data is None or piece not in data['names']:
        return None
    keep = np.flatnonzero(data['tp'] == data['names'].index(piece))
    if not len(keep):
        return None
    L, V, U = data['L'][keep], data['V'][keep], data['U']
    P, A, B, C = np.asarray(pt, float), U[L[:, 0]], U[L[:, 1]], U[L[:, 2]]
    r = GM._pick(GM._in_tri(P, A, B, C), P, A, B, C)
    if r is None:
        return None
    p = r[1] @ data['CO'][V[r[0]]]
    return data['M'] @ Vector(p.tolist())


def _views(context, spec):
    """The ways this 3D view shows a layout point: ('flat', None) for the pattern, ('cloth', data) for the dressed
    garment."""
    from . import view_visibility as VV
    out = []
    if PV.layout_empty(context) is not None and VV.allows_pattern(context):
        out.append(('flat', None))
    g = BU._garment(spec)
    if g is not None:
        try:
            shown = g.visible_get() and VV.allows_world(context, spec)
        except (ReferenceError, RuntimeError):
            shown = False
        if shown:
            out.append(('cloth', _garment_data(context, g)))
    return out


def _world(context, view, piece, pt):
    return _flat_world(context, pt) if view[0] == 'flat' else _garment_world(view[1], piece, pt)


def _px(context, w):
    if w is None or context.region is None or context.region_data is None:
        return None
    p = location_3d_to_region_2d(context.region, context.region_data, w)
    return (p.x, p.y) if p is not None else None


def items(context, spec):
    """[(button id, 'BUTTON' | 'HOLE', region xy)] of every button and hole this view shows: on the pattern each
    on its own point; on the dressed garment a fastened button at its hole (where it is drawn), an unfastened one
    and its hole each on its own point. Pieces switched off show none."""
    on = {pc['name'] for pc in spec.get('pieces', []) if pc.get('enabled', True)}
    out = []
    for view in _views(context, spec):
        for b in spec.get('buttons', []) or []:
            h = b.get('hole')
            if h and h.get('piece') not in on:
                h = None
            fastened_here = view[0] == 'cloth' and h and b.get('fastened', True)
            if b.get('piece') in on and not fastened_here:
                xy = _px(context, _world(context, view, b['piece'], b['pt']))
                if xy is not None:
                    out.append((b['id'], 'BUTTON', xy))
            if h:
                xy = _px(context, _world(context, view, h['piece'], h['pt']))
                if xy is not None:
                    out.append((b['id'], 'BUTTON' if fastened_here else 'HOLE', xy))
    return out


def pick(context, mx, my, spec):
    """(button id, 'BUTTON' | 'HOLE') nearest region (mx, my) within HIT_PX, a button before a hole, or None."""
    best = None
    for bid, which, (x, y) in items(context, spec):
        d = ((x - mx) ** 2 + (y - my) ** 2) ** 0.5 - (0.5 if which == 'BUTTON' else 0.0)
        if d <= HIT_PX and (best is None or d < best[0]):
            best = (d, bid, which)
    return (best[1], best[2]) if best else None


# ---------------------------------------------------------------- the picked buttons

def set_selection(context, ids):
    ids = [i for i in dict.fromkeys(ids) if i]
    context.scene.ac9_button_active = ids[0] if ids else ''
    context.scene.ac9_button_sel = ','.join(ids[1:])
    from . import tool_tab
    tool_tab.publish(context, 'BUTTON')
    _tag(context)


def _selected(context, spec):
    return BU.selected_ids(context, spec) if spec.get('buttons') else []


# ---------------------------------------------------------------- the hover (called by toolbar.AC9_OT_SimToolHover)

def _point(context, mx, my, spec, outlines):
    """(piece, layout mm) under region (mx, my), or (None, None); the click's dot on the cloth (garment_mark) is
    left where it was: the tools ask this on every mouse move."""
    from . import garment_mark as GM
    keep = dict(GM._mark)
    try:
        name, q = BU.point_in_view(context, mx, my, spec, outlines)
    finally:
        GM._mark.clear()
        GM._mark.update(keep)
    return name, (np.asarray(q, float) if q is not None else None)


def _mm_per_px(context, mx, my, spec, outlines):
    a = _point(context, mx, my, spec, outlines)
    b = _point(context, mx + 10, my, spec, outlines)
    if a[0] is None or b[0] is None or a[0] != b[0]:
        return 1.0
    return max(float(np.linalg.norm(b[1] - a[1])) / 10.0, 0.05)


def line_args(context):
    sc = context.scene
    return (sc.ac9_button_top * 1000.0, sc.ac9_button_bottom * 1000.0, sc.ac9_button_spacing * 1000.0)


def row_under(context, mx, my, spec, outlines):
    """(piece, line, points) of the row Line placing would put at region (mx, my), or (piece, None, None)."""
    name, q = _point(context, mx, my, spec, outlines)
    if name is None:
        return None, None, None
    tol = LINE_PX * _mm_per_px(context, mx, my, spec, outlines)
    hit = BT.line_at(spec, name, q, tol, context.scene.ac9_button_inset * 1000.0)
    if hit is None:
        return name, None, None
    pts = BT.line_up(hit[2], context.scene.ac9_button_count, *line_args(context))
    return name, hit[2], pts


def _sig(hov, shadow):
    """A comparable key of the hover and the shadow (the shadow holds numpy points: == on them is not a bool)."""
    if not shadow:
        return hov, None
    pts = tuple((n, tuple(round(float(x), 2) for x in p)) for n, p in shadow.get('pts') or ())
    return hov, pts, bool(shadow.get('bad'))


def hover(context, event, tool):
    spec, outlines = store.get(context)
    if spec is None:
        return
    mx, my = event.mouse_region_x, event.mouse_region_y
    old = (_ui['hover'], _ui['shadow'])
    _ui['hover'] = None
    _ui['shadow'] = None
    if tool == 'EDIT_BUTTONS':
        _ui['hover'] = pick(context, mx, my, spec)
    elif tool == 'ADD_BUTTON':
        if context.scene.ac9_button_layout == 'LINE':
            name, _line, pts = row_under(context, mx, my, spec, outlines)
            if pts:
                _ui['shadow'] = dict(pts=[(name, p) for p in pts],
                                     bad=not all(BT.inside(spec, name, p) for p in pts))
        else:
            name, q = _point(context, mx, my, spec, outlines)
            if name is not None:
                _ui['shadow'] = dict(pts=[(name, q)], bad=False)
    if _sig(_ui['hover'], _ui['shadow']) != _sig(*old):
        _tag(context)


def clear():
    _ui.update(hover=None, shadow=None, drag=None, box=None)


# ---------------------------------------------------------------- Edit Buttons: pick, drag, box

class AC9_OT_SimButtonEditPress(bpy.types.Operator):
    """(internal) Edit Buttons' press: a click picks the button or hole under it (Shift: add / take out), a drag
    moves it, a drag on nothing picks those in the box"""
    bl_idname = "ac9_cloth_sim.button_edit_press"
    bl_label = "Edit Buttons"
    bl_options = {'INTERNAL'}

    def invoke(self, context, event):
        if store.get(context)[0] is None:
            return {'CANCELLED'}
        self.started = False
        from . import toolbar as TB
        return TB.start_modal(self, context, event)

    def _start(self, context, event):
        from . import toolbar as TB
        spec, outlines = store.get(context)
        self.started = True
        self.x0, self.y0 = event.mouse_region_x, event.mouse_region_y
        self.shift = event.shift
        self.dragging = False
        self.hit = pick(context, self.x0, self.y0, spec)
        self.q0 = _point(context, self.x0, self.y0, spec, outlines)
        self.threshold = TB.drag_px(context)
        if self.hit is not None and not self.shift and self.hit[0] not in _selected(context, spec):
            set_selection(context, [self.hit[0]])

    def _moved(self, context, event):
        spec, outlines = store.get(context)
        mx, my = event.mouse_region_x, event.mouse_region_y
        if not self.dragging and max(abs(mx - self.x0), abs(my - self.y0)) > self.threshold:
            self.dragging = True
        if not self.dragging:
            return
        if self.hit is None:
            _ui['box'] = (self.x0, self.y0, mx, my)
        else:
            _ui['drag'] = self._targets(context, spec, outlines, mx, my)
        _tag(context)

    def _targets(self, context, spec, outlines, mx, my):
        """{'items': [(id, which, piece, mm)], 'ok'}: where the drag would put what it moves."""
        name, q = _point(context, mx, my, spec, outlines)
        bid, which = self.hit
        bs = {b['id']: b for b in spec.get('buttons', []) or []}
        if name is None or bid not in bs:
            return dict(items=[], ok=False)
        if which == 'HOLE':
            b = bs[bid]
            ok = not (name == b['piece'] and np.linalg.norm(q - np.asarray(b['pt'], float)) < BT.SELF_MIN_MM)
            return dict(items=[(bid, 'HOLE', name, q)], ok=ok)
        sel = _selected(context, spec)
        if len(sel) > 1 and bid in sel and self.q0[0] is not None:
            d = q - self.q0[1]
            out = [(i, 'BUTTON', bs[i]['piece'], np.asarray(bs[i]['pt'], float) + d) for i in sel if i in bs]
            return dict(items=out, ok=all(BT.inside(spec, p, x) for _i, _w, p, x in out))
        return dict(items=[(bid, 'BUTTON', name, q)], ok=True)

    def _release(self, context, event):
        spec, outlines = store.get(context)
        if self.dragging and self.hit is not None:
            t = self._targets(context, spec, outlines, event.mouse_region_x, event.mouse_region_y)
            if not t['ok'] or not t['items']:
                self.report({'WARNING'}, MSG.message("Not moved: the place is off the pieces (or too near its own button)"))
                return
            sp = S.loads(S.dumps(spec))
            bs = {b['id']: b for b in sp['buttons']}
            for bid, which, piece, q in t['items']:
                b = bs[bid]
                pt = [round(float(q[0]), 2), round(float(q[1]), 2)]
                if which == 'HOLE':
                    if not b.get('hole'):
                        b['fastened'] = True
                    b['hole'] = {'piece': piece, 'pt': pt}
                    b['hole_by'] = 'hand'
                else:
                    b['piece'], b['pt'] = piece, pt
            BT.refill_holes(sp, outlines)
            BU.commit(context, sp)
            UG.push("Move Button")
            return
        if self.dragging:                                   # the box
            x0, x1 = sorted((self.x0, event.mouse_region_x))
            y0, y1 = sorted((self.y0, event.mouse_region_y))
            got = [bid for bid, _w, (x, y) in items(context, spec) if x0 <= x <= x1 and y0 <= y <= y1]
            set_selection(context, (_selected(context, spec) if self.shift else []) + got)
            return
        if self.hit is not None:
            if self.shift:
                sel = _selected(context, spec)
                set_selection(context, [i for i in sel if i != self.hit[0]] if self.hit[0] in sel
                              else [self.hit[0]] + sel)
            else:
                set_selection(context, [self.hit[0]])
        elif not self.shift and _selected(context, spec):
            set_selection(context, [])

    def modal(self, context, event):
        if event.type in {'MIDDLEMOUSE', 'WHEELUPMOUSE', 'WHEELDOWNMOUSE', 'TRACKPADPAN', 'TRACKPADZOOM'}:
            return {'PASS_THROUGH'}
        if event.type == 'LEFTMOUSE' and event.value == 'PRESS' and not self.started:
            self._start(context, event)
            return {'RUNNING_MODAL'}
        if not getattr(self, 'started', False):
            return {'RUNNING_MODAL'}
        if event.type == 'MOUSEMOVE':
            self._moved(context, event)
            return {'RUNNING_MODAL'}
        if event.type in {'ESC', 'RIGHTMOUSE'} and event.value == 'PRESS':
            _ui.update(drag=None, box=None)
            _tag(context)
            return {'CANCELLED'}
        if event.type == 'LEFTMOUSE' and event.value == 'RELEASE':
            try:
                self._release(context, event)
            finally:
                _ui.update(drag=None, box=None)
                _tag(context)
            return {'FINISHED'}
        return {'RUNNING_MODAL'}


# ---------------------------------------------------------------- Add Buttons

class AC9_OT_SimButtonPlace(bpy.types.Operator):
    """(internal) Add Buttons' click: the button (or the row) there, then a click where its hole goes"""
    bl_idname = "ac9_cloth_sim.button_place"
    bl_label = "Add Buttons"
    bl_options = {'INTERNAL'}

    def invoke(self, context, event):
        if store.get(context)[0] is None:
            return {'CANCELLED'}
        self.stage = 'START'
        from . import toolbar as TB
        return TB.start_modal(self, context, event)

    def _press_button(self, context, event):
        spec, outlines = store.get(context)
        mx, my = event.mouse_region_x, event.mouse_region_y
        self.line = None
        if context.scene.ac9_button_layout == 'LINE':
            name, line, pts = row_under(context, mx, my, spec, outlines)
            if not pts:
                self.report({'WARNING'}, MSG.message("Line: click an internal line or an edge of a piece"))
                return False
            if not all(BT.inside(spec, name, p) for p in pts):
                self.report({'WARNING'}, MSG.message("The row runs off the piece: a smaller inset or fewer buttons"))
                return False
            self.line = line
        else:
            name, q = _point(context, mx, my, spec, outlines)
            if name is None:
                self.report({'WARNING'}, MSG.message("Click a piece of the pattern or the garment"))
                return False
            pts = [q]
        self.piece, self.pts = name, [np.asarray(p, float) for p in pts]
        return True

    def _holes(self, context, event):
        spec, outlines = store.get(context)
        mx, my = event.mouse_region_x, event.mouse_region_y
        name, q = _point(context, mx, my, spec, outlines)
        if name is None:
            return None, None, False, False
        line = None
        if len(self.pts) > 1:
            tol = LINE_PX * _mm_per_px(context, mx, my, spec, outlines)
            hit = BT.line_at(spec, name, q, tol, context.scene.ac9_button_inset * 1000.0)
            line = hit[2] if hit else None
        holes, snapped, ok = BT.holes_for_click(spec, self.piece, self.pts, name, q, snap=not event.ctrl,
                                                line=line, line_args=line_args(context), outlines=outlines)
        return name, holes, snapped, ok

    def _commit(self, context, holes=None, snapped=False):
        spec, outlines = store.get(context)
        sp = S.loads(S.dumps(spec))
        style = context.scene.ac9_button_style
        new = []
        for k, p in enumerate(self.pts):
            h = holes[k] if holes else None
            new.append(BT.add(sp, self.piece, p, style, hole=h, outlines=outlines, auto=False,
                              by_hand=bool(h) and not snapped)['id'])
        BU.commit(context, sp)
        set_selection(context, new)
        UG.push("Add Buttons")
        where = MSG.message(", holes on {0}", holes[0]['piece']) if holes else MSG.message(" (for show: no hole)")
        self.report({'INFO'}, MSG.message("{0} button(s) on {1}", len(new), self.piece) + where)

    def _show(self, context, holes=None, ok=True):
        _ui['shadow'] = dict(pts=[(self.piece, p) for p in self.pts], bad=False,
                             holes=[(h['piece'], h['pt']) for h in holes] if holes else None, holes_bad=not ok)
        _tag(context)

    def _end(self, context, r):
        _ui['shadow'] = None
        context.workspace.status_text_set(None)
        _tag(context)
        return r

    def modal(self, context, event):
        if event.type in {'MIDDLEMOUSE', 'WHEELUPMOUSE', 'WHEELDOWNMOUSE', 'TRACKPADPAN', 'TRACKPADZOOM'}:
            return {'PASS_THROUGH'}
        if self.stage == 'START':
            if event.type == 'LEFTMOUSE' and event.value == 'PRESS':
                if not self._press_button(context, event):
                    return self._end(context, {'CANCELLED'})
                if context.scene.ac9_button_target == 'NONE':
                    self._commit(context)
                    return self._end(context, {'FINISHED'})
                self.stage = 'HOLE'
                self._show(context)
                context.workspace.status_text_set(tx("Click where the hole goes (Ctrl: no snapping)   Enter: no hole "
                                                     "(for show)   right-click / Esc: cancel"))
            return {'RUNNING_MODAL'}
        if event.type == 'MOUSEMOVE':
            name, holes, _snapped, ok = self._holes(context, event)
            self._show(context, holes, ok)
            return {'RUNNING_MODAL'}
        if event.type in {'ESC', 'RIGHTMOUSE'} and event.value == 'PRESS':
            return self._end(context, {'CANCELLED'})
        if event.type in {'RET', 'NUMPAD_ENTER'} and event.value == 'PRESS':
            self._commit(context)
            return self._end(context, {'FINISHED'})
        if event.type == 'LEFTMOUSE' and event.value == 'PRESS':
            name, holes, snapped, ok = self._holes(context, event)
            if name is None:
                self.report({'WARNING'}, MSG.message("Click a piece for the hole (Enter: no hole)"))
                return {'RUNNING_MODAL'}
            if not ok:
                self.report({'WARNING'}, MSG.message("A hole would be off the piece (or nearer its own button than allowed)"))
                return {'RUNNING_MODAL'}
            self._commit(context, holes, snapped)
            return self._end(context, {'FINISHED'})
        return {'RUNNING_MODAL'}


# ---------------------------------------------------------------- X / Del and the right-click menu

class AC9_OT_SimButtonDeleteKey(bpy.types.Operator):
    """Delete the button under the cursor (and its hole), only the hole under it (the button stays, for show), or
    the picked buttons"""
    bl_idname = "ac9_cloth_sim.button_delete_key"
    bl_label = "Delete"
    bl_options = {'REGISTER', 'UNDO'}

    def invoke(self, context, event):
        spec = store.get(context)[0]
        if spec is None or not spec.get('buttons'):
            return {'CANCELLED'}
        hit = pick(context, event.mouse_region_x, event.mouse_region_y, spec) if context.region else None
        sp = S.loads(S.dumps(spec))
        if hit is not None and hit[1] == 'HOLE':
            b = next(b for b in sp['buttons'] if b['id'] == hit[0])
            b['hole'], b['fastened'], b['hole_by'] = None, False, 'hand'
            BU.commit(context, sp)
            self.report({'INFO'}, MSG.message("{0}: no hole (for show)", b['id']))
            return {'FINISHED'}
        ids = {hit[0]} if hit is not None else set(_selected(context, spec))
        if not ids:
            return {'CANCELLED'}
        sp['buttons'] = [b for b in sp['buttons'] if b['id'] not in ids]
        BU.commit(context, sp)
        set_selection(context, [i for i in _selected(context, spec) if i not in ids])
        self.report({'INFO'}, MSG.message("{0} removed", len(ids)))
        return {'FINISHED'}


class AC9_MT_SimButtonContext(bpy.types.Menu):
    bl_label = "Buttons"
    bl_idname = "AC9_MT_sim_button_context"

    def draw(self, context):
        lay = self.layout
        lay.operator_context = 'EXEC_DEFAULT'
        op = lay.operator("ac9_cloth_sim.button_fasten", text="Fasten", icon='LOCKED')
        op.button, op.state = '', True
        op = lay.operator("ac9_cloth_sim.button_fasten", text="Unfasten", icon='UNLOCKED')
        op.button, op.state = '', False
        lay.operator("ac9_cloth_sim.button_no_hole", text="Remove Hole", icon='RADIOBUT_OFF')
        lay.separator()
        lay.prop(context.scene, "ac9_button_style", text="")
        lay.operator("ac9_cloth_sim.button_set_style", text="Set Style", icon='BRUSH_DATA')
        lay.separator()
        op = lay.operator("ac9_cloth_sim.button_remove", text="Remove", icon='X')
        op.button = ''


class AC9_OT_SimButtonContext(bpy.types.Operator):
    """(internal) The right-click on a button tool: the button under the cursor picked if it is not, then its menu"""
    bl_idname = "ac9_cloth_sim.button_context"
    bl_label = "Button Menu"
    bl_options = {'INTERNAL'}

    def invoke(self, context, event):
        spec = store.get(context)[0]
        if spec is None:
            return {'CANCELLED'}
        hit = pick(context, event.mouse_region_x, event.mouse_region_y, spec) if spec.get('buttons') else None
        if hit is not None and hit[0] not in _selected(context, spec):
            set_selection(context, [hit[0]])
        if not _selected(context, spec):
            self.report({'WARNING'}, MSG.message("Click a button first"))
            return {'CANCELLED'}
        bpy.ops.wm.call_menu(name=AC9_MT_SimButtonContext.bl_idname)
        return {'FINISHED'}


# ---------------------------------------------------------------- the tools

def _keymap(tool):
    return (
        ("ac9_cloth_sim.tool_hover", {"type": 'MOUSEMOVE', "value": 'ANY', "any": True}, {"properties": [("tool", tool)]}),
        ("ac9_cloth_sim.tool_click", {"type": 'LEFTMOUSE', "value": 'PRESS'}, {"properties": [("tool", tool)]}),
        ("ac9_cloth_sim.tool_click", {"type": 'LEFTMOUSE', "value": 'PRESS', "shift": True}, {"properties": [("tool", tool)]}),
        ("ac9_cloth_sim.tool_click", {"type": 'LEFTMOUSE', "value": 'PRESS', "ctrl": True}, {"properties": [("tool", tool)]}),
        ("ac9_cloth_sim.button_delete_key", {"type": 'X', "value": 'PRESS'}, None),
        ("ac9_cloth_sim.button_delete_key", {"type": 'DEL', "value": 'PRESS'}, None),
        ("ac9_cloth_sim.button_context", {"type": 'RIGHTMOUSE', "value": 'PRESS'}, None),
    )


def draw_add_settings(context, layout):
    """Tool Header of Add Buttons: how the tool places (the picked button's own settings stay in Tool)."""
    sc = context.scene
    layout.prop(sc, "ac9_button_style", text="")
    row = layout.row(align=True)
    row.prop(sc, "ac9_button_layout", expand=True)
    if sc.ac9_button_layout == 'LINE':
        layout.prop(sc, "ac9_button_count")
        layout.prop(sc, "ac9_button_top")
        layout.prop(sc, "ac9_button_bottom")
        layout.prop(sc, "ac9_button_spacing")
        layout.prop(sc, "ac9_button_inset")
    row = layout.row(align=True)
    row.label(text="Hole", text_ctxt=CTX)
    row.prop(sc, "ac9_button_target", expand=True)


class AC9_WT_EditButtons(bpy.types.WorkSpaceTool):
    bl_space_type = 'VIEW_3D'
    bl_context_mode = 'OBJECT'
    bl_idname = "ac9_cloth_sim.edit_buttons_tool"
    bl_label = "Edit Buttons"
    bl_description = ("Click a button or a hole to pick it (Shift: more; drag on nothing: box), drag to move it, X to "
                      "delete, right-click to fasten or unfasten. On the pattern or the dressed garment")
    bl_icon = _IC.tool_icon(bl_idname)
    bl_widget = None
    bl_keymap = _keymap('EDIT_BUTTONS')

    def draw_settings(context, layout, tool):
        from . import toolbar as TB
        TB.header_hint(layout, 'EDIT_BUTTONS')


class AC9_WT_AddButtons(bpy.types.WorkSpaceTool):
    bl_space_type = 'VIEW_3D'
    bl_context_mode = 'OBJECT'
    bl_idname = "ac9_cloth_sim.add_button_tool"
    bl_label = "Add Buttons"
    bl_description = ("Click where a button goes (Line: an internal line or an edge, for a row), then click where its "
                      "hole goes; on a mirrored or sewn piece the holes snap to the matching places. Enter: no hole")
    bl_icon = _IC.tool_icon(bl_idname)
    bl_widget = None
    bl_keymap = _keymap('ADD_BUTTON')

    def draw_settings(context, layout, tool):
        draw_add_settings(context, layout)


# ---------------------------------------------------------------- drawing

def _circle(xy, r, n=20):
    import math
    return [(xy[0] + r * math.cos(2 * math.pi * k / n), xy[1] + r * math.sin(2 * math.pi * k / n), 0.0)
            for k in range(n + 1)]


def _square(xy, r):
    x, y = xy
    return [(x - r, y - r, 0), (x + r, y - r, 0), (x + r, y + r, 0), (x - r, y + r, 0), (x - r, y - r, 0)]


@redraw.drawing
def _draw():
    context = bpy.context
    try:
        if not active(context):
            return
        spec = store.get(context)[0]
    except Exception:
        return
    if spec is None or context.region is None:
        return
    region = context.region
    sh = gpu.shader.from_builtin('POLYLINE_UNIFORM_COLOR')
    gpu.state.blend_set('ALPHA')
    gpu.state.depth_test_set('NONE')
    sh.bind()
    sh.uniform_float('viewportSize', (region.width, region.height))

    def strip(pts, col, w, kind='LINE_STRIP'):
        sh.uniform_float('lineWidth', w)
        sh.uniform_float('color', col)
        batch_for_shader(sh, kind, {'pos': pts}).draw(sh)

    sel = set(_selected(context, spec))
    hov = _ui['hover']
    its = items(context, spec)
    # each button to its hole (where both are drawn on this view)
    by = {}
    for bid, which, xy in its:
        by.setdefault(bid, {})[which] = xy
    segs = []
    for bid, d in by.items():
        if 'BUTTON' in d and 'HOLE' in d:
            segs += [(*d['BUTTON'], 0.0), (*d['HOLE'], 0.0)]
    if segs:
        strip(segs, C_LINK, 1.5, 'LINES')
    for bid, which, xy in its:
        shape = _circle if which == 'BUTTON' else _square
        r = RING_PX if which == 'BUTTON' else RING_PX * 0.7
        if bid in sel:
            strip(shape(xy, r + 2), C_SEL, 4.0)
        elif hov is not None and hov == (bid, which):
            strip(shape(xy, r + 2), C_HOVER, 3.0)
        else:
            strip(shape(xy, r), C_MARK, 1.5)
    views = _views(context, spec)

    def px_of(piece, pt):
        for v in views:
            xy = _px(context, _world(context, v, piece, pt))
            if xy is not None:
                yield xy

    sd = _ui['shadow']
    if sd:
        col = C_BAD if sd.get('bad') else C_NEW
        first = []
        for piece, p in sd['pts']:
            for xy in px_of(piece, p):
                strip(_circle(xy, RING_PX), col, 2.5)
                first.append(xy)
        if sd.get('holes'):
            hc = C_BAD if sd.get('holes_bad') else C_NEW
            for (piece, p), (bp, bq) in zip(sd['holes'], sd['pts']):
                for xy in px_of(piece, p):
                    strip(_square(xy, RING_PX * 0.8), hc, 2.5)
                    for bxy in px_of(bp, bq):
                        strip([(*bxy, 0.0), (*xy, 0.0)], C_LINK, 1.5, 'LINES')
    dr = _ui['drag']
    if dr:
        col = C_SEL if dr.get('ok') else C_BAD
        for _bid, which, piece, q in dr['items']:
            for xy in px_of(piece, q):
                strip((_circle if which == 'BUTTON' else _square)(xy, RING_PX + 2), col, 3.0)
    if _ui['box']:
        x0, y0, x1, y1 = _ui['box']
        strip([(x0, y0, 0), (x1, y0, 0), (x1, y1, 0), (x0, y1, 0), (x0, y0, 0)], C_HOVER, 1.0)
    gpu.state.blend_set('NONE')


# ---------------------------------------------------------------- registration

CLASSES = (AC9_OT_SimButtonEditPress, AC9_OT_SimButtonPlace, AC9_OT_SimButtonDeleteKey, AC9_MT_SimButtonContext,
           AC9_OT_SimButtonContext)

PROPS = dict(
    ac9_button_layout=lambda: bpy.props.EnumProperty(
        name="Placing", items=[('ONE', "One", "One button a click"),
                               ('LINE', "Line", "A row along the internal line or the edge clicked")], default='ONE'),
    ac9_button_target=lambda: bpy.props.EnumProperty(
        name="Hole", items=[('CLICK', "Click", "After the button, click where its hole goes"),
                            ('NONE', "None", "Buttons for show, no hole")], default='CLICK'),
    ac9_button_count=lambda: bpy.props.IntProperty(name="Count", default=6, min=1, max=40),
    ac9_button_top=lambda: bpy.props.FloatProperty(name="From Top", default=0.03, min=0.0, max=1.0, precision=1,
                                                   subtype='DISTANCE', unit='LENGTH',
                                                   description="The first button this far down the line"),
    ac9_button_bottom=lambda: bpy.props.FloatProperty(name="From Bottom", default=0.05, min=0.0, max=1.0, precision=1,
                                                      subtype='DISTANCE', unit='LENGTH',
                                                      description="The last button this far above the line's end "
                                                                  "(Spacing 0)"),
    ac9_button_spacing=lambda: bpy.props.FloatProperty(name="Spacing", default=0.0, min=0.0, max=0.5, precision=1,
                                                       subtype='DISTANCE', unit='LENGTH',
                                                       description="Between buttons; 0: spread from the top to the "
                                                                   "bottom"),
    ac9_button_inset=lambda: bpy.props.FloatProperty(name="Inset", default=0.006, min=0.0, max=0.2, precision=1,
                                                     subtype='DISTANCE', unit='LENGTH',
                                                     description="On an edge: the row this far inside it"),
)


def register():
    for k, mk in PROPS.items():
        setattr(bpy.types.Scene, k, mk())
    for c in CLASSES:
        bpy.utils.register_class(c)
    _handles.append(bpy.types.SpaceView3D.draw_handler_add(_draw, (), 'WINDOW', 'POST_PIXEL'))


def unregister():
    for h in _handles:
        try:
            bpy.types.SpaceView3D.draw_handler_remove(h, 'WINDOW')
        except Exception:
            pass
    _handles.clear()
    for c in reversed(CLASSES):
        bpy.utils.unregister_class(c)
    for k in PROPS:
        if hasattr(bpy.types.Scene, k):
            delattr(bpy.types.Scene, k)
