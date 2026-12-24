# SPDX-License-Identifier: GPL-3.0-or-later
"""The adjusted shapes as Blender objects: one mesh per piece (a mirrored pair is one object with a Mirror modifier),
what Dress would start from. Move, rotate, tilt or edit them like any mesh (G, R, the N panel, Edit Mode); Dress then
starts a moved piece from its object instead of from the guide.

The guide cylinder is only a way to put a piece somewhere quickly (user decision 2026-10-10, DECISIONS
cloth-sim-placement-cylinder-is-only-a-start-2026-10-10): once placed, the shape is free. A piece is 'moved' when its
object's vertices are no longer where they were made (each vertex keeps the world position it was made at in the
attribute GEN_ATTR and its layout point in FLAT_ATTR, so a changed pattern still maps by the layout).

How far the object was moved and turned as a whole (its matrix: the pose) is also written to the spec, as
placement[piece]['pose'] (user 2026-10-14, DECISIONS cloth-sim-3d-piece-move-2026-10-14): numbers a person, the
panel's fields or an AI read and write, and what the object is made again with (Place, Adjust, Mirror Placement keep
it; only Back to Placed Shape drops it). Written by sync_pose at the start of the AC9 operators, never by a handler (the
spec's Text is then written inside an operator, so Ctrl+Z takes it back with the move). Edits in Edit Mode stay in
the object only.

A mirrored pair (S.linked_twins) is one object: the piece on +x (as Dress chooses it) with a Mirror modifier
about the center plane (CENTER_NAME, an Empty at the torso guide's axis x), so moving or editing it moves its pair too.
"""
from . import messages as MSG
from . import prepare_build as PB
import json
import hashlib

import bpy
from . import garment_owner as GO
from . import redraw
import numpy as np
from mathutils import Matrix, Vector
from .i18n import tx, rpt

COLL_NAME = "AC9_ClothSim_Placed"
CENTER_NAME = "AC9_ClothSim_Center"
OLD_CENTER_NAME = "AC9_ClothSim_Centre"     # the name before 2026-10-21 (American spelling), in older files
PREFIX = "AC9_Placed_"
PROP = "ac9_placed"             # on an object: the piece it holds
TWIN_PROP = "ac9_placed_twin"   # ... and the piece its Mirror modifier makes ('' if none)
LEAD_PROP = "ac9_placed_lead"   # ... a pair's side not mirror-meshed: the piece whose object it follows mirrored
FOLLOWER_PROP = "ac9_placed_follower"   # ... on that leader: the piece following it
GCENTER_PREFIX = "AC9 Center: "    # + the garment's name: its mirror center, an empty a person moves (user 2026-11-17)
GCENTER_PROP = "ac9_center_of"     # on that empty: the garment it is the center of
MIRROR_NAME = "AC9_ClothSim_Mirror"     # the empty mirroring a follower (its matrix: the x mirror at the center)
FLAT_ATTR = "ac9_flat"          # per vertex: the layout point (mm)
GEN_ATTR = "ac9_gen"            # per vertex: the world position it was made at (m)
HAND_PROP = "ac9_hand"          # on an object, in files before the computed-shape mark: read as SIM_PROP
SIM_PROP = "ac9_from_sim"       # ... its shape was computed (a Local Sim's last shape, a piece's shape kept while it was
                                #     Off): kept until Back to Adjusted Shape / Back to Placed Shape, which make it from the numbers again
FOLD_PROP = "ac9_fold"          # ... folded over its lines by Fold (place_fold): the user's shape too
SEAM_PROP = "ac9_to_seam"       # ... moved onto its seams by Part to Seam (place_seam): the user's shape too
BORN_PROP = "ac9_born"        # ... shown where it was born on its original (born.py): the user's shape too (a piece of
                                # its own after that, user 2026-12-10)
LAID_PROP = "ac9_laid"          # ... laid on its sewn edge by Band on Edge (place_lay): the user's shape, laid again
                                # by Simulate's lay (dress.py leaves it out of 'hand')
KK_PROP = "ac9_kk"              # ... and its vertex k was the piece's mesh vertex k when it was made (a mirror-meshed
                                # twin's: FLAT_ATTR holds the twin's own layout points, mirrored from the source). Kept for files and
                                # diagnosis only: a mesh made again since can renumber its vertices, so whether
                                # vertex k is still vertex k is decided from the layout points (layout_matches,
                                # core.shape_source.carry), never from this mark
GARMENT_PROP = "ac9_placed_garment"   # ... and the garment (spec name) it belongs to: a scene can hold several
KEY_PROP = "ac9_placed_key"     # ... and the piece's layout mesh when made (vertex count, a hash of the points): a
                                # cache key only; whether the pattern changed since is layout_matches
NV_PROP = "ac9_placed_nv"       # ... and its vertex count when made: vertices added or deleted by hand -> numbers
BODY_PROP = "ac9_placed_body"   # ... and the body it was made on (placement.body_fingerprint): the body changed since
                                # -> a piece not moved by hand is made again (user 2026-11-13, the shape seen is the start)
ORG_PROP = "ac9_placed_org"     # ... and the world point (mm) it was made round: its location then, the pose's pivot
ORIGIN_SHIFT_PROP = "ac9_origin_shift"  # local meters: display origin shift from the original pose frame
GEN_FRAME_PROP = 'ac9_generation_frame'  # local -> generated world meters, independent of free transforms
MOVED_TOL = 1e-5                # m: a vertex this far from where it was made has been moved
POSE_MM, POSE_DEG = 1e-3, 1e-4  # a pose smaller than this is no pose (not written)
MM = 0.001
_clicked_control = {}  # one-shot AC9 3D face selection, never saved as pattern state
_control_signature = None


def _selected(context):
    from . import selection as SEL
    return SEL.objects(context)


def _selection_signature(context):
    active = context.view_layer.objects.active
    return (tuple(sorted(ob.session_uid for ob in _selected(context))), active.session_uid if active else None)


@bpy.app.handlers.persistent
def clear_control_hints(*_args):
    _clicked_control.clear()


@bpy.app.handlers.persistent
def watch_control_selection(*_args):
    if _clicked_control and _selection_signature(bpy.context) != _control_signature:
        _clicked_control.clear()


def placed_face_piece(context, ob, face_index):
    """Resolve the actual half touched, independently of the object's current source."""
    if not ob.get(TWIN_PROP):
        return ob.get(PROP)
    modifiers = [m for m in ob.modifiers if m.show_viewport and m.name != THICK_MOD]
    if len(modifiers) != 1 or modifiers[0].type != 'MIRROR':
        return None  # face ownership is known only for the standard generated pair
    me = ob.evaluated_get(context.evaluated_depsgraph_get()).data
    if not (0 <= face_index < len(me.polygons)):
        return None
    core = core_count(ob, len(me.vertices))     # a face of the thickness: the vertices it was copied from
    verts, n = [v % core for v in me.polygons[face_index].vertices], len(ob.data.vertices)
    return ob[PROP] if max(verts) < n else ob[TWIN_PROP] if min(verts) >= n and max(verts) < 2 * n else None


def remember_control_side(context, ob, face_index):
    """Keep the actual clicked half of an AC9 placed-pair selection."""
    global _control_signature
    _clicked_control.clear()
    side = placed_face_piece(context, ob, face_index)
    if not ob.get(TWIN_PROP):
        return
    if side:
        _clicked_control[ob.session_uid] = (ob.name, ob[PROP], ob[TWIN_PROP], side)
        _control_signature = _selection_signature(context)


def take_clicked_half(context, ob, face_index):
    """A click on the mirrored half of a pair shown as one object: that half made the one moved (its object's origin
    is then on it), so the gizmo is on the side picked (user 2026-10-29, again 2026-11-15: it stayed on the same side
    whichever half was clicked). The pair's pieces stay picked. Returns (the object now carrying the pair, the
    clicked face's index on it)."""
    twin = ob.get(TWIN_PROP)
    if not twin or placed_face_piece(context, ob, face_index) != twin:
        return ob, face_index
    nf = len(ob.data.polygons)          # the mirror modifier puts the mirrored faces after the source's
    from . import store
    from . import selection as SEL
    spec = store.get(context)[0]
    if spec is None:
        return ob, face_index
    try:
        new = activate_side(context, spec, twin)
    except ValueError:
        return ob, face_index                   # kept as it was (a saved shape of its own): moved as before
    if new is None:
        return ob, face_index
    SEL.refresh(context, active=twin, view='world')
    return new, face_index - nf             # the clicked half is the source half now


def hand_selection(context, names):
    """Use a fresh clicked half for explicit movement controls; other pair operations stay paired."""
    out = list(names)
    watch_control_selection()
    hints = dict(_clicked_control)
    _clicked_control.clear()
    explicit = {ob.get('ac9_piece') for ob in _selected(context) if not ob.get(PROP)}
    for ob in _selected(context):
        hint = hints.get(ob.session_uid)
        if hint is not None and hint[:3] == (ob.name, ob.get(PROP), ob.get(TWIN_PROP)):
            other = hint[2] if hint[3] == hint[1] else hint[1]
            if other in out and other not in explicit:
                out.remove(other)
    return out


def center_x(spec):
    """World x (mm) of the plane a pair mirrors about: the body's center (core/spec.body_center), else 0."""
    from .core import spec as S
    return S.body_center(spec, 0)


def center_y(spec):
    """World y (mm) of the plane a front / back pair mirrors about: the body's center, else 0."""
    from .core import spec as S
    return S.body_center(spec, 1)


PLANE_PROP = "ac9_mirror_plane"    # on a follower (link) and a Mirror-modified object: 'y' for a front / back pair


def _plane_c(spec, plane, name=None):
    """(diagonal of the mirror, world m of the plane along its axis) of a pair mirrored in `plane` (the pair of
    `name`: its own plane position when it has one, S.mirror_center)."""
    from .core import spec as S
    return Matrix.Diagonal((*S.mirror_diag(plane), 1.0)), S.mirror_center(spec, plane, name) * MM


def _mirror_T(plane, c):
    """The translation that, after the mirror's diagonal, puts the plane back at c (m) along its axis."""
    v = [0.0, 0.0, 0.0]
    v[1 if plane == 'y' else 0] = 2.0 * c
    return Matrix.Translation(v)


def _collection(context):
    coll = bpy.data.collections.get(COLL_NAME)
    if coll is None:
        coll = bpy.data.collections.new(COLL_NAME)
        context.scene.collection.children.link(coll)
        from . import view_setup
        view_setup.refresh(context)
    return coll


def garment(spec):
    return str((spec or {}).get('name', ''))


def layout_key(V):
    """A fingerprint of a layout, for caches only (the same value in every session: Python's hash() of bytes is
    salted per process, so a key written before a restart never matched again). Never a proof that two meshes
    number their vertices alike: layout_matches compares the points themselves."""
    import hashlib
    V = np.ascontiguousarray(np.round(np.asarray(V, float), 3))
    return f"{len(V)}:{hashlib.sha1(V.tobytes()).hexdigest()[:8]}"


def layout_matches(ob, V):
    """Are the placed object's layout points (FLAT_ATTR) the mesh with layout V, vertex by vertex
    (core.shape_source.same_layout)? The marks written when it was made (KEY_PROP, KK_PROP) do not know a mesh made
    again since with the same vertex count."""
    from .core.shape_source import CARRY_ATOL, same_layout
    me = ob.data
    fl = me.attributes.get(FLAT_ATTR)
    n = len(me.vertices)
    if fl is None or n != len(V) or len(fl.data) != n:
        return False
    F = np.empty(n * 2)
    fl.data.foreach_get('vector', F)
    return same_layout(F.reshape(-1, 2), V, atol=CARRY_ATOL)


@redraw.once
def objects(spec=None, *, owner=GO.CURRENT):
    """{piece: object} for every piece an object holds (a pair's mirrored piece maps to the same object), of the
    garment of spec (all garments if None)."""
    coll = bpy.data.collections.get(COLL_NAME)
    out = {}
    if coll is None:
        return out
    for ob in coll.objects:
        if PROP in ob and (spec is None or GO.owns(ob, GO.PLACED, spec, owner=owner, legacy_name=ob.get(GARMENT_PROP))):
            out[ob[PROP]] = ob
            if ob.get(TWIN_PROP):
                out[ob[TWIN_PROP]] = ob
    return out


def _pair_key(spec, name):
    """The pair of `name` named by its two pieces, sorted (the suffix of a pair's own empties), or None."""
    from .core import draft as D
    tw = D.twin_of(spec, name) if name else None
    return "|".join(sorted((name, tw))) if tw else None


def aux_empties():
    """The empties placed_view makes: the center, a pair's own center, the mirrors, the garments' centers (names)."""
    from . import private_ids
    return [o.name for o in bpy.data.objects if o.type == 'EMPTY' and not private_ids.contains(o)
              and (o.name in (CENTER_NAME, OLD_CENTER_NAME) or o.name.startswith(CENTER_NAME + ".")
                   or o.name.startswith(OLD_CENTER_NAME + ".") or o.name.startswith(CENTER_NAME + ":")
                 or o.name.startswith(MIRROR_NAME) or o.get(GCENTER_PROP) is not None)]


def find_garment_center(spec):
    """The garment's center empty as it is (not moved to the spec's), or None."""
    return next((o for o in bpy.data.objects if o.type == 'EMPTY' and GCENTER_PROP in o
                 and GO.owns(o, GO.PLACED, spec, legacy_name=o.get(GCENTER_PROP))), None)


def garment_center_empty(context, spec):
    """The garment's mirror center shown as an empty (S.CENTER, user 2026-11-17): made when missing, put where the
    spec says. Only moved: its rotation and scale are locked (the planes through it are the world's). None when the
    garment has no center. The spec is the truth; a move of the empty is read back by sync_pose."""
    from .core import spec as S
    c = S.garment_center(spec)
    if c is None:
        return None
    ob = find_garment_center(spec)
    if ob is None:
        ob = bpy.data.objects.new(GCENTER_PREFIX + garment(spec), None)
        _record_aux(context, ob)
        ob[GCENTER_PROP] = garment(spec)
        ob[GO.PLACED] = GO.text(context=context)
        ob.empty_display_type = 'PLAIN_AXES'
        ob.empty_display_size = 0.12
        ob.show_name = True
        ob.show_in_front = True
        _collection(context).objects.link(ob)
    ob.lock_rotation = (True, True, True)
    ob.lock_rotation_w = True
    ob.lock_scale = (True, True, True)
    ob.rotation_euler = (0.0, 0.0, 0.0)
    ob.scale = (1.0, 1.0, 1.0)
    want = Vector(c) * MM
    if (ob.location - want).length > 1e-7:
        ob.location = want
    return ob


def center_empty(context, spec, name=None):
    """The empty a pair's Mirror modifier mirrors about: the garment's center for a pair laid flat (one per garment,
    shown and moved; S.uses_center), the body's center (one for every pair), or, for a pair with its own plane
    position (S.MIRROR_AT, an older file), an empty of its own at it."""
    from .core import spec as S
    if name and S.uses_center(spec, name):
        return garment_center_empty(context, spec)
    at = S.stored_mirror_at(spec, name) if name else None
    key = _pair_key(spec, name) if at is not None else None
    if key is None:
        nm = CENTER_NAME
    else:
        nm = CENTER_NAME + ":" + key
    ob = GO.auxiliary(nm, spec, context)
    if ob is None:
        ob = bpy.data.objects.new(nm, None)
        _record_aux(context, ob)
        ob[GO.PLACED] = GO.text(context=context)
        ob.empty_display_type = 'SINGLE_ARROW'
        ob.empty_display_size = 0.2
        ob.hide_select = True
        _collection(context).objects.link(ob)
    loc = [center_x(spec) * MM, center_y(spec) * MM, 0.0]     # x mirrors about its x, front / back its y
    if key is not None:
        loc[S.axis_of(S.pair_plane(spec, name))] = at * MM
    ob.location = loc
    ob.rotation_euler = (0.0, 0.0, 0.0)
    return ob


def _protected_mesh(mesh):
    return any(mesh in scope._shared_meshes.values() for scope in _backup_scopes)


def private_material_copy(mesh: bpy.types.Mesh):
    """Copy material/retained-input data, never a live or archive's storage membership."""
    clone=mesh.copy()
    clone.use_fake_user=False
    clone.pop(KEEP_PROP,None);clone.pop(BEFORE_SEAM_PROP,None)
    return clone


