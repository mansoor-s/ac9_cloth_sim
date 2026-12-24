# SPDX-License-Identifier: GPL-3.0-or-later
"""Painted pins: paint where the garment is held with Blender's Weight Paint, and Simulate holds it
there with soft springs (core/pin_field.py).

One record of the pins, on the pattern's side: a list kept on the garment's spec Text as an ID property (STORE_PROP),
never in the spec's body (so it is no pattern edit: no 3D Follows Edits, no shape fingerprint). Each pin has an id of
its own (not its softness: a later Gizmo moves one pin at a time), a name, a softness and a field per piece (the
weights on the piece's 2D layout, pin_field.capture). A Simulate reads only this record.

Painting opens the record onto one surface and folds it back: the canvas, a throwaway mesh made at the press from
what each piece shows (its part of the dressed garment, or its placed object; a pair's Mirror side as vertices of its
own, so each side paints on its own and a stroke crosses seams), laid as the pattern in the pattern view. The same
canvas before and after a Simulate (user 2026-12-11: no painting on the garment itself). While the canvas is there
it is the truth of the paint; fold() brings the record up to date from it, inside an operation only (the press, a
Simulate, a whole-piece move), and only for the pieces whose paint changed. Leaving Weight Paint any other way (Tab,
the mode menu) only puts the view back. A file saved while painting opens painting on (user 2026-12-10)."""
import json

import bpy
import numpy as np

from .i18n import tip, tx
from .core import pin_field as PF

GROUP = "AC9 Pin"
STORE_PROP = 'ac9_pins'                   # on the spec Text: JSON [{'id', 'name', 'sink', 'fields': {piece: field}}]
                                          # ('on': False: resting; 'hold': False: it only moves the cloth, in Live)
CANVAS_PROP = 'ac9_pin_canvas'            # on the canvas object: JSON {'names', 'mode', 'hidden', 'overlay'}
PIECE_ATTR = 'ac9_canvas_piece'           # canvas vertices: the piece (index into names)
CANVAS_COLL = 'AC9_PinCanvas'              # the canvas's own collection: shown only in the views it is laid out for
OPEN_ATTR = 'ac9_pin_open_'               # canvas vertices: each pin's weights when opened (+ the pin's id)
# marks of the files before 12/11 (painting on the garment itself), only cleaned away
LEGACY_PAINTING, LEGACY_SEEN, LEGACY_ZERO = 'ac9_pin_painting', 'ac9_pin_seen', 'ac9_pin_zero_was'
OWNER_PROP = 'ac9_pin_owner'              # on the canvas: the spec Text of the garment it was made for (its record)
LIFT = 0.0005                             # the 2D canvas over the pattern's own faces (m, along the layout's z)


def _spec(context=None):
    from . import store
    return store.get(context or bpy.context)[0]


def _text(context=None):
    from . import store
    return store.text(context or bpy.context)


# -- the record -----------------------------------------------------------------------------------------------------

def owner_text(ob, context=None):
    """The spec Text whose record the canvas's paint belongs to (a garment switched while painting must not take
    another garment's paint), else the current garment's."""
    t = ob.get(OWNER_PROP) if ob is not None else None
    return t if isinstance(t, bpy.types.Text) else _text(context)


def load(context=None, text=None):
    t = text if text is not None else _text(context)
    if t is None:
        return []
    try:
        pins = json.loads(t.get(STORE_PROP) or '[]')
    except ValueError:
        return []
    return [p for p in pins if isinstance(p, dict) and p.get('id')]


def save(context, pins, text=None):
    """The record written. A pin with nothing painted is kept (a named pin made with New does not go by itself)."""
    t = text if text is not None else _text(context)
    if t is None:
        return
    if pins:
        t[STORE_PROP] = json.dumps(pins)
    else:
        t.pop(STORE_PROP, None)


def has_pins(context=None, resting=False):
    """Any pin painted (in the record, or a canvas there: it may hold paint not yet folded in), or the marks of a
    file from before 12/11 left to clean away. resting: a resting pin counts, and one that only moves the cloth (Live:
    it can be switched on, or taken in hand)."""
    if (any(p.get('fields') and (resting or holds(p)) for p in load(context))
            or canvas_object(context) is not None):
        return True
    scene = getattr(context or bpy.context, 'scene', None)
    return scene is not None and (LEGACY_ZERO in scene or any(
        LEGACY_PAINTING in o or (o.type == 'MESH' and groups(o)) for o in scene.objects))


NEW_NAME = "Pin"                          # a new pin's name: "Pin 3" (an old file's "AC9 Pin 1" stays as it is)
ACTIVE_PROP = 'ac9_pin_active'            # on the Scene: the id of the pin chosen in the list (not while painting)


def pin_by_id(pins, pid):
    return next((p for p in pins if p.get('id') == pid), None) if pid else None


def unique_name(pins, name, skip=None):
    """name, else name.001, .002 ... : no two pins share a name (the run log and the canvas's groups go by it)."""
    name = (name or '').strip()[:60] or NEW_NAME
    have = {p.get('name') for p in pins if p is not skip}
    if name not in have:
        return name
    k = 1
    while f"{name}.{k:03d}" in have:
        k += 1
    return f"{name}.{k:03d}"


def _id_number(p):
    s = str(p.get('id', ''))
    return int(s[4:]) if s.startswith('pin-') and s[4:].isdigit() else 0


def holds(p):
    """Does the pin keep the cloth in its place with nobody there to take it in hand?"""
    return p.get('on', True) and p.get('hold', True)


def new_pin(pins, name=None, sink=None):
    """A new empty pin added at the end of pins, its id one past the largest. (Removing a pin takes its opening
    weights off the canvas in the same step, so a last id taken again finds nothing of the old pin.)"""
    k = max((_id_number(p) for p in pins), default=0) + 1
    p = {'id': f"pin-{k}", 'name': unique_name(pins, name or f"{NEW_NAME} {k}"),
         'sink': sink or PF.DEFAULT_SINK, 'fields': {}}
    pins.append(p)
    return p


