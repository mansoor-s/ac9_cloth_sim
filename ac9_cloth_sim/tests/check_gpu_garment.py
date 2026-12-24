# SPDX-License-Identifier: GPL-3.0-or-later
"""Blender background regression for the complete sew, drape and close sequence."""
import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile

import addon_utils
import bpy
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from ac9_cloth_sim import dress, pattern_view, placed_view, store
from ac9_cloth_sim.core import draft, linux_backend, spec as pattern


def seam_side(piece, edge, reverse=False):
    edge_id = piece['edges'][edge]['id']
    return {'piece': piece['name'], 'from': [edge_id, float(reverse)],
            'to': [edge_id, float(not reverse)], 'dir': -1 if reverse else 1}


def prepare(context):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0.13))
    collider = context.object
    collider.dimensions = (0.26, 0.18, 0.10)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    context.scene.ac9_cloth_sim.body = collider
    bpy.ops.ac9_cloth_sim.new_pattern(name='Sewn panels')
    garment = copy.deepcopy(store.get(context)[0])
    for name, x in [('Left', -200), ('Right', 10)]:
        draft.add_polygon(garment, [[x, -150], [x + 190, -150], [x + 190, 150], [x, 150]], name=name)
    left, right = garment['pieces']
    garment['seams'] = [{'id': 'Center', 'a': seam_side(left, 1), 'b': seam_side(right, 3, True),
                         'enabled': True, 'source': 'user'}]
    garment['placement'] = {piece['name']: {'guide': pattern.FLAT, 'anchor': [0, 0],
                            'flat': {'o': [0, 0, 240], 'R': np.eye(3).tolist()}}
                            for piece in garment['pieces']}
    garment['symmetry'] = 'off'
    store.write(context, garment, keep=True)
    pattern_view.rebuild(context, *store.get(context), switch_document=True)
    mesh = dress.prepare(context, 30.0, shapes_only=True, placed_only=True)
    placed_view.build(context, store.get(context)[0], mesh['pat'], mesh['tris'], mesh['X'], mesh['pairs'])
    info, _ = dress.prepare(context, 30.0)
    return info


def verify(job, stages):
    with np.load(job / 'scene.idx.npz') as mesh:
        initial, stitches = mesh['Xinit'] * 0.001, mesh['E_st']
    a, b = stitches.T
    np.testing.assert_allclose(np.linalg.norm(initial[a] - initial[b], axis=1), 0.020, atol=1e-6)
    for stage in stages:
        log = json.loads((stage / 'run_log.json').read_text())
        assert log['device']['backend'] == linux_backend.current().lower() and not log.get('error'), log
        frames = np.load(stage / 'frames.npy')
        assert len(frames) > 1 and frames.shape[1:] == initial.shape and np.isfinite(frames).all()
    final = frames[-1]
    seam_mm = 1000 * np.linalg.norm(final[a] - final[b], axis=1).max()
    drop_mm = 1000 * (initial[:, 2] - final[:, 2]).mean()
    x, y, z = final.T
    inside = (abs(x) < 0.129) & (abs(y) < 0.089) & (z > 0.081) & (z < 0.179)
    supported = (abs(x) < 0.125) & (abs(y) < 0.085) & (z >= 0.179) & (z < 0.193)
    assert seam_mm < 2 and drop_mm > 15, (seam_mm, drop_mm)
    assert not inside.any() and supported.sum() >= 5 and (z < 0.175).sum() >= 5
    print(f"{log['device']['name']}: maximum seam gap {seam_mm:.3f} mm, mean drop {drop_mm:.1f} mm")


def main():
    if not bpy.app.background or bpy.data.filepath:
        raise RuntimeError('Run in an empty factory-startup background session.')
    addon_utils.enable('ac9_cloth_sim', default_set=True)
    prefs = dress.addon_prefs(bpy.context)
    prefs.fast_start = False
    try:
        with tempfile.TemporaryDirectory(prefix='ac9-compute-garment-') as temp:
            bpy.ops.wm.save_as_mainfile(filepath=str(Path(temp) / 'test.blend'))
            info = prepare(bpy.context)
            job = Path(info['dir'])
            stages = [job / f's{i + 1}' for i in range(len(info['stages']))]
            python = dress.newton_python(bpy.context)
            if not python:
                raise RuntimeError('Configure a Newton Python worker or set AC9_CLOTH_SIM_PYTHON.')
            env = dress.solver_process_env(python, info.get('solver_env', {}))
            result = subprocess.run([python, dress.RUN_STAGES, job / 'scene.idx.npz', job / 'avatar.npz', *stages],
                                    env=env)
            if result.returncode:
                for stage in stages:
                    output = stage / 'stdout.txt'
                    if output.exists():
                        print(output.read_text()[-3000:], file=sys.stderr)
                result.check_returncode()
            verify(job, stages)
    finally:
        addon_utils.disable('ac9_cloth_sim', default_set=True)


if __name__ == '__main__':
    main()