def writable_mesh(ob):
    """A mesh write belongs to this placed object, never to its other Blender users."""
    mesh = ob.data
    if mesh.users - int(mesh.use_fake_user) > 1 or _protected_mesh(mesh):
        ob.data = private_material_copy(mesh)
    return ob.data


def sync_edit(ob):
    """An object in Edit Mode: its mesh as edited so far (else the vertices read are those before Edit Mode)."""
    if ob is not None and ob.mode == 'EDIT':
        ob.update_from_editmode()


def leave_edit(context):
    """Back to Object Mode when a placed object is being edited: it may be removed or rebuilt next, and in Edit Mode
    its attributes (the layout points) cannot be read (Blender keeps them in the edit mesh)."""
    if any(ob.mode == 'EDIT' for ob in objects().values()):
        try:
            bpy.ops.object.mode_set(mode='OBJECT')
        except RuntimeError:
            for ob in objects().values():
                if ob.mode == 'EDIT':
                    ob.update_from_editmode()


KEEP_PREFIX = "AC9_PlacedKeep_"
KEEP_PROP = "ac9_keep"          # on a kept mesh: JSON {"piece", "garment", "matrix", "props"} (see keep)
LOCAL_INPUT = 'ac9_local_input_mesh'     # the actual placement before the first local result; owned by its result mesh
LOCAL_RECORD = 'ac9_local_input_record'
KEEP_OB_PROPS = (SIM_PROP, HAND_PROP, FOLD_PROP, SEAM_PROP, LAID_PROP, BORN_PROP, KK_PROP, KEY_PROP, NV_PROP, ORG_PROP, ORIGIN_SHIFT_PROP, GEN_FRAME_PROP)
BEFORE_SEAM_PROP = "ac9_before_seam"  # fake-user mesh: the prepared shape, never the fitted result


def shape_record(ob):
    """Shape metadata for an operation-local backup or a persistent prepared mesh."""
    sync_edit(ob)
    return {'piece': ob[PROP], 'matrix': [float(v) for row in ob.matrix_world for v in row],
            'props': {p: (ob[p].to_list() if hasattr(ob[p], 'to_list') else ob[p])
                      for p in KEEP_OB_PROPS if p in ob}}


def put_shape(ob, me, record):
    """Install a mesh and its pose/shape flags together; the object's pair modifier stays."""
    old = ob.data
    ob.data = me
    ob.matrix_world = Matrix([record['matrix'][r * 4:r * 4 + 4] for r in range(4)])
    for p in KEEP_OB_PROPS:
        ob.pop(p, None)
    for p, v in record['props'].items():
        ob[p] = v
    if old.users == 0:
        bpy.data.meshes.remove(old)
    invalidate_shown()


def _archive_sources(spec, prop, *, owner=GO.CURRENT):
    records=[]
    for me in bpy.data.meshes:
        if me.get(prop):
            d=json.loads(me[prop])
            if GO.owns(me,GO.PLACED,spec,owner=owner,legacy_name=d.get('garment')):
                records.append((d['piece'],me))
    return records


def _archive_map(spec, prop, *, owner=GO.CURRENT, names=None):
    out = {}
    for name,me in _archive_sources(spec,prop,owner=owner):
        if names is not None and name not in names:
            continue
        old=out.get(name)
        if old is not None and (json.loads(old[prop])!=json.loads(me[prop]) or _mesh_unchanged(old,me)!='SAME'):
            raise MSG.error(ValueError,'{0}: retained shapes conflict; previous shapes kept. Use Back to Placed Shape to discard them and place this piece again',name)
        out[name]=me
    return out


def before_seam(spec, *, owner=GO.CURRENT, names=None):
    """Prepared meshes owned by this garment; read only at explicit operations, never draw/poll."""
    return _archive_map(spec,BEFORE_SEAM_PROP,owner=owner,names=names)


def _retire_archive(mesh, prop):
    """Consume this archive record without deleting live users or a retained input."""
    mesh.pop(prop, None)
    if any(role in mesh for role in (KEEP_PROP,BEFORE_SEAM_PROP)):
        # Older files may put both legitimate archive roles on one Mesh.
        # Consuming one role must not collect the other retained shape.
        mesh.use_fake_user=True
        return
    if not _protected_mesh(mesh):
        mesh.use_fake_user = False
        if mesh.users == 0:
            bpy.data.meshes.remove(mesh)


def _retire_archive_aliases(spec,prop,names,*,keep=None,owner=GO.CURRENT):
    """Consume only the replaced role, including identical old aliases of it."""
    for name,me in _archive_sources(spec,prop,owner=owner):
        if (names is None or name in names) and me!=keep:
            _retire_archive(me,prop)


def forget_before_seam(spec, names, *, owner=GO.CURRENT):
    _retire_archive_aliases(spec,BEFORE_SEAM_PROP,names,owner=owner)


def save_before_seam(ob, spec):
    """Capture only the first successful fit's input, after folding; repeated fits keep it."""
    n = ob[PROP]
    if n in before_seam(spec):
        return
    me = private_material_copy(ob.data)
    me.name = "AC9_BeforeSeam_" + garment(spec) + '_' + n
    d = dict(shape_record(ob), garment=garment(spec), twin=ob.get(TWIN_PROP, ''),
             pattern=before_seam_pattern(spec, n))
    me[GO.PLACED] = GO.text()
    me[BEFORE_SEAM_PROP] = json.dumps(d)
    me.use_fake_user = True


def before_seam_pattern(spec, piece):
    """Stable geometry identity even when the placed object is currently archived."""
    from .core import fold_hand as FH
    pc = FH.shape_only(next((p for p in spec.get('pieces', []) if p['name'] == piece), {}))   # a line's hand: no shape
    shape = {k: pc[k] for k in ('edges', 'internals', 'holes', 'mirror_axis') if k in pc}
    return hashlib.sha256(json.dumps(shape, sort_keys=True).encode('utf-8')).hexdigest()


def check_before_seam(spec, names):
    """Preflight all requested pieces before mutating any of them. Old fitted files have no inverse."""
    from .core import spec as S
    obs, saved, archived = objects(spec), before_seam(spec), _kept(spec)
    aliases = dict(saved)
    for me in saved.values():
        d = json.loads(me[BEFORE_SEAM_PROP])
        if d.get('twin'):
            aliases[d['twin']] = me
    for n in names:
        ob = obs.get(n)
        lead = ob.get(PROP) if ob is not None else n
        me = aliases.get(lead)
        if me is not None:
            lead = json.loads(me[BEFORE_SEAM_PROP])['piece']
        props = ob if ob is not None else json.loads(archived[n][KEEP_PROP])['props'] if n in archived else {}
        if me is not None:
            d = json.loads(me[BEFORE_SEAM_PROP])
            pair_changed = (ob is not None and ob.get(TWIN_PROP, '') != d.get('twin', ''))
            if ob is None and d.get('twin'):
                pair_changed = {lead, d['twin']} not in [set(p) for p in S.placement_pairs(spec)]
            if pair_changed:
                raise MSG.error(ValueError, "{0}: its pair changed after Part to Seam; undo the pair change or place it again", n)
            if d.get('invalid') or d.get('pattern') != before_seam_pattern(spec, lead):
                raise MSG.error(ValueError, "{0}: the pattern mesh changed after Part to Seam; its prepared shape was kept "
                                    "but cannot be restored. Undo the pattern change or place the piece again", n)
        elif props.get(SEAM_PROP):
            raise MSG.error(ValueError, "{0}: this file has no shape saved before Part to Seam. Undo that move or use "
                                "Back to Placed Shape to place it again (hand moves are lost)", n)


def restore_before_seam(spec, names, consume=True):
    """Remove the fit only. A simulation's archived fitted shape is replaced before Reset reads it."""
    names = set(names)
    check_before_seam(spec, names)
    obs, archived = objects(spec), _kept(spec)
    done = []
    for n, me in before_seam(spec).items():
        d = json.loads(me[BEFORE_SEAM_PROP])
        if not ({n, d.get('twin')} & names):
            continue
        restored = private_material_copy(me)
        ob = obs.get(n)
        if ob is not None:
            put_shape(ob, restored, d)
        else:
            restored[KEEP_PROP] = json.dumps({k: d[k] for k in ('piece', 'garment', 'matrix', 'props')})
            restored.use_fake_user = True
            restored.name = KEEP_PREFIX + garment(spec) + '_' + n
            _retire_archive_aliases(spec,KEEP_PROP,{n},keep=restored)
        if consume:
            _retire_archive_aliases(spec,BEFORE_SEAM_PROP,{n})
        done.append(n)
    return done


_backup_scopes = []


def _record_aux(context, ob):
    """Record an allocation at its creation site, never infer it from a later name scan."""
    if _backup_scopes:
        scope = _backup_scopes[-1]
        if scope.text == GO.text(context=context) and scope.scene == context.scene:
            scope.created_aux[int(ob.session_uid)] = ob


_ATTR_KEY = {'FLOAT': 'value', 'INT': 'value', 'BOOLEAN': 'value', 'INT8': 'value', 'INT32_2D': 'value',
             'FLOAT2': 'vector', 'FLOAT_VECTOR': 'vector', 'FLOAT_COLOR': 'color', 'BYTE_COLOR': 'color'}
_ATTR_WIDTH = {'INT32_2D': 2, 'FLOAT2': 2, 'FLOAT_VECTOR': 3, 'FLOAT_COLOR': 4, 'BYTE_COLOR': 4}


def _attr_values(a):
    # np.intc: the C int foreach_get copies directly (np.int32 took the slow per-item path, about 30 ns an item)
    dtype = bool if a.data_type == 'BOOLEAN' else np.intc if a.data_type in ('INT', 'INT8', 'INT32_2D') else np.float32
    out = np.empty(len(a.data) * _ATTR_WIDTH.get(a.data_type, 1), dtype)
    a.data.foreach_get(_ATTR_KEY[a.data_type], out)
    return out


def _mesh_unchanged(cur, kept, weights=True):
    """'SAME' when `cur` holds what its copy `kept` held (counts, every attribute, materials, vertex weights),
    'POSITION' when only the positions differ, '' otherwise (or for anything this cannot compare: shape keys,
    other attribute types). A copy made with Mesh.copy() compares SAME with its source."""
    if cur is None or kept is None:
        return ''
    def properties(data):
        def plain(value):
            if hasattr(value, 'to_dict'):
                return {key: plain(item) for key, item in value.to_dict().items()}
            if hasattr(value, 'to_list'):
                return [plain(item) for item in value.to_list()]
            return value
        # Archive membership belongs to its dedicated owner, not to the live
        # shape snapshot or a temporary writable copy of that same geometry.
        return {key: plain(value) for key, value in data.items() if key not in (KEEP_PROP,BEFORE_SEAM_PROP)}
    if properties(cur) != properties(kept):
        return ''
    if any(len(getattr(cur, k)) != len(getattr(kept, k)) for k in ('vertices', 'edges', 'loops', 'polygons')):
        return ''
    if cur.shape_keys is not None or kept.shape_keys is not None:
        return ''
    if [m.name if m else None for m in cur.materials] != [m.name if m else None for m in kept.materials]:
        return ''
    def listed(me):        # selection is not the garment's shape
        return sorted((a.name, a.domain, a.data_type) for a in me.attributes if '_select_' not in a.name.replace('.', '_'))
    names = listed(cur)
    if names != listed(kept):
        return ''
    moved = False
    for name, _, data_type in names:
        if data_type not in _ATTR_KEY:
            return ''
        if not np.array_equal(_attr_values(cur.attributes[name]), _attr_values(kept.attributes[name])):
            if name != 'position':
                return ''
            moved = True
    # vertex group weights live in the mesh but are not attributes, and have no bulk read: a per-vertex loop
    # (about 40 ms on 27k vertices), skipped when the object had and has no vertex group (weights = False)
    for a, b in zip(cur.vertices, kept.vertices) if weights else ():
        if len(a.groups) != len(b.groups) or any(x.group != y.group or x.weight != y.weight
                                                 for x, y in zip(a.groups, b.groups)):
            return ''
    return 'POSITION' if moved else 'SAME'