def follow_layout(context, rigid, sources=None):
    """Pieces moved whole in the layout (Whole Pieces' G / R, the placed objects' layout points follow alike in
    placed_view.follow_layout): the pins' fields on them moved the same, new = R @ old + t. A piece made from another
    (a cut: sources new -> the piece it came from) takes that piece's fields too: they are in pattern coordinates, so
    each half keeps the paint that lies on it. Returns the pieces changed."""
    import copy
    if canvas_object(context) is not None:        # its layout points are the old ones: folded in and gone first
        stop(context)
    pins = load(context)
    moved = set()
    for new, src in (sources or {}).items():
        for p in pins:
            fields = p.get('fields') or {}
            if new != src and src in fields and new not in fields:
                fields[new] = copy.deepcopy(fields[src])
                moved.add(new)
    for n, r in (rigid or {}).items():
        if callable(r):
            continue                                    # a map new -> old (a dart's turned part): not invertible here
        R, t = (np.asarray(x, float) for x in r)
        if np.allclose(R, np.eye(2)) and np.allclose(t, 0.):
            continue
        for p in pins:
            f = (p.get('fields') or {}).get(n)
            if f and f.get('pts'):
                P = np.asarray(f['pts'], float)
                f['pts'] = (P @ R.T + t).round(4).tolist()
                moved.add(n)
    _garment_moves(context, rigid)
    if moved:
        save(context, pins)
    return sorted(moved)


MOVES_PROP = 'ac9_pin_flat_moves'          # on the dressed garment's mesh: the whole-piece moves since it was made


def _garment_moves(context, rigid):
    """The dressed garment's layout points are those of the run that made it: the whole-piece moves since then are
    kept on its mesh (a new run's mesh starts without them), so paint on it lands where the piece is now."""
    g = _garment(context)
    if g is None or g.type != 'MESH':
        return
    try:
        moves = json.loads(g.data.get(MOVES_PROP, '{}'))
    except ValueError:
        moves = {}
    for n, r in (rigid or {}).items():
        if callable(r):
            continue
        R, t = (np.asarray(x, float) for x in r)
        if np.allclose(R, np.eye(2)) and np.allclose(t, 0.):
            continue
        R0, t0 = (np.asarray(x, float) for x in moves.get(n, (np.eye(2), np.zeros(2))))
        moves[n] = [(R @ R0).tolist(), (R @ t0 + t).tolist()]
    if moves:
        g.data[MOVES_PROP] = json.dumps(moves)


def _moved_flat(g, name, fl):
    try:
        m = json.loads(g.data.get(MOVES_PROP, '{}')).get(name)
    except ValueError:
        m = None
    if not m:
        return fl
    R, t = (np.asarray(x, float) for x in m)
    return fl @ R.T + t



# -- meshes ---------------------------------------------------------------------------------------------------------

def mesh_arrays(ob):
    """(flat (n,2) mm, piece of each vertex (n,), triangles (m,3), piece names) of a garment mesh made by the add-on
    or of the canvas, or None (no layout on it)."""
    if ob.mode == 'EDIT':
        ob.update_from_editmode()                   # Tab on the canvas: the mesh is in Edit Mode's copy
    me = ob.data
    if CANVAS_PROP in ob:
        from .placed_view import FLAT_ATTR          # the canvas keeps the layout point as the placed pieces do
        n = len(me.vertices)
        fl = np.empty(n * 2)
        me.attributes[FLAT_ATTR].data.foreach_get('vector', fl)
        pc = np.empty(n, np.int32)
        me.attributes[PIECE_ATTR].data.foreach_get('value', pc)
        F = np.empty(len(me.polygons) * 3, np.int32)
        me.polygons.foreach_get('vertices', F)
        return fl.reshape(-1, 2), pc.astype(np.int64), F.reshape(-1, 3), _info(ob)['names']
    uv = me.uv_layers.get('UVMap')
    att = me.attributes.get('ac9_piece')
    names = ob.get('ac9_piece_names')
    if uv is None or att is None or not names or any(len(p.vertices) != 3 for p in me.polygons):
        return None
    n = len(me.vertices)
    lv = np.empty(len(me.loops), np.int32)
    me.loops.foreach_get('vertex_index', lv)
    luv = np.empty(len(me.loops) * 2, np.float32)
    uv.data.foreach_get('uv', luv)
    flat = np.zeros((n, 2))
    flat[lv] = luv.reshape(-1, 2) * 1000.0
    F = np.empty(len(me.polygons) * 3, np.int32)
    me.polygons.foreach_get('vertices', F)
    F = F.reshape(-1, 3)
    fp = np.empty(len(me.polygons), np.int32)
    att.data.foreach_get('value', fp)
    piece = np.zeros(n, np.int64)
    piece[F.ravel()] = np.repeat(fp, 3)
    return flat, piece, F, json.loads(names)


def groups(ob):
    return [g for g in ob.vertex_groups if g.name.startswith(GROUP)] if ob is not None else []


def _all_weights(ob):
    """{group index: weights (n,)} of every vertex group of ob, in one pass over the vertices."""
    n = len(ob.data.vertices)
    out = {g.index: np.zeros(n) for g in ob.vertex_groups}
    for v in ob.data.vertices:
        for e in v.groups:
            w = out.get(e.group)
            if w is not None:
                w[v.index] = e.weight
    return out


def _weights(ob, g):
    return _all_weights(ob).get(g.index, np.zeros(len(ob.data.vertices)))


def _canvas_groups(ob, pins=None):
    """{pin id: its vertex group's name} on the canvas. A canvas from before the map (a file saved while painting)
    matched by name."""
    m = _info(ob).get('groups')
    if isinstance(m, dict):
        return dict(m)
    if pins is None:
        pins = load(text=owner_text(ob))
    return {p['id']: p['name'] for p in pins if ob.vertex_groups.get(p['name']) is not None}


