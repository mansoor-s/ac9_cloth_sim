# SPDX-License-Identifier: GPL-3.0-or-later
from .i18n import tip
"""What the Work Screen's 3D view shows: the garments, the body, the garments' wireframe (user 2026-11-29, DECISIONS
cloth-sim-3d-show-toggles-garment-term-2026-11-29). Not Overlays: the Overlays eye only hides AC9's lines, colors
and labels, never the garments or the body.

Each is its own layer over what AC9 already does, so neither undoes the other:
- Garments: the results and placed collections hidden in this view only (the view's local collections, as the Work
  Screen hides the body in the pattern view). AC9 hides and shows placed objects and masks hidden pieces itself
  (display_state, placed_view, piece_hide); an object-level hide here would fight that.
- Body: the body and the rest of its avatar hidden on the view layer (hide_set). AC9 never hides the body itself.
  A hidden object is still evaluated (Blender 5.2, measured 2026-11-29: an Array count changed while hidden reads
  back in the evaluated mesh), so the simulation, the guides and the measuring read it as before.
- Others (user 2026-11-30): everything else in the view layer, Collision objects included, hidden the body's way
  (hide_set), so a hidden Collision object still collides and the hide carries across workspaces.
- Wireframe: drawn by AC9 from the cloth before its display thickness (the triangles the simulation moves), like
  the face side (diagnose), so the Solidify's two shells do not double the lines.
The switches read the scene back (nothing kept beside it), so Blender's own Alt+H or a collection's eye is shown as it
is."""
import bpy
import numpy as np
import gpu
from gpu_extras.batch import batch_for_shader

from .i18n import CTX, tx
from . import redraw

WIRE = (0.05, 0.05, 0.05, 0.55)
# the tools that click the body: picking one with the body hidden shows it again (b-3, user 2026-11-29)
BODY_TOOLS = frozenset(('MEASURE', 'TAPE_ALONG', 'TAPE_STRAIGHT', 'MOVE_LEVEL', 'PLACE'))


def _garment_collections():
    from . import view_setup as VS
    from . import placed_view as PLV
    scene = bpy.context.scene
    out = [c for c in scene.collection.children if c.get(VS.OWNED)]
    placed = bpy.data.collections.get(PLV.COLL_NAME)
    if placed is not None:
        out.append(placed)
    return out


def _layer_nodes(context, colls):
    from . import view_setup as VS
    return [(i, n) for i, n in enumerate(VS._layers(context)) if n.collection in colls]


def garment_shown(context):
    """Are the garments shown in this 3D view (any of their collections)? True when there is nothing to hide."""
    nodes = _layer_nodes(context, _garment_collections())
    return not nodes or any(n.visible_get() for _i, n in nodes)


def set_garment(context, show):
    for i, n in _layer_nodes(context, _garment_collections()):
        if n.visible_get() != show:
            bpy.ops.object.hide_collection(collection_index=i, toggle=True, extend=False)
    if context.area is not None:
        context.area.tag_redraw()


def body_objects(context):
    """The body and the rest of its avatar: everything under the body's top parent (an armature's meshes, hair,
    eyes), except AC9's own objects and the collision objects (b-2: not part of the body)."""
    props = getattr(context.scene, 'ac9_cloth_sim', None)
    body = getattr(props, 'body', None)
    if body is None:
        return []
    root = body
    while root.parent is not None:
        root = root.parent
    out = [body]
    for ob in (root,) + tuple(root.children_recursive):
        # AC9's objects and the collision objects carry an ac9_ property (dress.COLLIDER_PROP)
        if ob is body or any(k.startswith('ac9_') for k in ob.keys()):
            continue
        if ob.name in context.view_layer.objects:
            out.append(ob)
    return out


def body_shown(context):
    props = getattr(context.scene, 'ac9_cloth_sim', None)
    body = getattr(props, 'body', None)
    if body is None or body.name not in context.view_layer.objects:
        return True
    return not body.hide_get()


def set_body(context, show):
    for ob in body_objects(context):
        ob.hide_set(not show)