class PreparedResetBackup:
    """Operation-local rollback. Private copies are excluded from generated-object readers."""

    def __init__(self, context, spec, *, allow_archive_conflicts=False):
        from . import store, dress as D
        # Pure preflight must precede auxiliary/live snapshot allocation. A
        # conflicting old archive is a normal refusal, not a partially owned scope.
        # Explicit Back to Placed Shape discards records only after taking a
        # rollback snapshot of every raw record, including conflicting aliases.
        archives = ([(prop, [me for _, me in _archive_sources(spec, prop)])
                     for prop in (KEEP_PROP, BEFORE_SEAM_PROP)] if allow_archive_conflicts else
                    [(KEEP_PROP, list(_kept(spec).values())),
                     (BEFORE_SEAM_PROP, list(before_seam(spec).values()))])
        self._private_owner, self._owned_objects = object(), {}
        self.context, self.spec = context, spec
        self.scene = context.scene
        self.text = store.text(context)
        if self.text is None:
            raise ValueError('No active pattern to back up')
        self.text_value = self.text.as_string()
        self._restored = self._closed = False
        self.preparation_owner = None
        self.had_collection = bpy.data.collections.get(COLL_NAME) is not None
        self.auxiliary = []
        for name in aux_empties():
            ob = bpy.data.objects.get(name)
            if ob is not None and ob.type == 'EMPTY' and GO.owns(ob, GO.PLACED, spec, context=context,
                                                               legacy_name=ob.get(GCENTER_PROP)):
                self.auxiliary.append((name, int(ob.session_uid), self._copy_object(ob),
                                       tuple(int(c.session_uid) for c in ob.users_collection), ob.hide_get()))
        self.live, self.meshes = [], []
        self.original_objects = {}
        self._shared_meshes, self._shared_originals = {}, []
        self.parents, self.targets, self.mirror_targets = {}, {}, {}
        self.selected = {}
        active = context.view_layer.objects.active
        self.active = active.name if active is not None else None
        self.active_uid = int(active.session_uid) if active is not None else None
        for ob in set(objects(spec).values()):
            sync_edit(ob)
            if ob.data.users - int(ob.data.use_fake_user) > 1 or _protected_mesh(ob.data):
                self._remember_shared(ob.data)
                self._shared_meshes[ob.name] = ob.data
            backup = self._copy_object(ob)
            backup.data = private_material_copy(ob.data)
            self.live.append((ob.name, backup, ob.hide_get()))
            self.original_objects[ob.name] = int(ob.session_uid)
            self.selected[ob.name] = ob.select_get(view_layer=context.view_layer)
            self.parents[ob.name] = (int(ob.parent.session_uid) if ob.parent else None, ob.matrix_world.copy(), ob.matrix_parent_inverse.copy())
            self.targets[ob.name] = [(c.name, c.type, int(c.target.session_uid)) for c in ob.constraints
                                     if hasattr(c, 'target') and c.target is not None]
            self.mirror_targets[ob.name] = [(m.name, int(m.mirror_object.session_uid)) for m in ob.modifiers
                                            if m.type == 'MIRROR' and m.mirror_object is not None]
        for prop, meshes in archives:
            for me in meshes:
                value = me[prop]
                backup = private_material_copy(me)
                self.meshes.append((prop, value, backup))
        self.g = D.garment(spec)
        self.gmesh = self.g.data.copy() if self.g is not None else None
        self.gdata = int(self.g.data.session_uid) if self.g is not None else None
        self.gweights = bool(self.g.vertex_groups) if self.g is not None else False
        self.gprops = {k: self.g.get(k) for k in D.ADDON_PROPS} if self.g else {}
        self.cache = [(m.name, m.show_viewport, m.show_render) for m in self.g.modifiers if m.type == 'MESH_CACHE'] if self.g else []
        self.created_aux = {}
        _backup_scopes.append(self)

    def _copy_object(self, ob):
        from . import private_ids
        backup = ob.copy()
        uid = private_ids.claim(backup, self._private_owner)
        self._owned_objects[uid] = backup
        return backup

    def _remember_shared(self, mesh):
        if not any(original == mesh for original, _ in self._shared_originals):
            self._shared_originals.append((mesh, mesh.use_fake_user))
            mesh.use_fake_user = True

    def _rollback_mesh(self, name, saved):
        """Shared inputs are protected by write-time isolation; other inputs restore their full snapshot."""
        if name in self._shared_meshes:
            return self._shared_meshes[name]
        uid = self.original_objects.get(name)
        current = next((o for o in bpy.data.objects if int(o.session_uid) == uid), None)
        if current is not None and _mesh_unchanged(current.data, saved, bool(current.vertex_groups)) == 'SAME':
            return current.data  # A preflight refusal did not change this datablock.
        return saved

    def isolate_shared_meshes(self, names=None):
        """Keep shared input meshes untouched until this operation commits.

        One private mesh per original preserves sharing among participating
        pieces. Rollback reconnects the original; outside users never see edits.
        """
        groups = {}
        placed = objects(self.spec)
        affected = {ob for name, ob in placed.items() if names is None or name in names}
        for ob in set(placed.values()):
            groups.setdefault(ob.data, []).append(ob)
        for me, obs in groups.items():
            if me.users <= 1:
                continue
            self._remember_shared(me)
            for ob in obs:
                self._shared_meshes.setdefault(ob.name, me)
            targets = [ob for ob in obs if ob in affected]
            if targets:
                private = private_material_copy(me)
                for ob in targets:
                    ob.data = private

    def _handoff(self, ob):
        from . import private_ids
        uid = int(ob.session_uid)
        if not private_ids.release(uid, self._private_owner):
            raise ValueError('A restored snapshot belongs to another operation')
        self._owned_objects.pop(uid, None)

    def can_restore(self):
        return self.preparation_owner is None or self.preparation_owner.can_restore(self)

    def rollback(self):
        from . import store, dress as D
        if self._restored:
            return
        if not self.can_restore():
            # A foreign Text/Scene/history owns the new state; an old operation must not write its snapshot over it.
            self._restored = True
            return
        restored_objects = {}
        for index, (name, uid, backup, collections, hidden) in enumerate(self.auxiliary):
            ob = next((o for o in bpy.data.objects if int(o.session_uid) == uid
                       and GO.owns(o, GO.PLACED, self.spec, owner=self.text, context=self.context,
                                   legacy_name=o.get(GCENTER_PROP))), None)
            if ob is None:
                ob = backup
                self._handoff(ob)
                ob.name = name
                for coll_uid in collections:
                    coll = next((c for c in bpy.data.collections if int(c.session_uid) == coll_uid), None)
                    if coll is not None:coll.objects.link(ob)
                if not ob.users_collection:_collection(self.context).objects.link(ob)
                self.auxiliary[index] = (name, uid, None, collections, hidden)
            else:
                ob.matrix_world = backup.matrix_world
            ob.hide_set(hidden)
            restored_objects[uid] = ob
        originals = set(self.original_objects.values())
        for ob in set(objects(self.spec).values()):
            if int(ob.session_uid) not in originals:
                me = ob.data
                bpy.data.objects.remove(ob, do_unlink=True)
                if me.users == 0:
                    bpy.data.meshes.remove(me)
        for i, (name, backup, hidden) in enumerate(self.live):
            uid = self.original_objects[name]
            ob = next((o for o in bpy.data.objects if int(o.session_uid) == uid), None)
            if ob is not None:ob.name = name
            if ob is None:
                ob = backup
                self._handoff(ob)
                ob.name = name
                _collection(self.context).objects.link(ob)
                self.live[i] = (name, None, hidden)
                restored_mesh = self._rollback_mesh(name, ob.data)
                if restored_mesh != ob.data:
                    put_shape(ob, restored_mesh, shape_record(ob))
            else:
                put_shape(ob, self._rollback_mesh(name, backup.data), shape_record(backup))
                for key in ('color', 'hide_viewport', 'hide_render', 'show_in_front', 'display_type', 'active_material_index'):
                    setattr(ob, key, getattr(backup, key))
                for k in list(ob.keys()):
                    del ob[k]
                for k, v in backup.items():
                    ob[k] = v.to_list() if hasattr(v, 'to_list') else v
                if backup.get(TWIN_PROP) and not any(m.type == 'MIRROR' for m in ob.modifiers):
                    _add_mirror(ob, center_empty(self.context, self.spec, backup[TWIN_PROP]), backup[TWIN_PROP], backup.get(PLANE_PROP, 'x'))
            ob.hide_set(hidden)
            restored_objects[uid] = ob
        # Deletion clears RNA targets even on object copies. Reconnect only
        # after all originals/replacements exist, by original identity rather
        # than a name which another object may have acquired in the meantime.
        def target_object(uid):
            return restored_objects.get(uid) or next((o for o in bpy.data.objects if int(o.session_uid) == uid), None)
        for name, (parent, world, inverse) in self.parents.items():
            ob = restored_objects.get(self.original_objects[name])
            if ob is not None:
                ob.parent = target_object(parent) if parent is not None else None
                ob.matrix_parent_inverse = inverse
                for constraint, kind, target in self.targets[name]:
                    c = ob.constraints.get(constraint)
                    if c is not None and c.type == kind and hasattr(c, 'target'):
                        c.target = target_object(target)
                for modifier, target in self.mirror_targets[name]:
                    m = ob.modifiers.get(modifier)
                    if m is not None and m.type == 'MIRROR':
                        m.mirror_object = target_object(target)
                ob.matrix_world = world
                if ob.name in self.context.view_layer.objects:
                    ob.select_set(self.selected[name], view_layer=self.context.view_layer)
        active = target_object(self.active_uid) if self.active_uid is not None else None
        if active is None or self.context.view_layer.objects.get(active.name) == active:
            self.context.view_layer.objects.active = active
        forget(self.spec)
        forget_before_seam(self.spec, {n for n, _ in _archive_sources(self.spec, BEFORE_SEAM_PROP)})
        for prop, value, me in self.meshes:
            me[prop] = value
            me.use_fake_user = True
        self.meshes.clear()  # restored meshes now belong to the garment
        if self.text.as_string() != self.text_value:
            self.text.from_string(self.text_value)
        store.invalidate()
        if self.g is not None:
            # The garment keeps its mesh when the operation left it as it was (a fold field changed only the placed
            # pieces): swapping in the copy anyway made a running Live stop ("the control shape changed"), and
            # replaced a datablock outside any undo step. Positions alone moved are written back in place.
            same = (_mesh_unchanged(self.g.data, self.gmesh, self.gweights or bool(self.g.vertex_groups))
                    if int(self.g.data.session_uid) == self.gdata else '')
            if same == 'POSITION':
                P = np.empty(len(self.gmesh.vertices) * 3, np.float32)
                self.gmesh.vertices.foreach_get('co', P)
                self.g.data.vertices.foreach_set('co', P)
                self.g.data.update()
            if not same:        # otherwise the garment keeps its mesh and close() frees the copy
                old = self.g.data
                self.g.data, self.gmesh = self.gmesh, None
                if old.users == 0:
                    bpy.data.meshes.remove(old)
            for k, v in self.gprops.items():
                if v is None:
                    self.g.pop(k, None)
                else:
                    self.g[k] = v
            for name, viewport, render in self.cache:
                m = self.g.modifiers.get(name)
                if m is not None and m.type == 'MESH_CACHE':
                    m.show_viewport, m.show_render = viewport, render
            D.sync_hidden(self.g, self.spec)
        invalidate_shown()
        for uid, ob in self.created_aux.items():
            try:
                if int(ob.session_uid) != uid:continue
            except ReferenceError:
                continue
            used = any(other.parent == ob or any(m.type == 'MIRROR' and m.mirror_object == ob for m in other.modifiers)
                       or any(getattr(c, 'target', None) == ob for c in other.constraints)
                       for other in bpy.data.objects if other != ob)
            if not used:bpy.data.objects.remove(ob, do_unlink=True)
        coll = bpy.data.collections.get(COLL_NAME)
        if not self.had_collection and coll is not None and not coll.objects and not coll.children:
            bpy.data.collections.remove(coll)
        self._restored = True

    def close(self):
        if self._closed:
            return
        if self in _backup_scopes:
            index = _backup_scopes.index(self)
            if not self._restored and index:
                parent = _backup_scopes[index - 1]
                if parent.text == self.text and parent.scene == self.scene:
                    parent.created_aux.update(self.created_aux)
            _backup_scopes.remove(self)
        from . import private_ids
        # A successful rigid move (or an unrelated operation) must not unlink
        # mesh users when no mesh content was edited. Never write into the
        # original: reconnect only a demonstrably unchanged private result.
        shared = self._shared_meshes.items() if not self._restored and self.can_restore() else ()
        for name, original in shared:
            ob = bpy.data.objects.get(name)
            if (ob is not None and int(ob.session_uid) == self.original_objects.get(name)
                    and self.scene.objects.get(name) == ob and ob.data != original
                    and _mesh_unchanged(ob.data, original) == 'SAME'):
                private = ob.data
                ob.data = original
                if private.users == 0:
                    bpy.data.meshes.remove(private)
        for uid, ob in list(self._owned_objects.items()):
            if not private_ids.release(uid, self._private_owner):
                continue
            try:
                me = ob.data
            except ReferenceError:
                continue
            bpy.data.objects.remove(ob, do_unlink=True)
            if me is not None and me.users == 0:
                bpy.data.meshes.remove(me)
        self._owned_objects.clear()
        for _, _, me in self.meshes:
            bpy.data.meshes.remove(me)
        if self.gmesh is not None:
            bpy.data.meshes.remove(self.gmesh)
        for me, fake_user in self._shared_originals:
            me.use_fake_user = fake_user
            if me.users == 0:
                bpy.data.meshes.remove(me)
        self._shared_originals.clear()
        self._closed = True


def _kept(spec, *, owner=GO.CURRENT, names=None):
    """{piece: mesh} kept at a Dress (keep) for the garment of spec."""
    return _archive_map(spec,KEEP_PROP,owner=owner,names=names)


def forget(spec, names=None, *, owner=GO.CURRENT):
    """The adjusted shapes kept for these pieces (all the garment's if None) dropped: they are made from the numbers."""
    _retire_archive_aliases(spec,KEEP_PROP,names,owner=owner)


def keep(ob, spec, *, owner=GO.CURRENT):
    """At a Dress: a moved object's mesh kept as it is (a fake user, out of the scene) with its matrix and the props
    of its shape, so the next build of its piece gives it back -- folded, moved to its seams, laid, edited (user
    2026-10-22: Back to Adjusted Shape after a Simulate kept the hand moves but lost a placket's Fold)."""
    _kept(spec,owner=owner)  # Replacing a retained shape is not an explicit discard of conflicting history.
    forget(spec, [ob[PROP]], owner=owner)
    if ob.mode == 'EDIT':
        ob.update_from_editmode()
    me = writable_mesh(ob)
    me[GO.PLACED] = GO.text(owner)
    me[KEEP_PROP] = json.dumps({'piece': ob[PROP], 'garment': garment(spec),
                                'matrix': [float(v) for row in ob.matrix_world for v in row],
                                'props': {p: (ob[p].to_list() if hasattr(ob[p], 'to_list') else ob[p])
                                          for p in KEEP_OB_PROPS if p in ob}})
    me.name = KEEP_PREFIX + garment(spec) + "_" + ob[PROP]
    me.use_fake_user = True


def keep_shape(spec, piece, flat, tris, X_mm):
    """A shape for `piece` kept as keep does, made from numbers (flat mm, triangles, world mm): the user's shape,
    given back when the piece is made again, under the object's own matrix (its pose kept). A piece switched Off
    keeps its last simulated shape this way when a run leaves it out (user 2026-11-03: switched On again it is
    where it was simulated, not where it was placed)."""
    _kept(spec)
    me = _mesh(KEEP_PREFIX + garment(spec) + "_" + piece, flat, tris, X_mm, np.zeros(3))
    forget(spec, [piece])
    from .core import material_frame as MF
    pc = next((p for p in spec['pieces'] if p['name'] == piece), None)
    if pc is not None:
        me['ac9_material_frame'] = json.dumps(pc.get(MF.KEY), sort_keys=True)
    me[GO.PLACED] = GO.text()
    me[KEEP_PROP] = json.dumps({'piece': piece, 'garment': garment(spec), 'world': True,
                                'props': {SIM_PROP: True, NV_PROP: len(flat), KEY_PROP: layout_key(flat)}})
    me.use_fake_user = True


def _give_back(ob, me):
    """A kept mesh back on the object build just made for its piece (the made mesh dropped)."""
    d = json.loads(me[KEEP_PROP])
    if me.users - int(me.use_fake_user) > 0 or _protected_mesh(me) or BEFORE_SEAM_PROP in me:
        original = me
        me = private_material_copy(original)
        _retire_archive(original, KEEP_PROP)
    me.pop(KEEP_PROP,None)
    me.use_fake_user = False
    made = ob.data
    ob.data = me
    ob.pop(GEN_FRAME_PROP, None)
    me.name = made.name
    if made.users == 0:
        bpy.data.meshes.remove(made)
    if d.get('world'):                          # keep_shape: vertices in world m, put under the object's matrix
        me.transform(ob.matrix_world.inverted())
    else:
        ob.matrix_world = Matrix([d['matrix'][r * 4:r * 4 + 4] for r in range(4)])
        ob.pop(ORIGIN_SHIFT_PROP, None)
    for p, v in d['props'].items():
        ob[p] = v
    _retire_archive_aliases({'name':d['garment']},KEEP_PROP,{d['piece']},keep=ob.data,
                            owner=ob.get(GO.PLACED,GO.CURRENT))


def remove(names, spec=None, forget_kept=True, *, owner=GO.CURRENT):
    """Drop the objects holding these pieces (they are made again from the numbers), and what a Dress kept of
    them (forget_kept)."""
    obs = objects(spec, owner=owner)
    names = set(names)
    names |= {obs[n][PROP] for n in names if n in obs}
    if forget_kept and spec is not None:
        forget(spec, set(names), owner=owner)
        forget_before_seam(spec, set(names), owner=owner)
    going = {obs[n] for n in names if n in obs}
    for ob in set(obs.values()) - going:
        if ob.get(LEAD_PROP) in names:      # its leader goes: it stays where it is, on its own until linked again
            unlink(ob)
    for ob in going:
        if ob.mode == 'EDIT':
            ob.update_from_editmode()
        me = ob.data
        bpy.data.objects.remove(ob)
        if me is not None and me.users == 0:
            bpy.data.meshes.remove(me)


def drop(spec, *, owner=GO.CURRENT):
    """At a Dress: the garment's placed objects removed, and the collection with its center Empty once no garment's
    are left (user 2026-10-14: after a Dress the garment is the one mesh to work on; the adjusted shapes are made again
    from the spec's placement and hand moves -- the pose -- when wanted: a Reset, show_placed after a whole Reset).
    The moved objects' shapes are kept (keep: a Fold, Part to Seam, Band on Edge or an Edit Mode edit is not only a
    pose, user 2026-10-22) and given back when their pieces are made again. Returns the pieces removed."""
    obs = objects(spec, owner=owner)
    gone = sorted(obs)
    forget(spec, set(gone), owner=owner)
    bpy.context.view_layer.update()             # a follower's matrix after its leader was just written
    for ob in {o.name: o for o in obs.values()}.values():
        unlink(ob)                              # kept as a plain object (its pose's matrix), linked again when made
    for ob in {o.name: o for o in obs.values()}.values():
        if is_moved(ob):
            keep(ob, spec, owner=owner)
            ob.data = bpy.data.meshes.new(ob.name)      # the kept mesh off the object, which goes
    remove(list(obs), spec, forget_kept=False, owner=owner)
    coll = bpy.data.collections.get(COLL_NAME)
    if coll is not None and not objects():
        for nm in aux_empties():
            ob = bpy.data.objects[nm]
            if GO.owns(ob, GO.PLACED, spec, owner=owner, legacy_name=ob.get(GCENTER_PROP)):
                bpy.data.objects.remove(ob)
        if not coll.objects and not coll.children:
            bpy.data.collections.remove(coll)
    # Publishing the merged garment can mask pieces still owned by these placed
    # objects. Once they are gone, reconcile the Mask before the first frame:
    # editing provenance is retained, but the garment now owns the visible mesh.
    from . import display_state
    display_state.apply(bpy.context, spec, owner=owner)
    return gone


