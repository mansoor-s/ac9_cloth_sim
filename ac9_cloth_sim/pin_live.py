"""Moving a painted pin in Live: drag a pin's painted area with the left mouse button, no modifier.

The Live modal (dress.py) calls press / move / release / tick / end. A press on a pin always belongs to the pin: let go
without moving = select it, moved a few pixels = move it parallel to the screen at the depth it was pressed. Ctrl and
Ctrl+Shift stay the cloth's grab and smooth brush (checked before this), anywhere, pins included. Let go, the pin
follows on a short way and the rest of the move is dropped (the solver's "release"). The asked place is drawn as a
faint outline, yellow and dashed while the cloth cannot reach it (a share of the pin's points held on the solver's
leash). A right click, Esc or the window left while a drag goes put the pin back where it was before the press and
the Live goes on (as G / R, owner 12/15); a left press that comes while it goes (the release was missed) lets it go
where it is. A pin that does not hold (Hold in Place off) only moves the cloth: it holds while it is in hand, its moves
counted from where the cloth was when it was taken; let go or put back, the cloth falls with it. On a selected pin a
press on the pin wins over a handle's ring (the rings lie over it), not over an arrow or the center. Errors here turn
the pins off for the run, never stop the Live.

Files (the stage's control folder, the solver reads them at the head of a frame, newton_vbd _pin_move_frame):
pin_move.json {"seq", "moves": {id: {pivot, quat, move}}, "release": [id], "rest": [id], "along": n, "over": true} written
here ("along": the number of the drag that takes the other pins along, Pull Other Pins; "over": it has ended; "free":
[id] the pins that only move the cloth; "hand": {id: n} those of them in hand, taken for the n-th time);
pin_state.json {"frame", "seq", "pins": {id: {pivot, quat, move, arrived, leashed}}} written by the solver.
Design DESIGN_pin_live_move_2026-12-13 §3, the user's answers DECISIONS cloth-sim-pins-live-move-2026-12-13 (12/14).
"""
import json
import math
import os
import time

import bpy
import numpy as np
from . import redraw
from .core import mesh_points
from .core import result_names as _RN
from mathutils import Vector

MOVE_PX = 4            # a press that moves less than this is a select
PICK_W = 0.1           # a pin's weight below this at the pressed triangle is not the pin
HOVER_EVERY = 0.05     # s between hover ray casts
RESEND_S = 0.5         # s: a let go the solver has not answered is written again
TICK_S = 0.05          # s between two looks at the solver's answer
DASH_ON, DASH_OFF = 0.2, 0.1   # share of a pin's points on the leash: dashed from the first, back to plain below the
                               # second (a few points the rigid target cannot fit on a round body are no pull).
                               # Starting values, the user decides them in the trial (Fable 12/14 must 4)

_draw = []             # [(handle, state)] of the running Live (one at a time)


def _state(op):
    st = getattr(op, '_pinlive', None)
    if st is not None:
        return st
    st = {'off': True}
    op._pinlive = st
    if getattr(op, 'mode', None) != 'LIVE' or getattr(op, 'local', None):
        return st
    try:
        cfg = json.load(open(os.path.join(op.stage_dirs[0], 'config.json'), encoding='utf-8'))
    except (OSError, ValueError, IndexError, AttributeError):
        return st
    pins = [p for p in cfg.get('pins') or [] if p.get('id') and p.get('verts')]
    ob = getattr(op, 'ob', None)
    if not pins or ob is None or ob.type != 'MESH':
        return st
    me = ob.data
    nv = len(me.vertices)
    tri = np.empty(len(me.polygons) * 3, np.int64)
    me.polygons.foreach_get('vertices', tri)
    T = tri.reshape(-1, 3)
    W = np.zeros((len(pins), nv), np.float32)
    for k, p in enumerate(pins):
        v = np.asarray(p['verts'], np.int64)
        ok = v < nv
        W[k, v[ok]] = np.asarray(p.get('w') or [1.0] * len(v), np.float32)[ok]
    # each pin's outline: the edges of the triangles the pick takes (a corner's weight PICK_W or more) that only one
    # of them has -- what lights up is what a press takes
    edges, tris = [], []
    for k in range(len(pins)):
        t = T[W[k][T].max(1) >= PICK_W]
        e = np.sort(np.concatenate([t[:, [0, 1]], t[:, [1, 2]], t[:, [2, 0]]]), axis=1)
        u, c = np.unique(e, axis=0, return_counts=True)
        edges.append(u[c == 1])
        tris.append(t)
    # the points drawn (the outlines' and the areas'), and each pin's lines and triangles among them
    at = np.unique(np.concatenate([a.ravel() for a in edges + tris]))
    drawn = [(np.searchsorted(at, e).ravel(), np.searchsorted(at, t).ravel()) for e, t in zip(edges, tris)]
    # the targets the run started with (the solver's X0): the job's start shape
    base = None
    try:
        idx = np.load(os.path.join(op.info['dir'], _RN.INDEX))
        X = idx['Xinit'].astype(np.float64)
        base = X / 1000.0 if len(X) == nv else None
    except (OSError, KeyError, ValueError):
        base = None
    st.update(off=False, ids=[p['id'] for p in pins], W=W, T=T, edges=edges, at=at, drawn=drawn, base=base, ob=ob.name,
              move_file=op._control_file('pin_move.json'), state_file=op._control_file('pin_state.json'),
              seq=0, pending=None, drag=None, sel=None, hover=None, hover_t=0.0, shown=None, state_mt=None,
              state_seq=None, dashed=set(), release_due=set(),
              rest={p['id'] for p in pins if p.get('rest')}, rec=None, asked={}, key=None, wait_seq=0,
              drags=0, along=None, free={p['id'] for p in pins if p.get('free')}, hand={}, own={})
    _add_draw(st)
    return st