def _set_canvas_groups(ob, m):
    info = _info(ob)
    info['groups'] = m
    _set_info(ob, info)


def _paint_group(ob, p, flat=None, piece=None, names=None):
    """p's paint as its own vertex group on the canvas (made or replaced, named as the pin), in the map."""
    m = _canvas_groups(ob)
    old = ob.vertex_groups.get(m.get(p['id'], '\0'))
    if old is not None:
        ob.vertex_groups.remove(old)
    g = ob.vertex_groups.new(name=p['name'])
    if p.get('fields') and flat is not None:
        w = PF.resolve(p['fields'], flat, piece, names)
        for v in np.nonzero(w > 0)[0]:
            g.add([int(v)], float(w[v]), 'REPLACE')
    m[p['id']] = g.name
    _set_canvas_groups(ob, m)
    return g


def _show(ob, pins, active=None):
    """The record's pins as vertex groups on ob (made or replaced); the group of `active` made the active one."""
    arr = mesh_arrays(ob)
    if arr is None:
        return None
    flat, piece, F, names = arr
    _set_canvas_groups(ob, {})
    act = None
    for p in pins:
        g = _paint_group(ob, p, flat, piece, names)
        if active is not None and p['id'] == active['id']:
            act = g
    if act is not None:
        ob.vertex_groups.active_index = act.index
    return act


def _canvas_active(ob):
    """The id of the pin whose group is the canvas's active one (the brush paints it), or ''."""
    g = ob.vertex_groups.active if ob is not None else None
    if g is None:
        return ''
    return next((pid for pid, name in _canvas_groups(ob).items() if name == g.name), '')


def record_text(context=None):
    """The Text whose pins the list shows and edits: while a canvas is there its owner's (a garment switched while
    painting must not have its pins shown or changed in place of the painted one's), else the current garment's."""
    c = canvas_object(context)
    return owner_text(c, context) if c is not None else _text(context)


def shown_pins(context=None):
    return load(context, record_text(context))


def active_id(context=None):
    """The pin chosen now: while a canvas is there its active group (Blender's own pick of a group follows), else
    the one chosen in the list, else the last pin; '' when there is no pin."""
    context = context or bpy.context
    pins = shown_pins(context)
    c = canvas_object(context)
    pid = _canvas_active(c) if c is not None else ''
    if not pin_by_id(pins, pid):
        pid = getattr(getattr(context, 'scene', None), ACTIVE_PROP, '')
    if not pin_by_id(pins, pid):
        pid = pins[-1]['id'] if pins else ''
    return pid


def set_active(context, pid):
    """pid the chosen pin: in the list, and on the canvas the group the brush paints. Writes no record (a press on a
    row is no undo step: the Scene's string and the canvas's active group only)."""
    setattr(context.scene, ACTIVE_PROP, pid or '')
    c = canvas_object(context)
    if c is not None:
        g = c.vertex_groups.get(_canvas_groups(c).get(pid, '\0'))
        if g is not None:
            c.vertex_groups.active_index = g.index


# -- the canvas -----------------------------------------------------------------------------------------------------
# The one surface pins are painted on, before and after a Simulate alike: a throwaway mesh made at the press from what
# each piece shows (display_state: the dressed garment's part of it, or its placed object; laid as the pattern in the
# pattern view). While it is there it is the truth (as the garment's mesh on screen is): the record is brought up to
# date from it only by fold(), only inside an operation, and only for the pieces whose paint changed since it was
# opened. A timer and the save/load/undo handlers never write the record: they only show or put back the view.

def _info(ob):
    try:
        return json.loads(ob[CANVAS_PROP])
    except (KeyError, ValueError, TypeError):
        return {'names': []}


def _set_info(ob, info):
    ob[CANVAS_PROP] = json.dumps(info)


def canvas_object(context=None):
    context = context or bpy.context
    scene = getattr(context, 'scene', None)
    if scene is None:
        return None
    return next((o for o in scene.objects if CANVAS_PROP in o and o.type == 'MESH'), None)


def placed_objects(spec):
    """The placed pieces' mesh objects of spec (a mirrored pair is one object), each once."""
    from . import placed_view as PV
    out = []
    for ob in PV.objects(spec).values() if spec is not None else ():
        if ob.type == 'MESH' and ob not in out:
            out.append(ob)
    return out


def _from_placed(context, spec, want):
    """Chunks (name, world points, layout points, triangles) of the placed pieces named in `want`, a pair's Mirror
    side as a chunk of its own (its Mirror evaluated alone: the thickness doubles the vertices). Notes for the
    pieces that could not be taken."""
    from . import placed_view as PV
    from .core import spec as S
    ol = {q['name']: S.Outline(q) for q in spec['pieces']}
    out, notes = [], []
    for ob in placed_objects(spec):
        me = ob.data
        lead, twin = ob.get(PV.PROP), ob.get(PV.TWIN_PROP) or ''
        if (lead not in want and twin not in want) or PV.FLAT_ATTR not in me.attributes:
            continue
        n = len(me.vertices)
        co = np.empty(n * 3)
        me.vertices.foreach_get('co', co)
        M = np.array(ob.matrix_world)
        W = co.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]
        fl = np.empty(n * 2)
        me.attributes[PV.FLAT_ATTR].data.foreach_get('vector', fl)
        fl = fl.reshape(-1, 2)
        me.calc_loop_triangles()
        tri = np.empty(len(me.loop_triangles) * 3, np.int32)
        me.loop_triangles.foreach_get('vertices', tri)
        tri = tri.reshape(-1, 3)
        if lead in want:
            out.append((lead, W, fl, tri))
        if twin and twin in want and lead in ol and twin in ol:
            off = [m for m in ob.modifiers if m.type != 'MIRROR' and m.show_viewport]
            for m in off:
                m.show_viewport = False
            try:
                dg = context.evaluated_depsgraph_get()
                dg.update()
                ev = ob.evaluated_get(dg)
                em = ev.to_mesh()
                if len(em.vertices) == 2 * n:
                    ec = np.empty(2 * n * 3)
                    em.vertices.foreach_get('co', ec)
                    WT = ec.reshape(-1, 3)[n:] @ M[:3, :3].T + M[:3, 3]
                    out.append((twin, WT, PV.mirror_flat(fl, ol[lead].B, ol[twin].B, ol[lead].plane), tri[:, ::-1]))
                else:
                    notes.append(twin)
                ev.to_mesh_clear()
            finally:
                for m in off:
                    m.show_viewport = True
    return out, notes