def is_moved(ob):
    """Has the object (its own vertices, not the mirrored copy) left the shape it was made with?"""
    if from_sim(ob) or ob.get(FOLD_PROP) or ob.get(SEAM_PROP) or ob.get(LAID_PROP) or ob.get(BORN_PROP):
        return True
    return moved_since_made(ob)


def from_sim(ob):
    """Does the object (or a kept mesh's props dict) hold a computed shape (SIM_PROP, or HAND_PROP of older files)?"""
    return bool(ob.get(SIM_PROP) or ob.get(HAND_PROP))


def write_local_result(ob, world_m):
    """Install an independent result. Its pre-simulation placement survives further local runs and a file reload."""
    sync_edit(ob)
    if not from_sim(ob):
        baseline = ob.data
        me = private_material_copy(baseline)
        me[LOCAL_INPUT] = baseline
        me[LOCAL_RECORD] = json.dumps(shape_record(ob))
        ob.data = me
    _set_world_co(ob, world_m, ob.matrix_world)
    me = ob.data
    gen = me.attributes.get(GEN_ATTR)
    if gen is not None:
        gen.data.foreach_set('vector', world_m.astype(np.float32).ravel())
    ob[SIM_PROP] = True


def restore_local_inputs(spec, names):
    """Restore both a live local result and one archived by a later Dress."""
    obs, archived = objects(spec), _kept(spec)
    restored = set()
    for n in names:
        ob = obs.get(n)
        me = ob.data if ob is not None else archived.get(n)
        if me is None or me.get(LOCAL_INPUT) is None:
            continue
        baseline = private_material_copy(me[LOCAL_INPUT])  # Other owners still refer to the saved input.
        rec = json.loads(me[LOCAL_RECORD])
        if ob is not None:
            put_shape(ob, baseline, rec)
        else:
            baseline[GO.PLACED] = GO.text()
            baseline[KEEP_PROP] = json.dumps(dict(rec, garment=garment(spec)))
            baseline.use_fake_user = True
            _retire_archive_aliases(spec,KEEP_PROP,{n},keep=baseline)
        restored.add(n)
    return restored


def drop_sim_shapes(spec, names):
    """Back to Adjusted Shape / Back to Placed Shape on these pieces: the computed shapes they hold (an object or a mesh kept at a
    Dress, from a Local Sim or a piece switched Off) dropped, so they are made from the numbers (their pose stays in
    the spec). Returns the pieces dropped."""
    names = set(names)
    obs = objects(spec)
    gone = {n for n in names if n in obs and from_sim(obs[n])}
    gone |= {n for n, me in _kept(spec).items()
             if n in names and from_sim(json.loads(me[KEEP_PROP]).get('props', {}))}
    if gone:
        forget(spec, gone)                      # the shape before Part to Seam stays (Back to Adjusted Shape restores it)
        remove(sorted(gone), spec, forget_kept=False)
    return sorted(gone)


def moved_since_made(ob):
    """Have the object's own vertices left where they were made or last written (GEN_ATTR: by a Dress, Fold, Part
    to Seam, Band on Edge), by a move as a whole or an edit?"""
    sync_edit(ob)
    me = ob.data
    n = len(me.vertices)
    gen = me.attributes.get(GEN_ATTR)
    if gen is None or n == 0 or len(gen.data) != n:
        return True
    co = np.empty(n * 3)
    me.vertices.foreach_get('co', co)
    g = np.empty(n * 3)
    gen.data.foreach_get('vector', g)
    M = np.array(ob.matrix_world)
    W = (np.c_[co.reshape(-1, 3), np.ones(n)] @ M.T)[:, :3]
    return bool(np.abs(W - g.reshape(-1, 3)).max() > MOVED_TOL)


def hand_shape(ob):
    """(flat (n, 2) mm, triangles (m, 3), world (n, 3) mm) of the object's own vertices, or None."""
    sync_edit(ob)
    me = ob.data
    fl = me.attributes.get(FLAT_ATTR)
    n = len(me.vertices)
    if fl is None or n == 0:
        return None
    co = np.empty(n * 3)
    me.vertices.foreach_get('co', co)
    W = (np.c_[co.reshape(-1, 3), np.ones(n)] @ np.array(ob.matrix_world).T)[:, :3] * 1000.0
    F = np.empty(n * 2)
    fl.data.foreach_get('vector', F)
    me.calc_loop_triangles()
    T = np.empty(len(me.loop_triangles) * 3, np.int64)
    me.loop_triangles.foreach_get('vertices', T)
    return F.reshape(-1, 2), T.reshape(-1, 3), W


def require_layout_generations(spec, names=None):
    """Reject stale flat frames before either an update or solver-input preparation."""
    from .core import material_frame as MF, spec as S
    pcs = S.piece_index(spec)
    checked = set()
    for n, ob in objects(spec).items():
        if n not in pcs or names is not None and n not in names:
            continue
        # A selected mirror half can read the other piece's Mesh. Validate that read dependency,
        # without adding its owner to the Local simulation targets.
        owner = ob.get(PROP)
        if owner not in pcs:
            raise MSG.error(MF.MaterialReferenceError, '{0}: invalid pattern-to-cloth correspondence', n)
        if ob.session_uid in checked:
            continue
        saved = json.loads(ob.data.get('ac9_material_frame', 'null'))
        MF.require_layout_generation(saved, pcs[owner])
        checked.add(ob.session_uid)


def shape_snapshot(ob, *, only_moved=False):
    """Capture the physical source once at an operation boundary; never keep RNA in the returned record.

    Existing flags are evidence, not a second persistent state. The world coordinates exclude display modifiers,
    exactly as hand_shape does. Layout coordinates remain millimeters, independent of the object's origin.
    """
    from .core.shape_source import PlacedShape
    moved = is_moved(ob)
    if only_moved and not moved:
        return None
    shape = hand_shape(ob)
    if shape is None:
        return None
    provenance = tuple(name for name, present in (
        ('result', from_sim(ob)), ('fold', bool(ob.get(FOLD_PROP))), ('seam', bool(ob.get(SEAM_PROP))),
        ('lay', bool(ob.get(LAID_PROP)))) if present)
    if not provenance:
        provenance = ('edited' if moved else 'guide',)
    flat, triangles, world = shape
    return PlacedShape(str(ob.get(PROP, '')), int(ob.session_uid), int(ob.data.session_uid), provenance,
                       flat, triangles, world, ob.get(NV_PROP), ob.get(KEY_PROP))


def set_mirror_plane(ob, plane):
    """A Mirror-modified pair object's axis set to its pair's plane (x, or y for front / back)."""
    for md in ob.modifiers:
        if md.type == 'MIRROR':
            md.use_axis = (plane != 'y', plane == 'y', False)
    if plane == 'y':
        ob[PLANE_PROP] = 'y'
    else:
        ob.pop(PLANE_PROP, None)


def _add_mirror(ob, cen, twin, plane='x'):
    ob[TWIN_PROP] = twin
    md = ob.modifiers.new("AC9 Pair", 'MIRROR')
    md.use_axis = (plane != 'y', plane == 'y', False)
    if plane == 'y':
        ob[PLANE_PROP] = 'y'
    else:
        ob.pop(PLANE_PROP, None)
    md.mirror_object = cen
    md.use_mirror_merge = False
    md.use_clip = False
    _thickness_last(ob)


# ---------------------------------------------------------------- the adjusted shapes drawn with their thickness
# The fabric's thickness drawn on the adjusted shapes too, not only on the dressed garment (user 2026-11-17: a fold over
# an internal line cannot be read without it). The same one switch and side as the garment's (Overlays > Thickness),
# a Solidify after the pair's Mirror, display only: every shape read for a run is the object's own mesh (hand_shape),
# never the evaluated one. One piece per object, so one value per object (a pair's mirrored half takes its source's),
# no vertex group: the mesh is swapped by many tools and a group's weights live on the mesh.
# Readers of the evaluated mesh (placed_face_piece, _read, box_pieces) count the vertices without it: the Solidify
# (simple) appends a copy of each vertex in the same order, so the first half are the shape's own (core_count).
THICK_MOD = "AC9_Thickness"          # the dressed garment's modifier has the same name (dress.THICK_MOD)


def thick_on(ob):
    """Is the thickness drawn on this object now (in Edit Mode it is not: the edited mesh shown as it is)?"""
    m = ob.modifiers.get(THICK_MOD)
    return m is not None and m.show_viewport and (ob.mode != 'EDIT' or m.show_in_editmode)


def core_count(ob, n_evaluated):
    """The evaluated vertices of the shape itself (with its pair's Mirror), the thickness's copies left out."""
    return n_evaluated // 2 if thick_on(ob) else n_evaluated


def _thickness_last(ob):
    """The thickness after every other modifier (a Mirror added later would mirror the copies in between)."""
    i = ob.modifiers.find(THICK_MOD)
    if 0 <= i < len(ob.modifiers) - 1:
        ob.modifiers.move(i, len(ob.modifiers) - 1)


def piece_thickness_mm(spec, name):
    """The piece's drawn thickness in mm: its fabric's, 0 with none or set to no thickness (pieces[].thickness)."""
    from .core import fabric as FA
    for pc in spec.get('pieces', []):
        if pc.get('name') == name and pc.get('thickness', True) is False:
            return 0.0
    return float(FA.thickness(FA.resolved(spec, name)) or 0.0)


def refresh_thickness(context, spec, obs=None):
    """Every placed object of the garment drawn with its piece's thickness, as the scene's switch and side say.
    Writes only what differs (called by display_state.apply on each change of what is shown)."""
    if not spec:
        return
    props = context.scene.ac9_cloth_sim
    on = bool(getattr(props, 'show_thickness', False))
    offset = {'INSIDE': -1.0, 'CENTER': 0.0, 'OUTSIDE': 1.0}.get(getattr(props, 'thickness_side', 'INSIDE'), -1.0)
    obs = objects(spec) if obs is None else obs
    for ob in {o.as_pointer(): o for o in obs.values()}.values():
        mm = piece_thickness_mm(spec, str(ob.get(PROP, ''))) if on else 0.0
        m = ob.modifiers.get(THICK_MOD)
        if mm <= 0.0:
            if m is not None:
                ob.modifiers.remove(m)
            continue
        if m is None:
            m = ob.modifiers.new(THICK_MOD, 'SOLIDIFY')
            m.show_in_editmode = False
            m.use_even_offset = False       # True shoots a vertex out at a sharp fold (as on the garment)
            m.use_rim = True
        if abs(m.thickness - mm / 1000.0) > 1e-9:
            m.thickness = mm / 1000.0
        if m.offset != offset:
            m.offset = offset
        _thickness_last(ob)


def _tag(ob, spec, piece, V):
    from . import store
    text = store.text(bpy.context)
    if text is not None:
        ob['ac9_placed_spec'] = text
    ob.pop(ORIGIN_SHIFT_PROP, None)
    ob.pop(GEN_FRAME_PROP, None)
    ob[ORG_PROP] = [float(c) * 1000.0 for c in ob.location]
    ob[PROP] = piece
    ob[GARMENT_PROP] = garment(spec)
    ob[KEY_PROP] = layout_key(V)
    ob[NV_PROP] = len(ob.data.vertices)
    from .core import material_frame as MF
    pc = next((p for p in spec['pieces'] if p['name'] == piece), None)
    if pc is not None:
        ob.data['ac9_material_frame'] = json.dumps(pc.get(MF.KEY), sort_keys=True)


def activate_side(context, spec, name, *, preparation=None):
    activate_sides(context, spec, [name], preparation=preparation)
    return objects(spec).get(name)


@PB.prepared_consumer
def activate_sides(context, spec, names, *, preparation=None):
    """Validate every requested pair before changing any pair's representation."""
    staged = []
    try:
        for name in dict.fromkeys(names):
            change = _stage_control_side(context, spec, name, preparation=preparation)
            if change is not None:
                staged.append(change)
        for commit, cleanup in staged:
            commit()
    finally:
        for commit, cleanup in staged:
            cleanup()
    invalidate_shown()
    from . import overlay, piece_look
    overlay.invalidate()
    piece_look.invalidate()
    context.view_layer.update()


def _stage_control_side(context, spec, name, *, preparation=None):
    """Make a specifically chosen mirrored half the control side, without moving either piece.

    This changes representation, not placement or pair membership. Stage every
    owned mesh and its fold/preparation metadata before replacing anything.
    A normal 3D selection still selects the whole pair; callers invoke this only
    when the other half was not selected explicitly.
    """
    from .core import spec as S, draft as DR
    from . import place_fold as PF
    ob = objects(spec).get(name)
    if ob is None or ob.get(TWIN_PROP) != name:
        return None
    source = ob[PROP]
    outlines = {p['name']: S.Outline(p) for p in spec['pieces'] if p['name'] in (source, name)}
    if set(outlines) != {source, name}:
        raise ValueError('AC9 cannot switch control: the paired pattern is missing')
    sync_edit(ob)
    plane = outlines[source].plane
    k = 1 if plane == 'y' else 0
    F, cx = _plane_c(spec, plane, source)
    T = _mirror_T(plane, cx)
    saved, kept = before_seam(spec), _kept(spec)
    if name in saved or name in kept:
        raise ValueError('AC9 cannot switch control while the other half has a separate saved shape')
    # The mesh attribute stores float32 layout points. Reflecting those can cross
    # layout_key's rounding boundary even though the pattern has not changed.
    # Use the canonical twin layout only when its vertex correspondence matches.
    from . import dress as D
    prepared = D.prepare(context, context.scene.ac9_cloth_sim.mesh_size,
                         shapes_only=True, placed_only=True, preparation=preparation)
    names = [str(n) for n in prepared['pat']['names']]
    canonical = np.asarray(prepared['pat'][f"V{names.index(name)}"], float) if name in names else None
    pending = []
    published = False

    def converted(me, record, ancestors=()):
        from . import shape_sync as SS
        from .core import material_frame as MF
        if me.session_uid in ancestors:
            raise ValueError('AC9 cannot switch control: cyclic retained material input')
        ancestors = (*ancestors, me.session_uid)
        _, source_triangles, _ = SS.require_input(me, source, expected_vertices=record.get('props', {}).get(NV_PROP),
                                               matrix=record.get('matrix'),spec=spec,prepared=prepared,twin=name,
                                               linked=any(m.type=='MIRROR' for m in ob.modifiers))
        saved_frame = json.loads(me.get('ac9_material_frame', 'null'))
        source_pc = S.piece_index(spec)[source]
        MF.require_layout_generation(saved_frame, source_pc)
        if MF.region_path(source, saved_frame) != MF.region_path(source, source_pc.get(MF.KEY)):
            raise ValueError('AC9 cannot switch control: retained material region is not current')
        if me.has_custom_normals:
            raise ValueError('AC9 cannot switch control of a shape with custom normals')
        props = dict(record.get('props', {}))
        if props.get(FOLD_PROP):
            folds = []
            for fold in json.loads(props[FOLD_PROP]):
                lid = str(fold.get('line', ''))
                if lid.startswith(PF.SEAM_KEY):
                    raise ValueError('AC9 cannot switch control of a saved seam fold; its shape was kept')
                twin = DR.twin_line(spec, source, lid)
                if twin is None or twin[0] != name:
                    raise ValueError('AC9 cannot match the saved fold to the other half: ' + lid)
                row = dict(fold, line=twin[1])
                # the saved side is an index into the mesh's two sides, not a letter: the other half's index of
                # the mirror image of that side, found by where the sides lie
                row['side'] = PF.mirror_raw_side(context, spec, source, lid, name, twin[1], int(row.get('side', 0)))
                folds.append(row)
            props[FOLD_PROP] = json.dumps(folds)
        fl = me.attributes.get(FLAT_ATTR)
        if fl is None or len(fl.data) != len(me.vertices):
            raise ValueError('AC9 cannot switch control: the saved layout correspondence is missing')
        V = np.empty(len(me.vertices) * 2)
        fl.data.foreach_get('vector', V)
        V = mirror_flat(V.reshape(-1, 2), outlines[source].B, outlines[name].B, plane)
        canonical_match = (canonical is not None and canonical.shape == V.shape
                           and np.allclose(canonical, V, atol=1e-3, rtol=0))
        if canonical_match:
            V = canonical
        q = json.loads(json.dumps(record))
        q['piece'] = name
        if 'twin' in q:
            q['twin'] = source
        if 'pattern' in q:
            if q.get('invalid') or q['pattern'] != before_seam_pattern(spec, source):
                raise ValueError('AC9 cannot switch control: the saved prepared pattern is incompatible')
            q['pattern'] = before_seam_pattern(spec, name)
        world = bool(q.get('world'))
        reflection = T @ F
        local_change = reflection if world else F
        if not world:
            M = Matrix([q['matrix'][i:i + 4] for i in range(0, 16, 4)])
            q['matrix'] = [float(v) for row in (reflection @ M @ F) for v in row]
        if GEN_FRAME_PROP in props:
            G = Matrix(np.asarray(props[GEN_FRAME_PROP]).reshape(4, 4).tolist())
            props[GEN_FRAME_PROP] = [float(v) for row in (reflection @ G @ local_change.inverted()) for v in row]
        if ORG_PROP in props:
            org = list(props[ORG_PROP])
            org[k] = 2.0 * cx / MM - org[k]
            props[ORG_PROP] = org
        if ORIGIN_SHIFT_PROP in props:
            shift = list(props[ORIGIN_SHIFT_PROP])
            shift[k] = -shift[k]
            props[ORIGIN_SHIFT_PROP] = shift
        props[KEY_PROP], props[KK_PROP] = layout_key(V), bool(canonical_match)
        q['props'] = props
        clone = private_material_copy(me)
        pending.append(clone)
        clone.transform(local_change, shape_keys=True)
        clone.flip_normals()
        clone.attributes[FLAT_ATTR].data.foreach_set('vector', V.astype(np.float32).ravel())
        for attr in clone.attributes:
            if attr.domain != 'POINT' or attr.data_type != 'FLOAT_VECTOR':
                continue
            if attr.name == GEN_ATTR or attr.name.startswith(PF.BEFORE_ATTR):
                co = np.empty(len(attr.data) * 3)
                attr.data.foreach_get('vector', co)
                co = co.reshape(-1, 3)
                co[:, k] = (2.0 * cx - co[:, k]) if attr.name == GEN_ATTR or world else -co[:, k]
                attr.data.foreach_set('vector', co.astype(np.float32).ravel())
        baseline = me.get(LOCAL_INPUT)
        if baseline is not None:
            local_record = json.loads(me[LOCAL_RECORD])
            if local_record.get('piece') != source:
                raise ValueError('AC9 cannot switch control: retained input belongs to another piece')
            saved_input, saved_record = converted(baseline, local_record, ancestors)
            saved_input.use_fake_user = False
            clone[LOCAL_INPUT] = saved_input
            clone[LOCAL_RECORD] = json.dumps(saved_record)
        clone['ac9_material_frame'] = json.dumps(S.piece_index(spec)[name].get(MF.KEY), sort_keys=True)
        clone.update()
        SS.stamp_mesh(clone, source_triangles[:, ::-1], len(me.vertices))
        return clone, q

    try:
        live, record = converted(ob.data, shape_record(ob))
        archives = []
        for prop, me in ((KEEP_PROP, kept.get(source)), (BEFORE_SEAM_PROP, saved.get(source))):
            if me is None:
                continue
            d = json.loads(me[prop])
            if prop == BEFORE_SEAM_PROP and d.get('twin', '') != name:
                raise ValueError('AC9 cannot switch control: the saved prepared pair is incompatible')
            clone, q = converted(me, d)
            clone[prop] = json.dumps(q)
            clone.use_fake_user = True
            archives.append((prop, me, clone))
        def commit():
            nonlocal published
            put_shape(ob, live, record)
            pending.remove(live)
            ob[PROP], ob[TWIN_PROP] = name, source
            if ob.name.startswith(PREFIX):
                ob.name = PREFIX + name
            ob.data.name = PREFIX + name
            for prop, old, clone in archives:
                clone.name = old.name.rsplit('_' + source, 1)[0] + '_' + name
                _retire_archive_aliases(spec,prop,{source})
                pending.remove(clone)
            published = True
        def cleanup():
            for me in pending:
                # A published root can retain its newly transformed local input.
                # On failure the parent is retired first, then that private input.
                if not published or me.users == 0:
                    bpy.data.meshes.remove(me)
            pending.clear()
        return commit, cleanup
    except Exception:
        for me in pending:
            bpy.data.meshes.remove(me)
        raise


