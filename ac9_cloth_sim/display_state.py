# SPDX-License-Identifier: GPL-3.0-or-later
"""One display plan per piece; scene changes are applied outside drawing.

The spec owns simulation state, reset_pieces owns the placement override, and
mesh metadata owns result membership. Visibility and Mask are outputs, never
evidence that a piece changed its shape source. No new saved state enum.
"""
from . import prepare_build as PB
from . import garment_owner as GO
from . import redraw
import json
import os
from .core import spec as S
from .core import material_frame as MF
from functools import lru_cache

OFF = frozenset(('off_all',))
HIDDEN = 'ac9_display_hidden'
WAS_HIDDEN = 'ac9_display_was_hidden'
_applying = False
_jobs = {}
_masks = {}
_members = {}


def result_names(g):
    if g is None or g.type != 'MESH':
        return frozenset()
    from . import store
    me = g.data
    pa = me.attributes.get('ac9_piece')
    if pa is None or pa.domain != 'FACE' or pa.data_type != 'INT' or len(pa.data) != len(me.polygons):
        return frozenset()
    raw = str(g.get('ac9_piece_names', '[]'))
    key = (me.as_pointer(), len(me.polygons), raw, store.GEN[0])
    if key in _members:
        return _members[key]
    try:
        import numpy as np
        names = json.loads(raw)
        if not isinstance(names, list) or not all(isinstance(n, str) for n in names):
            return frozenset()
        ids = np.empty(len(pa.data), np.int32)
        pa.data.foreach_get('value', ids)
        hit = frozenset(names[int(i)] for i in np.unique(ids) if 0 <= i < len(names))
        if len(_members) >= 32:
            _members.clear()
        _members[key] = hit
        return hit
    except (ValueError, TypeError):
        return frozenset()


@lru_cache(maxsize=8)
def _result_regions(raw):
    try:
        return {n: MF.region_id(n, frame) for n, frame in json.loads(raw).items()}
    except (ValueError, TypeError, AttributeError):
        return None


@lru_cache(maxsize=64)
def _placed_region(n, raw):
    try:
        return MF.region_id(n, json.loads(raw))
    except (ValueError, TypeError):
        return False    # unreadable is neither a verified region nor a pre-split surface (None)


def split_owners(spec, g, placed):
    """Resolve each missing child against the actual garment and adjusted mesh generations."""
    result = result_names(g)
    split = [pc['name'] for pc in spec['pieces'] if (pc.get(MF.KEY) or {}).get('regions')]
    if not split:
        return {}, {}
    garment_owners, placed_owners = {}, {}
    if result and any(n not in result for n in split):
        regions = _result_regions(g.data.get('ac9_material_frames', '{}'))
        if regions is not None:
            garment_owners = MF.split_sources(spec, {n: regions.get(n) for n in result})
    if placed and any(n not in placed for n in split):
        regions = {n: _placed_region(n, ob.data.get('ac9_material_frame', 'null')) for n, ob in placed.items()}
        placed_owners = MF.split_sources(spec, regions)
    return garment_owners, placed_owners


def plan(spec, result=(), placed=(), reset=(), hidden=()):
    """Pure decision table. Proxy is a fallback, never a second solid shape. hidden: the pieces whose eye is closed
    (piece_hide: not drawn in 3D, still simulated); an Off piece has no eye."""
    result, placed, reset, hidden = set(result), set(placed), set(reset), set(hidden)
    pcs = {pc['name']: pc for pc in spec['pieces']}
    # a piece with no placement (its pair's twin following counts, as a simulation reads it) is unplaced: never drawn
    # from the result, whatever the hiding mark says (one record for "unplaced", 2026-12-08)
    kept = S.placed_after_twins(spec)
    unplaced = {n for n in pcs if n not in kept}
    out = {}
    for n in pcs.keys() | result:
        pc = pcs.get(n)
        st = S.piece_state(pc) if pc is not None else 'off_all'
        source = ('none' if n not in placed and (n in unplaced or n in reset and n not in spec.get('placement', {}))
                  else 'placed' if n in placed and (n in reset or n not in result or n in unplaced)
                  else 'result' if n in result else 'placed' if n in placed
                  else 'proxy' if n in spec.get('placement', {}) else 'none')
        out[n] = {'state': st, 'source': source, 'solid': st not in OFF,
                  'dashed': st in OFF, 'seams': st != 'off_all',
                  'missing': st in ('active', 'freeze') and source in ('proxy', 'none'),
                  'can_materialize': source == 'proxy',
                  'hidden': n in hidden and st != 'off_all'}
    return out