DEFORM_ONLY = {'MESH_CACHE', 'MESH_SEQUENCE_CACHE', 'ARMATURE'}


def _from_garment(context, g, want):
    """Chunks of the dressed garment's pieces named in `want`, at the shape the view shows (the garment's frames
    played by its deforming modifiers; the others, which add or remove vertices, off while it is read)."""
    arr = mesh_arrays(g)
    if arr is None:
        return []
    flat, piece, F, names = arr
    n = len(g.data.vertices)
    co = np.empty(n * 3)
    g.data.vertices.foreach_get('co', co)
    co = co.reshape(-1, 3)
    off = [m for m in g.modifiers if m.type not in DEFORM_ONLY and m.show_viewport]
    if any(m.show_viewport for m in g.modifiers if m.type in DEFORM_ONLY):
        for m in off:
            m.show_viewport = False
        try:
            dg = context.evaluated_depsgraph_get()
            dg.update()
            ev = g.evaluated_get(dg)
            em = ev.to_mesh()
            if len(em.vertices) == n:
                ec = np.empty(n * 3)
                em.vertices.foreach_get('co', ec)
                co = ec.reshape(-1, 3)
            ev.to_mesh_clear()
        finally:
            for m in off:
                m.show_viewport = True
    M = np.array(g.matrix_world)
    W = co @ M[:3, :3].T + M[:3, 3]
    out = []
    for k, name in enumerate(names):
        if name not in want:
            continue
        vs = np.nonzero(piece == k)[0]
        tri = F[(piece[F] == k).all(1)]
        re = -np.ones(n, np.int64)
        re[vs] = np.arange(len(vs))
        out.append((name, W[vs], _moved_flat(g, name, flat[vs]), re[tri]))
    return out


def _garment(context):
    from . import dress as DR
    spec = _spec(context)
    return DR.garment(spec, context) if spec is not None else None


def _sources(context, spec, flat_layout):
    """Which pieces go on the canvas from where: {name: 'result' | 'placed'}. In the 3D view what each piece shows
    (display_state's source: its part of the dressed garment, or its placed object; hidden pieces are left out); in
    the pattern view every piece, from its placed object, else from the garment."""
    from . import display_state as DS
    g = _garment(context)
    placed = {}
    from . import placed_view as PV
    for ob in placed_objects(spec):
        for k in (ob.get(PV.PROP), ob.get(PV.TWIN_PROP)):
            if k:
                placed[k] = ob
    held = set(mesh_arrays(g)[3]) if g is not None and mesh_arrays(g) is not None else set()
    if flat_layout:
        return {pc['name']: ('placed' if pc['name'] in placed else 'result')
                for pc in spec['pieces'] if pc['name'] in placed or pc['name'] in held}
    shown = DS.snapshot(spec, g) if g is not None else {}
    sp = _view_3d(context)                # seen as in a 3D view: the button is pressed from the pattern view's sidebar

    def seen(ob):
        return ob.visible_get(viewport=sp) if sp is not None else ob.visible_get()
    out = {}
    for pc in spec['pieces']:
        n = pc['name']
        src = shown.get(n, {}).get('source') if shown else ('placed' if n in placed else None)
        if src == 'result' and n in held and seen(g):
            out[n] = 'result'
        elif src == 'placed' and n in placed and seen(placed[n]):
            out[n] = 'placed'
    return out


def _view_3d(context):
    """The 3D view (not the pattern view) to read what is shown in: the one pressed in, else the largest one open."""
    sp = context.space_data
    if sp is not None and sp.type == 'VIEW_3D' and sp.region_3d is not None and not sp.region_3d.lock_rotation:
        return sp
    best = None
    for a in context.window.screen.areas if context.window is not None else ():
        s = a.spaces.active if a.type == 'VIEW_3D' else None
        if s is not None and s.region_3d is not None and not s.region_3d.lock_rotation:
            if best is None or a.width * a.height > best[0]:
                best = (a.width * a.height, s)
    return best[1] if best else None


