# SPDX-License-Identifier: GPL-3.0-or-later
"""The left toolbar's AC9 tools (user 2026-10-13): grouped by what they do with separators, no "2D / 3D" in the
names, each tool's header says what it works on, and over something it cannot work on a note by the cursor says
so. A tool works by what is clicked (the pattern, the body, the garment), not by which view it is in (Fable review
REVIEW_fable_ui_layout_r2_2026-10-13 §2). All the AC9 tools are in the toolbar only while the "Pattern Tools"
switch at the top of the sidebar is on (scene.ac9_cloth_sim.pattern_tools), which turns on by itself the first time
the file has a garment: a file that only has the add-on installed shows none of them (user 2026-12-01; the measure
tapes and 3D Placement were always shown before).

  ──  Edit Pieces | Draw Piece ▾ Rectangle Piece ▾ Ellipse Piece | Internal Line ▾ Internal Rectangle ▾
      Internal Ellipse | Edit Seams ▾ Add Seam
  ──  Edit Measure ▾ Tape Around ▾ Tape Along ▾ Tape Straight | Place      (all with the switch on)
  (names: user 2026-10-21, DECISIONS cloth-sim-select-measure-delete-2026-10-21; the ids are kept)
In the Work Screen's pattern view (Object mode) the toolbar shows only the AC9 tools and Select, Move, Rotate and
Annotate (user 2026-10-28): VIEW3D_PT_tools_active.draw is wrapped, see _toolbar_draw.

The tools that start one of the sidebar's modal operators (Measure, Draw, Add Seam, Place) do it on the click
itself: the click is fed to the operator as its first (start_modal), so one click with the tool does what the
button and a click did."""
from . import messages as MSG
import json
import time
from .i18n import CTX, rpt, tx

import numpy as np

import bpy

from . import icons as _IC
import blf
from bpy.app.handlers import persistent
from bpy.props import StringProperty
from bpy_extras.view3d_utils import region_2d_to_origin_3d, region_2d_to_vector_3d
from mathutils import Vector
from mathutils.geometry import intersect_line_plane

from . import click_log as CL
from . import pattern_view as PV
from . import redraw
from . import store
from . import selection as SEL
from .core import guide_kind as GK

GARMENT_PREFIX = "AC9_Garment_"            # dress.GARMENT_PREFIX (not imported: dress imports the solver side)
COLLIDER_PROP = "ac9_collider"
PLACED_PROP = "ac9_placed"                 # placed_view.PROP

# what each tool works on: (its header, the note's short form, the kinds it acts on)
WORKS = {
    'EDIT_PATTERN': ("pattern (on the garment: picks the piece)", "the pattern", {'PATTERN', 'PLANE', 'GARMENT',
                                                                                  'PLACED'}),
    'TRANSFORM_PATTERN': ("pieces and internal lines", "the pattern", {'PATTERN', 'PLANE', 'GARMENT', 'PLACED',
                                                                       'OBSTACLE'}),
    'DRAW_PIECE': ("pattern", "the pattern", {'PATTERN', 'PLANE'}),
    'DRAW_LINE': ("pattern", "the pattern", {'PATTERN', 'PLANE'}),
    'RECT': ("pattern", "the pattern", {'PATTERN', 'PLANE', 'NONE'}),
    'ELLIPSE': ("pattern", "the pattern", {'PATTERN', 'PLANE', 'NONE'}),
    'IRECT': ("a piece of the pattern", "a pattern piece", {'PATTERN', 'PLANE'}),
    'IELLIPSE': ("a piece of the pattern", "a pattern piece", {'PATTERN', 'PLANE'}),
    'EDIT_SEAMS': ("pattern (3D seam lines: select)", "the pattern and the 3D seam lines",
                   {'PATTERN', 'PLANE', 'GARMENT', 'BODY', 'PLACED'}),
    'ADD_SEAM': ("pattern", "the pattern", {'PATTERN', 'PLANE'}),
    'ADD_SEAM_MN': ("pattern", "the pattern", {'PATTERN', 'PLANE'}),
    'MEASURE': ("body (tape), pattern (length)", "the body and the pattern", {'BODY', 'PATTERN', 'PLANE'}),
    'TAPE_ALONG': ("body (tape), pattern (length)", "the body and the pattern", {'BODY', 'PATTERN', 'PLANE'}),
    'TAPE_STRAIGHT': ("body (tape), pattern (length)", "the body and the pattern", {'BODY', 'PATTERN', 'PLANE'}),
    'MOVE_LEVEL': ("body", "the body", {'BODY'}),
    'PLACE': ("body (pattern: picks pieces)", "the body and the pattern",
              {'BODY', 'PATTERN', 'PLANE', 'NONE', 'GARMENT', 'OTHER', 'OBSTACLE', 'PLACED'}),
    'EDIT_BUTTONS': ("buttons and holes (pattern and garment)", "buttons",
                     {'BODY', 'PATTERN', 'PLANE', 'NONE', 'GARMENT', 'OTHER', 'OBSTACLE', 'PLACED'}),
    'ADD_BUTTON': ("pattern and garment", "the pattern and the garment", {'PATTERN', 'PLANE', 'GARMENT', 'OTHER'}),
}
NAMES = {'EDIT_PATTERN': "Edit Pieces", 'TRANSFORM_PATTERN': "Whole Pieces", 'DRAW_PIECE': "Draw Piece", 'DRAW_LINE': "Internal Line",
         'RECT': "Rectangle Piece", 'ELLIPSE': "Ellipse Piece", 'IRECT': "Internal Rectangle",
         'IELLIPSE': "Internal Ellipse", 'EDIT_SEAMS': "Edit Seams", 'ADD_SEAM': "Add Seam",
         'ADD_SEAM_MN': "Add Seam (M:N)", 'MEASURE': "Tape Around",
         'TAPE_ALONG': "Tape Along", 'TAPE_STRAIGHT': "Tape Straight", 'MOVE_LEVEL': "Edit Measure", 'PLACE': "3D Placement",
         'EDIT_BUTTONS': "Edit Buttons", 'ADD_BUTTON': "Add Buttons"}
TAPE_MODES = {'MEASURE': 'AROUND', 'TAPE_ALONG': 'ALONG', 'TAPE_STRAIGHT': 'STRAIGHT'}
KIND_TEXT = {'BODY': "the body", 'GARMENT': "the garment", 'OBSTACLE': "an obstacle", 'OTHER': "this object",
             'PLACED': "a placed piece",
             'NONE': "empty space", 'PATTERN': "the pattern", 'PLANE': "the pattern"}

_hint = {'text': None, 'xy': None, 'area': None, 'until': 0.0, 't0': 0.0}
_first = {'on': False, 'event': None}
_handles = []
_KEEP = "ac9_cloth_sim_pattern_tools"     # bpy.app.driver_namespace: the pattern tools were shown before F3
_trace = []                 # the last clicks (tool, kind, object, value, shift): for the GUI probe
_registered = []


# ---------------------------------------------------------------- what is under the cursor

def viewport_ray_cast(context, origin, direction, distance=1.0e38):
    """Nearest visible mesh hit, using Blender's native evaluated-object BVHs.

    Ordinary views retain scene.ray_cast. Restricted views use the same fast
    path for an ordinary visible first hit, then traverse evaluated instances
    when a hidden object occludes the wanted hit. Native object BVHs also cover
    evaluated curves/surfaces. No vertices or polygons are copied per hit.
    """
    space = getattr(context, 'space_data', None)
    graph = context.evaluated_depsgraph_get()
    if space is None or space.type != 'VIEW_3D' or not (space.use_local_collections or space.local_view):
        return context.scene.ray_cast(graph, origin, direction, distance=distance)
    from . import view_visibility as VV
    origin = Vector(origin)
    ray = Vector(direction).normalized()
    native = context.scene.ray_cast(graph, origin, ray, distance=distance)
    if native[0] and VV.object_allowed(context, native[4]):
        evaluated = native[4].evaluated_get(graph)
        if native[5] == evaluated.matrix_world:
            return native
    best = float(distance)
    found = (False, None, None, -1, None, None)
    for instance in graph.object_instances:
        evaluated = instance.object
        obj = evaluated.original
        owner = instance.parent.original if instance.is_instance and instance.parent is not None else obj
        if evaluated.type not in {'MESH', 'CURVE', 'SURFACE', 'FONT', 'META'} or not VV.object_allowed(context, owner):
            continue
        try:
            matrix = instance.matrix_world
            inverse = matrix.inverted()
            local_direction = inverse.to_3x3() @ ray
            scale = local_direction.length
            if scale < 1e-12:
                continue
            ok, local_hit, normal, index = evaluated.ray_cast(
                inverse @ origin, local_direction / scale, distance=min(best * scale, 1.0e38))
            if not ok:
                continue
            hit = matrix @ local_hit
            length = (hit - origin).length
            if length < best:
                best = length
                world_normal = (inverse.transposed().to_3x3() @ normal).normalized()
                found = (True, hit, world_normal, index, obj, matrix.copy())
        except (ReferenceError, RuntimeError, ValueError, TypeError):
            continue
    return found


def under(context, mx, my):
    """(kind, object, face index): what the click at region (mx, my) lands on. kind: 'PATTERN' (a pattern piece),
    'GARMENT' (a dressed garment), 'PLACED' (a placed piece's object, placed_view), 'BODY' (the scene's body),
    'OBSTACLE', 'OTHER' (another mesh), 'PLANE' (the
    pattern's layout plane, nothing in front of it) or 'NONE'. The first thing along the view ray wins, so a body
    standing in front of the pattern is the body."""
    region, rv3d = context.region, context.region_data
    if region is None or rv3d is None:
        return 'NONE', None, -1
    o = region_2d_to_origin_3d(region, rv3d, (mx, my))
    d = region_2d_to_vector_3d(region, rv3d, (mx, my))
    t_plane = None
    emp = PV.layout_empty(context)
    from . import view_visibility as VV
    if emp is not None and VV.allows_pattern(context):
        M = emp.matrix_world
        n = (M.to_3x3() @ Vector((0, 0, 1))).normalized()
        hit = intersect_line_plane(o, o + d, M.translation, n)
        if hit is not None and (hit - o).dot(d) > 0:
            t_plane = (hit - o).length
    try:
        ok, loc, _, idx, ob, _ = viewport_ray_cast(context, o, d)
    except Exception:
        ok = False
    if ok and ob is not None:
        ob = ob.original
        if PV.PIECE_PROP in ob:
            return 'PATTERN', ob, idx
        if PLACED_PROP in ob:
            return 'PLACED', ob, idx
        if t_plane is not None and t_plane < (loc - o).length - 1e-4:
            return 'PLANE', None, -1
        body = context.scene.ac9_cloth_sim.body
        if body is not None and ob == body:
            return 'BODY', ob, idx
        if ob.name.startswith(GARMENT_PREFIX):
            return 'GARMENT', ob, idx
        if COLLIDER_PROP in ob:
            return 'OBSTACLE', ob, idx
        return 'OTHER', ob, idx
    return ('PLANE' if t_plane is not None else 'NONE'), None, -1


CENTER_PICK_PX = 12          # how near the mirror center's empty a click must be (screen pixels)


def center_under(context, mx, my):
    """The garment's mirror-center empty when the click at region (mx, my) is within CENTER_PICK_PX of it in a view
    that shows the 3D side, else None. An empty has no faces, so the ray cast never finds it: it is picked by screen
    distance (user 2026-11-19: in the Work Screen nothing else could pick it to move it)."""
    region, rv3d = context.region, context.region_data
    if region is None or rv3d is None:
        return None
    spec = store.get(context)[0]
    if spec is None:
        return None
    from . import placed_view as PLV
    from . import view_visibility as VV
    ob = PLV.find_garment_center(spec)
    if ob is None or not VV.allows_world(context, spec):
        return None
    try:
        if not ob.visible_get():
            return None
    except (ReferenceError, RuntimeError):
        return None
    from bpy_extras.view3d_utils import location_3d_to_region_2d
    p = location_3d_to_region_2d(region, rv3d, ob.matrix_world.translation)
    if p is None or (p - Vector((mx, my))).length > CENTER_PICK_PX:
        return None
    return ob