def _pick(op, st, context, event):
    """(pin index, hit point in the object's space, region, rv3d) under the mouse, or None."""
    from bpy_extras.view3d_utils import region_2d_to_origin_3d, region_2d_to_vector_3d
    v = op._view_at(context, event)
    if v is None:
        return None
    region, rv3d, xy, area = v
    from . import view_visibility as VV
    with context.temp_override(area=area, region=region):   # not a view the garment is not shown in (the pattern's)
        if not VV.object_allowed(context, op.ob):
            return None
    from .dress import cloth_under
    mi = op.ob.matrix_world.inverted()
    # (pieces hidden in 3D are not picked, as the cloth's grab)
    _co, T, hit = cloth_under(op.ob, mi @ region_2d_to_origin_3d(region, rv3d, xy),
                              mi.to_3x3() @ region_2d_to_vector_3d(region, rv3d, xy), op._seen_faces(context, op.ob.data))
    if hit is None:
        return None
    t = T[hit[1]]
    w = st['W'][:, t].max(1)                          # each pin's weight at the triangle under the mouse
    for k, pid in enumerate(st['ids']):
        if pid in st.get('rest', ()):
            w[k] = 0.0                                # a resting pin holds nothing: not picked
    if st['sel'] is not None and w[st['sel']] >= PICK_W:
        k = st['sel']                                 # overlapping pins: the selected one first
    else:
        k = int(np.argmax(w))
        if w[k] < PICK_W:
            return None
    return k, np.array(hit[0], np.float64), region, rv3d, area


def _shows_garment(op, context, event):
    v = op._view_at(context, event)
    if v is None:
        return False
    from . import view_visibility as VV
    with context.temp_override(area=v[3], region=v[0]):
        return VV.object_allowed(context, op.ob)


def press(op, context, event):
    """A left press with no modifier: True when it is on a pin (then the pin takes it)."""
    if event.ctrl or event.shift or event.alt or event.oskey or context.mode != 'OBJECT':
        return False
    from . import pin_gizmo as PG
    lit = PG.highlighted()
    if lit not in (None, 'turn'):
        return False                                  # the selected pin's arrow or center under the mouse takes it
    st = _state(op)
    if st['off'] or op.proc is None:
        return False
    got = _pick(op, st, context, event)
    if lit == 'turn' and got is None:
        return False                                  # a ring off the pins: the ring's (on a pin the pin wins: the
                                                      # rings are wide and lie over it, a press there meant a move)
    if got is None:
        if st['sel'] is not None and _shows_garment(op, context, event):
            st['sel'] = None                          # a press off the pins lets the selected one go (G / R free)
            _redraw(context)
        return False
    k, p0, region, rv3d, area = got
    if let_go(st):                                    # (none is in hand here, unless its end was missed)
        _write(st, {})
    st['drag'] = {'k': k, 'p0': p0, 'region': region, 'rv3d': rv3d, 'xy0': (event.mouse_x, event.mouse_y),
                  'moved': False, 'start': None, 'last': None}
    _start(st)
    if st.get('hand'):
        _write(st, {})                                # held from the press on, not only once the mouse moves
    st['sel'] = k
    _redraw(context)
    return True


