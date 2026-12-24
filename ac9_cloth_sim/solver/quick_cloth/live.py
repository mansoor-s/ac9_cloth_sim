# SPDX-License-Identifier: GPL-3.0-or-later
"""Fast Preview on the quick engine, inside newton_vbd.py's frame loop (`g`: that script's globals).

The full solver builds the garment and its model as always. While every seam is closed this engine moves the cloth in its
place, at the speed of real cloth: the pins, the hand (Ctrl+drag), the brush and Live's settings pull and change the same
things. What it does not know (sewing, elastics, layers ...) the full solver does, from the shape shown."""
import json
import os
import time

import numpy as np

from . import engine

HAND_K = (800.0, 40.0)          # N/m: the hand's spring, shared by the points it holds; at most this for each of them
HAND_SPEED = 2.0                # m/s: the hand's speed towards the mouse
HAND_AHEAD = 0.05               # m: how far the hand gets ahead of the cloth it holds, so it pulls with 40 N at most
HAND_FOLLOW = 0.6               # share of the way to the mouse in a frame (mouse events come unevenly)
BRUSH_K = 6.0                   # N/m under the brush's middle
PIN_CAP, PIN_LAG = 0.02, 0.03   # m: a moved pin's way in a frame, and how far its targets get ahead of the cloth
PIN_PULL = 2.0                  # N: what a moved pin's points pull with at most, each
CLOSED = 0.002                  # m: a stitch shorter than this is closed
ASTRAY = 0.05                   # m: an edge of the start shape this much longer than in the pattern has a point that is far off
LOOK_AGAIN = 30                 # frames between two looks at a garment this engine could not take
SHOWN = 0.25                    # s between two progress notes


class Hand:
    """What a grab holds, and where it is pulled: a spring at each held point to its place around the hand's."""

    def __init__(self, ids, x):
        c = x[ids].mean(0, dtype=np.float64)
        self.ids, self.off, self.at = ids, x[ids] - c, c
        self.k = np.full(len(ids), min(HAND_K[1], HAND_K[0] / len(ids)), np.float32)

    def pull(self, x, target, fps):
        """This frame's springs towards the mouse: points, N/m, places at its start and end."""
        c = x[self.ids].mean(0, dtype=np.float64)
        way = np.asarray(target, np.float64) - self.at
        n = np.linalg.norm(way)
        if n > 1e-4:
            way *= min(HAND_FOLLOW, HAND_SPEED / fps / n)
        to = self.at + way
        ahead = to - c
        n = np.linalg.norm(ahead)
        if n > HAND_AHEAD:
            to = c + ahead * (HAND_AHEAD / n)
        a, self.at = self.at, to
        return self.ids, self.k, a + self.off, to + self.off