@redraw.once
def snapshot(spec, g=None, *, owner=GO.CURRENT):
    import bpy
    from . import placed_view as PV
    owner = GO.text(owner)
    if g is None:
        g = GO.garment(spec, owner=owner)
    elif (bpy.context.scene.objects.get(g.name) != g
          or not GO.owns(g, GO.GARMENT, spec, owner=owner, legacy_name=spec['name'])):
        g = None
    try:
        reset = json.loads(g.get('ac9_reset_pieces', '[]')) if g else []
    except (ValueError, TypeError):
        reset = []
    placed = {n: ob for n, ob in PV.objects(spec, owner=owner).items() if bpy.context.scene.objects.get(ob.name) == ob}
    from . import piece_hide as PH
    from . import control_basis as CB
    bs = CB.basis(g)
    reset = set(reset) | {n for n in placed if bs.get(n) != CB.RESULT}
    values = plan(spec, result_names(g), placed, reset, PH.names(bpy.context.scene, spec, owner=owner))
    garment_owners, placed_owners = split_owners(spec, g, placed)
    for owners, storage in ((garment_owners, 'result'), (placed_owners, 'placed')):
        for n, parent in owners.items():
            if values[n]['source'] in ('proxy', 'none') and values.get(parent, {}).get('source') == storage:
                values[n].update(source='none', missing=False, can_materialize=False, covered_by=parent)
    for n, v in values.items():
        v['basis'] = CB.placed_basis(placed[n]) if v['source'] == 'placed' else bs.get(n, CB.PLACED)
    for v in values.values():
        if 'covered_by' in v:
            v['basis'] = values[v['covered_by']]['basis']
    return values


def job(g):
    """Read-only, cached job lookup for drawing; never repairs ac9_job."""
    from . import result_reference as RR
    if g is None:
        return None
    paths = tuple(m.filepath for m in g.modifiers if m.type == 'MESH_CACHE' and m.filepath)
    key = (g.as_pointer(), str(g.get('ac9_job', '')), paths, g.library.filepath if g.library else '')
    if key not in _jobs:
        ref = RR.resolve(g, display=True)
        _jobs[key] = ref.path if ref is not None else None
    return _jobs[key]


def placed_names(spec, g, *, owner=GO.CURRENT):
    if not result_names(g):
        return None
    return frozenset(n for n, v in snapshot(spec, g, owner=owner).items() if v['source'] == 'placed')


def hidden_result(spec, g, *, owner=GO.CURRENT):
    return frozenset(n for n, v in snapshot(spec, g, owner=owner).items()
                     if n in result_names(g) and (v['source'] in ('placed', 'none') or not v['solid'] or v['hidden']))