def move(op, context, event):
    """Mouse moved: a pin drag going on (True), else the hover highlight (False, the event goes on)."""
    st = getattr(op, '_pinlive', None)
    if st is None or st.get('off'):
        return False
    d = st['drag']
    if d is None:
        now = time.time()
        if now - st['hover_t'] > HOVER_EVERY and context.mode == 'OBJECT':
            st['hover_t'] = now
            got = _pick(op, st, context, event) if op.proc is not None else None
            h = None if got is None else got[0]
            if h != st['hover']:
                st['hover'] = h
                _redraw(context)
        return False
    if not d['moved'] and np.hypot(event.mouse_x - d['xy0'][0], event.mouse_y - d['xy0'][1]) < MOVE_PX:
        return True
    d['moved'] = True
    if not _start(st):
        return True                                   # the solver has not yet answered the last ask: no jump
    from bpy_extras.view3d_utils import region_2d_to_location_3d
    mw = op.ob.matrix_world
    r = d['region']
    tgt = region_2d_to_location_3d(r, d['rv3d'], (event.mouse_x - r.x, event.mouse_y - r.y), mw @ Vector(d['p0']))
    delta = np.array(mw.inverted() @ tgt, np.float64) - d['p0']
    c = d['start']
    d['last'] = {'pivot': [float(x) for x in c['pivot']], 'quat': [float(x) for x in c['quat']],
                 'move': [float(x) for x in np.asarray(c['move'], np.float64) + delta]}
    _write(st, {'moves': {st['ids'][d['k']]: d['last']}})
    return True


def release(op, context, event):
    """Left let go: True when it ends a pin press (a select, or a move let go)."""
    st = getattr(op, '_pinlive', None)
    if st is None or st.get('off') or st['drag'] is None:
        return False
    d, st['drag'] = st['drag'], None
    over(st)
    if let_go(st):
        _write(st, {'moves': {st['ids'][d['k']]: d['last']}} if d['last'] is not None else {})
    elif d['moved'] and d['last'] is not None:
        pid = st['ids'][d['k']]
        st['release_due'].add(pid)                    # carried in every write until the solver's state shows it read
        _write(st, {'moves': {pid: d['last']}})
        st.setdefault('asked', {}).pop(pid, None)     # let go: the solver drops the rest of the way, shown from it
    _redraw(context)
    return True


def interrupt(op, context, event):
    """While a pin drag goes (True when it takes the event): a right click, Esc or the window left put the pin back
    where it was before the press, as G / R and the handles do (owner 12/15), and the Live goes on; a new left press
    (the release was missed) lets it go where it is."""
    st = getattr(op, '_pinlive', None)
    if st is None or st.get('off') or st['drag'] is None:
        return False
    if (event.type in ('RIGHTMOUSE', 'ESC') and event.value == 'PRESS') or event.type == 'WINDOW_DEACTIVATE':
        return _guard(st, lambda: cancel(op, context)) or True
    if event.type == 'LEFTMOUSE' and event.value == 'PRESS':
        return _guard(st, lambda: release(op, context, event)) or True
    return False


def cancel(op, context):
    """The drag put back: the pin asked to where it was before the press; its Esc / right click release is the pin's."""
    st = op._pinlive
    d, st['drag'] = st['drag'], None
    over(st)
    if let_go(st) or d['moved'] and d['start'] is not None:
        _write(st, {'moves': {st['ids'][d['k']]: d['start']}})
    st['eat'] = {'ESC', 'RIGHTMOUSE'}
    _redraw(context)
    return True


def on_event(op, context, event):
    """The modal's events with no grab or stroke going: True when a pin takes it. Any error turns the pins off."""
    st = _guard_state(op)
    if st is None:
        return False
    if event.type == 'LEFTMOUSE' and event.value == 'PRESS':
        return bool(_guard(st, lambda: press(op, context, event)))
    if event.type == 'MOUSEMOVE':
        return bool(_guard(st, lambda: move(op, context, event)))
    if event.type == 'LEFTMOUSE' and event.value == 'RELEASE':
        return bool(_guard(st, lambda: release(op, context, event)))
    return False


def _guard_state(op):
    try:
        st = _state(op)
    except Exception:                                 # noqa: BLE001  the pins off, the Live goes on
        op._pinlive = {'off': True}
        _log(op, 'pin_live: off (reading the pins failed)')
        return None
    return None if st.get('off') else st


def _guard(st, f):
    try:
        return f()
    except Exception as exc:                          # noqa: BLE001  the pins off, the Live goes on
        st['off'], st['drag'] = True, None
        if st.get('key') is not None:
            st['key'] = None
            _status(bpy.context, None)
        try:
            if let_go(st):
                _write(st, {})
        except Exception:                             # noqa: BLE001
            pass
        _remove_draw()
        print('AC9 pin_live: off,', type(exc).__name__, exc)
        return False


