# SPDX-License-Identifier: GPL-3.0-or-later
"""The entry for text the person reads in a 3D view (core/message_policy.py, which says where each kind goes and in
which color): the next step an operation waits for (next_step), a done-with-a-caution line (caution) and a lasting
problem that stops or loses work while it lasts (problem: a check asked at every draw). One draw handler for all;
an operation's lines go when it ends (clear) or when alive() turns false, so a failed operation leaves none behind.
Texts come in English and are translated here."""
import time
from textwrap import wrap

import bpy
import blf

from . import messages as MSG
from . import redraw
from .core import message_policy as POLICY
from .i18n import tx

WHITE = POLICY.PLACE['next step'][1]
ORANGE = POLICY.PLACE['done with a caution'][1]
RED = POLICY.PLACE['lasting problem'][1]
TOP_PX = 150                   # upper left: px from the view's top at UI scale 1 (where Part to Seam drew its lines)
CENTER_TOP_PX = 100            # top center: px from the view's top at UI scale 1 (the deleted pieces' banner)
PRESS_GRACE_S = 0.15           # a press this soon after a caution is the press it answered (notice.NOTE_PRESS_GRACE_S)

_shown = {}                    # key -> entry (dict), in the order added
_problems = {}                 # name -> check(context) -> [lines] (at most POLICY.PROBLEM_LINES) or None
_handle = None


def _text(line):
    """A line: English (str), (English, *args), or a message (messages.Message); translated here (a line already
    translated by its caller, built with tx() from its parts, comes back as it is)."""
    if isinstance(line, tuple):
        return tx(*line)
    if isinstance(line, MSG.Message):
        return MSG.render(line)
    return tx(line)


def _key(owner):
    return owner if isinstance(owner, str) else id(owner)


def _redraw():
    wm = getattr(bpy.context, 'window_manager', None)
    for win in (wm.windows if wm is not None else ()):
        for area in win.screen.areas:
            if area.type == 'VIEW_3D':
                area.tag_redraw()


def next_step(context, owner, lines, where=None, elsewhere=None, alive=None):
    """Show what `owner` (an operator) waits for. lines: a list of lines (see _text) or a function giving them now.
    where(context) -> True for the views that take the next click (None: every 3D view); the other 3D views of the
    window show `elsewhere` (one line, None: nothing). alive() -> False drops it (the operation is gone)."""
    _shown[_key(owner)] = dict(kind='next step', lines=lines, where=where, elsewhere=elsewhere, alive=alive,
                               window=context.window.as_pointer() if context.window else 0,
                               at=time.monotonic(), until=None)
    _redraw()


def caution(op, line):
    """The operation is done, with something to know: reported as a warning (status bar, Info) and kept in every 3D
    view until the next press (at most CAUTION_SECONDS)."""
    op.report({'WARNING'}, line)
    show_caution(MSG.render(line))


def show_caution(text):
    """Keep a done-with-a-caution line (already rendered) at the upper left of every 3D view until the next press (at
    most CAUTION_SECONDS). notice.py calls it for the warning of every operator that finished answering a press or
    key, so most cautions need no call here; the same line shown twice in a row is kept once (caution() reports
    through notice.py too)."""
    now = time.monotonic()
    if any(e['kind'] == 'done with a caution' and e['lines'] == [text] and now - e['at'] < 1.0
           for e in _shown.values()):
        return
    key = ('caution', len(_shown), now)
    _shown[key] = dict(kind='done with a caution', lines=[text], where=None, elsewhere=None, alive=None,
                       window=0, at=now, until=now + POLICY.CAUTION_SECONDS)
    if not bpy.app.timers.is_registered(_expire):
        bpy.app.timers.register(_expire, first_interval=POLICY.CAUTION_SECONDS + 0.1)
    _redraw()