def split_pair(context, spec, outlines, a, b, keep_shape=False):
    """Unlink: a pair's object becomes its source piece's alone. Moved by hand, the other side gets its own object
    where the mirror showed it: its own vertices the source's mirrored (an edit in Edit Mode included), its matrix the
    source's mirrored, so its pose is the mirror image of the source's and it was made at the mirror image of the
    source's start (its layout points the source's mirrored into its own outline, as the pattern mirrors a twin,
    core/pattern_build.py). Not moved, both are made again from the numbers."""
    obs = objects(spec)
    ob = obs.get(a) or obs.get(b)
    if ob is None or not ob.get(TWIN_PROP):
        return
    twin, src_name = ob[TWIN_PROP], ob[PROP]
    from . import shape_sync as SS
    # This also runs during a depsgraph projection: do not evaluate matrix_world
    # before the pair has been detached, which would reenter that same projection.
    sync_edit(ob)
    SS.require_write_source(ob,spec=spec)
    if not keep_shape and not is_moved(ob):
        remove([a, b], spec)
        return
    from .core import spec as S
    plane = outlines[src_name].plane
    k = 1 if plane == 'y' else 0
    D3 = np.array(S.mirror_diag(plane))
    src = ob.data
    n = len(src.vertices)
    co = np.empty(n * 3)
    src.vertices.foreach_get('co', co)
    co = co.reshape(-1, 3) * D3
    fl = np.empty(n * 2)
    src.attributes[FLAT_ATTR].data.foreach_get('vector', fl)
    fl_t = mirror_flat(fl.reshape(-1, 2), outlines[src_name].B, outlines[twin].B, plane)
    g = np.empty(n * 3)
    src.attributes[GEN_ATTR].data.foreach_get('vector', g)
    F, cx = _plane_c(spec, plane, src_name)
    g = g.reshape(-1, 3) * D3
    g[:, k] += 2.0 * cx
    src.calc_loop_triangles()
    T = np.empty(len(src.loop_triangles) * 3, np.int64)
    src.loop_triangles.foreach_get('vertices', T)
    me = bpy.data.meshes.new(PREFIX + twin)
    me.from_pydata(co.tolist(), [], T.reshape(-1, 3)[:, [0, 2, 1]].tolist())
    me.validate()
    me.shade_smooth()
    me.attributes.new(FLAT_ATTR, 'FLOAT2', 'POINT').data.foreach_set('vector', fl_t.astype(np.float32).ravel())
    me.attributes.new(GEN_ATTR, 'FLOAT_VECTOR', 'POINT').data.foreach_set('vector', g.astype(np.float32).ravel())
    SS.stamp_mesh(me, T.reshape(-1, 3)[:, [0, 2, 1]], n)
    nob = bpy.data.objects.new(PREFIX + twin, me)
    nob.matrix_world = _mirror_T(plane, cx) @ F @ ob.matrix_world @ F
    org = list(origin_mm(ob))
    _tag(nob, spec, twin, fl_t)
    org[k] = 2.0 * cx * 1000.0 - org[k]
    nob[ORG_PROP] = org
    if ob.get(ORIGIN_SHIFT_PROP) is not None:
        shift = list(ob[ORIGIN_SHIFT_PROP])
        shift[k] = -shift[k]
        nob[ORIGIN_SHIFT_PROP] = shift
    nob[KK_PROP] = True
    nob.color = ob.color
    _collection(context).objects.link(nob)
    for md in [m for m in ob.modifiers if m.type == 'MIRROR']:
        ob.modifiers.remove(md)
    del ob[TWIN_PROP]
    ob.pop(PLANE_PROP, None)


def join_pair(context, spec, a, b, prefer=None):
    """Link again: a side moved by hand leads (prefer: the active object's piece, when both were moved); its object
    gets the Mirror again and the other side's object goes. Neither moved: both are made again from the numbers."""
    obs = objects(spec)
    oa, ob_ = obs.get(a), obs.get(b)
    if any(ob is not None and from_sim(ob) for ob in (oa, ob_)):
        return  # the pattern link can change; output meshes keep their independent edits
    cand = [o for o in ((ob_, oa) if prefer == b else (oa, ob_)) if o is not None and is_moved(o)]
    lead = cand[0] if cand else None
    if lead is None:
        remove([a, b], spec)
        return
    other = b if lead.get(PROP) == a else a
    o2 = obs.get(other)
    if o2 is not None and o2 is not lead:
        me = o2.data
        bpy.data.objects.remove(o2)
        if me is not None and me.users == 0:
            bpy.data.meshes.remove(me)
    if not lead.get(TWIN_PROP):
        from .core import spec as S
        _add_mirror(lead, center_empty(context, spec, other), other, S.pair_plane(spec, other))


def origin_mm(ob):
    """The world point (mm) the object was made round (its pose's pivot): ORG_PROP, else (an object made before
    2026-10-14) the middle of where its vertices were made."""
    if ob.get(ORG_PROP) is not None:
        return np.asarray(ob[ORG_PROP], float)
    g = ob.data.attributes.get(GEN_ATTR)
    if g is None or not len(g.data):
        return np.array(ob.location) * 1000.0
    G = np.empty(len(g.data) * 3)
    g.data.foreach_get('vector', G)
    G = G.reshape(-1, 3) * 1000.0
    return 0.5 * (G.min(0) + G.max(0))


def pose_of(ob):
    """The object's move as a whole from where it was made: {'loc': mm, 'rot': deg (Euler XYZ)}, None if none.
    A scale is not part of it (it stays in the object, as an edit)."""
    shift = np.asarray(ob.get(ORIGIN_SHIFT_PROP, (0.0, 0.0, 0.0)), float)
    canonical = ob.matrix_world @ Matrix.Translation((-shift).tolist())
    loc, q, _sc = canonical.decompose()
    L = np.array(loc) * 1000.0 - (origin_mm(ob) - shift * 1000.0)
    E = np.degrees(np.array(q.to_euler('XYZ')))
    if np.abs(L).max() < POSE_MM and np.abs(E).max() < POSE_DEG:
        return None
    return {'loc': [round(float(x), 4) + 0.0 for x in L], 'rot': [round(float(x), 5) + 0.0 for x in E]}


def pose_matrix(pose, org_mm):
    """The object matrix of a pose about org_mm (the identity's location org_mm: as made)."""
    from mathutils import Euler
    loc = np.asarray(org_mm, float) + (np.asarray(pose['loc'], float) if pose else 0.0)
    R = Euler(np.radians(pose['rot']).tolist(), 'XYZ').to_matrix().to_4x4() if pose else Matrix.Identity(4)
    return Matrix.Translation((loc * MM).tolist()) @ R


def matrix_for_pose(ob, pose):
    """Apply a canonical saved pose while keeping the display origin on its piece."""
    shift = np.asarray(ob.get(ORIGIN_SHIFT_PROP, (0.0, 0.0, 0.0)), float)
    scale = ob.matrix_world.to_scale()
    return (pose_matrix(pose, origin_mm(ob) - shift * 1000.0)
            @ Matrix.Diagonal((*scale, 1.0)) @ Matrix.Translation(shift.tolist()))


def _recentred(me, record, shift=None):
    """(shift, record) putting a shape's origin on its vertices' mean, the world shape and canonical pose kept: the
    local shift and the record (matrix, ORG / ORIGIN_SHIFT / GEN_FRAME) for it. None when there is nothing to move.
    shift given: the record for that shift (the one the object's matrix took, see center_in_place)."""
    if record.get('world'):
        return None  # World-coordinate archives have no local origin to recenter.
    if not me.vertices:
        return None
    if shift is None:
        co = np.empty(len(me.vertices) * 3)
        me.vertices.foreach_get('co', co)
        shift = co.reshape(-1, 3).mean(0)
    if np.abs(shift).max() < 1e-7:
        return None
    q = json.loads(json.dumps(record))
    M = Matrix([q['matrix'][r * 4:r * 4 + 4] for r in range(4)])
    org = q['props'].get(ORG_PROP)
    if org is None:
        gen = me.attributes.get(GEN_ATTR)
        G = np.empty(len(me.vertices) * 3)
        if gen is not None:
            gen.data.foreach_get('vector', G)
            G = G.reshape(-1, 3)
            org = (0.5 * (G.min(0) + G.max(0)) * 1000.0).tolist()
        else:
            org = (np.array(M.translation) * 1000.0).tolist()
    q['props'][ORG_PROP] = (np.asarray(org) + shift * 1000.0).tolist()
    q['props'][ORIGIN_SHIFT_PROP] = (np.asarray(q['props'].get(ORIGIN_SHIFT_PROP, (0, 0, 0))) + shift).tolist()
    if GEN_FRAME_PROP in q['props']:
        frame = np.asarray(q['props'][GEN_FRAME_PROP]).reshape(4, 4)
        q['props'][GEN_FRAME_PROP] = (frame @ np.asarray(Matrix.Translation(shift.tolist()))).ravel().tolist()
    q['matrix'] = [float(v) for row in (M @ Matrix.Translation(shift.tolist())) for v in row]
    return shift, q


def _shift_mesh(me, shift):
    """Move a mesh's vertices (and its saved before-fold positions) by -shift, in its own local frame."""
    me.transform(Matrix.Translation((-shift).tolist()), shape_keys=True)
    for attr in me.attributes:
        if attr.name.startswith('ac9_fold_before_') and attr.domain == 'POINT' and attr.data_type == 'FLOAT_VECTOR':
            V = np.empty(len(attr.data) * 3)
            attr.data.foreach_get('vector', V)
            attr.data.foreach_set('vector', (V.reshape(-1, 3) - shift).astype(np.float32).ravel())
    me.update()


def _pair_follower(ob, obs):
    """The object following ob mirrored (its pair's following side, held by the AC9_Pair constraint), or None."""
    fol = obs.get(ob.get(FOLLOWER_PROP)) if ob is not None and ob.get(FOLLOWER_PROP) else None
    c = fol.constraints.get('AC9_Pair') if fol is not None and fol is not ob else None
    return fol if c is not None and c.target is ob else None


def center_in_place(context, spec, ob):
    """The origin back on a placed object's shape without another mesh: its own vertices moved, the matrix and the
    pose records with them (world shape unchanged). For a shape written where datablocks must not change (a fold
    typed in the Tool tab's field runs from a property's setter: no undo step of its own, CLAUDE.md "Undo"), so
    nothing is installed, freed or relinked. Left as they are: a pair's two sides as two objects (the follower is placed
    by its leader's frame, and moving the leader would rewrite the follower, which a fold of the leader leaves exactly
    as it was), an object in Edit Mode, and a mesh shared with another user or protected. Returns True when moved."""
    if ob is None or ob.get(LEAD_PROP) or ob.mode == 'EDIT' or _pair_follower(ob, objects(spec)) is not None:
        return False
    me = ob.data
    if me.users - int(me.use_fake_user) > 1 or _protected_mesh(me):
        return False
    record = shape_record(ob)
    got = _recentred(me, record)
    if got is None:
        return False
    before = np.array(ob.matrix_world, float)
    ob.matrix_world = Matrix([got[1]['matrix'][r * 4:r * 4 + 4] for r in range(4)])
    # the shift the stored (single precision) matrix took, not the one asked: the pose records add it in double, and
    # the difference added up step by step (a Fold field dragged 2000 steps: 4e-4 mm, towards pose_of's 1e-3)
    taken = (np.linalg.inv(before) @ np.array(ob.matrix_world, float))[:3, 3]
    got = _recentred(me, record, shift=taken)
    if got is None:
        ob.matrix_world = Matrix(before.tolist())
        return False
    shift, q = got
    _shift_mesh(me, shift)
    for p in KEEP_OB_PROPS:
        ob.pop(p, None)
    for p, v in q['props'].items():
        ob[p] = v
    invalidate_shown()
    return True