def placement_guides(context, spec):
    """The guides available to both Place hover and its placement gesture."""
    if not spec or not spec.get('guides'):
        return {}
    from . import view_visibility as VV
    props = getattr(getattr(context, 'scene', None), 'ac9_cloth_sim', None)
    body = getattr(props, 'body', None)
    if not VV.allows_world(context, spec):
        return {}
    # no body: no guides of the body's to place round (they are hidden with it); Place lays the pieces flat, as off
    # the guides. A guide added at the 3D cursor is not the body's (a bag with no body, core/guide_kind.attached)
    if body is None or not VV.object_allowed(context, body):
        return {k: g for k, g in spec['guides'].items() if not GK.attached(k, g)}
    return spec['guides']


def _guide_under(context, event):
    """True when a placement guide (the cylinders round the avatar) is under the cursor."""
    spec = store.get(context)[0]
    guides = placement_guides(context, spec)
    if not guides or context.region_data is None:
        return False
    from .core import body_axes as BA
    xy = (event.mouse_region_x, event.mouse_region_y)
    o = np.array(region_2d_to_origin_3d(context.region, context.region_data, xy)) * 1000.0
    d = np.array(region_2d_to_vector_3d(context.region, context.region_data, xy))
    from .core import guide_shape as GS
    inside = bool(getattr(context.scene.ac9_cloth_sim, 'place_inside', False))
    return GS.guide_hit(guides, o, d, inside) is not None


def hold_places(context, kind, event):
    """True when a hold of the Place tool at event starts placing (AC9_OT_SimPlacePress), for the press and the
    hover's preview alike (place_preview): not on the pattern's plane, not in the pattern view, and on something
    -- a body, a guide, an object, or the ground where it takes pieces (empty space: a click deselects there)."""
    if kind == 'PLANE' or in_pattern_view(context):
        return False
    return not (kind == 'NONE' and not _guide_under(context, event) and not _ground_here(context))


def _ground_here(context):
    """True when a press on nothing may lay the pieces on the ground (placement.ground_allowed)."""
    from . import placement as PL
    try:
        return PL.ground_allowed(context)
    except Exception:                                # noqa: BLE001 -- no pattern: nothing to lay
        return False


def placed_piece(context, ob, idx):
    """The piece of a placed object's face (placed_view.placed_face_piece), or None."""
    from . import placed_view as PLV
    try:
        return PLV.placed_face_piece(context, ob, idx)
    except Exception:
        return None


def garment_piece(ob, idx):
    """The pattern piece name of face idx of a dressed garment (its face attribute ac9_piece), or None. idx is a face
    of the evaluated mesh (a ray cast's): the thickness's Solidify adds the back and the rim faces after the mesh's
    own, a Reset's Mask drops some, and the attribute goes with them, so it is read there (user 2026-11-03: a collar
    seen from its back hit faces past the mesh's 14214 and could not be picked; the click log showed it)."""
    try:
        a = ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).data.attributes.get('ac9_piece')
        names = json.loads(ob.get('ac9_piece_names', '[]'))
        if a is None or not (0 <= idx < len(a.data)):
            return None
        k = a.data[idx].value
        return names[k] if 0 <= k < len(names) else None
    except Exception:
        return None


# ---------------------------------------------------------------- overlapping pieces: a click again goes deeper

# A click again at the same place picks the next piece behind (user 2026-11-30: two placed pieces on top of each other
# could only be told apart by clicking in the pattern view). As Blender's own click select: the front piece first,
# then each piece along the view ray in turn, back to the front. Within CYCLE_PX (UI scale 1) of the last click.
CYCLE_PX = 8.0
CYCLE_DEPTH = 8                  # hits read per object along the ray (a piece's thickness gives two)
_cycle = {'area': None, 'xy': None, 'keys': (), 'picked': None}


def _cycle_kind(ob, body):
    if PLACED_PROP in ob:
        return 'PLACED'
    if ob.name.startswith(GARMENT_PREFIX):
        return 'GARMENT'
    return 'BODY' if body is not None and ob == body else None


def pieces_under(context, mx, my):
    """The pieces along the view ray at region (mx, my), nearest first, each once: dicts of kind ('PLACED' or
    'GARMENT'), ob, idx (a face of the evaluated mesh), name, loc (world). The body hides what is behind it."""
    region, rv3d = context.region, context.region_data
    if region is None or rv3d is None:
        return []
    from . import view_visibility as VV
    o = region_2d_to_origin_3d(region, rv3d, (mx, my))
    d = region_2d_to_vector_3d(region, rv3d, (mx, my)).normalized()
    graph = context.evaluated_depsgraph_get()
    body = context.scene.ac9_cloth_sim.body
    hits, wall = [], float('inf')
    for ob in context.view_layer.objects:
        if ob.type != 'MESH':
            continue
        kind = _cycle_kind(ob, body)
        try:
            if kind is None or not ob.visible_get() or not VV.object_allowed(context, ob):
                continue
            ev = ob.evaluated_get(graph)
            M = ev.matrix_world
            Mi = M.inverted()
            lo, ld = Mi @ o, Mi.to_3x3() @ d
            scale = ld.length
            if scale < 1e-12:
                continue
            ld = ld / scale
            for _ in range(1 if kind == 'BODY' else CYCLE_DEPTH):
                ok, loc, _n, fi = ev.ray_cast(lo, ld)
                if not ok:
                    break
                w = M @ loc
                t = (w - o).dot(d)
                if kind == 'BODY':
                    wall = min(wall, t)
                else:
                    hits.append((t, kind, ob, fi, w))
                lo = loc + ld * (1e-5 * scale)       # just past this face (0.01 mm in the world)
        except (ReferenceError, RuntimeError, ValueError):
            continue
    out, seen = [], set()
    for t, kind, ob, fi, w in sorted(hits, key=lambda h: h[0]):
        if t > wall + 1e-5:
            break
        name = placed_piece(context, ob, fi) if kind == 'PLACED' else garment_piece(ob, fi)
        if name is None or (kind, name) in seen:
            continue
        seen.add((kind, name))
        out.append(dict(kind=kind, ob=ob, idx=fi, name=name, loc=w))
    return out


def _cycle_next(context, cands, xy):
    """The index into `cands` this click picks: the next after the last pick when clicked again at the same place
    with the same pieces under it and the last pick still selected, else 0 (the front)."""
    keys = tuple((c['kind'], c['name']) for c in cands)
    area = context.area.as_pointer() if context.area else None
    near = CYCLE_PX * bpy.context.preferences.view.ui_scale
    last = _cycle['picked']
    i = 0
    if (_cycle['area'] == area and _cycle['xy'] is not None and keys == _cycle['keys'] and last in keys
            and (xy[0] - _cycle['xy'][0]) ** 2 + (xy[1] - _cycle['xy'][1]) ** 2 <= near * near
            and last[1] in set(SEL.pieces(context))):
        i = (keys.index(last) + 1) % len(keys)
    _cycle.update(area=area, xy=tuple(xy), keys=keys, picked=keys[i] if keys else None)
    return i


def cycles_here(context, kind, xy):
    """True when a press at region xy picks the next piece behind instead of placing the held ones: pressed again
    where the last 3D pick was (within CYCLE_PX), on a placed piece or the garment, that pick still selected, and
    two or more pieces under it, the same as then. The hold took a 3D pick up, so the second click at the same place
    placed it instead of reaching the piece behind (a pocket on a front: the front could not be picked in 3D,
    user 2026-12-16). A click moved away from there still places."""
    if kind not in {'PLACED', 'GARMENT'} or _cycle['picked'] is None or len(_cycle['keys']) < 2:
        return False
    area = context.area.as_pointer() if context.area else None
    near = CYCLE_PX * bpy.context.preferences.view.ui_scale
    if (_cycle['area'] != area or _cycle['xy'] is None
            or (xy[0] - _cycle['xy'][0]) ** 2 + (xy[1] - _cycle['xy'][1]) ** 2 > near * near
            or _cycle['picked'][1] not in set(SEL.pieces(context))):
        return False
    try:
        keys = tuple((c['kind'], c['name']) for c in pieces_under(context, *xy))
    except Exception:                                # noqa: BLE001 -- not readable: place as usual
        return False
    return keys == _cycle['keys']


def pick_3d(context, kind, ob, idx, xy, extend=False):
    """A click on a placed piece or the dressed garment in 3D: the piece picked (the front one, or the next one
    behind it when clicked again at the same place). Shift adds the front one, without going deeper. True when a
    piece was picked."""
    from . import garment_mark as GM
    i, cands = 0, []
    if not extend:
        cands = pieces_under(context, *xy)
        i = _cycle_next(context, cands, xy) if cands else 0
    else:
        _cycle.update(area=None, xy=None, keys=(), picked=None)
    if i > 0:
        c = cands[i]
        kind, ob, idx = c['kind'], c['ob'], c['idx']
        d = region_2d_to_vector_3d(context.region, context.region_data, xy).normalized()
        GM.mark_ray(context, ob, c['loc'] - d * 1e-4, d)
    else:
        GM.mark(context, ob, xy[0], xy[1])
    if kind == 'PLACED':
        return bool(select_object(context, ob, extend=extend, face_index=idx))
    if kind == 'GARMENT':
        name = cands[i]['name'] if i > 0 else garment_piece(ob, idx)
        return bool(name) and bool(pick_garment_piece(context, ob, name, extend=extend))
    return False


def select_object(context, ob, extend=False, face_index=None):
    """Make `ob` the selected active object (a click on a placed piece's object: as Blender's click select, so G /
    R move it next and the Placement panel shows its move)."""
    if SEL._kind(ob) is not None and not SEL.owns(context, ob):
        return False
    names = SEL._names(ob)
    if names and face_index is not None:
        from . import placed_view as PLV
        name = PLV.placed_face_piece(context, ob, face_index)
        names = [name] if name is not None else []
    off = extend and bool(names) and all(n in SEL.ids(context) for n in names)
    if names:                                       # a piece's object: its pieces picked in every view
        SEL.apply(context, names, 'SUB' if off else 'ADD' if extend else 'SET', active=names[0], view='world')
    else:
        if not extend:
            SEL.deselect_all(context)
        ob.select_set(not off)
        context.view_layer.objects.active = ob
        SEL._remember(context)                      # the gizmo's fallback select after this click puts it back
    if face_index is not None and ob.select_get():
        from . import placed_view as PLV
        # the half clicked of a pair shown as one object is the one moved (the gizmo on the side picked)
        ob, face_index = PLV.take_clicked_half(context, ob, face_index)
        PLV.remember_control_side(context, ob, face_index)
    from . import tool_tab
    tool_tab.piece_clicked(context)
    return True


def select_piece(context, name, extend=False):
    """Make the pattern piece object `name` the selected active object (the Tool tab then shows it)."""
    ob = PV.piece_objects().get(name)
    if ob is None or not SEL.owns(context, ob):
        return False
    off = extend and ob.select_get() and context.view_layer.objects.active == ob
    SEL.apply(context, [name], 'SUB' if off else 'ADD' if extend else 'SET', active=name, view='pattern')
    from . import tool_tab
    tool_tab.piece_clicked(context)
    return True


def pick_garment_piece(context, g, name, extend=False):
    """A click on the dressed garment's piece `name`: a handle at its center, selected, to move or turn the piece on
    the garment with G / R (piece_move.py, user 2026-10-14 b-A)."""
    from . import piece_move as PM
    if g != PM._garment(context):
        return False
    if PM._live() or not len(PM.piece_verts(g, [name])):
        return False
    # handled even when a Shift-click took the last garment piece out (no handle left): a None here sent the click
    # on as a press on nothing (the Place tool's other branches)
    PM.pick(context, g, name, extend=extend)
    from . import tool_tab
    tool_tab.piece_clicked(context)
    return True


