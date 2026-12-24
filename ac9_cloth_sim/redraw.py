# SPDX-License-Identifier: GPL-3.0-or-later
"""One redraw of one 3D view. The scene cannot change before it ends, so what several drawings read of it (the pieces
this view shows, the garment and where its vertices are) is read once: a function marked `once`, called from a drawing
marked `drawing`, keeps its answer until the redraw ends. Everywhere else it reads anew as always. The answers are
shared, so a drawing never writes into one."""
import functools

import bpy

_kept = {}
_state = {'open': False, 'inside': 0}
_handles = []


def _begin():
    _kept.clear()
    _state['open'] = True


def _end():
    _state['open'] = False
    _kept.clear()


def drawing(fn):
    """A draw handler: its reads may be the ones an earlier drawing of the same redraw made."""
    @functools.wraps(fn)
    def draw(*args, **kwargs):
        if not _state['open']:
            return fn(*args, **kwargs)
        _state['inside'] += 1
        try:
            return fn(*args, **kwargs)
        finally:
            _state['inside'] -= 1
    return draw


def _name(value):
    if isinstance(value, bpy.types.Context):
        return 'context'                    # one redraw, one view
    if isinstance(value, (dict, list, set)):
        return 'id', id(value)              # (kept with the answer, so its id is not given to another one)
    return value


def once(fn):
    @functools.wraps(fn)
    def read(*args, **kwargs):
        if not _state['inside']:
            return fn(*args, **kwargs)
        key = (fn, *map(_name, args), *((k, _name(v)) for k, v in kwargs.items()))
        hit = _kept.get(key)
        if hit is None:
            hit = _kept[key] = (fn(*args, **kwargs), args, kwargs)
        return hit[0]
    return read


def register():
    """Last, so that its end comes after every drawing of the add-on."""
    add = bpy.types.SpaceView3D.draw_handler_add
    _handles.extend((add(_begin, (), 'WINDOW', 'PRE_VIEW'), add(_end, (), 'WINDOW', 'POST_PIXEL')))


def unregister():
    while _handles:
        bpy.types.SpaceView3D.draw_handler_remove(_handles.pop(), 'WINDOW')
    _end()
