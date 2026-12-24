# SPDX-License-Identifier: GPL-3.0-or-later
"""A mesh's points as one array: through their attribute (the vertices' own setter runs once for each of them), or through
the vertices in Edit Mode, where a mesh has no such attribute."""
import numpy as np

POSITION = 'position'               # Blender's own attribute


def _attribute(me):
    at = me.attributes.get(POSITION)
    return at.data if at is not None and len(at.data) == len(me.vertices) else None


def read(me):
    """The points (local m, float32 (n, 3))."""
    co, at = np.empty(len(me.vertices) * 3, np.float32), _attribute(me)
    if at is not None:
        at.foreach_get('vector', co)
    else:
        me.vertices.foreach_get('co', co)
    return co.reshape(-1, 3)


def write(me, co):
    co, at = np.ascontiguousarray(co, np.float32).ravel(), _attribute(me)
    if at is not None:
        at.foreach_set('vector', co)
    else:
        me.vertices.foreach_set('co', co)