def make_canvas(context, flat_layout):
    """The canvas (see above) and what it covers hidden; (None, notes) when there is nothing to paint on."""
    from . import pattern_view as PTV
    from . import placed_view as PV
    spec = _spec(context)
    if spec is None:
        return None, []
    src = _sources(context, spec, flat_layout)
    chunks, notes = _from_placed(context, spec, {n for n, s in src.items() if s == 'placed'})
    g = _garment(context)
    dressed = {n for n, s in src.items() if s == 'result'}
    if dressed and g is not None:
        chunks += _from_garment(context, g, dressed)
    if not chunks:
        return None, notes
    order = {pc['name']: i for i, pc in enumerate(spec['pieces'])}
    chunks.sort(key=lambda c: order.get(c[0], 1 << 30))
    P, FL, PC, T, names, base = [], [], [], [], [], 0
    for name, W, fl, tri in chunks:
        names.append(name)
        P.append(W)
        FL.append(fl)
        PC.append(np.full(len(W), len(names) - 1))
        T.append(tri + base)
        base += len(W)
    P, FL, PC, T = np.concatenate(P), np.concatenate(FL), np.concatenate(PC), np.concatenate(T)
    if flat_layout:
        emp = PTV.layout_empty(context)
        E = np.array(emp.matrix_world) if emp is not None else np.eye(4)
        L = np.c_[FL / 1000.0, np.full(len(FL), LIFT)]
        P = L @ E[:3, :3].T + E[:3, 3]
    me = bpy.data.meshes.new('AC9_PinCanvas')
    me.from_pydata(P.tolist(), [], T.tolist())
    me.update()
    me.attributes.new(PV.FLAT_ATTR, 'FLOAT2', 'POINT').data.foreach_set('vector', FL.ravel())
    me.attributes.new(PIECE_ATTR, 'INT', 'POINT').data.foreach_set('value', PC.astype(np.int32))
    ob = bpy.data.objects.new('AC9_PinCanvas', me)
    # a collection of its own, shown only in the views it is laid out for (an object under the Scene Collection shows
    # in every view; the pattern collection is hidden for the whole view layer, its objects cannot be made active)
    coll = bpy.data.collections.get(CANVAS_COLL)
    if coll is None:
        coll = bpy.data.collections.new(CANVAS_COLL)
    if coll not in context.scene.collection.children_recursive:
        context.scene.collection.children.link(coll)
    coll.objects.link(ob)
    if flat_layout:
        pcoll = bpy.data.collections.get(PTV.COLL_NAME)
        cover = [o.name for o in (pcoll.objects if pcoll is not None else ()) if o.type == 'MESH']
    else:
        cover = [o.name for o in placed_objects(spec)] + ([g.name] if g is not None else [])
    _set_info(ob, {'names': names, 'mode': '2d' if flat_layout else '3d', 'cover': cover, 'dressed': sorted(dressed),
                   'state': 'painting'})
    ob[OWNER_PROP] = _text(context)
    return ob, notes


def _canvas_views(context, flat_layout):
    """In the Work Screen's views (Local Collections), the canvas's collection shown in the pattern views for a 2D
    canvas and in the other 3D views for a 3D one (a view's own visibility: no data made or freed)."""
    from . import view_setup
    coll = bpy.data.collections.get(CANVAS_COLL)
    if coll is None:
        return
    for win in context.window_manager.windows:
        if win.scene != context.scene:
            continue
        for area in win.screen.areas:
            sp = area.spaces.active if area.type == 'VIEW_3D' else None
            if sp is None or not sp.use_local_collections or sp.region_3d is None:
                continue
            reg = next((r for r in area.regions if r.type == 'WINDOW'), None)
            if reg is None:
                continue
            want = bool(sp.region_3d.lock_rotation) == bool(flat_layout)
            with context.temp_override(window=win, area=area, region=reg):
                layers = view_setup._layers(bpy.context)
                item = next(((i, n) for i, n in enumerate(layers) if n.collection == coll), None)
                if item is not None and item[1].visible_get() != want:
                    bpy.ops.object.hide_collection(collection_index=item[0], toggle=True, extend=False)


def _pattern_views(context):
    for win in context.window_manager.windows:
        for a in win.screen.areas:
            sp = a.spaces.active if a.type == 'VIEW_3D' else None
            if sp is not None and sp.region_3d.lock_rotation and sp.use_local_collections:
                yield sp


def _overlays(context, on):
    """The pattern view keeps Blender's overlays off (the add-on draws its own); the paint's colors are one of them.
    Nothing is kept of the views (a file opened or an area closed frees them): set again in every pattern view."""
    for sp in _pattern_views(context):
        sp.overlay.show_overlays = on


_ZERO = {}


def view_on(context, ob):
    """The screen set for painting on the canvas: what it covers hidden (the user's own hiding kept to give back),
    the canvas shown in its own views, the pattern view's overlays on for a 2D one, the part with no pin blue (the
    Zero Weights display put to None). The same call at the press, after an undo / redo and when a file opens: it
    makes and frees no data. All it keeps is in the canvas's one record."""
    info = _info(ob)
    hidden = info.get('hidden')
    if hidden is None:
        hidden = {}
        for name in info.get('cover', []):
            o = bpy.data.objects.get(name)
            if o is not None and o.name in context.view_layer.objects:
                hidden[name] = bool(o.hide_get())
        info['hidden'] = hidden
    for name in hidden:
        o = bpy.data.objects.get(name)
        if o is not None and o.name in context.view_layer.objects:
            o.hide_set(True)
    ts = context.scene.tool_settings
    if 'zero_was' not in info:
        info['zero_was'] = ts.vertex_group_user
    if ts.vertex_group_user != 'NONE':
        _ZERO['was'] = ts.vertex_group_user        # tool settings are not undone: kept here too for an undo past the end
    ts.vertex_group_user = 'NONE'
    info['state'] = 'painting'
    _set_info(ob, info)
    ob.hide_set(False)
    _canvas_views(context, info.get('mode') == '2d')
    if info.get('mode') == '2d':
        _overlays(context, True)
    _start_watch()


def view_off(context, ob):
    """The screen put back from painting: the objects the canvas covered shown as they were, the overlays and the
    Zero Weights display put back, the canvas hidden (it stays, the truth of the paint, until the next press or
    Simulate folds it into the record). No data made or freed, the record not written: safe from a timer."""
    info = _info(ob)
    for name, was in (info.pop('hidden', None) or {}).items():
        o = bpy.data.objects.get(name)
        if o is not None and o.name in context.view_layer.objects:
            o.hide_set(was)
    if 'zero_was' in info:
        try:
            context.scene.tool_settings.vertex_group_user = info['zero_was']
        except (TypeError, ValueError):
            pass
        del info['zero_was']
    _ZERO.pop('was', None)
    info['state'] = 'left'
    _set_info(ob, info)
    if info.get('mode') == '2d':
        _overlays(context, False)
    ob.hide_set(True)