def center_control_origins(context, spec, obs):
    """Put native gizmos on their source geometry, keeping shape and canonical pose.

    show_placed and build (each object it makes) call this. Each live/kept/prepared shape carries
    its own local frame; no current-world translation is copied into an archive.
    A pair's following side (LEAD_PROP) is left as it is, as build and write_shape do: its matrix is its leader's
    (the AC9_Pair constraint), so the matrix moved by the shift is undone and only the vertices' shift back shows.
    A follower remeshed alone (Refresh after its piece's pattern changed, its leader unchanged) then sat off where it
    was made by the shift (0.39 mm on a test shirt) and counted as moved by hand: placed again, it was never made again.
    """
    obs = [ob for ob in obs if not ob.get(LEAD_PROP)]
    staged = []
    pending = []
    def centered(me, record):
        got = _recentred(me, record)
        if got is None:
            return None
        shift, q = got
        clone = private_material_copy(me)
        pending.append(clone)
        _shift_mesh(clone, shift)
        return clone, q
    obs_all = objects(spec)
    try:
        scope = {ob[PROP] for ob in obs}
        saved, kept = before_seam(spec,names=scope), _kept(spec,names=scope)
        for ob in set(obs):
            sync_edit(ob)
            item = centered(ob.data, shape_record(ob))
            if item is not None:
                staged.append((ob, None, ob.data, *item))
            for prop, meshes in ((KEEP_PROP, kept), (BEFORE_SEAM_PROP, saved)):
                me = meshes.get(ob[PROP])
                if me is None:
                    continue
                item = centered(me, json.loads(me[prop]))
                if item is not None:
                    staged.append((None, prop, me, *item))
        # a leader's follower copies the leader's matrix (mirrored): the leader's matrix moved by its shift carried
        # the follower off its shape by that shift mirrored, and it then counted as moved by hand, so placing again
        # never made it again (a pair of trouser legs 2026-11-22: the follower 62 mm off its pair's mirror image).
        # Its world shape is kept, as link does.
        followers = []
        for ob, *_rest in staged:
            fol = _pair_follower(ob, obs_all)
            if fol is not None:
                followers.append((fol, _world_co(fol), fol.matrix_world.copy()))
        for ob, prop, old, clone, record in staged:
            if ob is not None:
                put_shape(ob, clone, record)
                clone.name = PREFIX + ob[PROP]
            else:
                name = old.name
                clone[prop] = json.dumps(record)
                clone.use_fake_user = True
                _retire_archive_aliases(spec,prop,{record['piece']},keep=clone)
                clone.name = name
            pending.remove(clone)
        if followers:
            context.view_layer.update()
            for fol, W, old_matrix in followers:
                _set_world_co(fol, W, fol.matrix_world, from_matrix=old_matrix)
    finally:
        for me in pending:
            bpy.data.meshes.remove(me)
    invalidate_shown()
    context.view_layer.update()


def same_pose(p, q):
    if not p or not q:
        return not p and not q
    return (np.abs(np.subtract(p['loc'], q['loc'])).max() < POSE_MM
            and np.abs(np.subtract(p['rot'], q['rot'])).max() < POSE_DEG * 10)


def _bary_extend(Q, Vr, T, Xr):
    """dress._bary_map, but a point outside the reference piece is carried by its nearest triangle's plane (not
    clamped onto the old outline): a pattern made larger grows on its adjusted shape too (user 2026-10-26)."""
    from mathutils.kdtree import KDTree
    Q = np.asarray(Q, np.float64)
    A, B, C = Vr[T[:, 0]], Vr[T[:, 1]], Vr[T[:, 2]]
    cen = (A + B + C) / 3.0
    k = min(16, len(T))
    tree = KDTree(len(T))
    for i, c in enumerate(cen):
        tree.insert((float(c[0]), float(c[1]), 0.0), i)
    tree.balance()
    cand = np.array([[i for _co, i, _d in tree.find_n((float(q[0]), float(q[1]), 0.0), k)] for q in Q], np.int64)
    a, v0, v1 = A[cand], B[cand] - A[cand], C[cand] - A[cand]
    v2 = Q[:, None, :] - a
    d00 = (v0 * v0).sum(-1); d01 = (v0 * v1).sum(-1); d11 = (v1 * v1).sum(-1)
    d20 = (v2 * v0).sum(-1); d21 = (v2 * v1).sum(-1)
    den = d00 * d11 - d01 * d01
    with np.errstate(divide='ignore', invalid='ignore'):
        v = (d11 * d20 - d01 * d21) / den
        w = (d00 * d21 - d01 * d20) / den
    u = 1 - v - w
    worst = np.nan_to_num(np.minimum(np.minimum(u, v), w), nan=-np.inf)
    j = np.argmax(worst, 1)
    r = np.arange(len(Q))
    W = np.stack([u[r, j], v[r, j], w[r, j]], 1)
    t = cand[r, j]
    return W[:, 0:1] * Xr[T[t, 0]] + W[:, 1:2] * Xr[T[t, 1]] + W[:, 2:3] * Xr[T[t, 2]]


def remesh_candidate(ob, V, T, extend=False, *, material_target=None):
    """Build a private material mesh; do not change a live object or seam backup."""
    from . import dress as D
    from .core import shape_source as SH
    from . import shape_sync as SS
    SS.require_write_source(ob,material_target=material_target)
    me = ob.data; n = len(me.vertices)
    Fp, co, G = np.empty(n*2), np.empty(n*3), np.empty(n*3)
    me.attributes[FLAT_ATTR].data.foreach_get('vector', Fp)
    me.vertices.foreach_get('co', co)
    me.attributes[GEN_ATTR].data.foreach_get('vector', G)
    Fp = Fp.reshape(-1, 2); V = np.asarray(V, float)
    To = np.array([p.vertices[:] for p in me.polygons], np.int64)
    bm = _bary_extend if extend else D._bary_map
    co2 = SH.carry(V, Fp, To, co.reshape(-1, 3), bm)[0]
    G2 = SH.carry(V, Fp, To, G.reshape(-1, 3), bm)[0]
    from .shape_sync import material_candidate
    with material_candidate(me.name) as new:
        new.from_pydata(co2.tolist(), [], np.asarray(T, np.int64).tolist())
        new.validate()
        new.shade_smooth()
        new.attributes.new(FLAT_ATTR, 'FLOAT2', 'POINT').data.foreach_set('vector', V.astype(np.float32).ravel())
        new.attributes.new(GEN_ATTR, 'FLOAT_VECTOR', 'POINT').data.foreach_set('vector', G2.astype(np.float32).ravel())
        from .core import material_frame as MF
        for key in ('ac9_material_frame',):
            if key in me:
                new[key] = me[key]
        for a in list(me.attributes):        # a fold's shape before it (place_fold.BEFORE_ATTR) carried too
            if a.name.startswith("ac9_fold_before_") and a.data_type == 'FLOAT_VECTOR' and a.domain == 'POINT':
                B = np.empty(n * 3)
                a.data.foreach_get('vector', B)
                B2 = SH.carry(V, Fp, To, B.reshape(-1, 3), bm)[0]
                new.attributes.new(a.name, 'FLOAT_VECTOR', 'POINT').data.foreach_set('vector', B2.astype(np.float32).ravel())
        for m in me.materials:
            new.materials.append(m)
        from . import look_apply as LA
        LA.ensure_uv_placed(new)
        SS.stamp_mesh(new, T, len(V))
        return new


def publish_remesh(ob, new, V, T):
    """Publish one checked candidate; the operation owner protects all affected sources."""
    from . import store
    me = ob.data
    for saved in bpy.data.meshes:
        if saved.get(BEFORE_SEAM_PROP):
            d = json.loads(saved[BEFORE_SEAM_PROP])
            if (d['piece'] == ob.get(PROP) and d['garment'] == ob.get(GARMENT_PROP)
                    and GO.owns(saved, GO.PLACED, store.get(bpy.context)[0],
                                owner=ob.get(GO.PLACED, GO.CURRENT), legacy_name=d['garment'])):
                d['invalid'] = True
                saved[BEFORE_SEAM_PROP] = json.dumps(d)
    ob.data = new
    if me.users == 0 and not _protected_mesh(me):bpy.data.meshes.remove(me)
    ob[KEY_PROP] = layout_key(V)
    ob[NV_PROP] = len(new.vertices)
    invalidate_shown()


def remesh(ob, V, T, extend=False):
    """Give the object a new material mesh; pattern growth uses extend=True."""
    publish_remesh(ob, remesh_candidate(ob, V, T, extend), V, T)


def has_edits(ob):
    """Were the object's own vertices edited (Edit Mode), beyond a move as a whole?"""
    if ob.get(NV_PROP) is not None and len(ob.data.vertices) != int(ob[NV_PROP]):
        return True
    g = ob.data.attributes.get(GEN_ATTR)
    n = len(ob.data.vertices)
    if g is None or len(g.data) != n or n == 0:
        return True
    co = np.empty(n * 3)
    ob.data.vertices.foreach_get('co', co)
    G = np.empty(n * 3)
    g.data.foreach_get('vector', G)
    # made with its vertices at (where made - its origin); an Unlink side's: the source's mirrored, as its GEN
    return bool(np.abs(generated_co(ob, co.reshape(-1, 3)) - G.reshape(-1, 3)).max() > MOVED_TOL)


def sync_pose(context, spec):
    """The placed objects' poses written to the spec's placement (a mirrored pair's object: its twin gets the
    mirror image). Returns the new spec, or None when nothing changed. Called at the start of the AC9 operators
    that read the placement (Dress, Place, Adjust, Center, the pose fields, Mirror Placement...)."""
    from .core import spec as S
    if not spec or not spec.get('placement'):
        return None
    leave_edit(context)
    from . import control_basis as CB
    projected = CB.project_pose(context, spec, consume=True)
    spec = projected or spec
    pl = spec['placement']
    new = {}
    # the garment's center moved as an empty (user 2026-11-17): read back, the spec is the truth from here
    c_new = None
    c = S.garment_center(spec)
    gc = find_garment_center(spec) if c is not None else None
    if gc is not None:
        o = [float(v) * 1000.0 for v in gc.matrix_world.translation]
        if max(abs(o[i] - c[i]) for i in range(3)) > 0.01:
            c_new = o
    for ob in {o.name: o for o in objects(spec).values()}.values():
        n = ob.get(PROP)
        if n not in pl or ob.get(LEAD_PROP) or from_sim(ob):
            continue
        p = pose_of(ob)
        if not same_pose(p, pl[n].get('pose')):
            new[n] = p
        tw = ob.get(TWIN_PROP) or ob.get(FOLLOWER_PROP)
        if tw and tw in pl:
            pm = S.mirror_pose(p, S.pair_plane(spec, n))
            if not same_pose(pm, pl[tw].get('pose')):
                new[tw] = pm
    if not new and c_new is None:
        return projected
    sp = S.loads(S.dumps(spec))
    if c_new is not None:
        S.set_garment_center(sp, c_new)
        sp['placement'], _ = S.mirror_twins(sp)       # the pairs about it placed again in the spec
    for n, p in new.items():
        if p:
            sp['placement'][n]['pose'] = p
        else:
            sp['placement'][n].pop('pose', None)
    return sp


def _mesh(name, flat, tris, X_mm, origin_mm):
    from .shape_sync import material_candidate
    with material_candidate(name) as me:
        V = (np.asarray(X_mm, float) - origin_mm) * MM
        me.from_pydata(V.tolist(), [], np.asarray(tris, np.int64).tolist())
        me.validate()
        me.shade_smooth()           # drawn smooth like the dressed garment (user 2026-10-15)
        a = me.attributes.new(FLAT_ATTR, 'FLOAT2', 'POINT')
        a.data.foreach_set('vector', np.asarray(flat, np.float32).ravel())
        g = me.attributes.new(GEN_ATTR, 'FLOAT_VECTOR', 'POINT')
        g.data.foreach_set('vector', (np.asarray(X_mm, float) * MM).astype(np.float32).ravel())
        from . import look_apply as LA                # the UV as the garment's: a look's texture in the same place
        LA.ensure_uv_placed(me)
        from .shape_sync import stamp_mesh
        stamp_mesh(me, tris, len(flat))
        return me


def build(context, spec, pat, tris, X, pairs, keep_moved=True, only=None, *, link=True):
    """Make the objects from a start shape (dress.prepare(..., shapes_only=True)): X per piece (world mm), pairs =
    [(src, tgt)] piece indices mirrored (tgt made by the Mirror modifier). Moved objects are kept (keep_moved) and
    their pieces skipped. A piece with a pose in the spec (moved by hand before) is made moved by it. Returns (made, kept, notes): notes = the sides of pairs shown as two
    objects that were placed apart and now follow their pair mirrored (link_pairs, 2026-11-04). only: these pieces (with their pairs) alone,
    the other pieces' objects left as they are (a dressed garment with a few pieces Reset, user 2026-10-20)."""
    from .core import spec as S
    coll = _collection(context)
    cen = center_empty(context, spec)
    names = [str(n) for n in pat['names']]
    poses = placement_poses(spec)
    old = objects(spec)
    if only is not None:
        only = set(only)
        only |= {names[t_] for s_, t_ in pairs if names[s_] in only} | {names[s_] for s_, t_ in pairs if names[t_] in only}
        old = {n: ob for n, ob in old.items() if n in only}
    back = _kept(spec,names=only)
    independent = {n for n, ob in old.items() if from_sim(ob)}
    independent.update(n for n, me in back.items() if from_sim(json.loads(me[KEEP_PROP])['props']))
    if independent:
        detach_result_pairs(context, spec, independent)
        old = objects(spec)
        pairs = [(a, b) for a, b in pairs if names[a] not in independent and names[b] not in independent]
    kept = set()
    for n, ob in old.items():
        if keep_moved and is_moved(ob):
            kept.add(n)
    back = _kept(spec,names=only)                # scoped reads leave other pieces' conflicts untouched
    remove([n for n in old if n not in kept], spec)
    tgt_of = {}
    for s_, t_ in pairs:
        if only is not None and names[s_] not in only:
            continue
        if (names[t_] in kept or names[t_] in back) and not (names[s_] in kept or names[s_] in back):
            s_, t_ = t_, s_                     # the side moved by hand leads
        tgt_of[s_] = t_
    tgts = set(tgt_of.values())
    from .core import spec as S_
    for s_, t_ in tgt_of.items():
        ob = objects(spec).get(names[s_])
        if names[s_] in kept and ob is not None and not ob.get(TWIN_PROP):
            other = objects(spec).get(names[t_])
            if other is not None and other is not ob:
                remove([names[t_]], spec)
            _add_mirror(ob, center_empty(context, spec, names[s_]), names[t_], S_.pair_plane(spec, names[s_]))
        elif names[s_] in kept and ob is not None:
            set_mirror_plane(ob, S_.pair_plane(spec, names[s_]))      # kept, its pair's plane changed since
            for md in ob.modifiers:
                if md.type == 'MIRROR' and md.name == "AC9 Pair":
                    md.mirror_object = center_empty(context, spec, names[s_])      # ... or its plane's place
    made = []
    from . import placement as PL_
    body_fp = PL_.body_fingerprint(context)
    for i, n in enumerate(names):
        if i in tgts or n in kept or (only is not None and n not in only):
            continue
        Xi = np.asarray(X[i], float)
        org = 0.5 * (Xi.min(0) + Xi.max(0))
        ob = bpy.data.objects.new(PREFIX + n, _mesh(PREFIX + n, pat[f"V{i}"], tris[i], Xi, org))
        # matrix_world, not location only: it stays the identity until the depsgraph runs, and a shape read at once
        # (a Reset after the Dress removed the objects, dress.write_placed) came out moved by -org
        ob.matrix_world = Matrix.Translation(tuple(org * MM))
        _tag(ob, spec, n, pat[f"V{i}"])
        ob[BODY_PROP] = body_fp
        from . import look_apply as LA
        LA.apply_piece(ob, spec, n)
        # the pieces' generated positions were written in world coordinates; the object's matrix is a translation, so
        # the comparison in is_moved holds from the start -- unless it has a pose: then it starts moved
        if n in poses:
            ob.matrix_world = pose_matrix(poses[n], org)
        if n in back and back[n].get(KEEP_PROP):
            _give_back(ob, back[n])
            LA.apply_piece(ob, spec, n)
        if i in tgt_of:
            _add_mirror(ob, center_empty(context, spec, n), names[tgt_of[i]], S_.pair_plane(spec, n))
        ob.color = (0.55, 0.75, 1.0, 1.0)
        ob.pop('ac9_problems', None)        # diagnose.PROP: a placed piece made again starts with none
        coll.objects.link(ob)
        made.append(n)
    # a pair shown as two objects: the second follows the first mirrored; notes = followers placed apart by hand
    # before, which go to their pair's mirror image (design review 11/04: told, not moved silently)
    # A batch may finish generated geometry in its canonical object frames before installing pair constraints.
    notes = link_pairs(context, spec) if link else []
    # the origin on the piece from the start, not only after Move by Hand: a placed piece selected by a click and
    # turned with R turns about its own middle (user 2026-11-17: the origin was 34 mm off the piece's middle; it is
    # made round the middle of its bounding box, which on a piece bent round a cylinder lies off the piece). World
    # shape and saved pose unchanged (ORIGIN_SHIFT_PROP); a pair's following side stays under its leader.
    obs = objects(spec)
    center_control_origins(context, spec, [obs[n] for n in made if n in obs and not obs[n].get(LEAD_PROP)])
    from . import display_state
    display_state.apply(context, spec, allow_split=True)
    return made, sorted(kept), notes