# the user's own objects may carry these AC9 marks (a Collision object, a measured avatar not set as the Body); any
# other ac9_ property marks AC9's own objects (guides, buttons, handles, garments), which Others leaves alone
# ac9_guides: the guides found on a body stay on it (placement.BODY_GUIDES), also after the Body field is emptied --
# without it a body once used could never be put away in the Work Screen
USER_MARKS = frozenset(('ac9_collider', 'ac9_measure', 'ac9_measure_geo', 'ac9_guides'))
# cameras and lights draw nothing to get out of the way, and hiding a light changes the lit preview
NOT_OTHERS = frozenset(('CAMERA', 'LIGHT', 'LIGHT_PROBE', 'SPEAKER'))


def others_objects(context):
    """Everything in the view layer that is not a garment, a placed piece, the pattern or the body (user 2026-11-30,
    DECISIONS cloth-sim-3d-show-others-2026-11-30): Collision objects, reference objects, an avatar not set as the
    Body."""
    from . import pattern_view as PV
    skip = set(body_objects(context))
    colls = _garment_collections()
    pattern = bpy.data.collections.get(PV.COLL_NAME)
    if pattern is not None:
        colls.append(pattern)
    for c in colls:
        skip.update(c.all_objects)
    out = []
    for ob in context.view_layer.objects:
        if ob in skip or ob.type in NOT_OTHERS:
            continue
        if any(k.startswith('ac9_') and k not in USER_MARKS for k in ob.keys()):
            continue
        out.append(ob)
    return out


def others_shown(context):
    """Shown while any of them is; True when there is nothing to hide (a new object shows the switch pressed)."""
    obs = others_objects(context)
    return not obs or any(not ob.hide_get() for ob in obs)


def set_others(context, show):
    for ob in others_objects(context):
        ob.hide_set(not show)


def tool_changed(context, tool):
    """b-3: a tool that clicks the body (tool: the active tool's id), picked while the body is hidden, shows it
    again."""
    from .core import tool_policy as TP
    key = TP.BY_ID.get(tool or '', {}).get('key')
    if key in BODY_TOOLS and not body_shown(context):
        set_body(context, True)


# the switches read from the scene, in the header's order: what -> the overlay_policy key
VIEW_KEYS = {'GARMENT': 'show_garment_3d', 'BODY': 'show_body_3d', 'OTHERS': 'show_others_3d'}


class AC9_OT_ViewShow(bpy.types.Operator):
    """Show or hide in this 3D view (not Overlays: the simulation, collisions and seams do not change)"""
    bl_idname = "ac9_cloth_sim.view_show"
    bl_label = "Show"
    bl_options = {'INTERNAL'}

    what: bpy.props.EnumProperty(items=(('GARMENT', "Garment", ""), ('BODY', "Body", ""), ('OTHERS', "Other Objects", "")),
                                 options={'HIDDEN'})

    @classmethod
    def description(cls, context, props):
        from .core import overlay_policy as OP
        return tip(OP.note(VIEW_KEYS[props.what]))

    @classmethod
    def poll(cls, context):
        return context.space_data is not None and context.space_data.type == 'VIEW_3D'

    def execute(self, context):
        if self.what == 'GARMENT':
            set_garment(context, not garment_shown(context))
        elif self.what == 'BODY':
            set_body(context, not body_shown(context))
        else:
            set_others(context, not others_shown(context))
        return {'FINISHED'}


def shown(context, key):
    if key == 'show_garment_3d':
        return garment_shown(context)
    if key == 'show_body_3d':
        return body_shown(context)
    if key == 'show_others_3d':
        return others_shown(context)
    return bool(getattr(context.scene.ac9_cloth_sim, key))


def draw_buttons(layout, context):
    """The header's [Garment][Body][Other Objects][Wireframe][v] (like Blender's X-ray button: pressed in = shown)."""
    from .core import overlay_policy as OP
    props = context.scene.ac9_cloth_sim
    row = layout.row(align=True)
    for what, key in VIEW_KEYS.items():
        row.operator('ac9_cloth_sim.view_show', text="", icon=OP.BY_KEY[key]['icon'],
                     depress=shown(context, key)).what = what
    row.prop(props, 'show_garment_wire', text="", icon=OP.BY_KEY['show_garment_wire']['icon'])
    row.popover(panel="AC9_PT_View3DShow", text="")