# -- the record from the canvas: the one way in ----------------------------------------------------------------------

def _open_attr(pin):
    return OPEN_ATTR + pin['id']


def mark_open(ob, pins):
    """The weights each pin was opened with, kept on the canvas (an attribute: it goes with the mesh through undo
    and a save), so fold() can tell which pieces were painted."""
    me = ob.data
    m = _canvas_groups(ob, pins)
    W = _all_weights(ob)
    for p in pins:
        g = ob.vertex_groups.get(m.get(p['id'], '\0'))
        w = W.get(g.index) if g is not None else None
        w = w if w is not None else np.zeros(len(me.vertices))
        a = me.attributes.get(_open_attr(p)) or me.attributes.new(_open_attr(p), 'FLOAT', 'POINT')
        a.data.foreach_set('value', w.astype(np.float32))


def fold(context, ob=None, write=True):
    """The canvas's paint into its record: for each pin, only the pieces whose weights changed since it was opened
    get their field made again (the others keep theirs, untouched by the trip through the mesh). Returns the pins.
    With write, inside an operation only: the record written and the canvas's opening weights brought up to date."""
    ob = ob or canvas_object(context)
    if ob is None:
        return load(context)
    t = owner_text(ob, context)
    pins = load(context, t)
    arr = mesh_arrays(ob)
    if arr is None:
        return pins
    flat, piece, F, names = arr
    me = ob.data
    W = None
    for pid, gname in _canvas_groups(ob, pins).items():
        p, g = pin_by_id(pins, pid), ob.vertex_groups.get(gname)
        if p is None or g is None:
            continue
        if W is None:
            W = _all_weights(ob)
        w = W[g.index]
        a = me.attributes.get(_open_attr(p))
        w0 = np.zeros(len(w))
        if a is not None and len(a.data) == len(w):
            a.data.foreach_get('value', w0)
        changed = {names[int(k)] for k in np.unique(piece[np.abs(w - w0) > 1e-6])}
        if not changed:
            continue
        cap = PF.capture(flat, piece, F, w, names)
        fields = {k: v for k, v in (p.get('fields') or {}).items() if k not in changed}
        fields.update({k: v for k, v in cap.items() if k in changed})
        p['fields'] = fields
        if write and a is not None:
            a.data.foreach_set('value', w.astype(np.float32))
    if write:
        save(context, pins, t)
    return pins


def remove_canvas(context, keep_paint=True):
    """The canvas folded into its record (unless keep_paint is False: Remove All Pins) and removed, the view put
    back (an operation only: it frees data)."""
    ob = canvas_object(context)
    if ob is None:
        return
    if keep_paint:
        fold(context, ob)                         # empty pins kept (a pin made with New and not painted yet)
        pid = _canvas_active(ob)
        if pid:
            setattr(context.scene, ACTIVE_PROP, pid)  # the pin painted last stays the chosen one
    if context.view_layer.objects.active is ob and context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    view_off(context, ob)
    me = ob.data
    bpy.data.objects.remove(ob, do_unlink=True)
    if me.users == 0:
        bpy.data.meshes.remove(me)
    coll = bpy.data.collections.get(CANVAS_COLL)
    if coll is not None and not coll.all_objects:
        bpy.data.collections.remove(coll)
    from . import display_state
    spec = _spec(context)
    if spec is not None:
        display_state.apply(context, spec)


def clean_legacy(context):
    """Files from before the canvas was the one surface (12/11): a garment marked as painted gets its locks, thickness
    and face mask back; the pin groups left on garments and placed pieces, and the old marks, go. Their paint is
    not read (the user: old pins are painted again)."""
    import base64
    scene = context.scene
    for ob in list(scene.objects):
        keep = ob.get(LEGACY_PAINTING)
        if keep is not None:
            try:
                keep = json.loads(keep)
            except ValueError:
                keep = {}
            for name, was in keep.get('locks', {}).items():
                g = ob.vertex_groups.get(name)
                if g is not None:
                    g.lock_weight = was
            for name, was in keep.get('mods', {}).items():
                m = ob.modifiers.get(name)
                if m is not None:
                    m.show_viewport = was
            m = keep.get('mask')
            if m and ob.type == 'MESH':
                me = ob.data
                unbits = lambda s, n: np.unpackbits(np.frombuffer(base64.b64decode(s), np.uint8))[:n].astype(bool)
                try:
                    me.polygons.foreach_set('select', unbits(m['faces'], len(me.polygons)))
                    me.vertices.foreach_set('select', unbits(m['verts'], len(me.vertices)))
                except (ValueError, KeyError, RuntimeError):
                    pass
                me.use_paint_mask = m.get('use', False)
                me.use_paint_mask_vertex = m.get('use_vertex', False)
            del ob[LEGACY_PAINTING]
        ob.pop(LEGACY_SEEN, None)
        if CANVAS_PROP not in ob and ob.type == 'MESH':
            for g in groups(ob):
                ob.vertex_groups.remove(g)
    if LEGACY_ZERO in scene:
        try:
            scene.tool_settings.vertex_group_user = scene[LEGACY_ZERO]
        except (TypeError, ValueError):
            pass
        del scene[LEGACY_ZERO]


# -- painting on and off ----------------------------------------------------------------------------------------------

def painted_object(context):
    """The canvas when pins are being painted on it now, or None."""
    ob = context.view_layer.objects.active if context.view_layer else None
    if ob is None or context.mode != 'PAINT_WEIGHT':
        return None
    return ob if CANVAS_PROP in ob else None


def stop(context):
    """Painting ends here (an operation): the canvas folded into the record and removed, the view put back."""
    remove_canvas(context)
    if context.mode == 'PAINT_WEIGHT':
        bpy.ops.object.mode_set(mode='OBJECT')