# ---------------------------------------------------------------- the note by the cursor

def hint(context, event, tool, kind):
    """Show (or clear) the note by the cursor for `tool` over `kind`. Returns True when the tool works there."""
    ok = kind in WORKS[tool][2]
    text = None if ok else tx("{0} works on {1}, not on {2}", tx(NAMES[tool]), tx(WORKS[tool][1]), tx(KIND_TEXT[kind]))
    from . import work_mode
    if kind == 'NONE' or work_mode.quiet_notes(context):
        text = None                                   # empty space, or editing guides in the 3D view: nothing to say
    xy = (event.mouse_region_x, event.mouse_region_y)
    moved_away(context, xy)
    if text is None and _hint.get('until', 0.0) > time.monotonic():
        return ok                                     # a refusal shown by the cursor stays its few seconds (notice)
    if text != _hint['text'] or (text and xy != _hint['xy']):
        _hint.update(text=text, xy=xy, area=context.area.as_pointer() if context.area else None, until=0.0)
        if context.area:
            context.area.tag_redraw()
    return ok


def set_note(context, event, text):
    """The note by the cursor: text is the English, translated here."""
    _hint.update(text=tx(text) if text else text, xy=(event.mouse_region_x, event.mouse_region_y),
                 area=context.area.as_pointer() if context.area else None, until=0.0)
    if context.area:
        context.area.tag_redraw()


NOTE_SECONDS = 4.0
# A timed note goes as soon as the person shows they read it (user 2026-11-30: "it stays after I have understood"):
# any press (click, drag, key) or a move of NOTE_AWAY_PX (at UI scale 1) away from where it was shown. A move in the
# first NOTE_MOVE_GRACE_S does not count -- the hand settling after the release cleared the old note before anyone
# could read it -- and a press within NOTE_PRESS_GRACE_S is the same press the note answered, passed on to another
# keymap item. NOTE_SECONDS stays the upper bound for someone reading without moving.
NOTE_AWAY_PX = 200.0
NOTE_MOVE_GRACE_S = 0.5
NOTE_PRESS_GRACE_S = 0.15


def _timed_note():
    return bool(_hint['text']) and _hint.get('until', 0.0) > time.monotonic()


def dismiss_note(reason='press'):
    """Take the timed note away now (a press, or the cursor moved away). Hover notes are not touched."""
    if not _timed_note():
        return False
    age = time.monotonic() - _hint.get('t0', 0.0)
    if age < (NOTE_PRESS_GRACE_S if reason == 'press' else NOTE_MOVE_GRACE_S):
        return False
    area = _hint.get('area')
    _hint.update(text=None, until=0.0)
    for win in getattr(bpy.context.window_manager, 'windows', ()):
        for a in win.screen.areas:
            if a.as_pointer() == area:
                a.tag_redraw()
    return True


def moved_away(context, xy):
    """The cursor at `xy` in `context.area`: a timed note shown far from here (or in another area) goes."""
    if not _timed_note() or _hint.get('xy') is None:
        return False
    area = context.area.as_pointer() if getattr(context, 'area', None) else None
    away = NOTE_AWAY_PX * bpy.context.preferences.view.ui_scale
    dx, dy = xy[0] - _hint['xy'][0], xy[1] - _hint['xy'][1]
    if area != _hint.get('area') or dx * dx + dy * dy > away * away:
        return dismiss_note('move')
    return False


def flash(context, event, text, seconds=NOTE_SECONDS):
    """A note answering a press (English, translated here), kept `seconds` by the cursor: set_note's note was cleared by
    the next mouse move's hover note, so the line after a click was never seen (user 2026-11-30)."""
    if context.area is None:
        return
    show_notice(context.area, (event.mouse_region_x, event.mouse_region_y), tx(text) if text else text, seconds)


def show_notice(area, xy, text, seconds):
    """A refusal by the cursor (notice.py): already translated, kept `seconds` before the hover notes take over."""
    now = time.monotonic()
    until = now + seconds
    _hint.update(text=text, xy=tuple(xy), area=area.as_pointer(), until=until, t0=now)
    area.tag_redraw()

    def _end():
        if _hint.get('until') == until:
            _hint.update(text=None, until=0.0)
            try:
                area.tag_redraw()
            except ReferenceError:                    # the area was closed meanwhile
                pass
        return None
    bpy.app.timers.register(_end, first_interval=seconds)


def clear_hint():
    if _hint['text']:
        _hint['text'] = None


@redraw.drawing
def _draw_hint():
    if not _hint['text']:
        return
    ctx = bpy.context
    if ctx.area is None or ctx.area.as_pointer() != _hint['area']:
        return
    x, y = _hint['xy']
    fid = 0
    blf.size(fid, 13)
    from . import text_band
    text_band.draw(fid, [(x + 16, y - 22, _hint['text'], (1.0, 0.85, 0.35, 1.0))])


# ---------------------------------------------------------------- starting a modal operator on the click

class _Event:
    """The tool's click as the operator's modal reads it. An operator called from Python gets the window's last
    event state, whose region coordinates are not the click's (GUI probe 2026-10-14: the first click was lost)."""
    def __init__(self, ev, type_, value):
        self.type, self.value = type_, value
        self.mouse_region_x, self.mouse_region_y = ev.mouse_region_x, ev.mouse_region_y
        self.mouse_x, self.mouse_y = ev.mouse_x, ev.mouse_y
        self.ctrl, self.shift, self.alt, self.oskey = ev.ctrl, ev.shift, ev.alt, ev.oskey
        self.unicode, self.is_repeat = '', False


def start_modal(op, context, event):
    """End of a modal operator's invoke: add the handler and, when a tool started it with a click, run that click
    through the operator's modal first -- a move to the click, then the press -- so the click is the operator's
    first, not lost to starting it."""
    ev = _first['event'] if _first['on'] else None
    op.from_tool = ev is not None
    if ev is not None:
        _first.update(on=False, event=None)
        op.modal(context, _Event(ev, 'MOUSEMOVE', 'NOTHING'))
        r = op.modal(context, _Event(ev, 'LEFTMOUSE', 'PRESS'))
        if 'RUNNING_MODAL' not in r:
            return r
    context.window_manager.modal_handler_add(op)
    return {'RUNNING_MODAL'}


def _call(idname, event, **kw):
    mod, name = idname.split('.')
    fn = getattr(getattr(bpy.ops, mod), name)
    if not fn.poll():
        return None
    _first.update(on=True, event=event)
    try:
        return fn('INVOKE_DEFAULT', **kw)
    finally:
        _first.update(on=False, event=None)


# ---------------------------------------------------------------- the operators the tools' keymaps call

DRAW_TOOLS = ('DRAW_PIECE', 'DRAW_LINE', 'RECT', 'ELLIPSE', 'IRECT', 'IELLIPSE')
# what each drawing tool snaps to (as its operator: draft_tool SNAP_KINDS, shape_tool), for the mark before the click
_SHAPE_SNAP = ('corner', 'notch', 'iend', 'mid', 'edge', 'iline')
DRAW_SNAP = {'DRAW_PIECE': ('corner', 'notch', 'mid', 'edge'), 'DRAW_LINE': _SHAPE_SNAP, 'RECT': _SHAPE_SNAP,
             'ELLIPSE': _SHAPE_SNAP, 'IRECT': _SHAPE_SNAP, 'IELLIPSE': _SHAPE_SNAP}


class AC9_OT_SimToolHover(bpy.types.Operator):
    """(internal) An AC9 tool: the note by the cursor over what it cannot work on"""
    bl_idname = "ac9_cloth_sim.tool_hover"
    bl_label = "AC9 Tool Hover"
    bl_options = {'INTERNAL'}

    tool: StringProperty(options={'HIDDEN'})

    def invoke(self, context, event):
        if context.area is not None and context.area.type == 'VIEW_3D' and self.tool in WORKS:
            from . import pre_click as PC
            t = self.tool
            kind = under(context, event.mouse_region_x, event.mouse_region_y)[0]
            ok = hint(context, event, t, kind)
            # before the click, what it would land on (pre_click.py, user 2026-10-21)
            if t in TAPE_MODES or t == 'MOVE_LEVEL':     # the line under the cursor, the ring to lay
                from . import measure_edit as MEE
                MEE.hover(context, event, t)
                if (t in ('TAPE_ALONG', 'TAPE_STRAIGHT') or (t == 'MEASURE' and context.window_manager.ac9_tape_method == 'THREE_POINTS')) and ok and MEE.MT._ui['hot'] is None:
                    PC.tape_point(context, event, kind)
                else:
                    PC.clear(context)
            elif t in DRAW_TOOLS:                        # the pattern's view, as with Edit Pieces
                from . import draft_tool as DT
                DT.hover_piece(context, event)
                if ok:
                    PC.snap_point(context, event, DRAW_SNAP[t],outline_only=t in ('DRAW_LINE','IRECT','IELLIPSE'),internal_positions=t in ('DRAW_LINE','IRECT','IELLIPSE'))
            elif t in ('ADD_SEAM', 'ADD_SEAM_MN'):
                PC.seam_point(context, event) if ok else PC.clear(context)
            elif t in ('EDIT_BUTTONS', 'ADD_BUTTON'):
                from . import button_tool as BTL
                BTL.hover(context, event, t)
            elif t == 'PLACE':
                picked = PC.place_guide(context, event)
                if not picked and kind == 'BODY' and _guide_under(context, event):
                    set_note(context, event, "Place: click pattern pieces first (Shift: more)")
        return {'PASS_THROUGH'}


_branch = {'name': None}      # the branch the last click took (click_log writes it, then clears it)


def _branch_done(name, res):
    _branch['name'] = name
    return res


_press = {'kind': None, 'ob': None, 'idx': -1, 'event': None}   # the Place tool's press (AC9_OT_SimPlacePress)

# 3D Placement holds the picked pieces (user 2026-12-11, Fable docs/reviews/REVIEW_fable_click_to_place_2026-12-11.md):
# while held their outline follows the cursor and a click anywhere places them there; once placed they are deselected
# (user 2026-12-12: left orange they looked still held), so the next click picks again. Picking pieces (in the pattern
# view or in 3D) takes them up; Esc deselects. 'released': a selection that is shown but not held (none is left so
# now: a placement and Esc deselect); held while the selection is not that one.
_hold = {'released': None}


def holding(context):
    """True while 3D Placement holds the selected pieces (a click places them)."""
    s = tuple(SEL.pieces(context))
    return bool(s) and s != _hold['released']


def take_hold():
    """A pick (a click on a piece): what is selected now is held, even the same pieces again."""
    _hold['released'] = None


def release_hold(context):
    """Let the selected pieces go while they stay selected (not used by 3D Placement now: it deselects)."""
    _hold['released'] = tuple(SEL.pieces(context))
    from . import place_preview as PP
    PP.clear(context)
_PASS = {'MIDDLEMOUSE', 'WHEELUPMOUSE', 'WHEELDOWNMOUSE', 'TRACKPADPAN', 'TRACKPADZOOM'}


def drag_px(context, event=None):
    """Blender's drag threshold (Preferences > Input), pixels: the tablet's when the event came from a pen."""
    try:
        inputs = context.preferences.inputs
        if event is not None and getattr(event, 'is_tablet', False):
            return inputs.drag_threshold_tablet
        return inputs.drag_threshold_mouse
    except Exception:
        return 3


# a short click is a click, a press held HOLD_S or moved past the drag threshold is a drag, wherever it is pressed in
# 3D (user 2026-11-30: a press that showed the outline at once had no use and hid where a drag begins). The pattern's
# plane (the pattern view's empty space) has no hold: there a click drops the selection
HOLD_S = 0.3
HOLD_TICK = 0.05
DRAG_NOTE = "Place: click the piece to take it up again, or drag to place it"
_timers = {'live': 0}            # window timers the presses hold now (read by the tests: Blender lists none to Python)


_skipped_worn = []               # the pieces on the dressed garment Place left out of its last drag (said in one line)