def problem(name, check):
    """A lasting problem (pattern objects not matching, pieces deleted, frames hiding edits): check(context) is asked
    in each 3D view at every draw and gives the lines to show there (what, and how to fix it; at most
    PROBLEM_LINES) or None. It decides the views itself (a pattern problem in the pattern view, one not tied to a
    view in both). Registered once by the module that knows the state."""
    _problems[name] = check


def clear(owner):
    if _shown.pop(_key(owner), None) is not None:
        _redraw()


def pressed():
    """A press (notice.py, the outermost operator answering it): the cautions shown before it go."""
    now = time.monotonic()
    gone = [k for k, e in _shown.items() if e['until'] is not None and now - e['at'] > PRESS_GRACE_S]
    for k in gone:
        del _shown[k]
    if gone:
        _redraw()


def _expire():
    now = time.monotonic()
    gone = [k for k, e in _shown.items() if e['until'] is not None and e['until'] <= now]
    for k in gone:
        del _shown[k]
    if gone:
        _redraw()
    rest = [e['until'] - now for e in _shown.values() if e['until'] is not None]
    return (min(rest) + 0.1) if rest else None


def lines_for(context):
    """[(text, rgba, place)] this 3D view shows now: the lasting problems, the cautions, then the next steps."""
    out = []
    place, color = POLICY.PLACE['lasting problem']
    for name, check in list(_problems.items()):
        try:
            lines = check(context) or []
        except Exception:                               # noqa: BLE001 -- a check must never stop the drawing
            lines = []
        out += [(_text(t), color, place) for t in list(lines)[:POLICY.PROBLEM_LINES] if t]
    now = time.monotonic()
    win = context.window.as_pointer() if context.window else 0
    for k, e in sorted(list(_shown.items()), key=lambda kv: kv[1]['until'] is None):
        if e['alive'] is not None and not e['alive']():
            _shown.pop(k, None)
            continue
        if e['until'] is not None and e['until'] <= now:
            continue
        if e['window'] and e['window'] != win:
            continue
        if e['where'] is None or e['where'](context):
            lines = e['lines']() if callable(e['lines']) else e['lines']
        else:
            lines = [] if e['elsewhere'] is None else [e['elsewhere']]
        place, color = POLICY.PLACE[e['kind']]
        out += [(_text(t), color, place) for t in lines if t]
    return out


@redraw.drawing
def _draw():
    context = bpy.context
    if (not _shown and not _problems) or context.region is None:
        return
    try:
        rows = lines_for(context)
    except Exception:                                   # noqa: BLE001 -- drawing must never raise
        return
    if not rows:
        return
    from . import ui as U, text_band
    region = context.region
    scale = context.preferences.system.ui_scale
    items = []
    blf.size(0, 14)
    y = region.height - CENTER_TOP_PX * scale       # one column, so two problems never overlap
    for text, color, place in rows:
        if place != 'top_center':
            continue
        for part in wrap(text, max(24, int(region.width / 8) - 6)):
            w, _ = blf.dimensions(0, part)
            items.append(((region.width - w) / 2, y, part, color))
            y -= 22 * scale
    text_band.draw(0, items)
    items = []
    blf.size(0, 13)
    x, y = U.view_text_origin(context, TOP_PX)
    for text, color, place in rows:
        if place != 'upper_left':
            continue
        for part in wrap(text, max(24, int((region.width - x) / 7) - 6)):
            items.append((x, y, part, color))
            y -= 20
    text_band.draw(0, items)


def register():
    global _handle
    if _handle is None:
        _handle = bpy.types.SpaceView3D.draw_handler_add(_draw, (), 'WINDOW', 'POST_PIXEL')


def unregister():
    global _handle
    if _handle is not None:
        bpy.types.SpaceView3D.draw_handler_remove(_handle, 'WINDOW')
        _handle = None
    _shown.clear()
    _problems.clear()
    if bpy.app.timers.is_registered(_expire):
        bpy.app.timers.unregister(_expire)