def _watch():
    """Leaving Weight Paint any other way (Tab, the mode menu): the view put back. The record is not written here (a
    timer has no undo step): the canvas stays, hidden, as the truth of the paint until the next press or Simulate."""
    try:
        context = bpy.context
        if painted_object(context) is not None:
            return 0.5
        c = canvas_object(context)
        if c is None or _info(c).get('state') != 'painting':
            return None
        if context.view_layer.objects.active is c and context.mode != 'OBJECT':
            # Tab from Weight Paint goes to Edit Mode: painting pins ends in Object Mode (an operator from a timer:
            # no undo step of its own; it makes and frees no data)
            win = next((w for w in context.window_manager.windows if w.scene == context.scene), None)
            try:
                with context.temp_override(window=win, active_object=c, object=c):
                    bpy.ops.object.mode_set(mode='OBJECT')
            except Exception as e:
                print("AC9 Cloth Sim: painted pins: Object Mode not set back:", e)
        view_off(context, c)
    except Exception as e:
        print("AC9 Cloth Sim: painted pins: the view not put back after leaving Weight Paint:", e)
    return None


def _start_watch():
    if not bpy.app.timers.is_registered(_watch):
        bpy.app.timers.register(_watch, first_interval=0.5)


@bpy.app.handlers.persistent
def _on_load(*_):
    """A file opened, an undo or a redo: the screen made to match the canvas's state (painting on, or put back). A
    file saved while painting opens painting on (user 2026-12-10)."""
    try:
        context = bpy.context
        c = canvas_object(context)
        if c is None:
            # an undo / redo past the press or the end: no canvas, the Zero Weights display (not undone) put back
            if 'was' in _ZERO and context.scene.tool_settings.vertex_group_user == 'NONE':
                context.scene.tool_settings.vertex_group_user = _ZERO.pop('was')
            _overlays(context, False)
            return
        if painted_object(context) is c:
            view_on(context, c)
        elif _info(c).get('state') == 'painting':
            view_off(context, c)
    except Exception:
        pass


# -- a Simulate -------------------------------------------------------------------------------------------------------

def before_run(context):
    """At a Simulate's press (an operation): painting ends and a canvas goes, folded into the record."""
    try:
        if canvas_object(context) is not None:
            stop(context)
    except Exception as e:                          # never in a run's way
        print("AC9 Cloth Sim: painted pins not closed before the run:", e)


def run_pins(ob, names, flat, fp, F, resting=False):
    """The cfg 'pins' of a run on these arrays (the run's own mesh: flat mm, face pieces, triangles) from the record
    (and a canvas still there, read without writing), and notes for the report. resting (Live): a resting pin is
    handed in too, marked "rest" (held at no stiffness until switched on, pin_live.sync_rest), and one that only moves the
    cloth, marked "free"."""
    pins = fold(bpy.context, write=False)
    if not pins:
        return [], []
    piece = np.zeros(len(flat), np.int64)
    piece[np.asarray(F).ravel()] = np.repeat(np.asarray(fp), 3)
    out, notes = [], []
    for p in pins:
        if not p.get('fields') or not (resting or holds(p)):
            continue
        w = PF.resolve(p['fields'], flat, piece, names)
        v = np.nonzero(w > 0)[0]
        gone = PF.missing(p.get('fields') or {}, names)
        if gone:
            notes.append(f"pin {p['name']}: not on {', '.join(gone)} (off or gone)")       # i18n-skip: run log
        # a piece still there that no point of the field lands on: reshaped (or moved some way the pins do not follow)
        lost = [k for k in p['fields'] if k in names and not (w[piece == names.index(k)] > 0).any()]
        if lost:
            notes.append(f"pin {p['name']}: no point on {', '.join(lost)} (the piece was reshaped?)")  # i18n-skip: run log
        if len(v):
            out.append({'id': p['id'], 'verts': v.tolist(), 'w': w[v].round(4).tolist(),
                        'sink_mm': PF.sink_mm(p.get('sink', PF.DEFAULT_SINK)),
                        **({'rest': True} if not p.get('on', True) else {}),
                        **({'free': True} if not p.get('hold', True) else {})})
            notes.append(f"pin {p['name']}: {len(v)} points, sink {PF.sink_mm(p.get('sink', PF.DEFAULT_SINK)):g} mm")  # i18n-skip: run log
    return out, notes


# -- the buttons ------------------------------------------------------------------------------------------------------