class AC9_OT_SimPlaceEscape(bpy.types.Operator):
    """Put the held pieces down where they were: deselect"""
    bl_idname = "ac9_cloth_sim.place_escape"
    bl_label = "Deselect"
    bl_options = {'INTERNAL'}

    def invoke(self, context, event):
        SEL.deselect_all(context)
        SEL._drop_seam(context)
        take_hold()
        from . import garment_mark as GM
        GM.clear(context)
        from . import place_preview as PP
        PP.clear(context)
        if context.area is not None:
            context.area.tag_redraw()
        return {'CANCELLED'}                 # a selection change: no undo step (as a click)


class AC9_OT_SimPlacePress(bpy.types.Operator):
    """Click selection and drag placement use distinct input paths; a drag keeps the press's logical selection."""
    bl_idname = "ac9_cloth_sim.place_press"
    bl_label = "Select"
    bl_description = "Select"
    bl_options = {'REGISTER', 'UNDO', 'INTERNAL'}
    notice_answers_timer = True      # the hold's timer answers the press (notice.py): a refusal then still shows

    def invoke(self, context, event):
        self.p = dict(_press)
        _press.update(kind=None, ob=None, idx=-1, event=None)
        self._timer = None
        if self.p['event'] is None:
            return {'CANCELLED'}
        self.p['selection'] = tuple(SEL.pieces(context))
        self.p['owner'] = store.text(context)
        ev = self.p['event']
        self.xy = (ev.mouse_region_x, ev.mouse_region_y)
        self.t0 = time.monotonic()
        self.pattern = in_pattern_view(context)     # here a press only selects: no hold starts placing
        # empty space in 3D (no body, guide or other object under it, and no ground to lay on): a click drops the
        # selection as in the pattern view and Whole Pieces (user 2026-12-11), and no hold starts placing there
        places = hold_places(context, self.p['kind'], ev)
        self.empty = self.p['kind'] == 'NONE' and not self.pattern and not places
        if places and not ev.shift and holding(context) and not cycles_here(context, self.p['kind'], self.xy):
            # held: the press places at once, wherever it is -- on a body, a guide, the ground or another piece --
            # a release where it was pressed keeps them there, a move carries them (the outline showed where)
            return self._drag(context, ev, branch='click_place')
        if places and context.window is not None:
            self._timer = context.window_manager.event_timer_add(HOLD_TICK, window=context.window)
            _timers['live'] += 1
        context.window_manager.modal_handler_add(self)
        return {'RUNNING_MODAL'}

    def _end_timer(self, context):
        t = getattr(self, '_timer', None)
        if t is not None:
            self._timer = None
            _timers['live'] -= 1
            try:
                context.window_manager.event_timer_remove(t)
            except Exception:                    # noqa: BLE001 -- the window is gone with its timers
                pass

    def cancel(self, context):
        # a file opened, the window closed: modal is not called, only this
        self._end_timer(context)

    def _ob(self):
        return bpy.data.objects.get(self.p['ob']) if self.p['ob'] else None

    @CL.logged_end
    def modal(self, context, event):
        r = {'CANCELLED'}
        try:
            r = self._modal(context, event)
            return r
        finally:
            if 'RUNNING_MODAL' not in r and 'PASS_THROUGH' not in r:
                self._end_timer(context)

    def _modal(self, context, event):
        if event.type in _PASS:
            return {'PASS_THROUGH'}
        if event.type == 'TIMER':
            if self._timer is not None and time.monotonic() - self.t0 >= HOLD_S:
                # held without moving: the drag begins where it was pressed (Place reads the press event)
                self._end_timer(context)
                return self._drag(context, self.p['event'], branch='hold_place')
            return {'PASS_THROUGH'}                  # another timer (a Live run's): not held up by the press
        if event.type == 'MOUSEMOVE':
            dx, dy = event.mouse_region_x - self.xy[0], event.mouse_region_y - self.xy[1]
            if dx * dx + dy * dy > drag_px(context, event) ** 2:
                self._end_timer(context)
                return self._drag(context, event)
            return {'RUNNING_MODAL'}
        if event.type == 'LEFTMOUSE' and event.value == 'RELEASE':
            return self._click(context)
        if event.type in {'ESC', 'RIGHTMOUSE'} and event.value == 'PRESS':
            return {'CANCELLED'}
        return {'RUNNING_MODAL'}

    def _log_extra(self):
        t0 = getattr(self, 't0', None)
        return None if t0 is None else dict(press_held_s=round(time.monotonic() - t0, 3))

    def _click(self, context):
        # A click only selects: it leaves no undo step (user 2026-11-17: a click is not work to undo). CANCELLED keeps
        # the selection (Blender reverts nothing); a drag still makes its step
        ev, kind, ob, idx = self.p['event'], self.p['kind'], self._ob(), self.p['idx']
        if kind == 'PLACED' and ob is not None:
            pick_3d(context, kind, ob, idx, (ev.mouse_region_x, ev.mouse_region_y), extend=ev.shift)
            take_hold()                                  # picked up: the next click places it
            return _branch_done('click_placed', {'CANCELLED'})
        if kind == 'GARMENT' and ob is not None:
            if pick_3d(context, kind, ob, idx, (ev.mouse_region_x, ev.mouse_region_y), extend=ev.shift):
                take_hold()
                return _branch_done('click_garment', {'CANCELLED'})
        if ev.shift:                                     # Shift on nothing: the selection stays
            return _branch_done('click_nothing_shift', {'CANCELLED'})
        if kind != 'PLANE' and not getattr(self, 'pattern', False) and not getattr(self, 'empty', False):
            # a click on the body, a guide or the ground in 3D keeps the selection (user 2026-11-30): it is where the
            # pieces go, a hold or a drag places them. Empty space, the pattern view's empty click and Esc drop it
            # (user 2026-12-11)
            from . import garment_mark as GM
            GM.clear(context)
            if self.p.get('selection'):
                flash(context, ev, DRAG_NOTE)
            return _branch_done('click_nothing_kept', {'CANCELLED'})
        SEL.deselect_all(context)
        SEL._drop_seam(context)
        from . import garment_mark as GM
        GM.clear(context)
        return _branch_done('click_nothing', {'CANCELLED'})

    def _drag(self, context, event, branch='drag_place'):
        t0 = time.time()
        try:
            return self._drag_(context, event, branch)
        except RuntimeError as exc:           # the operator it started failed (reported by Blender): nothing held
            CL.note('drag_failed', str(exc))
            # An operator called from Python has its ERROR turned into this exception and shown nowhere: every drag
            # failed in silence on a tester's machine. notice.py shows its report by the cursor and has this
            # operator report it again; only when nothing was shown is the exception's text put here.
            from . import notice
            if not notice.shown_since(t0) and notice.cursor_notes_on(context):
                msg = str(exc).strip()
                msg = msg.split(':', 1)[1].strip() if msg.startswith('Error:') else msg
                flash(context, event, notice._first_line(msg) or "Place could not start")
            return _branch_done('drag_failed', {'CANCELLED'})

    def _worn_note(self):
        """One line in the status bar when the drag left pieces on the dressed garment out (user 2026-11-17)."""
        if _skipped_worn:
            self.report({'WARNING'}, MSG.message("{0}: on the dressed garment, not placed (Back to Adjusted Shape first)",
                                         MSG.join(', ', _skipped_worn)))
            _skipped_worn.clear()

    def _drag_(self, context, event, branch='drag_place'):
        # The dressed garment is not grabbed here: a drag from it is a drag from the surface the pieces go onto, as from
        # the body (user 2026-11-17, Fable review: the same drag did two things by where it began). Its pieces move with
        # G / R or Whole Pieces
        ev, kind, ob, idx = self.p['event'], self.p['kind'], self._ob(), self.p['idx']
        if getattr(self, 'pattern', False):
            flash(context, ev, PATTERN_VIEW_NOTE)
            return _branch_done('drag_in_pattern_view', {'CANCELLED'})
        _skipped_worn.clear()
        selected = tuple(SEL.pieces(context))
        before = self.p.get('selection', selected)
        # the same pieces with the same lead: the order a selection is read back in is not a change
        same = set(selected) == set(before) and selected[:1] == tuple(before)[:1]
        if not same or ('owner' in self.p and store.text(context) != self.p['owner']):
            # another input replaced the press's intent; never select a new target here
            return _branch_done('drag_selection_changed', {'CANCELLED'})
        if not selected:
            flash(context, ev, "Place: click pieces first (Shift: more), then drag to where they go")
            return _branch_done('no_pieces', {'CANCELLED'})
        r = _call("ac9_cloth_sim.place", ev, dragged=True, from_press=(branch in ('hold_place', 'click_place')))
        if r is None and not _skipped_worn:
            flash(context, ev, "Place: click pieces first (Shift: more), then drag to where they go")
        self._worn_note()
        return _branch_done(branch, {'CANCELLED'})          # Place makes the undo step


class AC9_OT_SimToolClick(bpy.types.Operator):
    """(internal) An AC9 tool's click: what it does depends on what is clicked"""
    bl_idname = "ac9_cloth_sim.tool_click"
    bl_label = "AC9 Tool Click"
    bl_options = {'INTERNAL'}

    tool: StringProperty(options={'HIDDEN'})

    @CL.logged
    def invoke(self, context, event):
        if context.area is None or context.area.type != 'VIEW_3D':
            return {'PASS_THROUGH'}
        # Edit Guides: a click near a cylinder picks it first, whichever tool (work_mode.take, before this runs)
        kind, ob, idx = under(context, event.mouse_region_x, event.mouse_region_y)
        t = self.tool
        if t != 'PLACE' and kind in ('NONE', 'PLANE') and not event.shift:
            from . import garment_mark as GM
            GM.clear(context)
        _trace.append((t, kind, ob.name if ob else None, event.value, event.shift))
        del _trace[:-20]
        if not hint(context, event, t, kind):
            return {'CANCELLED'}
        if kind in ('GARMENT', 'PLACED'):               # the point clicked shown on the pattern too (garment_mark)
            from . import garment_mark as GM
            GM.mark(context, ob, event.mouse_region_x, event.mouse_region_y)
        r = None
        if t in TAPE_MODES or t == 'MOVE_LEVEL':
            # a click on a measurement's line picks it (Edit Measure: a measured line or a tape, which it then
            # drags; a click on nothing just drops the pick)
            from . import measure_edit as MEE
            key = None if event.ctrl and t in TAPE_MODES else MEE.pick(
                context, (event.mouse_region_x, event.mouse_region_y),
                kinds=MEE.EDIT_KINDS if t == 'MOVE_LEVEL' else None)
            if key is not None and t != 'MOVE_LEVEL':
                MEE.select(context, key)
                return {'FINISHED'}
            if key is None and MEE.sel(context):
                MEE.select(context, '')
            MEE.clear_hover(context)
            if key is None and t == 'MOVE_LEVEL':
                return {'FINISHED'}
        if t in TAPE_MODES:
            if kind == 'BODY':
                r = _call("ac9_cloth_sim.measure_tape", event, mode=TAPE_MODES[t])
                if r is not None and 'FINISHED' in r:
                    from . import undo_guard
                    undo_guard.push("Tape")
            else:
                r = _call("ac9_cloth_sim.measure_pattern", event)
        elif t == 'MOVE_LEVEL':
            r = _call("ac9_cloth_sim.measure_move_level", event)
            if r is None:
                flash(context, event, "Edit Measure: measure the body first (Measure Body)")
                return {'CANCELLED'}
        elif t in ('DRAW_PIECE', 'DRAW_LINE'):
            if store.get(context)[0] is None and t == 'DRAW_PIECE':
                bpy.ops.ac9_cloth_sim.new_pattern()
            r = _call("ac9_cloth_sim." + t.lower(), event)
        elif t in ('RECT', 'ELLIPSE', 'IRECT', 'IELLIPSE'):
            from . import shape_tool as ST
            shape, internal = ST.SHAPE_TOOLS[t]
            r = _call("ac9_cloth_sim.draw_shape", event, shape=shape, internal=internal)
        elif t == 'ADD_SEAM':
            r = _call("ac9_cloth_sim.add_seam", event)
        elif t == 'ADD_SEAM_MN':
            r = _call("ac9_cloth_sim.add_seam_mn", event)
        elif t == 'EDIT_BUTTONS':
            r = _call("ac9_cloth_sim.button_edit_press", event)
        elif t == 'ADD_BUTTON':
            r = _call("ac9_cloth_sim.button_place", event)
        elif t == 'PLACE':
            if kind == 'PATTERN':
                select_piece(context, ob[PV.PIECE_PROP], extend=event.shift)
                take_hold()
                from . import place_preview as PP
                PP.warm(context)                            # its mesh started now, made before the hover needs it
                from .draft_tool import _mark_flat, mouse_mm   # the point clicked shown on the cloth too
                _mark_flat(context, ob[PV.PIECE_PROP],
                           mouse_mm(context, PV.layout_matrix(context), event.mouse_region_x, event.mouse_region_y))
                return _branch_done('pick_pattern', {'FINISHED'})
            # a click picks, a drag places (user 2026-11-17, DECISIONS cloth-sim-place-click-drag-box-2026-11-17):
            # the press itself does nothing; its release (a click) or the first move past the drag threshold (a drag)
            # decides, in AC9_OT_SimPlacePress. Selecting by mistake costs another click (a click leaves no undo step,
            # user 2026-11-17), placing by mistake a Ctrl+Z.
            from . import place_preview as PP
            PP.now(context, event)      # what shows while it is held is what a hold places
            _press.update(kind=kind, ob=ob.name if ob is not None else None, idx=idx,
                          event=_Event(event, 'LEFTMOUSE', 'PRESS'))
            r = bpy.ops.ac9_cloth_sim.place_press('INVOKE_DEFAULT')
            return _branch_done('press', {'FINISHED'} if 'RUNNING_MODAL' in r else {'CANCELLED'})
        if r is None:
            flash(context, event, tx("{0}: nothing to work on yet", tx(NAMES[t])))
            return {'CANCELLED'}
        return {'FINISHED'}