def apply(context, spec, create_missing=False, allow_split=False, only=None, *, owner=GO.CURRENT):
    """Reconcile derived scene display inside an operation, never a draw/poll.

    Existing geometry is not regenerated. Missing adjusted shapes use the normal
    shape builder, without starting a simulation or creating a job folder.
    only: with create_missing, make only these pieces' missing shapes.
    """
    global _applying
    if _applying or not spec:
        return []
    import bpy
    from . import dress as D, placed_view as PV, store
    _applying = True
    notes = []
    try:
        from . import legacy_garment
        legacy_garment.reconcile(context)
        owner = GO.text(owner, context)
        if owner is None:
            return []
        from . import piece_hide
        piece_hide.bind_legacy(context.scene, spec, owner=owner)
        g = D.garment(spec, context, owner=owner)
        p = snapshot(spec, g, owner=owner)
        missing = {n for n, v in p.items() if v['missing'] and (only is None or n in only)}
        if create_missing:
            unplaced = {n for n in missing if not p[n]['can_materialize']}
            if unplaced:
                notes.append('AC9 place these pieces first: ' + ', '.join(sorted(unplaced)))
            missing -= unplaced
            if (g is not None and len(g.data.polygons) and g.get('ac9_piece_names')
                    and not result_names(g)):
                notes.append('AC9 result piece mapping is invalid; its shape was kept, not rebuilt')
                missing.clear()
        if create_missing and missing and not D.AC9_OT_SimDress.running():
            try:
                with PB.operation(context) as preparation:
                    res = D.prepare(context, context.scene.ac9_cloth_sim.mesh_size,
                                    shapes_only=True, placed_only=True, preparation=preparation)
                    pn = [str(n) for n in res['pat']['names']]
                    pairs = [(a, b) for a, b in res['pairs'] if pn[a] in missing and pn[b] in missing]
                    made, _, _ = PV.build(context, spec, res['pat'], res['tris'], res['X'], pairs, only=missing)
                    if made:
                        context.view_layer.update()
                    if result_names(g) and made:
                        D.set_shown_as_placed(g, spec, set(D.reset_pieces(g)) | set(made) |
                                              {pn[b] for a, b in pairs if pn[a] in made})
                # PV.build restores saved hand geometry and its pose once.
                # That visible shape, not a cylinder proxy, is the next start.
            except (ValueError, RuntimeError) as exc:
                notes.append('AC9 adjusted shape unavailable: ' + str(exc))
            spec = store.get(context)[0] if store.text(context) is not None else spec
            p = snapshot(spec, g, owner=owner)
            unavailable = {n for n in missing if p.get(n, {}).get('missing')}
            if unavailable:
                notes.append('AC9 no 3D shape created for: ' + ', '.join(sorted(unavailable)))
        obs = {n: ob for n, ob in PV.objects(spec, owner=owner).items() if context.scene.objects.get(ob.name) == ob}
        # A legacy mirrored object may hold two pieces. Split only a mixed-state
        # pair, preserving its current geometry with the existing split tool.
        split = False
        for ob in set(obs.values()):
            a, b = ob.get(PV.PROP), ob.get(PV.TWIN_PROP)
            seen = lambda n: (p.get(n, {}).get('solid'), p.get(n, {}).get('hidden'))
            if (allow_split or create_missing) and b and seen(a) != seen(b):
                outlines = {pc['name']: S.Outline(pc) for pc in spec['pieces']}
                PV.split_pair(context, spec, outlines, a, b, keep_shape=True)
                split = True
        if split:
            # A newly linked twin is not in ViewLayer.objects until evaluated.
            context.view_layer.update()
        obs = {n: ob for n, ob in PV.objects(spec, owner=owner).items() if context.scene.objects.get(ob.name) == ob}
        for ob in set(obs.values()):
            if ob.name not in context.view_layer.objects:
                continue
            held = [n for n, o in obs.items() if o == ob]
            should_hide = all(not p.get(n, {}).get('solid', False) or p.get(n, {}).get('source') != 'placed'
                              or p.get(n, {}).get('hidden', False) for n in held)
            if should_hide and not ob.get(HIDDEN):
                ob[WAS_HIDDEN] = bool(ob.hide_get())
                ob[HIDDEN] = True
                ob.hide_set(True)
            elif should_hide and not ob.hide_get():
                # this module is the one writer of a placed object's display: shown again by something else (an
                # Alt+H, a file saved by an older version) it is hidden again, the plan read every time, the mark
                # only remembering the user's own hiding to give back
                ob.hide_set(True)
            elif not should_hide and ob.get(HIDDEN):
                ob.hide_set(bool(ob.get(WAS_HIDDEN, False)))
                ob.pop(HIDDEN, None)
                ob.pop(WAS_HIDDEN, None)
        # Qualify legacy data only at an operation boundary, after unique ownership was checked.
        if g is not None and GO.GARMENT not in g:
            g[GO.GARMENT] = owner
        for ob in set(obs.values()):
            if GO.PLACED not in ob:
                ob[GO.PLACED] = owner
        PV.refresh_thickness(context, spec, obs)       # the adjusted shapes drawn with their fabric's thickness
        if result_names(g):
            hidden = hidden_result(spec, g, owner=owner)
            key = (g.as_pointer(), g.data.as_pointer(), len(g.data.vertices), len(g.data.polygons),
                   str(g.get('ac9_piece_names', '')), hidden)
            m = g.modifiers.get(D.HIDE_MOD)
            signature = (key, m.as_pointer() if m else None)
            if _masks.get(g.as_pointer()) != signature:
                D.hide_pieces(g, hidden)
                m = g.modifiers.get(D.HIDE_MOD)
                _masks[g.as_pointer()] = (key, m.as_pointer() if m else None)
        return notes
    finally:
        _applying = False


def invalidate():
    _result_regions.cache_clear()
    _placed_region.cache_clear()
    _jobs.clear()
    _masks.clear()
    _members.clear()
    from . import garment_view
    garment_view.invalidate()


def _sync_all():
    import bpy
    from . import dress as D, store
    invalidate()
    for owner, spec in D.garment_records():
        apply(bpy.context, spec, owner=owner)
    from . import overlay, piece_look
    overlay.invalidate()
    piece_look.invalidate()


def _on_load(*_):
    _sync_all()


def _on_undo(*_):
    _sync_all()


def _startup():
    _sync_all()


def register():
    import bpy
    for key, fn in (('load_post', _on_load), ('undo_post', _on_undo), ('redo_post', _on_undo)):
        handlers = getattr(bpy.app.handlers, key)
        for old in [f for f in handlers if getattr(f, '__module__', '') == __name__]:
            handlers.remove(old)
        handlers.append(bpy.app.handlers.persistent(fn))
    if not bpy.app.timers.is_registered(_startup):
        bpy.app.timers.register(_startup, first_interval=0.2)


def unregister():
    import bpy
    for key in ('load_post', 'undo_post', 'redo_post'):
        handlers = getattr(bpy.app.handlers, key)
        for old in [f for f in handlers if getattr(f, '__module__', '') == __name__]:
            handlers.remove(old)
    if bpy.app.timers.is_registered(_startup):
        bpy.app.timers.unregister(_startup)
    invalidate()