class AC9_PT_View3DShow(bpy.types.Panel):
    """What the 3D view shows: garments, body, other objects, garment wireframe, fabric thickness"""
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'HEADER'
    bl_label = "Show in 3D"
    bl_ui_units_x = 11

    @classmethod
    def poll(cls, context):
        return context.space_data is not None and context.space_data.type == 'VIEW_3D'

    def draw(self, context):
        from .core import overlay_policy as OP
        props = context.scene.ac9_cloth_sim
        layout = self.layout
        layout.label(text=tx(OP.SHOW_TITLE))
        # every row the same: a check icon and the name, left (the garments and the body are read from the view, so
        # an operator; GUI 2026-11-29: an operator's text centered while the properties' sat left)
        col = layout.column(align=True)

        def check(on):
            return 'CHECKBOX_HLT' if on else 'CHECKBOX_DEHLT'
        for what, key in VIEW_KEYS.items():
            row = col.row(align=True)
            row.alignment = 'LEFT'
            row.operator('ac9_cloth_sim.view_show', text=OP.label(key), text_ctxt=CTX, emboss=False,
                         icon=check(shown(context, key))).what = what
        for key in ('show_garment_wire', 'show_thickness'):
            row = col.row(align=True)
            row.alignment = 'LEFT'
            row.prop(props, key, text=OP.label(key), text_ctxt=CTX, emboss=False, icon=check(getattr(props, key)))
        sub = col.row()
        sub.active = props.show_thickness
        sub.prop(props, 'thickness_side', text=OP.label('thickness_side'), text_ctxt=CTX)


# ---- the wireframe
_wb = {'key': None}


@redraw.drawing
def _draw_wire():
    context = bpy.context
    props = getattr(context.scene, 'ac9_cloth_sim', None)
    if props is None or not props.show_garment_wire or context.region_data is None:
        return
    if not garment_shown(context):
        return
    from . import store
    from . import diagnose as DG
    from . import pattern_view as PV
    spec, outlines = store.get(context)
    if not spec or PV.layout_empty(context) is None:
        return
    got, key = DG._pieces_now(context, spec, outlines)
    if not got:
        return
    rv3d = context.region_data
    k = (key, np.array(rv3d.view_matrix).tobytes(), rv3d.is_perspective)
    if _wb['key'] != k:
        P = []
        for _n, (_F, T, W, _turned) in got.items():
            T = np.asarray(T, np.int64)
            if not len(T):
                continue
            E = np.sort(np.vstack([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]]), axis=1)
            E = np.unique(E, axis=0)
            P.append(np.asarray(W, float)[E.ravel()])
        if not P:
            _wb.update(key=k, batch=False)
            return
        _wb.update(key=k, batch=None, P=np.ascontiguousarray(DG._lift(np.vstack(P), rv3d), np.float32))
    if _wb.get('batch') is False:
        return
    su = gpu.shader.from_builtin('UNIFORM_COLOR')
    if _wb.get('batch') is None:
        _wb['batch'] = batch_for_shader(su, 'LINES', {'pos': _wb['P']})
    gpu.state.blend_set('ALPHA')
    gpu.state.depth_test_set('LESS_EQUAL')
    su.bind()
    su.uniform_float('color', WIRE)
    _wb['batch'].draw(su)
    gpu.state.depth_test_set('NONE')
    gpu.state.blend_set('NONE')


_handles = []
CLASSES = (AC9_OT_ViewShow, AC9_PT_View3DShow)


def register():
    for c in CLASSES:
        bpy.utils.register_class(c)
    _handles.append(bpy.types.SpaceView3D.draw_handler_add(_draw_wire, (), 'WINDOW', 'POST_VIEW'))


def unregister():
    for h in _handles:
        bpy.types.SpaceView3D.draw_handler_remove(h, 'WINDOW')
    _handles.clear()
    for c in reversed(CLASSES):
        bpy.utils.unregister_class(c)