class AC9_OT_SimPatternToolsSwitch(bpy.types.Operator):
    """Make the tool the active one (turning the pattern tools on for one of them); pressed again, back to Whole
    Pieces"""
    bl_idname = "ac9_cloth_sim.use_tool"
    bl_label = "Use Tool"
    bl_options = {'INTERNAL'}

    tool: StringProperty(options={'HIDDEN'})

    @classmethod
    def poll(cls, context):
        return context.area is not None and context.mode == 'OBJECT' and (
            context.area.type == 'VIEW_3D' or _a_view(context) is not None)

    def execute(self, context):
        if context.area.type != 'VIEW_3D':          # pressed in the Properties editor's Tool tab
            area = _a_view(context)
            region = next((r for r in area.regions if r.type == 'WINDOW'), None)
            with context.temp_override(area=area, region=region):
                return self.execute(bpy.context)
        props = context.scene.ac9_cloth_sim
        if active_tool(context) == self.tool:
            # pressed again: back to Whole Pieces, the tool that picks pieces (Blender's Select Box does not pick
            # them, user 2026-11-17); Whole Pieces pressed again stays
            if self.tool == WHOLE_PIECES_ID:
                return {'FINISHED'}
            self.tool = WHOLE_PIECES_ID
        if self.tool in ALL_TOOL_IDS and not props.pattern_tools:
            props.pattern_tools = True                   # update: sync() registers them
        bpy.ops.wm.tool_set_by_id(name=self.tool)
        return {'FINISHED'}


def _a_view(context):
    """A 3D view of the window (the tool is the workspace's, the same in each of its 3D views)."""
    win = context.window
    return next((a for a in win.screen.areas if a.type == 'VIEW_3D'), None) if win is not None else None


def active_tool(context):
    """The id of the 3D view's active tool in the current mode, or None."""
    try:
        t = context.workspace.tools.from_space_view3d_mode(context.mode, create=False)
    except (AttributeError, TypeError, RuntimeError):
        return None
    return t.idname if t is not None else None


def tool_button(layout, context, tool_id, text, icon):
    """A sidebar button that makes a tool the active one, shown pressed while it is (user 2026-10-14: which of the
    buttons was on could not be told)."""
    v = _IC.tool_value(tool_id)          # the toolbar's own icon (one table, icons.py; user 2026-11-29)
    kw = dict(icon_value=v) if v else dict(icon=icon)
    op = layout.operator("ac9_cloth_sim.use_tool", text=text, depress=active_tool(context) == tool_id, **kw)
    op.tool = tool_id
    return op


# ---------------------------------------------------------------- the tools

def tool_policy(context):
    from .core import tool_policy as TP
    return TP.policy(active_tool(context) or '')


def _pattern_eye(props):
    from . import overlay
    return overlay.master(props, 'PATTERN')


def pattern_seams(context):
    from .core import tool_policy as TP
    props = context.scene.ac9_cloth_sim
    return TP.pattern_seams(active_tool(context) or '', props.show_pattern_seams_always,
                            enabled=_pattern_eye(props))


def mismatch_header(layout, context):
    """A red line first in every AC9 tool's header while the pattern objects do not match the pattern (a piece's object
    copied with Blender's own copy, user 2026-12-09): every pattern edit is refused then and the refusal shows only
    in the status bar for a moment. True when it was drawn."""
    from . import pattern_view as PVW
    try:
        spec = store.get(context)[0]
        bad = spec is not None and not PVW.integrity(context, spec)['ok']
    except Exception:                               # noqa: BLE001 -- a header must draw
        return False
    if bad:
        row = layout.row()
        row.alert = True
        row.label(text=tx("Pattern objects do not match: pattern edits are paused (Ctrl+Z, or Restore Pieces in "
                          "the AC9 Cloth Sim tab)"), icon='ERROR')
    return bad


def _mismatch_problem(context):
    """At the top center of every 3D view (say.problem; not tied to a view) while the pattern objects do not match
    the pattern other than by deleted pieces (those have their own lines in the pattern view): every pattern edit is
    paused until it is fixed."""
    from . import pattern_view as PVW
    spec = store.get(context)[0]
    if spec is None:
        return None
    check = PVW.integrity(context, spec)
    if check['ok'] or not any(check[k] for k in check if k not in ('ok', 'missing')):
        return None
    return [tx("Pattern objects do not match: pattern edits are paused"),
            tx("Undo (Ctrl+Z), or Restore Pieces in the AC9 Cloth Sim tab")]


_OWN_DRAW = {}          # {tool class: its own draw_settings}, kept when it is registered again


def guide_edit_header(layout, context):
    """A red line with Done first in every AC9 tool's header while Edit Guides is on (user 2026-12-11: an edit left
    on and forgotten while other work goes on). True when it was drawn."""
    from . import work_mode
    try:
        on = work_mode.current(context) == work_mode.GUIDE_EDIT
    except Exception:                               # noqa: BLE001 -- a header must draw
        return False
    if on:
        row = layout.row(align=True)
        row.alert = True
        row.label(text=tx("Editing guides: press Done before other work"), icon='ERROR')
        row.operator("ac9_cloth_sim.edit_guides", text="Done", text_ctxt=CTX, icon='CHECKMARK')
    return on


def _guide_edit_problem(context):
    """At the top center of every 3D view while Edit Guides is on (say.problem)."""
    from . import work_mode
    if work_mode.current(context) != work_mode.GUIDE_EDIT:
        return None
    return [tx("Editing guides"), tx("Press Done (the tool's header, or the Body panel) before other work")]


def _with_mismatch(draw):
    def draw_settings(context, layout, tool):
        if mismatch_header(layout, context):
            return None
        guide_edit_header(layout, context)
        return draw(context, layout, tool)
    return draw_settings


def header_hint(layout, tool):
    """The tool's one header hint (tool_policy.HEADER_HINTS, user 2026-11-29: the header ran far past the view)."""
    from .core import tool_policy as TP
    if tool == 'MEASURE' and bpy.context.window_manager.ac9_tape_method == 'ONE_POINT':
        tool = 'MEASURE_ONE_POINT'
    elif tool == 'MOVE_LEVEL' and _one_point_ring(bpy.context):
        tool = 'MOVE_LEVEL_RING'          # Ctrl+wheel tilts a one-point ring only (a three-point ring: its points)
    layout.label(text_ctxt=CTX, text=tx(TP.HEADER_HINTS[tool]))


def _one_point_ring(context):
    """Is the tape under the cursor, or else the picked one, a ring laid from one point (the only kind Ctrl+wheel
    tilts, measure_edit.AC9_OT_MeasureTiltRing)?"""
    from . import measure_edit as MEE
    from . import measure_tool as MT
    key = MT._ui.get('hot') or MEE.sel(context) or ''
    if not key.startswith('tape:'):
        return False
    body = MT._body(context)
    t = next((t for t in MT.read(body).get('tapes', []) if t['name'] == key[5:]), None) if body is not None else None
    return t is not None and t['kind'] == 'around' and t.get('method') != 'THREE_POINTS'


# every key of each tool, for the Pattern panel's Keys (ui.draw_keys); the header shows only header_hint. X / Del
# deletes with every AC9 tool (core/tool_policy.COMMON_KEYS); MENU_TOOLS also open a right-click menu.
KEYS = {
    'DRAW_PIECE': "click corners  first corner / Enter: close  type a length  Shift 15 deg  Backspace undo",
    'DRAW_LINE': "click points on a piece  Enter: finish  Shift 15 deg  type a length  Backspace undo",
    'RECT': "drag, or click two corners  Shift square  Alt from center",
    'ELLIPSE': "drag, or click two corners  Shift circle  Alt from center",
    'IRECT': "drag inside a piece, or click two corners  Shift square  Alt from center",
    'IELLIPSE': "drag inside a piece, or click two corners  Shift circle  Alt from center",
    'ADD_SEAM': "select A, then B  Enter / click: add  Ctrl: invert snapping  F: other way",
    'ADD_SEAM_MN': "select stretches on A, Enter  select stretches on B, Enter: add  Ctrl: invert snapping",
    'MEASURE': "click three body points: keep the ring  click a line: pick",
    'MEASURE_ONE_POINT': "click: keep the ring  Tab direction  Ctrl+wheel tilt (Shift 1 deg)  click a line: pick",
    'TAPE_ALONG': "click points  Enter: keep  Backspace undo  Esc / right-click: cancel  click a line: pick",
    'TAPE_STRAIGHT': "click two points: pulled taut (over bulges, across hollows)  click a line: pick",
    'MOVE_LEVEL': "drag a line or a tape, release: keep  Esc / right-click: put back  Ctrl+wheel on a laid ring: tilt",
    'PLACE': ("click a piece: take it up  then click where it goes  drag a placed piece: slide it  "
              "Esc / right-click: deselect"),
    'EDIT_BUTTONS': "click: select (Shift: add)  drag: move  drag on nothing: box",
    'EDIT_SEAMS': ("click a seam (again: the next one there; Shift adds)  drag its end  Ctrl no snapping  M move a side  "
                   "N notch pair (Ctrl+N one side)  F2 name  double-click piece"),
    'ADD_BUTTON': "click: the button  then click: its hole  Enter: no hole  Ctrl: no snapping",
}


MENU_TOOLS = {'MOVE_LEVEL', 'PLACE', 'EDIT_BUTTONS', 'ADD_BUTTON'}       # these show a right-click menu (draft_tool.AC9_MT_SimContext)


def draw_seam_settings(context, layout):
    """Tool Header: how the active tool works; target attributes stay in Tool."""
    row = layout.row(align=True)
    row.label(text="Selection", text_ctxt=CTX)
    row.prop(context.window_manager, 'ac9_seam_pick_mode', expand=True)
    wm = context.window_manager
    layout.prop(wm, 'ac9_pattern_snap', text='', icon='SNAP_ON' if wm.ac9_pattern_snap else 'SNAP_OFF')