def _log(op, line):
    try:
        op.log.write(line + chr(10))
    except Exception:                                 # noqa: BLE001
        print('AC9', line)


def _read_state(st):
    """The solver's last pin_state.json, when it changed. True when read."""
    try:
        mt = os.path.getmtime(st['state_file'])
    except OSError:
        return False
    if mt == st['state_mt']:
        return False
    try:
        A = json.load(open(st['state_file'], encoding='utf-8'))
    except (OSError, ValueError):
        return False                                  # half written: the next read
    st['shown'], st['state_seq'], st['state_mt'] = A.get('pins') or {}, A.get('seq'), mt
    if st['state_seq'] is not None and st['state_seq'] >= st.get('release_seq', -1):
        st['release_due'] -= st.get('release_sent', set())
    asked = st.setdefault('asked', {})
    for pid in list(asked):                           # the asked place reached: drawn from the solver again
        s_ = st['shown'].get(pid) or {}
        if s_.get('arrived') and (st['state_seq'] or 0) >= asked[pid][1]:
            del asked[pid]
    for k, pid in enumerate(st['ids']):               # the dashed outline, with a gap between on and off
        s = st['shown'].get(pid) or {}
        f = float(s.get('leashed_share', 0.0))
        if f >= DASH_ON:
            st['dashed'].add(k)
        elif f < DASH_OFF:
            st['dashed'].discard(k)
    return True


def _goal(st, k):
    """Pin k's transform as asked (where the solver walks to), else its transform now; {} unknown."""
    s = (st.get('shown') or {}).get(st['ids'][k]) or {}
    return s.get('goal') or s


def waiting(st):
    """The solver has not answered the last ask that moves a pin yet."""
    w = st.get('wait_seq', st['seq'])
    return bool(w) and (st['state_seq'] is None or st['state_seq'] < w)


def _start(st):
    """Fix where a drag starts from: the solver's state once it has answered everything written (else a press right
    after a let go starts from a stale transform and jumps). True when fixed."""
    d = st['drag']
    if d['start'] is not None:
        return True
    if st['ids'][d['k']] in st.get('free', ()):
        d['start'] = {'pivot': [float(x) for x in d['p0']], 'quat': [1.0, 0.0, 0.0, 0.0], 'move': [0.0, 0.0, 0.0]}
        along(st)
        take(st, d['k'])
        return True
    _read_state(st)
    if waiting(st):
        return False
    cur = _goal(st, d['k'])
    d['start'] = {'pivot': cur.get('pivot', d['p0'].tolist()), 'quat': cur.get('quat', [1.0, 0.0, 0.0, 0.0]),
                  'move': cur.get('move', [0.0, 0.0, 0.0])}
    along(st)
    return True


def take(st, k):
    """Pin k, which only moves the cloth, is in hand from now (after along(st): numbered as that drag): what is asked
    of it counts from where the cloth is now."""
    st['hand'] = {st['ids'][k]: st['drags']}
    st.setdefault('own', {})[k] = _cloth(st)
    (st.get('moves_last') or {}).pop(st['ids'][k], None)


def let_go(st):
    """No pin that only moves the cloth is in hand any more (the solver hears it with the next ask, written again until it
    has answered, as a drag's end). True when one was."""
    hand, st['hand'] = st.get('hand'), {}
    st['release_due'] |= set(hand or ())
    for pid in hand or ():
        (st.get('asked') or {}).pop(pid, None)
    return bool(hand)


def _cloth(st):
    """The points the garment shows now, in the object's space."""
    return mesh_points.read(bpy.data.objects[st['ob']].data).astype(np.float64)


def base(st, k):
    """The points pin k's moves count from: where the run started, or where the pin was taken in hand; None unknown."""
    own = st.get('own') or {}
    return own[k] if k in own else st.get('base')


def along(st):
    """A drag of a pin starts: its number, for the solver to have the other pins come along (Pull Other Pins)."""
    props = getattr(bpy.context.scene, 'ac9_cloth_sim', None)
    st['drags'] = st.get('drags', 0) + 1
    st['along'] = {'along': st['drags']} if props is not None and props.pull_lower_pins else None


def over(st):
    """That drag has ended: said with the next ask."""
    if st.get('along'):
        st['along']['over'] = True