# ---------------------------------------------------------------- a pair not mirror-meshed as one (user 2026-11-04 b-1)
# A pair whose two meshes are not mirror images (a sleeve meshed 512 / 516 vertices) is two objects; the second
# follows the first mirrored: parented to an empty whose matrix is the x mirror at the center, with a Copy Transforms
# of the leader in its own (local) space, so its world matrix is Mirror @ leader and its vertices are kept in that
# frame. G / R / the Gizmo move the leader and the follower moves at once, mirrored (one undo step). Its world
# vertices stay where they were, so everything reading matrix_world @ co reads it as before.

def _mirror_empty(context, spec, plane='x', piece=None):
    """The empty a follower is parented to: the mirror in x (or, front / back, in y) about the center (the pair of
    `piece`: about its own plane position when it has one; about the garment's center, followed as it is moved)."""
    from .core import spec as S
    cen = center_empty(context, spec, piece)
    if piece and S.uses_center(spec, piece):
        return _following_mirror(context, spec, plane, cen)
    key = _pair_key(spec, piece) if S.stored_mirror_at(spec, piece) is not None and piece else None
    name = MIRROR_NAME + ("_Y" if plane == 'y' else "") + (":" + key if key else "")
    ob = GO.auxiliary(name, spec, context)
    if ob is None:
        ob = bpy.data.objects.new(name, None)
        _record_aux(context, ob)
        ob[GO.PLACED] = GO.text(context=context)
        ob.empty_display_size = 0.05
        ob.hide_select = True
        ob.hide_viewport = True
        _collection(context).objects.link(ob)
    C = Matrix.Translation(cen.location)
    ob.matrix_world = C @ Matrix.Diagonal((*S.mirror_diag(plane), 1.0)) @ C.inverted()
    return ob


def _following_mirror(context, spec, plane, cen):
    """The mirror about the garment's center `cen`, following it while it is moved (user 2026-11-17: the other side
    goes the opposite way at once): scale -1 across the plane's axis, that coordinate 2 c by a driver, so its matrix is
    T(2 c) S = C S C^-1 for any c."""
    from .core import spec as S
    k = S.axis_of(plane)
    name = MIRROR_NAME + ("_Y" if plane == 'y' else "") + ":C:" + garment(spec)
    ob = GO.auxiliary(name, spec, context)
    if ob is None:
        ob = bpy.data.objects.new(name, None)
        _record_aux(context, ob)
        ob[GO.PLACED] = GO.text(context=context)
        ob.empty_display_size = 0.05
        ob.hide_select = True
        ob.hide_viewport = True
        _collection(context).objects.link(ob)
    ob.parent = None
    ob.rotation_euler = (0.0, 0.0, 0.0)
    sc = [1.0, 1.0, 1.0]
    sc[k] = -1.0
    ob.scale = sc
    loc = [0.0, 0.0, 0.0]
    loc[k] = 2.0 * cen.location[k]
    ob.location = loc
    # its matrix written too: a hidden empty no one is parented to yet is not evaluated by the update below, and a
    # follower linked under it would keep its vertices under the identity (measured: the back panel shown on the front)
    ob.matrix_world = Matrix.Translation(loc) @ Matrix.Diagonal((*sc, 1.0))
    if ob.animation_data is not None:
        for fc in list(ob.animation_data.drivers):
            ob.animation_data.drivers.remove(fc)
    fc = ob.driver_add('location', k)
    drv = fc.driver
    drv.type = 'SCRIPTED'
    var = drv.variables.new()
    var.name = 'c'
    var.type = 'TRANSFORMS'
    var.targets[0].id = cen
    var.targets[0].transform_type = 'LOC_Y' if plane == 'y' else 'LOC_X'
    var.targets[0].transform_space = 'WORLD_SPACE'
    drv.expression = '2 * c'                  # a simple expression: runs without Python scripts allowed
    context.view_layer.update()
    return ob


def _world_co(ob):
    me = ob.data
    co = np.empty(len(me.vertices) * 3)
    me.vertices.foreach_get('co', co)
    return (np.c_[co.reshape(-1, 3), np.ones(len(me.vertices))] @ np.array(ob.matrix_world).T)[:, :3]


def generation_frame(ob):
    """Object local to unposed generated world; linking changes this frame, moving a gizmo does not."""
    value = ob.get(GEN_FRAME_PROP)
    return np.asarray(value).reshape(4, 4) if value is not None else np.asarray(Matrix.Translation((origin_mm(ob) * MM).tolist()))


def generated_co(ob, local, *, inverse=False):
    """Convert local meters to generated meters, or invert it, including separate reflected follower frames."""
    frame = generation_frame(ob)
    if inverse:
        frame = np.linalg.inv(frame)
    return (np.c_[local, np.ones(len(local))] @ frame.T)[:, :3]


def _set_world_co(ob, W, M, *, from_matrix=None):
    """Write world vertices under M; a frame change carries local fold history through the same transform."""
    Mi = np.array(M.inverted())
    mesh = writable_mesh(ob)
    mesh.vertices.foreach_set('co', (np.c_[W, np.ones(len(W))] @ Mi.T)[:, :3].astype(np.float32).ravel())
    if from_matrix is not None:
        transform = Mi @ np.asarray(from_matrix)
        ob[GEN_FRAME_PROP] = (generation_frame(ob) @ np.linalg.inv(transform)).ravel().tolist()
        for attribute in mesh.attributes:
            if attribute.name.startswith('ac9_fold_before_') and attribute.data_type == 'FLOAT_VECTOR':
                values = np.empty((len(attribute.data), 3))
                attribute.data.foreach_get('vector', values.ravel())
                local = (np.c_[values, np.ones(len(values))] @ transform.T)[:, :3]
                attribute.data.foreach_set('vector', local.astype(np.float32).ravel())
    mesh.update()


def set_matrix(ob, M):
    """Put the object at world matrix M; a follower is put there by moving its leader (it copies the leader)."""
    c = ob.constraints.get('AC9_Pair')
    # the follower's own mirror (front / back, or a pair's own plane), not the shared x one
    E = ob.parent if ob.parent is not None and ob.parent.name.startswith(MIRROR_NAME) else bpy.data.objects.get(MIRROR_NAME)
    if c is not None and c.target is not None and E is not None:
        c.target.matrix_world = E.matrix_world @ M      # follower = Mirror @ leader, Mirror its own inverse
    else:
        ob.matrix_world = M
    bpy.context.view_layer.update()


def _mirror_gap(lead, ob, plane='x'):
    """(mm, A): how far (the worst vertex) ob is from where its leader's pose mirrored puts it, and the world matrix
    A taking it there."""
    from .core import spec as S
    pl, po = pose_of(lead), pose_of(ob)
    org = origin_mm(ob) - np.asarray(ob.get(ORIGIN_SHIFT_PROP, (0.0, 0.0, 0.0)), float) * 1000.0
    A = np.array(pose_matrix(S.mirror_pose(pl, plane), org) @ pose_matrix(po, org).inverted())
    Wm = _world_co(ob)
    Wn = (np.c_[Wm, np.ones(len(Wm))] @ A.T)[:, :3]
    return float(np.linalg.norm(Wn - Wm, axis=1).max()) * 1000.0, Matrix(A.tolist())


def link(context, spec, lead, ob):
    """Make ob (a pair's side not mirror-meshed) follow lead mirrored, its world shape kept."""
    if ob.mode == 'EDIT':
        ob.update_from_editmode()
    W = _world_co(ob)
    old_matrix = ob.matrix_world.copy()
    from .core import spec as S
    plane = S.pair_plane(spec, ob.get(PROP, ''))
    E = _mirror_empty(context, spec, plane, ob.get(PROP))
    if plane == 'y':
        ob[PLANE_PROP] = 'y'
    else:
        ob.pop(PLANE_PROP, None)
    ob.parent = E
    ob.matrix_parent_inverse = Matrix.Identity(4)
    ob.matrix_basis = Matrix.Identity(4)
    c = ob.constraints.get('AC9_Pair') or ob.constraints.new('COPY_TRANSFORMS')
    c.name = 'AC9_Pair'
    c.target = lead
    c.target_space, c.owner_space = 'WORLD', 'LOCAL'
    matrix = E.matrix_world @ lead.matrix_world
    _set_world_co(ob, W, matrix, from_matrix=old_matrix)
    ob[LEAD_PROP] = lead[PROP]
    lead[FOLLOWER_PROP] = ob[PROP]


def make_lead(context, spec, name):
    """The side `name` of a linked pair made the one moved, its partner following it mirrored; both shapes stay where
    they are. Returns its object."""
    obs = objects(spec)
    ob = obs.get(name)
    if ob is None or not ob.get(LEAD_PROP):
        return ob
    c = ob.constraints.get('AC9_Pair')
    lead = c.target if c is not None else obs.get(ob[LEAD_PROP])
    unlink(ob)
    if lead is not None and lead is not ob:
        context.view_layer.update()
        link(context, spec, ob, lead)
    context.view_layer.update()
    return ob


def unlink(ob):
    """ob follows no one any more, its world shape kept (a rigid matrix again: the leader's move mirrored)."""
    c = ob.constraints.get('AC9_Pair')
    if not ob.get(LEAD_PROP) and c is None:
        return
    if ob.mode == 'EDIT':
        ob.update_from_editmode()
    W = _world_co(ob)
    old_matrix = ob.matrix_world.copy()
    lead = c.target if c is not None else None
    if c is not None:
        ob.constraints.remove(c)
    if lead is not None and lead.get(FOLLOWER_PROP) == ob.get(PROP):
        del lead[FOLLOWER_PROP]
    ob.parent = None
    ob.matrix_world = Matrix.Identity(4)
    # the matrix its pose in the spec gives (its leader's mirrored), so pose_of reads that pose from it again
    from .core import spec as S
    M = matrix_for_pose(ob, S.mirror_pose(pose_of(lead), ob.get(PLANE_PROP, 'x')) if lead is not None else None)
    ob.matrix_world = M
    _set_world_co(ob, W, M, from_matrix=old_matrix)
    ob.pop(LEAD_PROP, None)


def detach_result_pairs(context, spec, independent):
    """A result can occupy either half of a pair. Keep each side's world shape and leave the pattern link intact."""
    from .core import spec as S
    obs = objects(spec)
    context.view_layer.update()  # load_post may precede evaluation of saved object and constraint matrices
    for ob in {obs[n] for n in independent if n in obs}:
        twin = ob.get(TWIN_PROP)
        if twin:
            src = ob[PROP]
            split_pair(context, spec, S.Outlines(S.piece_index(spec)), src, twin, keep_shape=True)
            other = objects(spec)[twin]
            if ob.get('ac9_placed_spec') is not None:
                other['ac9_placed_spec'] = ob['ac9_placed_spec']
            from . import look_apply
            look_apply.ensure_uv_placed(other.data)
            look_apply.apply_piece(other, spec, twin)
            refresh_thickness(context, spec, {twin: other})
            if from_sim(ob):
                other[SIM_PROP] = True  # legacy shared result had that same mirrored surface on screen
        follower = obs.get(ob.get(FOLLOWER_PROP)) if ob.get(FOLLOWER_PROP) else ob
        if follower is not None and follower.get(LEAD_PROP):
            unlink(follower)
    context.view_layer.update()


def detach_legacy_results(context, spec):
    """Older Local results may still have the modifier or constraint which drives both sides."""
    coupled = {n for n, ob in objects(spec).items() if from_sim(ob) and ob.is_editable and
               (ob.get(TWIN_PROP) or ob.get(LEAD_PROP) or ob.get(FOLLOWER_PROP))}
    from .core import material_frame as MF
    ready = set()
    for n in coupled:
        try:
            require_layout_generations(spec, {n})
        except MF.MaterialReferenceError:
            # Selection must remain possible for explicit recovery. Do not promote
            # an unresolved shared shape into a freshly tagged independent piece.
            continue
        ready.add(n)
    if ready:
        detach_result_pairs(context, spec, ready)


def placement_poses(spec):
    """Effective free transforms, using the same leader rule as separate-object pair linking."""
    from .core import spec as S
    pl = S.mirror_twins(spec)[0]
    poses = {n: p['pose'] for n, p in pl.items() if p.get('pose')}
    for a, b in S.placement_pairs(spec):
        lead, fol = (b, a) if poses.get(b) and not poses.get(a) else (a, b)
        mirrored = S.mirror_pose(poses.get(lead), S.pair_plane(spec, lead))
        if mirrored:
            poses[fol] = mirrored
        else:
            poses.pop(fol, None)
    return poses


def link_pairs(context, spec, *, prefer=None):
    """Every linked pair shown as two objects made one: the second follows the first mirrored (the side with a pose
    leads, else the primary). A pair Unlinked is two independent objects."""
    from .core import spec as S
    obs = objects(spec)
    linked = set()
    notes = []
    pl = spec.get('placement', {})
    for a, b in S.placement_pairs(spec):
        oa, ob_ = obs.get(a), obs.get(b)
        if oa is None or ob_ is None or oa is ob_ or from_sim(oa) or from_sim(ob_):
            continue
        linked |= {oa.name, ob_.name}
        if any(f.get(LEAD_PROP) == l_.get(PROP) and f.constraints.get('AC9_Pair')
               and f.constraints['AC9_Pair'].target is l_ for l_, f in ((oa, ob_), (ob_, oa))):
            continue
        lead, fol = ((ob_, oa) if prefer == b else (oa, ob_)) if prefer in (a, b) else (
            (ob_, oa) if pl.get(b, {}).get('pose') and not pl.get(a, {}).get('pose') else (oa, ob_))
        unlink(lead)
        unlink(fol)
        context.view_layer.update()
        gap, A = _mirror_gap(lead, fol, S.pair_plane(spec, a))
        if gap > 1.0:                       # placed apart by hand before: it goes to its pair's mirror now (told)
            fol.matrix_world = A @ fol.matrix_world
            context.view_layer.update()
            notes.append(f"{fol[PROP]} ({gap:.0f} mm)")
        link(context, spec, lead, fol)
    for o in set(obs.values()):
        if o.name not in linked and o.get(LEAD_PROP):
            unlink(o)                       # Unlinked since
    context.view_layer.update()
    return notes


def center(ob, spec):
    """Move a single (unpaired) placed object along x so its shape's middle is on the center plane."""
    me = ob.data
    n = len(me.vertices)
    co = np.empty(n * 3)
    me.vertices.foreach_get('co', co)
    W = (np.c_[co.reshape(-1, 3), np.ones(n)] @ np.array(ob.matrix_world).T)[:, :3]
    mid = 0.5 * (W[:, 0].min() + W[:, 0].max())
    ob.matrix_world = Matrix.Translation((center_x(spec) * MM - mid, 0.0, 0.0)) @ ob.matrix_world


# ---------------------------------------------------------------- the adjusted shapes as drawn (seams, rims, clicks)
# User 2026-10-14 (DECISIONS cloth-sim-3d-piece-move-2026-10-14): the seam ladders, the selected rim and the state
# colors of a piece shown by a placed object are drawn on the object as it is now (moved, rotated, edited, a pair's
# mirrored half), so the seams follow the piece being moved. Read from the evaluated mesh (the Mirror modifier's
# half, Edit Mode's edits); all coordinates participate in the update signature so local edits cannot be missed.

_ev = {}            # object name -> {'sig', 'W' (all evaluated vertices, world m), 'tkey', 'F', 'T', 'n'}
_bary = {}          # (vertices, points) -> (layout used, vertex triple per point, barycentric weights)