# X / Delete, Shift+D and F2 in every AC9 tool, and Blender's object copy / join / parent / move keys stopped on a
# pattern piece: one table, core/tool_policy.COMMON_KEYS and GUARDED_KEYS (user 2026-10-21 for X / Del, 2026-12-10 for
# the rest). X / Del: the corner, notch or line end under the cursor, else the picked internal line, seam, measurement
# or pieces (draft_tool.AC9_OT_SimDeleteSelected); never the objects themselves
def with_common_keys(items):
    """A tool's own key items, then the shared ones it does not have yet, then the guard of Blender's object keys."""
    from .core import tool_policy as TP
    def same(kw):
        return tuple(sorted(kw.items()))
    have = {(op, same(kw)) for op, kw, _ in items}
    out = list(items)
    for _, _, op, keys in TP.COMMON_KEYS:
        for k in keys:
            kw = {"value": 'PRESS', **k}
            if (op, same(kw)) not in have:
                out.append((op, kw, None))
    out += [(AC9_OT_PatternKeyGuard.bl_idname, {"value": 'PRESS', **k}, None) for k in TP.GUARDED_KEYS]
    return tuple(out)


class AC9_OT_PatternKeyGuard(bpy.types.Operator):
    """Blender's object copy, join, parent and move to a collection are not used on pattern pieces: use the AC9 commands (Shift+D copies pieces)"""
    bl_idname = "ac9_cloth_sim.pattern_key_guard"
    bl_label = "Pattern Pieces Are Not Blender Objects"
    bl_options = {'INTERNAL'}

    @classmethod
    def poll(cls, context):
        # only with a pattern piece or a placed piece selected: else the key goes on to Blender's own (a failed poll)
        from . import placed_view as PLV
        return any(PV.PIECE_PROP in ob or PLV.PROP in ob for ob in SEL.objects(context))

    def execute(self, context):
        self.report({'WARNING'}, MSG.message("Not for pattern pieces: Blender's object copy, join, parent and move "
                                             "to a collection would break the pattern. Shift+D copies pieces"))
        return {'CANCELLED'}


# The pattern's drawing tools (pieces, internal lines, shapes, seams): right-click opens the AC9 menu, not Blender's
# object menu (smooth shading, parenting...: nothing to do with a pattern). On a piece or a closed internal shape it
# has Numeric Input (its size). While a tool is drawing, its own right-click (cancel) comes first (user 2026-11-17)
DRAW_MENU_KEYS = (
    ("ac9_cloth_sim.context_menu", {"type": 'RIGHTMOUSE', "value": 'PRESS'}, {"properties": [("tool", 'DRAW')]}),
)


class AC9_WT_DrawPiece(bpy.types.WorkSpaceTool):
    bl_space_type = 'VIEW_3D'
    bl_context_mode = 'OBJECT'
    bl_idname = "ac9_cloth_sim.draw_piece_tool"
    bl_label = "Draw Piece"
    bl_description = ("Draw a new pattern piece: click its corners, click the first corner or Enter to close. Type "
                      "a number for the side length, Ctrl: no snapping")
    bl_icon = _IC.tool_icon(bl_idname)
    bl_widget = None
    bl_keymap = (
        ("ac9_cloth_sim.tool_hover", {"type": 'MOUSEMOVE', "value": 'ANY'}, {"properties": [("tool", 'DRAW_PIECE')]}),
        ("ac9_cloth_sim.tool_click", {"type": 'LEFTMOUSE', "value": 'PRESS'}, {"properties": [("tool", 'DRAW_PIECE')]}),
    ) + DRAW_MENU_KEYS

    def draw_settings(context, layout, tool):
        header_hint(layout, 'DRAW_PIECE')


class AC9_WT_DrawLine(bpy.types.WorkSpaceTool):
    bl_space_type = 'VIEW_3D'
    bl_context_mode = 'OBJECT'
    bl_idname = "ac9_cloth_sim.draw_line_tool"
    bl_label = "Internal Line"
    bl_description = "Draw an internal line inside a piece: click its points, Enter to finish"
    bl_icon = _IC.tool_icon(bl_idname)
    bl_widget = None
    bl_keymap = (
        ("ac9_cloth_sim.tool_hover", {"type": 'MOUSEMOVE', "value": 'ANY'}, {"properties": [("tool", 'DRAW_LINE')]}),
        ("ac9_cloth_sim.tool_click", {"type": 'LEFTMOUSE', "value": 'PRESS'}, {"properties": [("tool", 'DRAW_LINE')]}),
    ) + DRAW_MENU_KEYS

    def draw_settings(context, layout, tool):
        header_hint(layout, 'DRAW_LINE')


class AC9_WT_AddSeam(bpy.types.WorkSpaceTool):
    bl_space_type = 'VIEW_3D'
    bl_context_mode = 'OBJECT'
    bl_idname = "ac9_cloth_sim.add_seam_tool"
    bl_label = "Add Seam"
    bl_description = ("Add a seam: click the start and end of a stretch of outline on one piece, then on the other "
                      "piece")
    bl_icon = _IC.tool_icon(bl_idname)
    bl_widget = None
    bl_keymap = (
        ("ac9_cloth_sim.tool_hover", {"type": 'MOUSEMOVE', "value": 'ANY', "any": True}, {"properties": [("tool", 'ADD_SEAM')]}),
        ("ac9_cloth_sim.tool_hover", {"type": 'LEFT_CTRL', "value": 'ANY', "any": True}, {"properties": [("tool", 'ADD_SEAM')]}),
        ("ac9_cloth_sim.tool_hover", {"type": 'RIGHT_CTRL', "value": 'ANY', "any": True}, {"properties": [("tool", 'ADD_SEAM')]}),
        ("ac9_cloth_sim.tool_click", {"type": 'LEFTMOUSE', "value": 'PRESS'}, {"properties": [("tool", 'ADD_SEAM')]}),
        ("ac9_cloth_sim.tool_click", {"type": 'LEFTMOUSE', "value": 'PRESS', "ctrl": True}, {"properties": [("tool", 'ADD_SEAM')]}),
    ) + DRAW_MENU_KEYS

    def draw_settings(context, layout, tool):
        draw_seam_settings(context, layout)
        header_hint(layout, 'ADD_SEAM')


class AC9_WT_AddSeamMN(bpy.types.WorkSpaceTool):
    bl_space_type = 'VIEW_3D'
    bl_context_mode = 'OBJECT'
    bl_idname = "ac9_cloth_sim.add_seam_mn_tool"
    bl_label = "Add Seam (M:N)"
    bl_description = ("Add an M:N seam (one side made of several stretches, on one piece or more): on side A click the "
                      "start and end of each stretch, Enter; then side B the same, Enter. The sides are cut by the "
                      "proportion of their lengths")
    bl_icon = _IC.tool_icon(bl_idname)
    bl_widget = None
    bl_keymap = (
        ("ac9_cloth_sim.tool_hover", {"type": 'MOUSEMOVE', "value": 'ANY', "any": True}, {"properties": [("tool", 'ADD_SEAM_MN')]}),
        ("ac9_cloth_sim.tool_hover", {"type": 'LEFT_CTRL', "value": 'ANY', "any": True}, {"properties": [("tool", 'ADD_SEAM_MN')]}),
        ("ac9_cloth_sim.tool_hover", {"type": 'RIGHT_CTRL', "value": 'ANY', "any": True}, {"properties": [("tool", 'ADD_SEAM_MN')]}),
        ("ac9_cloth_sim.tool_click", {"type": 'LEFTMOUSE', "value": 'PRESS'}, {"properties": [("tool", 'ADD_SEAM_MN')]}),
        ("ac9_cloth_sim.tool_click", {"type": 'LEFTMOUSE', "value": 'PRESS', "ctrl": True}, {"properties": [("tool", 'ADD_SEAM_MN')]}),
    ) + DRAW_MENU_KEYS

    def draw_settings(context, layout, tool):
        draw_seam_settings(context, layout)
        header_hint(layout, 'ADD_SEAM_MN')


def _tape_keymap(tool):
    return (
        ("ac9_cloth_sim.tool_hover", {"type": 'MOUSEMOVE', "value": 'ANY'}, {"properties": [("tool", tool)]}),
        ("ac9_cloth_sim.tool_click", {"type": 'LEFTMOUSE', "value": 'PRESS'}, {"properties": [("tool", tool)]}),
        ("ac9_cloth_sim.tool_click", {"type": 'LEFTMOUSE', "value": 'PRESS', "ctrl": True}, {"properties": [("tool", tool)]}),
    ) + DRAW_MENU_KEYS


class AC9_WT_Measure(bpy.types.WorkSpaceTool):
    """Tape Around (its id stays measure_tool: the keymaps and workspaces keep it)."""
    bl_space_type = 'VIEW_3D'
    bl_context_mode = 'OBJECT'
    bl_idname = "ac9_cloth_sim.measure_tool"
    bl_label = "Tape Around"
    bl_description = ("Tape round the body: choose three points, or one point with a direction in Tool Settings")
    bl_icon = _IC.tool_icon(bl_idname)
    bl_widget = None
    bl_keymap = _tape_keymap('MEASURE') + (
        ("ac9_cloth_sim.tape_plane", {"type": 'TAB', "value": 'PRESS'}, None),
        ("ac9_cloth_sim.tape_tilt", {"type": 'WHEELUPMOUSE', "value": 'PRESS', "ctrl": True},
         {"properties": [("delta", 5.0)]}),
        ("ac9_cloth_sim.tape_tilt", {"type": 'WHEELDOWNMOUSE', "value": 'PRESS', "ctrl": True},
         {"properties": [("delta", -5.0)]}),
        ("ac9_cloth_sim.tape_tilt", {"type": 'WHEELUPMOUSE', "value": 'PRESS', "ctrl": True, "shift": True},
         {"properties": [("delta", 1.0)]}),
        ("ac9_cloth_sim.tape_tilt", {"type": 'WHEELDOWNMOUSE', "value": 'PRESS', "ctrl": True, "shift": True},
         {"properties": [("delta", -1.0)]}),
    )

    def draw_settings(context, layout, tool):
        layout.prop(context.window_manager, "ac9_tape_method", expand=True)
        if context.window_manager.ac9_tape_method == 'ONE_POINT':
            layout.prop(context.window_manager, "ac9_tape_plane", text="")
            layout.prop(context.window_manager, "ac9_tape_tilt")
        header_hint(layout, 'MEASURE')


class AC9_WT_TapeAlong(bpy.types.WorkSpaceTool):
    bl_space_type = 'VIEW_3D'
    bl_context_mode = 'OBJECT'
    bl_idname = "ac9_cloth_sim.tape_along_tool"
    bl_label = "Tape Along"
    bl_description = ("A tape along the body's surface: click points along the way, Enter keeps it, Esc or "
                      "right-click cancels (it also has the straight length). Click a measured line: pick it")
    bl_icon = _IC.tool_icon(bl_idname)
    bl_widget = None
    bl_keymap = _tape_keymap('TAPE_ALONG')

    def draw_settings(context, layout, tool):
        header_hint(layout, 'TAPE_ALONG')


class AC9_WT_TapeStraight(bpy.types.WorkSpaceTool):
    bl_space_type = 'VIEW_3D'
    bl_context_mode = 'OBJECT'
    bl_idname = "ac9_cloth_sim.tape_straight_tool"
    bl_label = "Tape Straight"
    bl_description = ("A tape pulled taut between two points of the body: it lies on the bulges and spans the "
                      "hollows, as a tape measure held tight (e.g. bust point to bust point, over the shoulder). Its "
                      "straight line through the body is kept too. Click a measured line: pick it")
    bl_icon = _IC.tool_icon(bl_idname)
    bl_widget = None
    bl_keymap = _tape_keymap('TAPE_STRAIGHT')

    def draw_settings(context, layout, tool):
        header_hint(layout, 'TAPE_STRAIGHT')