def tick(op, between=False):
    """The modal's timer: write again what could not be written (the solver reading it), read the solver's state.
    between: one of a quick run's many events (dress._quick_tick), so not each one looks, and none fills in the Tool tab's
    numbers (the whole window is drawn again for them)."""
    st = _guard_state(op)                             # read here first: the hover lights before any press
    if st is None or between and time.monotonic() - st.get('tick_t', 0.0) < TICK_S:
        return
    st['tick_t'] = time.monotonic()

    def run():
        from . import pin_gizmo as PG
        if PG.end_if_let_go(st):
            _redraw(bpy.context)
        sync_rest(st, bpy.context)
        if st['pending'] is not None:
            _write(st, None)
        elif (st['release_due'] and (st['state_seq'] or 0) < st.get('release_seq', 0)
              and time.time() - st.get('write_t', 0.0) > RESEND_S):
            _write(st, {})                            # a let go not read yet (a coarse mtime, written over): again
        if _read_state(st) or st.get('sync_sel') != st['sel']:
            st['sync_sel'], st['sync_due'] = st['sel'], True
            _redraw(bpy.context)
        if st.get('sync_due') and not between:
            st['sync_due'] = False
            PG.sync(st)                               # the Tool tab's numbers follow the solver
    _guard(st, run)


def sync_rest(st, context):
    """The list's use / rest checkboxes and Hold in Place (the pins' record, an undo included) to the solver: the resting
    pins hold at no stiffness, one switched on holds again where its target is (owner 12/15); one that is to hold in place
    from now does so where the cloth is."""
    from . import pin_paint as PP
    t = PP.record_text(context)
    raw = t.get(PP.STORE_PROP) if t is not None else None
    if raw == st.get('rec'):
        return False
    st['rec'] = raw
    pins = PP.load(text=t)
    rest = {p['id'] for p in pins if not p.get('on', True)} & set(st['ids'])
    free = {p['id'] for p in pins if not p.get('hold', True)} & set(st['ids'])
    if rest == st.get('rest', set()) and free == st.get('free', set()):
        return False
    other = free ^ st.get('free', set())
    st['rest'], st['free'] = rest, free
    if other:
        _change_hands(st, context, other)
    if st['sel'] is not None and st['ids'][st['sel']] in rest:
        st['sel'] = None                              # a resting pin is not held: not selected either
    _write(st, {})
    if other - free:
        st['wait_seq'] = st['seq']                    # the solver answers with where they hold: a drag starts from there
    _redraw(context)
    return True


def _change_hands(st, context, pids):
    """These pins are to hold in place from now, or no longer: what was going on with them ends, their moves count anew."""
    ks = {st['ids'].index(p) for p in pids}
    for what in ('drag', 'gz'):
        if (st.get(what) or {}).get('k') in ks:
            st[what] = None
            over(st)
    if st.get('key') is not None and st['key']['g']['k'] in ks:
        st['key'] = None
        over(st)
        _status(context, None)
    if set(st.get('hand') or ()) & pids:
        let_go(st)
    for k in ks:
        (st.get('own') or {}).pop(k, None)
    for p in pids:
        for d in (st.get('asked'), st.get('moves_last')):
            (d or {}).pop(p, None)


def end(op):
    """The run ended (or another file opened, or the add-on goes): no outline left drawn."""
    _remove_draw()
    st = getattr(op, '_pinlive', None) if op is not None else None
    if st and st.get('key') is not None:
        _status(bpy.context, None)                   # the run ended while G / R went
    if op is not None:
        try:
            op._pinlive = None
        except (ReferenceError, AttributeError):
            pass


def _remove_draw():
    for h, _s in _draw:
        try:
            bpy.types.SpaceView3D.draw_handler_remove(h, 'WINDOW')
        except (ValueError, RuntimeError):
            pass
    _draw.clear()


def _write(st, payload):
    """Write the ask (tmp, then replace). The let-go pins ride along until the solver's state shows them read."""
    if payload is not None:
        st['seq'] += 1
        if payload.get('moves') or st['release_due']:
            st['wait_seq'] = st['seq']                # an ask the solver answers (a rest alone gets no answer)
        for pid, t in (payload.get('moves') or {}).items():
            if pid not in st.get('free', ()) or pid in (st.get('hand') or ()):
                st.setdefault('asked', {})[pid] = (t, st['seq'])   # drawn at once, not after the solver's answer (B-1)
        moves = dict(payload.get('moves') or {})
        if (st.get('moves_seq') or 0) > (st.get('state_seq') or 0):
            # the last moves not read yet (one file, read at a frame's head): carried, not written over by a rest
            # or a resend (Fable 12/15)
            moves = dict(st['moves_last'], **moves)
        if payload.get('moves'):
            st['moves_last'], st['moves_seq'] = moves, st['seq']
        # the resting pins, those that only move the cloth and the drag going on in every ask
        st['pending'] = dict(payload, seq=st['seq'], rest=sorted(st.get('rest') or ()), free=sorted(st.get('free') or ()),
                             hand=dict(st.get('hand') or {}), **(st.get('along') or {}))
        if moves:
            st['pending']['moves'] = moves
        if st['release_due']:
            st['pending']['release'] = sorted(st['release_due'])
            st['release_sent'], st['release_seq'] = set(st['release_due']), st['seq']
    try:
        with open(st['move_file'] + '.tmp', 'w', encoding='utf-8') as f:
            json.dump(st['pending'], f)
        os.replace(st['move_file'] + '.tmp', st['move_file'])
        st['pending'], st['write_t'] = None, time.time()
    except OSError:
        pass                                          # the solver is reading it: the timer writes it again