class AC9_OT_pin_paint(bpy.types.Operator):
    """Paint where the garment is held, on all the pieces. Press again to finish"""
    bl_idname = "ac9_cloth_sim.pin_paint"
    bl_label = "Paint Pins"
    bl_options = {'REGISTER', 'UNDO'}

    # which view is painted in is the button's, not where it is pressed: the Work Screen has the sidebar in the
    # pattern view only, so a press there must still be able to paint in the 3D view
    where: bpy.props.EnumProperty(
        name="Where",
        items=(('3D', "3D", "In the 3D view, on the pieces as placed or dressed"),
               ('PATTERN', "Pattern", "In the pattern view, on the pieces laid out as the pattern")),
        default='3D', options={'HIDDEN', 'SKIP_SAVE'})

    # the pin painted: its id (a row's button), else the chosen one; a new Pin 1 when there is none
    pin: bpy.props.StringProperty(name="Pin", options={'HIDDEN', 'SKIP_SAVE'})

    @classmethod
    def poll(cls, context):
        if painted_object(context) is not None:          # pressed again to stop, whichever garment is current now
            return True
        from . import pin_list as PL
        if PL.busy():
            cls.poll_message_set(tx("Stop the Simulate first"))
            return False
        if _spec(context) is None:
            cls.poll_message_set(tx("No pattern yet: Import BOM, or draw a piece"))
            return False
        return True

    @classmethod
    def description(cls, context, props):
        if painted_object(context) is not None:
            return tip("Finish painting the pins and keep them")
        if props.where == 'PATTERN':
            return tip("Paint where the garment is held, in the pattern view on all the pieces laid out as the pattern")
        return tip("Paint where the garment is held, in the 3D view on all the pieces as placed or dressed. After a Simulate, selected pieces only when some are selected")

    def execute(self, context):
        from . import selection as SEL
        from . import messages as MSG
        if painted_object(context) is not None:          # pressed again: painting ends
            stop(context)
            return {'FINISHED'}
        if context.mode != 'OBJECT':
            bpy.ops.object.mode_set(mode='OBJECT')
        remove_canvas(context)                            # one left by Tab or a save: folded and gone first
        clean_legacy(context)
        flat_layout = self.where == 'PATTERN'
        ob, notes = make_canvas(context, flat_layout)
        if ob is None:
            self.report({'ERROR'}, MSG.message("No placed piece or dressed garment to paint on"))
            return {'CANCELLED'}
        pins = load(context)
        pin = pin_by_id(pins, self.pin or active_id(context))
        if pin is None and self.pin:                      # a row's pin gone (an undo past it): nothing made in its place
            remove_canvas(context, keep_paint=False)
            self.report({'ERROR'}, MSG.message("That pin is no longer there"))
            return {'CANCELLED'}
        pin = pin or new_pin(pins)
        _show(ob, pins, pin)
        mark_open(ob, pins)
        save(context, pins)                               # a new pin kept while it is painted
        setattr(context.scene, ACTIVE_PROP, pin['id'])
        info = _info(ob)
        names = info['names']
        pieces = [n for n in SEL.pieces(context) if n in names] if info.get('dressed') and not flat_layout else []
        if pieces:                                        # after a Simulate, the selected pieces only
            me = ob.data
            pc = np.empty(len(me.vertices), np.int32)
            me.attributes[PIECE_ATTR].data.foreach_get('value', pc)
            F = np.empty(len(me.polygons) * 3, np.int32)
            me.polygons.foreach_get('vertices', F)
            on = np.isin(pc, [names.index(n) for n in pieces])
            me.polygons.foreach_set('select', on[F.reshape(-1, 3)].all(1))
            me.vertices.foreach_set('select', on)
            me.use_paint_mask = True
        for o in context.selected_objects:
            o.select_set(False)
        ob.select_set(True)
        context.view_layer.objects.active = ob
        bpy.ops.object.mode_set(mode='WEIGHT_PAINT')
        view_on(context, ob)
        if pieces:
            note = MSG.message("Paint {0} on {1}: red holds, blue is free. Simulate keeps it", pin['name'],
                               ", ".join(pieces))
        elif info.get('dressed') and not flat_layout:
            note = MSG.message("Paint {0} on the garment: red holds, blue is free. Simulate keeps it", pin['name'])
        else:
            note = MSG.message("Paint {0} on all the pieces: red holds, blue is free. Simulate keeps it", pin['name'])
        if notes:
            note += MSG.message("; not on the canvas: {0}", ", ".join(notes))
        self.report({'INFO'}, note)
        return {'FINISHED'}


class AC9_OT_pin_clear(bpy.types.Operator):
    """Remove all the painted pins"""
    bl_idname = "ac9_cloth_sim.pin_clear"
    bl_label = "Remove All Pins"
    bl_options = {'REGISTER', 'UNDO'}

    @classmethod
    def poll(cls, context):
        from . import pin_list as PL
        if PL.busy():
            cls.poll_message_set(tx("Stop the Simulate first"))
            return False
        return bool(load(context)) or has_pins(context)

    def execute(self, context):
        remove_canvas(context, keep_paint=False)
        if context.mode == 'PAINT_WEIGHT':
            bpy.ops.object.mode_set(mode='OBJECT')
        clean_legacy(context)
        t = _text(context)
        if t is not None:
            t.pop(STORE_PROP, None)
        return {'FINISHED'}


class AC9_OT_pin_brush(bpy.types.Operator):
    """Paint adds the pin, Erase takes it away (the brush's weight 1 or 0)"""
    bl_idname = "ac9_cloth_sim.pin_brush"
    bl_label = "Pin Brush"
    bl_options = {'INTERNAL'}

    erase: bpy.props.BoolProperty(options={'HIDDEN'})

    def execute(self, context):
        owner, _ = _brush_owner(context, 'weight')
        if owner is not None:
            owner.weight = 0.0 if self.erase else 1.0
        return {'FINISHED'}


def _brush_owner(context, attr):
    """Where the Weight Paint brush's attr lives: the unified settings when they hold it, else the brush."""
    wp = context.tool_settings.weight_paint
    ups = getattr(wp, 'unified_paint_settings', None) or getattr(context.tool_settings, 'unified_paint_settings', None)
    if ups is not None and getattr(ups, 'use_unified_' + attr, False):
        return ups, attr
    return wp.brush, attr


CLASSES = (AC9_OT_pin_paint, AC9_OT_pin_clear, AC9_OT_pin_brush)   # the list and the Tool tab: pin_list.py


def register():
    for c in CLASSES:
        bpy.utils.register_class(c)
    setattr(bpy.types.Scene, ACTIVE_PROP, bpy.props.StringProperty(name="Active Pin", default="", options={'HIDDEN'}))
    bpy.app.handlers.load_post.append(_on_load)
    bpy.app.handlers.undo_post.append(_on_load)
    bpy.app.handlers.redo_post.append(_on_load)


def unregister():
    for h, f in ((bpy.app.handlers.load_post, _on_load),
                 (bpy.app.handlers.undo_post, _on_load), (bpy.app.handlers.redo_post, _on_load)):
        if f in h:
            h.remove(f)
    if bpy.app.timers.is_registered(_watch):
        bpy.app.timers.unregister(_watch)
    if hasattr(bpy.types.Scene, ACTIVE_PROP):
        delattr(bpy.types.Scene, ACTIVE_PROP)
    for c in reversed(CLASSES):
        bpy.utils.unregister_class(c)