class AC9_WT_MoveLevel(bpy.types.WorkSpaceTool):
    bl_space_type = 'VIEW_3D'
    bl_context_mode = 'OBJECT'
    bl_idname = "ac9_cloth_sim.move_level_tool"
    bl_label = "Edit Measure"
    bl_description = ("Edit a measurement on the body: drag a measured line up or down, or a tape you laid to "
                      "another place (a ring slides with the cursor, a tape's nearest point follows it); Ctrl+wheel "
                      "over a ring tape you laid tilts it forward / back (Shift: by 1 deg)")
    bl_icon = _IC.tool_icon(bl_idname)
    bl_widget = None
    bl_keymap = _tape_keymap('MOVE_LEVEL') + (
        ("ac9_cloth_sim.context_menu", {"type": 'RIGHTMOUSE', "value": 'PRESS'}, {"properties": [("tool", 'EDIT_MEASURE')]}),
    ) + tuple(
        ("ac9_cloth_sim.measure_tilt_ring", {"type": w, "value": 'PRESS', "ctrl": True, **({"shift": True} if s else {})},
         {"properties": [("delta", (1.0 if s else 5.0) * (1 if w == 'WHEELUPMOUSE' else -1))]})
        for w in ('WHEELUPMOUSE', 'WHEELDOWNMOUSE') for s in (False, True))

    def draw_settings(context, layout, tool):
        header_hint(layout, 'MOVE_LEVEL')


class AC9_WT_Place(bpy.types.WorkSpaceTool):
    bl_space_type = 'VIEW_3D'
    bl_context_mode = 'OBJECT'
    bl_idname = "ac9_cloth_sim.place_tool"
    bl_label = "3D Placement"
    bl_description = ("Click a piece to select it (Shift: more; on nothing: deselect). Drag from a guide, a surface, the "
                      "dressed garment or the ground (only while no avatar is shown) to place the selected pieces "
                      "there, release to keep; drag a placed "
                      "piece to slide it round its guide. Pieces on the dressed garment are not placed again: Back to "
                      "Adjusted Shape first")
    bl_icon = _IC.tool_icon(bl_idname)
    bl_widget = None
    bl_keymap = (
        # any: with Ctrl (no snapping) or Shift held the preview still follows; Ctrl pressed or let go redraws it
        ("ac9_cloth_sim.tool_hover", {"type": 'MOUSEMOVE', "value": 'ANY', "any": True}, {"properties": [("tool", 'PLACE')]}),
        ("ac9_cloth_sim.tool_hover", {"type": 'LEFT_CTRL', "value": 'ANY', "any": True}, {"properties": [("tool", 'PLACE')]}),
        ("ac9_cloth_sim.tool_hover", {"type": 'RIGHT_CTRL', "value": 'ANY', "any": True}, {"properties": [("tool", 'PLACE')]}),
        ("ac9_cloth_sim.tool_click", {"type": 'LEFTMOUSE', "value": 'PRESS'}, {"properties": [("tool", 'PLACE')]}),
        ("ac9_cloth_sim.tool_click", {"type": 'LEFTMOUSE', "value": 'PRESS', "shift": True},
         {"properties": [("tool", 'PLACE')]}),
        ("ac9_cloth_sim.tool_click", {"type": 'LEFTMOUSE', "value": 'PRESS', "ctrl": True},
         {"properties": [("tool", 'PLACE')]}),
        ("ac9_cloth_sim.context_menu", {"type": 'RIGHTMOUSE', "value": 'PRESS'}, {"properties": [("tool", 'PLACE')]}),
        ("ac9_cloth_sim.place_escape", {"type": 'ESC', "value": 'PRESS'}, None),
    )

    def draw_settings(context, layout, tool):
        # outside (default) / inside of the guides (user 2026-12-11): how the tool places, not what is picked
        row = layout.row(align=True)
        props = context.scene.ac9_cloth_sim
        row.prop(props, "place_inside", text="Inside", toggle=True, icon='MOD_SOLIDIFY')
        header_hint(layout, 'PLACE')


def _pattern_tools():
    from . import button_tool, draft_tool, seam_edit_tool, shape_tool as ST
    # (class, starts a group); a group's later members follow its first
    return [(draft_tool.AC9_WT_TransformPattern, False), (draft_tool.AC9_WT_EditPattern, False), (AC9_WT_DrawPiece, True), (ST.AC9_WT_Rect, None),
            (ST.AC9_WT_Ellipse, None), (AC9_WT_DrawLine, True), (ST.AC9_WT_IRect, None), (ST.AC9_WT_IEllipse, None),
            (seam_edit_tool.AC9_WT_EditSeams, True), (AC9_WT_AddSeam, None),
            (AC9_WT_AddSeamMN, None), (button_tool.AC9_WT_EditButtons, True), (button_tool.AC9_WT_AddButtons, None)]


def _always_tools():
    # Edit Measure and the tapes in one group, like Edit Seams / Add Seam (user 2026-10-21). The name is kept from
    # when they were always shown; since 2026-12-01 they follow the switch like the pattern tools
    return [(AC9_WT_MoveLevel, True), (AC9_WT_Measure, None), (AC9_WT_TapeAlong, None), (AC9_WT_TapeStraight, None),
            (AC9_WT_Place, False)]


WHOLE_PIECES_ID = "ac9_cloth_sim.transform_pattern_tool"
PATTERN_TOOL_IDS = ("ac9_cloth_sim.transform_pattern_tool", "ac9_cloth_sim.edit_pattern_tool", "ac9_cloth_sim.draw_piece_tool",
                    "ac9_cloth_sim.draw_line_tool", "ac9_cloth_sim.edit_seams_tool", "ac9_cloth_sim.add_seam_tool",
                    "ac9_cloth_sim.add_seam_mn_tool",
                    "ac9_cloth_sim.rect_tool", "ac9_cloth_sim.ellipse_tool", "ac9_cloth_sim.internal_rect_tool",
                    "ac9_cloth_sim.internal_ellipse_tool", "ac9_cloth_sim.edit_buttons_tool",
                    "ac9_cloth_sim.add_button_tool")
# every AC9 tool: the ones above and the measure tapes / 3D Placement (_always_tools), all behind the switch
ALL_TOOL_IDS = PATTERN_TOOL_IDS + ("ac9_cloth_sim.move_level_tool", "ac9_cloth_sim.measure_tool",
                                   "ac9_cloth_sim.tape_along_tool", "ac9_cloth_sim.tape_straight_tool",
                                   "ac9_cloth_sim.place_tool")


def _experimental_on():
    try:
        from . import dress as D
        return D.experimental(bpy.context)
    except Exception:                                    # noqa: BLE001 -- the preferences not registered yet
        return False


def _shown_pattern_tools(experimental):
    """The pattern tools to register: the experimental ones (core/tool_policy EXPERIMENTAL_IDS, the garment buttons)
    only with Experimental Features on (user 2026-11-29)."""
    from .core import tool_policy as TP
    return [(c, g) for c, g in _pattern_tools() if experimental or c.bl_idname not in TP.EXPERIMENTAL_IDS]


def _wanted_tools(show, experimental):
    """The tools to register: none with the switch off (a file without a garment: user 2026-12-01), else the pattern
    tools (the experimental ones only with Experimental Features on) and the measure tapes / 3D Placement."""
    return (_shown_pattern_tools(experimental) + _always_tools()) if show else []


def _register_tools(show_pattern, experimental=None):
    if experimental is None:
        experimental = _experimental_on()
    seq = _wanted_tools(show_pattern, experimental)
    if not seq:
        return
    first_of_bunch = {id(seq[0][0]), id(_always_tools()[0][0])}
    prev = None
    for cls, group in seq:
        kw = {}
        if group is None:                                # joins the group started by the tool before it
            kw['after'] = {prev.bl_idname}
        else:
            kw['separator'] = id(cls) in first_of_bunch
            kw['group'] = bool(group)
        # the keys every AC9 tool shares (with_common_keys), added to the tool's own once
        own = cls.__dict__.get('_ac9_own_keymap') or cls.bl_keymap
        cls._ac9_own_keymap = own
        cls.bl_keymap = with_common_keys(own)
        # ... and the red line of a pattern objects mismatch first in its header (mismatch_header)
        if cls not in _OWN_DRAW:
            _OWN_DRAW[cls] = getattr(cls, 'draw_settings', None) or (lambda context, layout, tool: None)
        cls.draw_settings = staticmethod(_with_mismatch(_OWN_DRAW[cls]))
        bpy.utils.register_tool(cls, **kw)
        _registered.append(cls)
        prev = cls


def _unregister_tools():
    while _registered:
        cls = _registered.pop()
        try:
            bpy.utils.unregister_tool(cls)
        except Exception:
            pass


def _drop_active_pattern_tool(ids=PATTERN_TOOL_IDS):
    """Workspaces holding one of ids switch to Select Box (a removed tool would stay active, its keymap gone)."""
    wm = bpy.context.window_manager
    for win in wm.windows if wm else []:
        try:
            if win.workspace.tools.from_space_view3d_mode('OBJECT').idname not in ids:
                continue
        except Exception:
            continue
        for area in win.screen.areas:
            if area.type == 'VIEW_3D':
                region = next((r for r in area.regions if r.type == 'WINDOW'), None)
                try:
                    with bpy.context.temp_override(window=win, area=area, region=region):
                        bpy.ops.wm.tool_set_by_id(name="builtin.select_box")
                except Exception:
                    pass
                break


def sync(context=None):
    """Register the tools as the scene's Pattern Tools switch says (re-registering all: their order and the
    separators stay put)."""
    context = context or bpy.context
    scene = getattr(context, 'scene', None)
    if auto_on(context):
        return                          # the switch's update ran sync with it on
    show = bool(scene is not None and hasattr(scene, 'ac9_cloth_sim') and scene.ac9_cloth_sim.pattern_tools)
    exp = _experimental_on()
    want = {c.bl_idname for c, _g in _wanted_tools(show, exp)}
    if want == {c.bl_idname for c in _registered}:
        return
    gone = {c.bl_idname for c in _registered} - want
    if gone & set(ALL_TOOL_IDS):
        _drop_active_pattern_tool(tuple(gone))
    _unregister_tools()
    _register_tools(show, exp)


def auto_on(context):
    """The first time the file has a garment, the Pattern Tools switch on (user 2026-10-22). True when it was turned
    on now. Cheap: one property read once it is decided."""
    scene = getattr(context, 'scene', None)
    props = getattr(scene, 'ac9_cloth_sim', None) if scene is not None else None
    if props is None or props.pattern_tools_set or props.pattern_tools:
        return False
    from . import store
    try:
        if store.get(context)[0] is None:
            return False
    except Exception:
        return False
    props.pattern_tools = True          # its update marks it decided and registers the tools
    return True


# ---------------------------------------------------------------- the pattern view's toolbar

# The Work Screen's two views each list their own tools (core/tool_policy.py: views, BUILTIN_KEEP; user 2026-11-29):
# the pattern view the pattern tools and the Annotate bunch (user 2026-10-28), the 3D view the 3D tools and none of
# Blender's (its Select bunch, Move and Rotate do not pick pieces, user 2026-11-17). Only what is shown: a hidden tool
# can still be picked by key or Shift+Space. The tool is the workspace's, one for both views, so the tool picked in
# one view is the tool in the other too (it acts where WORKS says). Other workspaces keep Blender's whole toolbar.
_ORIG_DRAW = "_ac9_orig_draw"              # on VIEW3D_PT_tools_active: its own draw, kept once over F3


def _kept(item, view):
    """Whether `view`'s ('PATTERN' / 'WORLD') toolbar lists the tool `item`."""
    from .core import tool_policy as TP
    row = TP.BY_ID.get(item.idname)
    if row is not None:
        return row['views'] in (view, 'BOTH')
    return item.idname in TP.BUILTIN_KEEP[view]