def _redraw(context):
    from .dress import redraw_views
    if context.window:
        redraw_views(context)                         # (the run's timer has the panels drawn again)


# -- drawing ----------------------------------------------------------------------------------------------------------

def _add_draw(st):
    _remove_draw()
    _draw.append((bpy.types.SpaceView3D.draw_handler_add(_draw_view, (st,), 'WINDOW', 'POST_VIEW'), st))


def _qmat(q):
    w, x, y, z = np.asarray(q, np.float64) / max(np.linalg.norm(q), 1e-30)
    return np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - w * z), 2 * (x * z + w * y)],
                     [2 * (x * y + w * z), 1 - 2 * (x * x + z * z), 2 * (y * z - w * x)],
                     [2 * (x * z - w * y), 2 * (y * z + w * x), 1 - 2 * (x * x + y * y)]])


def _dashed(P):
    """Every line drawn on its first half only."""
    P = P.copy()
    P[1::2] = (P[0::2] + P[1::2]) * 0.5
    return P


@redraw.drawing
def _draw_view(st):
    try:
        import gpu
        from gpu_extras.batch import batch_for_shader
        ob = bpy.data.objects.get(st.get('ob') or '')
        if ob is None or st.get('off'):
            return
        from .dress import AC9_OT_SimDress
        if getattr(AC9_OT_SimDress._active_instance, '_pinlive', None) is not st:
            return                                    # not the running Live's pins
        from . import view_visibility as VV
        if not VV.object_allowed(bpy.context, ob):     # only the views that show the garment
            return
        from . import overlay as OV
        if not OV.shows(getattr(bpy.context.scene, 'ac9_cloth_sim', None), 'show_pins'):
            return                                    # Overlays > Pins off (owner 12/15)
        from .pin_list import color as _color
        if not st['ids']:
            return
        mw = np.array(ob.matrix_world, np.float64)
        to_w = lambda P: P @ mw[:3, :3].T + mw[:3, 3]
        P = to_w(mesh_points.read(ob.data)[st['at']].astype(np.float64))
        lines, areas = {}, []                         # per line width [(points, color)], the same for the areas
        put = lambda w, pts, c: lines.setdefault(w, []).append((pts, c))
        # every pin always (where the pins are, before the mouse finds them; owner 12/15 "A"): faint, the one under
        # the mouse strong, the selected one (or the one dragged) white
        held = {k for k in (st['sel'], (st['drag'] or {}).get('k')) if k is not None}
        for k, pid in enumerate(st['ids']):
            E, T = st['drawn'][k]
            c = _color(pid)
            if pid in st.get('rest', ()):
                put(1.0, P[E], (0.6, 0.6, 0.6, 0.5))      # resting: holds nothing
                continue
            # the area held, tinted in the pin's color (owner 12/15: the outline alone was still hard to see),
            # the outline over it: each pin its own color (b5), the one under the mouse strong, the selected white
            # a dark rim under every outline: the cloth is often white (owner 12/15: still hard to see)
            if k in held:
                fill, rim, line = 0.55, (6.0, 0.7), (3.0, (1.0, 1.0, 1.0, 1.0))
            elif k == st['hover']:
                fill, rim, line = 0.5, (5.5, 0.6), (3.0, (*c, 1.0))
            else:
                fill, rim, line = 0.35, (4.5, 0.45), (2.0, (*c, 0.95))
            areas.append((P[T], (*c, fill)))
            put(rim[0], P[E], (0.0, 0.0, 0.0, rim[1]))
            put(line[0], P[E], line[1])
        # the asked place: faint while on its way, yellow and dashed while the leash pulls (the cloth cannot follow)
        if st['base'] is not None:
            for k, pid in enumerate(st['ids']):
                if pid in st.get('free', ()) and pid not in (st.get('hand') or ()):
                    continue                              # let go: it has no place
                a_ = (st.get('asked') or {}).get(pid)
                s = a_[0] if a_ is not None else (st['shown'] or {}).get(pid)   # the asked place at once (B-1)
                if not s or (a_ is None and s.get('arrived') and k not in st['dashed']):
                    continue
                B = base(st, k)[st['edges'][k].ravel()]
                L = to_w((B - s['pivot']) @ _qmat(s['quat']).T + np.asarray(s['pivot']) + np.asarray(s['move']))
                if k in st['dashed']:
                    put(2.0, _dashed(L), (1.0, 0.85, 0.1, 0.95))
                elif a_ is not None:
                    put(2.0, L, (1.0, 1.0, 1.0, 0.8))     # asked, the cloth on its way
                else:
                    put(1.0, L, (1.0, 1.0, 1.0, 0.35))
        gpu.state.blend_set('ALPHA')
        gpu.state.depth_test_set('NONE')

        def draw(sh, kind, parts):
            pts = np.ascontiguousarray(np.concatenate([p for p, _c in parts]), np.float32)
            if len(pts):
                col = np.repeat(np.array([c for _p, c in parts], np.float32), [len(p) for p, _c in parts], axis=0)
                batch_for_shader(sh, kind, {'pos': pts, 'color': col}).draw(sh)
        sh = gpu.shader.from_builtin('SMOOTH_COLOR')
        sh.bind()
        if areas:
            draw(sh, 'TRIS', areas)
        sh = gpu.shader.from_builtin('POLYLINE_SMOOTH_COLOR')
        sh.bind()
        sh.uniform_float('viewportSize', (bpy.context.region.width, bpy.context.region.height))
        for w in sorted(lines, reverse=True):             # the dark rims under all the outlines
            sh.uniform_float('lineWidth', w)
            draw(sh, 'LINES', lines[w])
        gpu.state.blend_set('NONE')
    except Exception:                                 # noqa: BLE001  a drawing error must not stop the Live
        pass