class Live:
    def __init__(self, g):
        self.g = g
        self.cloth = self.body = self.hand = self.brush = None
        self.why = None                 # what keeps the garment with the full solver
        self.look = 0                   # the frame of the next look
        self.applied = 0
        self.due = self.told = None     # the clock: the next frame, the last progress note
        self.stamp = None
        self.held = None                # grab.json as it was read last
        self.pin_was = None             # how the full solver moves pins
        self.eases = False              # a fold was easing in during the last frame
        self.log = g['log'].setdefault('quick_cloth', {'spans': []})
        try:
            engine.library()
        except engine.Unavailable as e:
            self.off(str(e))

    def off(self, why):
        self.why, self.look = why, None
        self.log['off'] = why
        print('quick_cloth off:', why, flush=True)

    # ---- which garments ----------------------------------------------------------------------------------------------

    def unfit(self, f):
        """Why the full solver has to do frame f, or None."""
        g = self.g
        for name in ('WELD', 'MIRROR', 'LOCK', 'BIND', 'ATTACH', 'DRIVE', 'FOLD_CARRY', 'GATE', 'PATH'):
            if g.get(name) is not None:
                return name.lower()
        for name in ('BOUND_COUPLING', 'FAST_LIVE', 'KIN_ON', 'ELASTIC', 'LAYER_K', 'STRENGTHEN', 'HOLD', 'SREST'):
            if g.get(name):
                return name.lower()
        if not g['MEMBRANE_BW']:
            return 'membrane'
        if g.get('FOLD_RAMP') is not None and f <= g['FOLD_RAMP'][3] + 1:
            return 'fold ramp'
        if g['model'].particle_count != g['N_G']:
            return 'particles outside the cloth'
        for ids, start, frames in g['DELAY']:
            if start < g['frames'] and f <= start + frames + 1 and len(ids):
                return 'a seam being sewn'
        first = f == g['_RESUME_FRAME'] + 1
        if not first and g['LIVEP'].get('sewing'):
            return 'sewing'
        q = g['s0'].particle_q.numpy() if self.cloth is None else self.cloth.x
        if g['model'].spring_count:
            k = g['model'].spring_stiffness.numpy()
            if (k[g['N_ST']:] > 0).any():
                return 'springs that are no stitches'
            s = g['model'].spring_indices.numpy().reshape(-1, 2)[k > 0]
            if len(s) and np.linalg.norm(q[s[:, 0]] - q[s[:, 1]], axis=1).max() > CLOSED:
                return 'open seams'
        if not np.isfinite(q).all():
            return 'non-finite start'
        if self.cloth is None:
            t = g['model'].tri_indices.numpy().reshape(-1, 3)
            flat = np.asarray(g['d']['flat'])[g['sel']] / 1000.0
            now, cut = (np.linalg.norm(x[t] - x[np.roll(t, 1, 1)], axis=2) for x in (q, flat))
            if (now - cut).max() > ASTRAY:
                return 'points far off'
        return None

    def read(self):
        """The garment as the model has it now."""
        g, m = self.g, self.g['model']
        length = m.edge_rest_length.numpy()
        k, rest = m.edge_bending_properties.numpy()[:, 0].copy(), m.edge_rest_angle.numpy().copy()
        B = g.get('BF2')
        if B is not None and B['f_on'] is not None:        # the hysteresis has rewritten its rows
            k[B['r_np']], rest[B['r_np']] = B['k0'].numpy(), B['ra0'].numpy()
        s = np.zeros((0, 2), np.int32)
        if m.spring_count:
            s = m.spring_indices.numpy().reshape(-1, 2)[m.spring_stiffness.numpy() > 0]
        mass = np.where(m.particle_inv_mass.numpy() > 0, m.particle_mass.numpy(), 0)
        return dict(flat=np.asarray(g['d']['flat'])[g['sel']] / 1000.0, piece=g['v_piece'][g['sel']], tri=m.tri_indices.numpy().reshape(-1, 3),
                    pose=m.tri_poses.numpy(), area=m.tri_areas.numpy(), materials=m.tri_materials.numpy()[:, [0, 1, 3]],
                    edge=m.edge_indices.numpy().reshape(-1, 4), hinge_k=k * length, hinge_rest=rest, stitches=s, mass=mass,
                    gravity=float(m.gravity.numpy().reshape(-1)[2]))

    def settings(self):
        g, m = self.g, self.g['model']
        shape = g['BODY_SHAPE']
        ke, mu = float(m.soft_contact_ke), float(m.soft_contact_mu)
        return dict(fps=g['fps'], radius=float(m.particle_radius.numpy().max()),
                    body_k=(ke + float(m.shape_material_ke.numpy()[shape])) / 2,
                    body_mu=float(np.sqrt(mu * float(m.shape_material_mu.numpy()[shape]))),
                    gap=float(g['solver'].particle_self_contact_margin), cloth_k=ke, cloth_mu=mu)

    def build(self, f, x, v):
        g = self.g
        self.close()
        self.sewn(f)
        self.now = self.read()
        if self.body is None or self.body.left(x):
            self.body = None
            self.body = engine.Body(g['Bv'], g['Bt'], x)
        self.cloth = engine.Cloth(self.now, self.body, x, v, gravity=self.now['gravity'], **self.settings())
        self.applied = len((g.get('LIVEP') or {}).get('applied', ()))
        P = g.get('PINMV')
        if P is not None:
            self.pin_was = self.pin_was or {k: P[k] for k in ('cap', 'lag', 'leash')}
            P['cap'], P['lag'] = PIN_CAP, PIN_LAG
            P['leash'] = np.minimum(P['lag'], PIN_PULL / np.maximum(np.asarray(g['PIN_SOFT'][2], np.float64), 1e-9))
        self.hand = self.brush = self.due = None
        self.log['spans'].append([f, None])
        self.log.pop('waits', None)

    def sewn(self, f):
        """Live's notes as after the sewing: a garment whose seams are closed when it starts has its weight at once."""
        g = self.g
        L, PG, B = g['LIVEP'], g.get('PG'), g.get('BF2')
        if not L.get('sewing'):
            return
        L['sewing'] = False
        g['model'].set_gravity((0.0, 0.0, -9.81 if L['gravity'] else 0.0))
        g['SEWS'].update(sewn_at_start=True, gravity_on_frame=f)
        if PG is not None:
            PG['ag'].zero_()
            PG['last_float'][:] = False
            PG['ready'][:] = PG['last_ready'][:] = True
            if B is not None:
                B['thy'].assign(PG['thy_full'])
        g['log'].setdefault('sew_first', {'pieces': {}}).update(all_gravity_frame=f, sewn_at_start=True, gravity=L['gravity'])

    def close(self):
        if self.cloth is not None:
            self.cloth.close()
            self.cloth = None
            self.log['spans'][-1][1] = self.at

    def hand_back(self):
        """The full solver goes on from here."""
        g = self.g
        if self.cloth is None:
            return
        v = self.cloth.speeds()
        for s in (g['s0'], g['s1']):
            s.particle_q.assign(self.cloth.x)
            s.particle_qd.assign(v)
        if g.get('FANCH') is not None:
            g['FANCH']['hit'].zero_()
        P = g.get('PINMV')
        if P is not None:
            g['solver'].ac9_pin_target.assign(P['tgt'].astype(np.float32))
            P['step'].zero_()
            P.update(self.pin_was)
        self.close()

    # ---- what pulls --------------------------------------------------------------------------------------------------

    def pins(self, f):
        g = self.g
        P = g.get('PINMV')
        if P is None:
            return None
        path = g['cfg'].get('pin_move_file')
        try:
            asked = path and os.path.getmtime(path) != P['mt']
        except OSError:
            asked = False
        if asked or g['cfg'].get('pin_script') or P.get('along') or P.get('state_due') or any(x is not None for x in P['goal']):
            g['s0'].particle_q.assign(self.cloth.x)
            g['_pin_move_frame'](f)
            return P['idx'], P['k_now'], P['from'], P['tgt']
        return P['idx'], P['k_now'], P['tgt'], P['tgt']

    def grab_file(self, f):
        """grab.json now, or None: nothing is held."""
        g = self.g
        for s in g['GRAB_SCRIPT']:
            if s['from'] <= f <= s['to']:
                return s
        path = g['cfg'].get('grab_file') or os.path.join(g['out'], 'grab.json')
        try:
            t = os.stat(path)
        except OSError:
            self.held = None
            return None
        t = (t.st_mtime_ns, t.st_ino)
        if self.held is None or self.held[0] != t:
            try:
                with open(path, encoding='utf-8') as s:
                    self.held = (t, json.load(s))
            except (OSError, ValueError):
                pass                                       # half written: the next frame reads it
        return self.held[1] if self.held else None

    def pull(self, f):
        """All springs of this frame."""
        G = self.grab_file(f)
        parts, loose = [self.pins(f)], 0
        if G is not None and G.get('stroke'):
            self.hand = None
            parts.append(self.stroke(G))
            loose = 0 if parts[1] is None else len(parts[1][0])
        else:
            self.brush = None
            parts.append(self.grab(G, f))
        parts = [p for p in parts if p is not None]
        if parts:
            self.cloth.pull(*(np.concatenate([np.asarray(p[i]) for p in parts]) for i in range(4)), loose)
        else:
            self.cloth.pull([], [], np.zeros((0, 3)), np.zeros((0, 3)))

    def grab(self, G, f):
        if G is None:
            if self.hand is not None:
                self.hand = None
                self.g['log']['grab'].append([f, 'released'])
            return None
        x = self.cloth.x
        if self.hand is None:
            ids = self.g['_full2loc'][np.asarray(G['verts'], np.int64)]
            ids = ids[ids >= 0]
            ids = ids[self.now['mass'][ids] > 0]
            if not len(ids):
                return None
            self.hand = Hand(ids, x)
        return self.hand.pull(x, G['target'], self.g['fps'])

    def stroke(self, S):
        """The brush: the cloth under it is pressed down and carried along (newton_vbd.py's _stroke_frame)."""
        x = self.cloth.x.astype(np.float64)
        c, r = np.asarray(S['center'], np.float64), max(float(S.get('radius', 0.03)), 1e-4)
        t = np.clip(1.0 - np.linalg.norm(x - c, axis=1) / r, 0.0, 1.0)
        w = t * t * (3.0 - 2.0 * t) * min(max(float(S.get('strength', 0.5)), 0.0), 1.0)
        ids = np.nonzero((w > 0) & (self.now['mass'] > 0))[0]
        n = -np.asarray(S.get('view', [0.0, 0.0, -1.0]), np.float64)
        n /= max(np.linalg.norm(n), 1e-12)
        way = np.zeros(3) if self.brush is None or self.brush[0] != S.get('id') else c - self.brush[1]
        way -= n * (way @ n)
        way *= min(1.0, 0.5 * r / max(np.linalg.norm(way), 1e-12), HAND_SPEED / self.g['fps'] / max(np.linalg.norm(way), 1e-12))
        self.brush = (S.get('id'), c)
        if not len(ids):
            return None
        x, w = x[ids], w[ids]
        down = np.maximum((x - (x * w[:, None]).sum(0) / w.sum()) @ n, 0.0)
        a = x - down[:, None] * n
        return ids, (BRUSH_K * w).astype(np.float32), a, a + way

    # ---- a frame -----------------------------------------------------------------------------------------------------

    def changed(self, f):
        """Live's settings changed, or a fold eases in: the engine's garment follows. False: the full solver's turn."""
        g = self.g
        why = self.unfit(f)
        if why is not None:
            self.why, self.look = why, f + LOOK_AGAIN
            self.log['waits'] = why
            self.hand_back()
            return False
        new = self.read()
        diff = {k for k in new if not np.array_equal(new[k], self.now[k])}
        if diff & (set(new) - {'gravity', 'hinge_rest', 'mass'}):
            self.build(f, self.cloth.x.copy(), self.cloth.speeds())
            return True
        self.now = new
        if 'mass' in diff:
            self.cloth.set(self.cloth.x.copy(), self.cloth.speeds(), new['mass'])
        if 'hinge_rest' in diff:
            self.cloth.hinge_rest(new['hinge_rest'])
        if 'gravity' in diff:
            self.cloth.gravity(new['gravity'])
        self.applied = len(g['LIVEP'].get('applied', ()))
        return True

    def take(self, f):
        """Has this engine the garment for frame f?"""
        g = self.g
        if self.cloth is not None:
            L = g['LIVEP']
            eases, self.eases = self.eases, bool(L.get('ramps'))
            if len(L.get('applied', ())) != self.applied or eases or self.eases:        # (its last step too)
                return self.changed(f)
            if self.body.left(self.cloth.x):
                self.build(f, self.cloth.x.copy(), self.cloth.speeds())
            return True
        if self.look is None or f < self.look:
            return False
        self.why = self.unfit(f)
        if self.why is None:
            self.at = f
            self.build(f, g['s0'].particle_q.numpy(), g['s0'].particle_qd.numpy())
            return True
        self.look = f + LOOK_AGAIN
        if self.log.get('waits') != self.why:
            self.log['waits'] = self.why
            print('quick_cloth waits:', self.why, flush=True)
        return False

    def frame(self, f):
        """Frame f. False: the full solver does it. 'stop': the add-on asked to stop."""
        g = self.g
        good = None if self.cloth is None else self.cloth.x.copy()
        try:
            if not self.take(f):
                return False
            self.at = f
            t0 = time.perf_counter()
            good = self.cloth.x.copy()
            self.pull(f)
            moved = self.cloth.frame()
            if moved and not np.isfinite(self.cloth.x).all():
                raise RuntimeError('non-finite positions')
        except Exception as e:
            # whatever it was: the full solver goes on from the last good shape, at rest
            self.close()
            self.off(str(e))
            if good is not None:
                for s in (g['s0'], g['s1']):
                    s.particle_q.assign(good)
                    s.particle_qd.zero_()
                if self.pin_was is not None:
                    g['PINMV'].update(self.pin_was)
            return False
        first = self.due is None
        g['res'][f] = self.cloth.x
        if moved or first:
            g['log']['frame_s'].append(round(time.perf_counter() - t0, 4))
            self.show()
            self.cloth.ahead()
        now = time.perf_counter()
        if first or now - self.told > SHOWN:
            self.told = now
            self.progress(f)
        if os.path.exists(os.path.join(g['out'], 'stop')):
            self.hand_back()
            return 'stop'
        self.wait(first)
        return True

    def wait(self, first):
        """Real time: a frame of the cloth takes as long on the clock."""
        now = time.perf_counter()
        step = 1.0 / self.g['fps']
        self.due = now + step if first or now > self.due + 2 * step else self.due + step
        if self.g['cfg'].get('quick_cloth') != 'unpaced' and self.due > now:
            time.sleep(self.due - now)

    def show(self):
        """The shape for the screen (written beside and renamed: the reader never sees half a file)."""
        g = self.g
        if self.stamp is None:
            self.full = (g['X_full'] / 1000.0).astype(np.float32)
            self.stamp = True
            if g['_NATIVE_RUNTIME'] is not None:
                g['_NATIVE_RUNTIME'].set_expected_points(len(self.full))
        self.full[g['sel']] = self.cloth.x
        try:
            tmp = os.path.join(g['LIVE_OUT'], 'live_tmp.npy')
            np.save(tmp, self.full)
            os.replace(tmp, os.path.join(g['LIVE_OUT'], 'live.npy'))
        except OSError:
            pass

    def progress(self, f):
        g = self.g
        print(f"progress {f} {g['frames']}", flush=True)
        try:
            tmp = os.path.join(g['LIVE_OUT'], 'progress_tmp.txt')
            with open(tmp, 'w') as s:
                s.write(f"{f} {g['frames']}")
            os.replace(tmp, os.path.join(g['LIVE_OUT'], 'progress.txt'))
        except OSError:
            pass