def _view_tools(items, view):
    """The toolbar's items (tools, bunches as tuples, None for a separator) cut to the ones `view` lists; separators and
    bunches that end up empty or doubled are dropped."""
    out = []
    for item in items:
        if item is None:
            if out and out[-1] is not None:
                out.append(None)
        elif type(item) is tuple:
            sub = tuple(i for i in item if i is not None and _kept(i, view))
            if sub:
                out.append(sub if len(sub) > 1 else sub[0])
        elif _kept(item, view):
            out.append(item)
    while out and out[-1] is None:
        out.pop()
    return out


def in_pattern_view(context):
    """True in a view that shows the flat pattern: the Work Screen's pattern view, or any orthographic view looking
    straight down on the layout (silhouette.pattern_view). The 3D Placement tool, shared by both views, only selects
    pieces there: a hold or a drag on its grid laid the pieces on it as on the floor (user 2026-12-01)."""
    from . import silhouette as SIL
    try:
        view = _work_view(context)
        # the Work Screen says which view is which; its 3D view looked at from the top stays the 3D view
        return view == 'PATTERN' if view is not None else bool(SIL.pattern_view(context))
    except Exception:                        # noqa: BLE001 -- no layout yet, a view being closed: not a pattern view
        return False


PATTERN_VIEW_NOTE = "3D Placement: place pieces in the 3D view (in the pattern view it only selects)"


def _work_view(context):
    """'PATTERN' for the Work Screen's pattern view, 'WORLD' for its 3D view, None elsewhere (other workspaces)."""
    from . import work_screen as WS
    sd = context.space_data
    win = context.window
    if sd is None or sd.type != 'VIEW_3D' or sd.region_3d is None or win is None or win.workspace.name != WS.NAME:
        return None
    return 'PATTERN' if sd.region_3d.lock_rotation else 'WORLD'


_cut = {'cls': None}                       # the helper class lending draw_cls the cut list, made in _wrap_toolbar


def _toolbar_draw(self, context):
    """VIEW3D_PT_tools_active.draw: in the Work Screen's views in Object mode their cut lists, elsewhere Blender's own. Any
    failure (a newer Blender's toolbar code) falls back to the whole toolbar."""
    from bl_ui.space_toolsystem_toolbar import VIEW3D_PT_tools_active as TA
    orig = getattr(TA, _ORIG_DRAW)
    cls = _cut['cls']
    try:
        view = _work_view(context) if cls is not None and context.mode == 'OBJECT' else None
        if view is None:
            return orig(self, context)
        cls.items = _view_tools(TA.tools_from_context(context), view)
    except Exception:
        return orig(self, context)
    try:
        cls.draw_cls(self.layout, context)
    except Exception:
        orig(self, context)


def _wrap_toolbar():
    from bl_ui.space_toolsystem_toolbar import VIEW3D_PT_tools_active as TA
    from bl_ui.space_toolsystem_common import ToolSelectPanelHelper

    class CutTools(ToolSelectPanelHelper):          # not registered
        _tool_group_active = TA._tool_group_active  # the bunch's shown tool, shared with the whole toolbar
        items = []

        @classmethod
        def tools_from_context(cls, context, mode=None):
            return iter(cls.items)
    _cut['cls'] = CutTools
    if not hasattr(TA, _ORIG_DRAW):              # an F3 without unregister must not wrap the wrapper
        setattr(TA, _ORIG_DRAW, TA.draw)
    TA.draw = _toolbar_draw


def _unwrap_toolbar():
    from bl_ui.space_toolsystem_toolbar import VIEW3D_PT_tools_active as TA
    orig = getattr(TA, _ORIG_DRAW, None)
    if orig is not None:
        TA.draw = orig
        delattr(TA, _ORIG_DRAW)


_ORIG_POLL = "_ac9_orig_poll"              # on VIEW3D_PT_active_tool_duplicate: its own poll, kept once over F3


def _active_tool_poll(cls, context):
    """The Properties editor's copy of the active tool's settings (Move: orientation, drag), hidden in the Work
    Screen: its Tool tab is for the piece and the run, the tool's settings stay in the 3D view's header. A name
    compare only (it runs on every redraw); any failure falls back to Blender's own poll."""
    orig = getattr(cls, _ORIG_POLL, None)
    try:
        from . import work_screen as WS
        a, ws = context.area, context.window.workspace if context.window else None
        if a is not None and a.type == 'PROPERTIES' and ws is not None and ws.name.startswith(WS.NAME):
            return False
    except Exception:
        pass
    return orig.__func__(cls, context) if orig is not None else True


def _wrap_active_tool():
    from bl_ui.space_view3d import VIEW3D_PT_active_tool_duplicate as AT
    if 'poll' not in AT.__dict__:                # only a poll it had when registered is called (bpy_rna)
        return
    if not hasattr(AT, _ORIG_POLL):
        setattr(AT, _ORIG_POLL, AT.__dict__['poll'])
    AT.poll = classmethod(_active_tool_poll)


def _unwrap_active_tool():
    from bl_ui.space_view3d import VIEW3D_PT_active_tool_duplicate as AT
    orig = getattr(AT, _ORIG_POLL, None)
    if orig is not None:
        AT.poll = orig
        delattr(AT, _ORIG_POLL)


def _sync_later():
    try:
        sync()
    except Exception:
        pass
    return None


@persistent
def _on_load(_):
    bpy.app.timers.register(_sync_later, first_interval=0.0)


class AC9_OT_SimPickObject(bpy.types.Operator):
    """Pick the object with the eyedropper: click it in a 3D view (Esc / right click: cancel)"""
    bl_idname = "ac9_cloth_sim.pick_object"
    bl_label = "Pick Object"
    bl_options = {'REGISTER', 'UNDO'}

    # the scene property (scene.ac9_cloth_sim) it sets. Blender's own eyedropper is drawn only in an empty object
    # field, so a field already set (the body) gets this button (user 2026-11-17)
    prop: StringProperty(default="body", options={'HIDDEN', 'SKIP_SAVE'})

    @classmethod
    def poll(cls, context):
        return context.window is not None

    def invoke(self, context, event):
        if self.prop not in {'body'}:
            return {'CANCELLED'}
        context.window.cursor_modal_set('EYEDROPPER')
        context.workspace.status_text_set(tx("Click the object in a 3D view   Esc / right click: cancel"))
        from . import say
        say.next_step(context, self, ["Click the object in a 3D view   Esc / right click: cancel"])
        context.window_manager.modal_handler_add(self)
        return {'RUNNING_MODAL'}

    def _end(self, context):
        context.window.cursor_modal_restore()
        context.workspace.status_text_set(None)
        from . import say
        say.clear(self)

    def _hit(self, context, event):
        """The object under the cursor in whichever 3D view it is over, or None."""
        for area in context.window.screen.areas:
            if area.type != 'VIEW_3D':
                continue
            region = next((r for r in area.regions if r.type == 'WINDOW'), None)
            if region is None or not (region.x <= event.mouse_x < region.x + region.width
                                      and region.y <= event.mouse_y < region.y + region.height):
                continue
            xy = (event.mouse_x - region.x, event.mouse_y - region.y)
            with context.temp_override(area=area, region=region, space_data=area.spaces.active):
                rv3d = area.spaces.active.region_3d
                o = region_2d_to_origin_3d(region, rv3d, xy)
                d = region_2d_to_vector_3d(region, rv3d, xy)
                try:
                    ok, _, _, _, ob, _ = viewport_ray_cast(bpy.context, o, d)
                except Exception:
                    ok = False
            return ob.original if ok and ob is not None else None
        return None

    def modal(self, context, event):
        if event.type in {'ESC', 'RIGHTMOUSE'} and event.value == 'PRESS':
            self._end(context)
            return {'CANCELLED'}
        if event.type == 'LEFTMOUSE' and event.value == 'PRESS':
            ob = self._hit(context, event)
            props = context.scene.ac9_cloth_sim
            ok = (ob is not None and ob.type == 'MESH' and PV.PIECE_PROP not in ob and PLACED_PROP not in ob
                  and not ob.name.startswith('AC9_') or (ob is not None and ob == props.body))
            if not ok:
                self.report({'WARNING'}, MSG.message("Not a mesh to use here: {0}", ob.name if ob else MSG.message("nothing")))
                return {'RUNNING_MODAL'}
            setattr(props, self.prop, ob)
            self._end(context)
            self.report({'INFO'}, MSG.message("{0}: {1}", self.prop.title(), ob.name))
            return {'FINISHED'}
        if event.type in {'LEFTMOUSE', 'MIDDLEMOUSE'} or event.type.startswith(('WHEEL', 'MOUSE', 'TRACKPAD')) \
                or event.type in {'LEFT_SHIFT', 'RIGHT_SHIFT', 'LEFT_CTRL', 'RIGHT_CTRL', 'LEFT_ALT', 'RIGHT_ALT'}:
            return {'PASS_THROUGH'} if event.type != 'LEFTMOUSE' else {'RUNNING_MODAL'}
        return {'RUNNING_MODAL'}


CLASSES = (AC9_OT_PatternKeyGuard, AC9_OT_SimToolHover, AC9_OT_SimToolClick, AC9_OT_SimPlacePress, AC9_OT_SimPlaceEscape, AC9_OT_SimPatternToolsSwitch,
           AC9_OT_SimPickObject)


def register():
    from . import placed_view as PLV
    for handlers, callback in ((bpy.app.handlers.depsgraph_update_post, PLV.watch_control_selection),
                               (bpy.app.handlers.load_post, PLV.clear_control_hints),
                               (bpy.app.handlers.undo_post, PLV.clear_control_hints),
                               (bpy.app.handlers.redo_post, PLV.clear_control_hints)):
        if callback not in handlers:
            handlers.append(callback)
    for c in CLASSES:
        bpy.utils.register_class(c)
    # F3 registers with the scene out of reach and a timer added then never ran (GUI probe 2026-10-14): what the
    # toolbar showed before F3 is kept over the reload. At startup and on loading a file the switch decides
    _register_tools(bool(bpy.app.driver_namespace.pop(_KEEP, False)))
    bpy.app.handlers.load_post.append(_on_load)
    bpy.app.timers.register(_sync_later, first_interval=0.0)
    _handles.append(bpy.types.SpaceView3D.draw_handler_add(_draw_hint, (), 'WINDOW', 'POST_PIXEL'))
    from . import say
    say.problem('pattern mismatch', _mismatch_problem)
    say.problem('guide edit', _guide_edit_problem)
    try:
        _wrap_toolbar()
    except Exception:                     # Blender's toolbar code changed: the whole toolbar everywhere
        pass
    try:
        _wrap_active_tool()
    except Exception:                     # Blender's panel changed: shown as before
        pass


def unregister():
    from . import placed_view as PLV
    for handlers, callback in ((bpy.app.handlers.depsgraph_update_post, PLV.watch_control_selection),
                               (bpy.app.handlers.load_post, PLV.clear_control_hints),
                               (bpy.app.handlers.undo_post, PLV.clear_control_hints),
                               (bpy.app.handlers.redo_post, PLV.clear_control_hints)):
        for fn in list(handlers):
            if getattr(fn, '__module__', '') == PLV.__name__ and getattr(fn, '__name__', '') == callback.__name__:
                handlers.remove(fn)
    PLV.clear_control_hints()
    try:
        _unwrap_toolbar()
    except Exception:
        pass
    try:
        _unwrap_active_tool()
    except Exception:
        pass
    _cut['cls'] = None
    for h in _handles:
        try:
            bpy.types.SpaceView3D.draw_handler_remove(h, 'WINDOW')
        except Exception:
            pass
    _handles.clear()
    if _on_load in bpy.app.handlers.load_post:
        bpy.app.handlers.load_post.remove(_on_load)
    if bpy.app.timers.is_registered(_sync_later):
        bpy.app.timers.unregister(_sync_later)
    bpy.app.driver_namespace[_KEEP] = any(c.bl_idname in ALL_TOOL_IDS for c in _registered)
    _unregister_tools()
    for c in reversed(CLASSES):
        bpy.utils.unregister_class(c)