# -- G / R ------------------------------------------------------------------------------------------------------------
# The selected pin moved (G) or turned (R) with the mouse as Blender's own keys do (owner 12/15): X / Y / Z keep it to
# an axis (again: free), a left click or Enter keeps it (it goes all the way, as a handle), a right click or Esc puts
# it back where it was. While it goes every key and click is the pin's (Esc does not stop the Live). Not Blender's
# transform: the pin is not an object, and its operator would write an undo step in the middle of the run.

KEY_MODES = {'G': 'move', 'R': 'turn'}
KEY_AXES = {'X': 0, 'Y': 1, 'Z': 2}


def _key_start(op, st, context, event):
    from . import pin_gizmo as PG
    if (st['sel'] is None or context.mode != 'OBJECT' or event.ctrl or event.shift or event.alt or event.oskey):
        return False
    if st['drag'] is not None or PG.dragging():
        return True                                   # a pin held already: the key is taken, nothing more
    v = op._view_at(context, event)
    if v is None:
        return False
    region, rv3d, xy, area = v
    from . import view_visibility as VV
    with context.temp_override(area=area, region=region):
        if not VV.object_allowed(context, op.ob):
            return False
    g = PG._begin(op, st)
    if g is None:
        return True                                   # the solver answers the last ask first: the key is taken
    st['key'] = {'mode': KEY_MODES[event.type], 'axis': None, 'g': g, 'region': region, 'rv3d': rv3d,
                 'xy0': (event.mouse_x, event.mouse_y), 'xy': (event.mouse_x, event.mouse_y),
                 'back': PG.ask(g, 'plane', 0, (0.0, 0.0, 0.0))}
    if st.get('hand'):
        _write(st, {})
    _status(context, st['key'])
    _redraw(context)
    return True


def _status(context, key):
    from .i18n import tx
    try:
        if key is None:
            context.workspace.status_text_set(None)
            return
        what = tx("Move Pin") if key['mode'] == 'move' else tx("Turn Pin")
        axis = '' if key['axis'] is None else '  ' + 'XYZ'[key['axis']]
        context.workspace.status_text_set(what + axis + "   " + tx("X / Y / Z: axis   Click: keep   Right click / Esc: cancel"))
    except (AttributeError, ReferenceError):
        pass