def _connectivity_key(me):
    """Read connectivity in bulk without retriangulating an unchanged mesh."""
    loops = np.empty(len(me.loops), np.int32)
    sizes = np.empty(len(me.polygons), np.int32)
    me.loops.foreach_get('vertex_index', loops)
    me.polygons.foreach_get('loop_total', sizes)
    return (len(me.vertices), hash(loops.tobytes()), hash(sizes.tobytes())), bool((sizes > 3).any())


def _layout_mesh(source, matrix, spec, old_spec, n, R, t, *, _created=None):
    """Copy layout references only; all 3D coordinates and retained histories stay exact."""
    from .core import material_frame as MF
    previous = {p['name']: p for p in old_spec['pieces']} if old_spec else {}
    current = {p['name']: p for p in spec['pieces']}
    if n in previous:
        saved = json.loads(source.get('ac9_material_frame', 'null'))
        MF.require_layout_generation(saved, previous[n])
    flat = np.empty((len(source.vertices), 2))
    source.attributes[FLAT_ATTR].data.foreach_get('vector', flat.ravel())
    created = [] if _created is None else _created
    me = private_material_copy(source)
    created.append(me)
    try:
        me.attributes[FLAT_ATTR].data.foreach_set('vector', (flat @ R.T + t).astype(np.float32).ravel())
        baseline = source.get(LOCAL_INPUT)
        if baseline is not None:
            rec = json.loads(source[LOCAL_RECORD])
            me[LOCAL_INPUT] = _layout_mesh(baseline, np.asarray(rec['matrix']).reshape(4, 4),
                                          spec, old_spec, n, R, t, _created=created)
        frame = current[n].get(MF.KEY)
        if frame and 'regions' in frame:
            # Reorganizing the layout changes the coordinate frame, not the cut material still on this mesh.
            frame = dict(frame)
            previous_regions = (json.loads(source.get('ac9_material_frame', 'null')) or {}).get('regions')
            if previous_regions:
                frame['regions'] = previous_regions
            else:
                frame.pop('regions')
        me['ac9_material_frame'] = json.dumps(frame, sort_keys=True)
        # Older releases may carry this obsolete plane. It is neither read nor required.
        me.pop('ac9_material_axes', None)
        me.update()
        return me
    except Exception:
        if _created is None:
            for made in created:
                if made.users == 0:
                    _retire_archive(made, KEEP_PROP)
        raise


def follow_layout(spec, rigid, *, old_spec=None):
    """Pieces moved whole in the layout (Whole Pieces' G / R): the layout points their placed objects hold
    (FLAT_ATTR) moved alike; both G and R keep every current 3D point unchanged. They kept the old points: the point clicked on a placed
    piece was shown where the piece had been in 2D, and a Dress mapped a hand-moved shape through the old layout.
    rigid: {piece: (R, t)}, new = R @ old + t; a map new -> old (a dart's turned part) is not invertible here and is
    skipped (the cloth outside a dart does not move). Returns the pieces whose objects were updated."""
    obs, kept, before = objects(spec), _kept(spec), before_seam(spec)
    staged, done, created = [], [], []
    try:
        for n, r in (rigid or {}).items():
            if callable(r):
                continue
            R, t = (np.asarray(x, float) for x in r)
            if np.allclose(R, np.eye(2)) and np.allclose(t, 0.):
                continue
            ob = obs.get(n)
            if ob is not None and ob.get(PROP) == n and ob.type == 'MESH':
                sync_edit(ob)
                if len(ob.data.vertices) and ob.data.attributes.get(FLAT_ATTR):
                    made = _layout_mesh(ob.data, ob.matrix_world, spec, old_spec, n, R, t, _created=created)
                    made.pop(KEEP_PROP, None); made.pop(BEFORE_SEAM_PROP, None)
                    staged.append((ob, ob.data, made, None))
                    done.append(n)
            for archive, prop in ((kept, KEEP_PROP), (before, BEFORE_SEAM_PROP)):
                source = archive.get(n)
                if source is None or not source.attributes.get(FLAT_ATTR):
                    continue
                rec = json.loads(source[prop])
                matrix = np.eye(4) if rec.get('world') else np.asarray(rec['matrix']).reshape(4, 4)
                made = _layout_mesh(source, matrix, spec, old_spec, n, R, t, _created=created)
                if prop == BEFORE_SEAM_PROP and old_spec is not None and rec.get('pattern') == before_seam_pattern(old_spec, n):
                    rec['pattern'] = before_seam_pattern(spec, n)
                made[prop] = json.dumps(rec)
                staged.append((None, source, made, prop))
        # Nothing published until every target, retained input and archive was built.
        for ob, source, made, prop in staged:
            if ob is not None:
                put_shape(ob, made, shape_record(ob))
                _ev.pop(ob.name, None)
            else:
                made.use_fake_user = True
                _retire_archive_aliases(spec,prop,{json.loads(made[prop])['piece']},keep=made)
        return done
    except Exception:
        for made in created:
            if made.users == 0:
                _retire_archive(made, KEEP_PROP)
        raise


def mirror_flat(F, B_src, B_twin, plane='x'):
    """Layout points of a source piece mirrored into its twin's outline (as core/pattern_build.py mirrors a twin):
    across x for a left / right pair, across y for a front / back one."""
    ca, cb = 0.5 * (B_src.min(0) + B_src.max(0)), 0.5 * (B_twin.min(0) + B_twin.max(0))
    F = np.asarray(F, float) - ca
    F[:, 1 if plane == 'y' else 0] *= -1.0
    return F + cb


def _stamp(ob):
    """What _read's result depends on, read in O(1): the object's and mesh's identities and geometry epochs (the
    depsgraph handler, overlay.epoch), the world matrix, the AC9 tags, the modifiers' switches and a Mirror's center,
    the frame for an animated object, and the undo / load generation. None when it cannot be trusted (Edit Mode, the
    handler not running): then the mesh is read whole. Before this every redraw read and hashed every placed mesh
    (about 1.2 ms an object, five times a redraw; 1.3 s after a pair's half was clicked, measured 2026-11-19)."""
    from . import overlay
    if ob.mode == 'EDIT' or not overlay.watching():
        return None
    me = ob.data
    mods = []
    for m in ob.modifiers:
        mo = getattr(m, 'mirror_object', None)
        mods.append((m.name, m.type, m.show_viewport,
                     np.array(mo.matrix_world).tobytes() if mo is not None else None))
    # the frame always: a frame change re-evaluates without depsgraph_update_post, and what moves a placed piece over
    # time (an armature, a hook, the mesh's own animation, a node tree) is not all on the object
    return (ob.session_uid, me.session_uid, overlay.epoch(ob), overlay.epoch(me), overlay._generation[0],
            np.array(ob.matrix_world).tobytes(), ob.get(KEY_PROP), ob.get(TWIN_PROP, ''), ob.get(PROP),
            ob.get(NV_PROP), tuple(mods), bpy.context.scene.frame_current)


def _read(context, ob, dg):
    stamp = _stamp(ob)
    c = _ev.get(ob.name)
    if stamp is not None and c is not None and c.get('stamp') == stamp:
        return c
    ev = ob.evaluated_get(dg)
    me = ev.data
    nE = len(me.vertices)
    edit = nE == 0 and ob.mode == 'EDIT'
    if edit:
        # in Edit Mode the evaluated mesh keeps its vertices in the edit mesh (none in .vertices, measured in 5.0):
        # to_mesh() makes them (the edits so far included), read whole each redraw (a placed piece is a few
        # thousand vertices)
        me = ev.to_mesh()
        nE = len(me.vertices)
    try:
        if nE == 0:
            return None
        co = np.empty(nE * 3, np.float32)
        me.vertices.foreach_get('co', co)
        connectivity, ngons = _connectivity_key(me)
        coordinate_key = hash(co.tobytes())
        fl = me.attributes.get(FLAT_ATTR)
        flat = np.zeros(nE * 2, np.float32)
        if fl is not None and len(fl.data) == nE:
            fl.data.foreach_get('vector', flat)
        twin = bool(ob.get(TWIN_PROP)) and any(m.type == 'MIRROR' and m.show_viewport for m in ob.modifiers)
        tkey = (ob.as_pointer(), ob.data.as_pointer(), nE, len(me.polygons), ob.get(KEY_PROP),
                ob.get(TWIN_PROP, ''), twin, connectivity, hash(flat.tobytes()),
                coordinate_key if ngons else None)
        sig = (tkey, np.array(ob.matrix_world).tobytes(), coordinate_key)
        c = _ev.get(ob.name)
        if c is not None and c['sig'] == sig:
            c['stamp'] = stamp
            return c
        Mw = np.array(ob.matrix_world)
        W = co.reshape(-1, 3).astype(np.float64) @ Mw[:3, :3].T + Mw[:3, 3]
        if c is None or c.get('tkey') != tkey:
            me.calc_loop_triangles()
            triangles = np.empty(len(me.loop_triangles) * 3, np.int32)
            me.loop_triangles.foreach_get('vertices', triangles)
            F, T = flat.reshape(-1, 2).astype(np.float64), triangles.reshape(-1, 3)
            n_core = core_count(ob, nE) if not edit else nE    # the thickness's copies left out
            n_own = n_core // 2 if twin else n_core
            T = T[(T < n_own).all(1)]               # the object's own half (the Mirror appends the mirrored copy)
            c = {'tkey': tkey, 'F': F[:n_own], 'T': T, 'n': n_own, 'twin': twin}
            _ev[ob.name] = c
        c.update(sig=sig, W=W, stamp=stamp)
        return c
    finally:
        if edit:
            ev.to_mesh_clear()


def reveal(context, spec, obs):
    """Show the objects obs: the user's own hiding (H, the Outliner's eye, the screen icon, the exclude box) undone --
    hide_set alone left a hidden AC9_ClothSim_Placed hidden, and the seam lines stayed on the result (user 2026-10-14).
    Whether each object is shown is then the display plan's (display_state.apply, the one writer): an Off piece's
    adjusted shape stays hidden under its dashed outline. Returns the collections made visible."""
    from .view_state import reveal_collection
    opened = []
    for ob in obs:
        ob.hide_viewport = False
        if ob.get('ac9_display_hidden'):
            ob['ac9_display_was_hidden'] = False     # shown when the plan lets it, not back to the user's hiding
        else:
            ob.hide_set(False)
        for coll in ob.users_collection:
            opened.extend(reveal_collection(context, int(coll.session_uid)))
    from . import display_state
    display_state.apply(context, spec)
    return sorted(set(opened))


def any_seen(spec):
    """A placed object of the garment is seen in the viewport: the 3D seams and tints go on the placed pieces then,
    not on the result (moving them is what the seams are for; a Dress hides them, user 2026-10-14 b-3)."""
    return any(o.visible_get() for o in set(objects(spec).values()))


@redraw.once
def shown(context, spec, outlines, include_off=False):
    """{piece: (layout mm (n, 2), triangles (m, 3), world m (n, 3), topology key, shape key)} for every piece a placed object
    shows (a pair's mirrored piece: the Mirror modifier's half, its layout points the source's mirrored into its own
    outline), and a signature that changes when any of them moved or changed. Hidden objects are left out (a
    Reset of some pieces shows their placed objects only: the others' seams and tints are not drawn in the air)."""
    dg = context.evaluated_depsgraph_get()
    out, sig = {}, []
    for ob in {o.name: o for o in objects(spec).values()}.values():
        try:
            if not ob.visible_get() and not (include_off and ob.get('ac9_display_hidden')
                                            and not ob.get('ac9_display_was_hidden')):
                continue
        except ReferenceError:
            continue
        try:
            c = _read(context, ob, dg)
        except (ReferenceError, RuntimeError):
            c = None
        if c is None:
            continue
        sig.append((ob.name, c['sig']))
        n = ob[PROP]
        n_ = c['n']
        out[n] = (c['F'], c['T'], c['W'][:n_], (ob.name, c['tkey']), c['sig'])
        tw = ob.get(TWIN_PROP)
        if c['twin'] and tw and outlines is not None and n in outlines and tw in outlines and len(c['W']) >= 2 * n_:
            if c.get('ftw_key') != (c['tkey'], store_key()):
                c['Ft'] = mirror_flat(c['F'], outlines[n].B, outlines[tw].B, outlines[n].plane)
                c['ftw_key'] = (c['tkey'], store_key())
            out[tw] = (c['Ft'], c['T'], c['W'][n_:2 * n_], (ob.name, c['tkey'], 'twin'), c['sig'])
    return out, tuple(sorted(sig))


def store_key():
    from . import store
    return store._cache['key']


_layout_bvhs = {}   # (vertices, triangles) -> (layout, triangles, BVHTree): one per piece while its layout stays


def _layout_bvh(F, T):
    """A BVH of the piece's layout triangles (z = 0), kept while the layout and triangles are the same."""
    from mathutils.bvhtree import BVHTree
    k = (len(F), len(T))
    c = _layout_bvhs.get(k)
    if c is not None and (c[0] is F or c[0].shape == F.shape and np.allclose(c[0], F, atol=0.01, rtol=0)) \
            and (c[1] is T or np.array_equal(c[1], T)):
        return c[2]
    verts = np.zeros((len(F), 3))
    verts[:, :2] = F[:, :2]
    bvh = BVHTree.FromPolygons(verts.tolist(), np.asarray(T).tolist(), all_triangles=True)
    if len(_layout_bvhs) > 256:
        _layout_bvhs.clear()
    _layout_bvhs[k] = (F, T, bvh)
    return bvh


def to_world(entry, P):
    """World (m) points of layout points P (mm, on the piece) on a shown piece: each in the layout triangle it lies
    in (the nearest, its weights clamped, for a point just off the meshed outline), carried by the same weights."""
    F, T, W, tkey = entry[:4]
    P = np.ascontiguousarray(np.asarray(P, float))
    if not len(T) or not len(P):
        return None
    # Kept by what the weights depend on -- the piece's layout points, checked, and the points asked -- not by the
    # mesh datablock: a pair's half clicked swaps the source mesh for its mirrored copy (same layout within float32,
    # same vertex order), and a pointer key recomputed every seam's weights then (0.25 s, measured 2026-11-19)
    k = (len(F), len(P), hash(P.tobytes()))
    b = _bary.get(k)
    if b is not None and (not (b[0] is F or b[0].shape == F.shape and np.allclose(b[0], F, atol=0.01, rtol=0))
                          or not np.array_equal(b[3], T)):
        b = None
    if b is None:
        # the triangle each point is in (or nearest to, off the meshed outline) from a BVH of the layout. Before:
        # every point against every triangle's center, then the 8 nearest tested -- O(points x triangles), 1.4 s on
        # the first draw after a long trouser piece was placed (measured 2026-11-22)
        bvh = _layout_bvh(F, T)
        F2 = F[:, :2]
        ti = np.zeros(len(P), np.int64)
        for j, (x, y) in enumerate(P[:, :2].tolist()):
            f = bvh.find_nearest((x, y, 0.0))[2]
            if f is not None:
                ti[j] = f
        a, bb, cc = F2[T[ti, 0]], F2[T[ti, 1]], F2[T[ti, 2]]
        v0, v1, v2 = bb - a, cc - a, P[:, :2] - a
        den = v0[:, 0] * v1[:, 1] - v1[:, 0] * v0[:, 1]
        den = np.where(np.abs(den) < 1e-12, 1e-12, den)
        w1 = (v2[:, 0] * v1[:, 1] - v1[:, 0] * v2[:, 1]) / den
        w2 = (v0[:, 0] * v2[:, 1] - v2[:, 0] * v0[:, 1]) / den
        wt = np.clip(np.stack([1.0 - w1 - w2, w1, w2], -1), 0.0, None)
        wt /= np.maximum(wt.sum(1, keepdims=True), 1e-12)
        if len(_bary) > 4096:
            _bary.clear()
        b = _bary[k] = (F, T[ti], wt, np.asarray(T).copy())
    _, tr, wt, _ = b
    if tr.size and tr.max() >= len(W):
        return None
    return (W[tr] * wt[:, :, None]).sum(1)


def invalidate_shown():
    """Read the placed objects again at the next draw. The seam weights (_bary) stay: they check the layout they
    were made from."""
    _ev.clear()