def _key_ask(op, st, key):
    """The transform for the mouse now."""
    from bpy_extras.view3d_utils import location_3d_to_region_2d, region_2d_to_location_3d
    from . import pin_gizmo as PG
    g, r, rv = key['g'], key['region'], key['rv3d']
    mw = op.ob.matrix_world
    cw = mw @ Vector(g['c'])                          # the pin's center in the world
    a = Vector((key['xy0'][0] - r.x, key['xy0'][1] - r.y))
    b = Vector((key['xy'][0] - r.x, key['xy'][1] - r.y))
    if key['mode'] == 'move':
        d = region_2d_to_location_3d(r, rv, b, cw) - region_2d_to_location_3d(r, rv, a, cw)
        if key['axis'] is None:
            return PG.ask(g, 'plane', 0, tuple(d))
        ax = Vector(PG.AXES[key['axis']])
        # along the axis as the mouse runs along its line on the screen
        c2 = location_3d_to_region_2d(r, rv, cw)
        e2 = location_3d_to_region_2d(r, rv, cw + ax * 0.1)
        if c2 is None or e2 is None or (e2 - c2).length < 3.0:   # the axis seen end-on: along it in 3D
            return PG.ask(g, 'move', key['axis'], float(d.dot(ax)))
        u = e2 - c2
        return PG.ask(g, 'move', key['axis'], float((b - a).dot(u) / u.length_squared * 0.1))
    c2 = location_3d_to_region_2d(r, rv, cw)
    if c2 is None:
        return None
    va, vb = a - c2, b - c2
    if va.length < 1e-3 or vb.length < 1e-3:
        return PG.ask(g, 'plane', 0, (0.0, 0.0, 0.0))
    ang = math.atan2(va.x * vb.y - va.y * vb.x, va.dot(vb))   # counterclockwise on the screen
    eye = rv.view_rotation @ Vector((0.0, 0.0, 1.0))          # toward the viewer
    if key['axis'] is None:
        return PG.ask(g, 'turn_world', eye.normalized(), ang)
    ax = Vector(PG.AXES[key['axis']])
    return PG.ask(g, 'turn_world', ax, ang if ax.dot(eye) >= 0.0 else -ang)


def _key_send(op, st, key):
    t = _key_ask(op, st, key)
    if t is not None:
        _write(st, {'moves': {st['ids'][key['g']['k']]: t}})


def _key_end(op, st, context, back, click=False):
    key, st['key'] = st['key'], None
    st['eat'] = {'LEFTMOUSE'} if click else {'ESC', 'RIGHTMOUSE'}   # its release and held repeats stay the pin's
    over(st)
    if let_go(st) or back or st.get('along'):
        _write(st, {'moves': {st['ids'][key['g']['k']]: key['back']}} if back else {})
    _status(context, None)
    _redraw(context)


def key_event(op, context, event):
    """G / R on the selected pin, and every event while it goes: True when the pin takes it."""
    st = getattr(op, '_pinlive', None)
    if st is None or st.get('off'):
        return False
    key = st.get('key')
    if key is None:
        eat = st.get('eat') or ()
        if event.type in eat:
            if event.value == 'RELEASE':
                st['eat'] = None
            if event.value == 'RELEASE' or getattr(event, 'is_repeat', False):
                return True                           # the end key held or let go: not the Live's Esc, no select
        elif eat and event.type != 'MOUSEMOVE' and not event.type.startswith('TIMER'):
            st['eat'] = None
        if event.type in KEY_MODES and event.value == 'PRESS' and not getattr(event, 'is_repeat', False):
            return bool(_guard(st, lambda: _key_start(op, st, context, event)))
        return False
    if event.type.startswith('TIMER'):
        return False
    if getattr(event, 'is_repeat', False):
        return True                                   # a key held: once

    def run():
        if event.type == 'MOUSEMOVE':
            key['xy'] = (event.mouse_x, event.mouse_y)
            _key_send(op, st, key)
        elif event.value != 'PRESS':
            pass
        elif event.type in KEY_AXES:
            i = KEY_AXES[event.type]
            key['axis'] = None if key['axis'] == i else i
            _key_send(op, st, key)
            _status(context, key)
        elif event.type in KEY_MODES:
            if KEY_MODES[event.type] != key['mode']:
                _write(st, {'moves': {st['ids'][key['g']['k']]: key['back']}})
                key.update(mode=KEY_MODES[event.type], axis=None, xy0=key['xy'])
                _status(context, key)
        elif event.type in ('LEFTMOUSE', 'RET', 'NUMPAD_ENTER', 'SPACE'):
            _key_end(op, st, context, back=False, click=event.type == 'LEFTMOUSE')
        elif event.type in ('RIGHTMOUSE', 'ESC'):
            _key_end(op, st, context, back=True)
        return True
    if event.type == 'WINDOW_DEACTIVATE':
        _guard(st, lambda: _key_end(op, st, context, back=True))
        return True
    return bool(_guard(st, run)) or True
